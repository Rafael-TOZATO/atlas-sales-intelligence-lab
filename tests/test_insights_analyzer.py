import csv
import importlib.util
import tempfile
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).parents[1] / "scripts" / "insights_analyzer.py"
SPEC = importlib.util.spec_from_file_location("insights_analyzer", MODULE_PATH)
ANALYZER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ANALYZER)


class AnalyzerTests(unittest.TestCase):
    def write_csv(self, rows):
        temp = tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="", suffix=".csv", delete=False)
        writer = csv.writer(temp, delimiter=";")
        writer.writerows(rows)
        temp.close()
        self.addCleanup(Path(temp.name).unlink, missing_ok=True)
        return Path(temp.name)

    def test_analyzes_repository_schema_and_reconciles_profit(self):
        path = Path(__file__).parents[1] / "atlas-vendas.csv"
        rows, source = ANALYZER.read_csv(path)
        result = ANALYZER.aggregate(rows)
        self.assertEqual(len(rows), 1800)
        self.assertEqual(source["currency"], "USD")
        self.assertAlmostEqual(result["gross_profit"], result["sales"] - result["cogs"])
        self.assertGreater(result["gross_margin_pct"], 0)

    def test_accepts_portuguese_month_and_comma_decimal(self):
        path = self.write_csv([
            ["Ano", "Mês", "Produto", "Categoria", "Região", "Unidades", "Receita", "Custos", "Descontos", "Lucro"],
            ["2025", "Mar", "Produto A", "Varejo", "Brasil", "10", "1.234,50", "900,00", "20,00", "334,50"],
        ])
        rows, _ = ANALYZER.read_csv(path)
        self.assertEqual(rows[0]["month"], 3)
        self.assertEqual(rows[0]["sales"], 1234.5)
        self.assertEqual(ANALYZER.aggregate(rows)["gross_profit"], 334.5)

    def test_rejects_profit_that_does_not_match_sales_minus_cost(self):
        path = self.write_csv([
            ["Ano", "Mês", "Produto", "Categoria", "Região", "Unidades", "Receita", "Custos", "Lucro"],
            ["2025", "1", "Produto A", "Varejo", "Brasil", "10", "100", "70", "50"],
        ])
        with self.assertRaisesRegex(ValueError, "lucro informado difere"):
            ANALYZER.read_csv(path)

    def test_rejects_missing_required_fields(self):
        path = self.write_csv([["Produto", "Receita"], ["Produto A", "100"]])
        with self.assertRaisesRegex(ValueError, "Colunas obrigatórias"):
            ANALYZER.read_csv(path)

    def test_accepts_negative_gross_profit_when_costs_exceed_sales(self):
        path = self.write_csv([
            ["Ano", "Mês", "Produto", "Categoria", "Região", "Unidades", "Receita", "Custos", "Lucro"],
            ["2025", "1", "Produto A", "Varejo", "Brasil", "10", "100", "130", "-30"],
        ])
        rows, _ = ANALYZER.read_csv(path)
        result = ANALYZER.aggregate(rows)
        self.assertEqual(result["gross_profit"], -30)
        self.assertEqual(result["gross_margin_pct"], -30)

    def test_rejects_duplicate_normalised_headers(self):
        path = self.write_csv([
            ["Ano", "Mês", "Produto", " produto ", "Categoria", "Região", "Unidades", "Receita", "Custos"],
            ["2025", "1", "Produto A", "Produto A", "Varejo", "Brasil", "10", "100", "70"],
        ])
        with self.assertRaisesRegex(ValueError, "cabeçalhos vazios ou duplicados"):
            ANALYZER.read_csv(path)

    def test_rejects_impossible_calendar_dates(self):
        path = self.write_csv([
            ["Data", "Produto", "Categoria", "Região", "Unidades", "Receita", "Custos"],
            ["2025-02-31", "Produto A", "Varejo", "Brasil", "10", "100", "70"],
        ])
        with self.assertRaisesRegex(ValueError, "data fora do calendário"):
            ANALYZER.read_csv(path)


if __name__ == "__main__":
    unittest.main()
