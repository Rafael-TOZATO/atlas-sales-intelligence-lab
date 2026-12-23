#!/usr/bin/env python3
"""Local CSV analyzer for Insights Playground; standard library only."""
from __future__ import annotations

import argparse
import csv
import datetime
import io
import json
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

ALIASES = {
    "year": {"ano", "year"}, "month": {"mes", "month"}, "date": {"data", "date"},
    "product": {"produto", "product"}, "category": {"categoria", "category", "segmento", "segment"},
    "region": {"regiao", "region", "pais", "country"}, "units": {"unidades", "units", "unitssold", "unidadesvendidas"},
    "sales": {"receita", "receitaliquida", "vendas", "sales", "vendasusd", "receitausd"},
    "cogs": {"custos", "cogs", "cost", "custosusd"},
    "discounts": {"descontos", "discounts", "descontosusd"}, "profit": {"lucro", "profit", "lucrousd", "lucrobruto"},
}
MONTHS = {
    "jan": 1, "janeiro": 1, "january": 1, "feb": 2, "fev": 2, "fevereiro": 2, "february": 2,
    "mar": 3, "marco": 3, "march": 3, "apr": 4, "abr": 4, "abril": 4, "april": 4,
    "may": 5, "mai": 5, "maio": 5, "jun": 6, "junho": 6, "june": 6,
    "jul": 7, "julho": 7, "july": 7, "aug": 8, "ago": 8, "agosto": 8, "august": 8,
    "sep": 9, "set": 9, "setembro": 9, "september": 9, "oct": 10, "out": 10, "outubro": 10, "october": 10,
    "nov": 11, "novembro": 11, "dec": 12, "dez": 12, "dezembro": 12, "december": 12,
}


def normalise(value: str) -> str:
    raw = unicodedata.normalize("NFD", value.strip().lower())
    return re.sub(r"[^a-z0-9]", "", "".join(ch for ch in raw if unicodedata.category(ch) != "Mn"))


def parse_number(value: str, field: str, line: int, allow_negative: bool = False) -> float:
    raw = value.strip().replace("\u00a0", "").replace(" ", "")
    if not raw:
        raise ValueError(f"Linha {line}: campo {field} vazio.")
    if "," in raw and "." in raw:
        raw = raw.replace(".", "").replace(",", ".") if raw.rfind(",") > raw.rfind(".") else raw.replace(",", "")
    elif "," in raw:
        raw = raw.replace(",", ".")
    try:
        number = float(raw)
    except ValueError as exc:
        raise ValueError(f"Linha {line}: número inválido em {field}: {value!r}.") from exc
    if not (-float("inf") < number < float("inf")) or (not allow_negative and number < 0):
        qualifier = "finito" if allow_negative else "finito e não negativo"
        raise ValueError(f"Linha {line}: {field} deve ser {qualifier}.")
    return number


def read_csv(path: Path) -> tuple[list[dict], dict]:
    text = path.read_text(encoding="utf-8-sig")
    try:
        dialect = csv.Sniffer().sniff(text[:8192], delimiters=";,\t,")
    except csv.Error:
        dialect = csv.excel
        first_line = text.splitlines()[0] if text.splitlines() else ""
        dialect.delimiter = ";" if first_line.count(";") >= first_line.count(",") else ","
    reader = csv.DictReader(io.StringIO(text), dialect=dialect)
    if not reader.fieldnames:
        raise ValueError("CSV sem cabeçalho.")
    normalised_headers = [normalise(h or "") for h in reader.fieldnames]
    if any(not header for header in normalised_headers) or len(set(normalised_headers)) != len(normalised_headers):
        raise ValueError("CSV contém cabeçalhos vazios ou duplicados.")
    headers = {normalise(h): h for h in reader.fieldnames if h}
    mapped = {key: next((headers[a] for a in aliases if a in headers), None) for key, aliases in ALIASES.items()}
    required = ("product", "category", "region", "units", "sales", "cogs")
    missing = [key for key in required if not mapped[key]]
    if not mapped["date"] and not (mapped["year"] and mapped["month"]):
        missing.append("date ou year + month")
    if missing:
        raise ValueError("Colunas obrigatórias não identificadas: " + ", ".join(missing))

    rows = []
    for line, raw in enumerate(reader, start=2):
        if not any((v or "").strip() for v in raw.values()):
            continue

        def value(key: str, default: str = "") -> str:
            column = mapped.get(key)
            return (raw.get(column) or default).strip() if column else default

        if mapped["date"]:
            date = value("date")
            iso = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", date)
            br = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", date)
            match = iso or br
            if not match:
                raise ValueError(f"Linha {line}: data inválida: {date!r}.")
            parts = [int(part) for part in match.groups()]
            year, month, day = (parts[0], parts[1], parts[2]) if iso else (parts[2], parts[1], parts[0])
            try:
                datetime.date(year, month, day)
            except ValueError as exc:
                raise ValueError(f"Linha {line}: data fora do calendário: {date!r}.") from exc
            if not 1900 <= year <= 9999:
                raise ValueError(f"Linha {line}: ano fora do intervalo permitido.")
        else:
            try:
                year = int(value("year"))
                month_raw = normalise(value("month"))
                month = int(month_raw) if month_raw.isdigit() else MONTHS.get(month_raw, 0)
            except ValueError as exc:
                raise ValueError(f"Linha {line}: ano inválido.") from exc
            if not 1900 <= year <= 9999 or not 1 <= month <= 12:
                raise ValueError(f"Linha {line}: ano ou mês fora do intervalo permitido.")

        product, category, region = value("product"), value("category"), value("region")
        if not product or not category or not region:
            raise ValueError(f"Linha {line}: produto, categoria e região são obrigatórios.")
        units = parse_number(value("units"), "unidades", line)
        if not units.is_integer():
            raise ValueError(f"Linha {line}: unidades deve ser inteiro.")
        sales = parse_number(value("sales"), "receita", line)
        cogs = parse_number(value("cogs"), "custos", line)
        discounts = parse_number(value("discounts", "0") or "0", "descontos", line)
        profit = sales - cogs
        if mapped["profit"] and value("profit"):
            supplied_profit = parse_number(value("profit"), "lucro", line, allow_negative=True)
            if abs(supplied_profit - profit) > 0.01:
                raise ValueError(f"Linha {line}: lucro informado difere de receita menos custos.")
        rows.append({"year": year, "month": month, "product": product, "category": category,
                     "region": region, "units": int(units), "sales": sales, "cogs": cogs,
                     "discounts": discounts, "profit": profit})
    if not rows:
        raise ValueError("CSV sem registros válidos.")
    if len(rows) > 50000:
        raise ValueError("O limite do analisador é de 50.000 registros.")
    currency = "USD" if any("usd" in normalise(h) for h in reader.fieldnames) else "não identificada"
    return rows, {"delimiter": dialect.delimiter, "currency": currency, "columns": mapped}


def aggregate(rows: list[dict]) -> dict:
    sales = sum(row["sales"] for row in rows)
    cogs = sum(row["cogs"] for row in rows)
    profit = sales - cogs
    units = sum(row["units"] for row in rows)
    return {"sales": round(sales, 2), "cogs": round(cogs, 2), "gross_profit": round(profit, 2),
            "gross_margin_pct": round(profit / sales * 100, 2) if sales else None,
            "units": units, "discounts": round(sum(row["discounts"] for row in rows), 2),
            "revenue_per_unit": round(sales / units, 2) if units else None}


def group_by(rows: list[dict], field: str, limit: int) -> list[dict]:
    groups = defaultdict(list)
    for row in rows:
        groups[row[field]].append(row)
    return [{"name": name, **aggregate(items)} for name, items in sorted(
        groups.items(), key=lambda item: sum(r["sales"] for r in item[1]), reverse=True
    )[:limit]]


def main() -> int:
    parser = argparse.ArgumentParser(description="Valida e resume uma base CSV comercial.")
    parser.add_argument("csv", type=Path, help="Caminho para o CSV de vendas")
    parser.add_argument("--top", type=int, default=5, help="Quantidade de grupos exibidos (1–50)")
    args = parser.parse_args()
    if not 1 <= args.top <= 50:
        parser.error("--top deve estar entre 1 e 50")
    try:
        rows, source = read_csv(args.csv)
        output = {
            "source": {"file": args.csv.name, "records": len(rows), "years": sorted({r["year"] for r in rows}), **source},
            "summary": aggregate(rows),
            "segments": {
                "products_by_revenue": group_by(rows, "product", args.top),
                "categories_by_revenue": group_by(rows, "category", args.top),
                "regions_by_revenue": group_by(rows, "region", args.top),
                "products_by_profit": sorted(group_by(rows, "product", 50), key=lambda r: r["gross_profit"], reverse=True)[:args.top],
            },
            "quality": {"status": "valid", "profit_rule": "gross_profit = sales - cogs", "external_transmission": False},
        }
        print(json.dumps(output, ensure_ascii=False, indent=2))
        return 0
    except (OSError, UnicodeError, csv.Error, ValueError) as exc:
        print(json.dumps({"quality": {"status": "invalid"}, "error": str(exc)}, ensure_ascii=False, indent=2), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
