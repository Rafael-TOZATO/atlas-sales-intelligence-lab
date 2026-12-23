import { describe, expect, it } from 'vitest';
import { parseCsv, suggestMapping, validateImport } from '@/lib/csv-import';

describe('CSV import validation', () => {
  it('maps and validates sales records using Brazilian numeric notation', () => {
    const table = parseCsv(
      'Data;Produto;Categoria;Região;Unidades;Receita;Custos;Descontos\n' +
      '2025-01-15;Produto A;Varejo;Brasil;10;1500,50;900,00;0',
    );
    const mapping = suggestMapping('sales', table.headers);
    const result = validateImport('sales', table, mapping, 'br');

    expect(result.issues).toEqual([]);
    expect(result.records.sales).toHaveLength(1);
    expect(result.records.sales[0]).toMatchObject({
      year: 2025,
      month: 0,
      units: 10,
      sales: 1500.5,
      cogs: 900,
      profit: 600.5,
    });
  });

  it('rejects invalid sales values before replacing the current dataset', () => {
    const table = parseCsv(
      'Data;Produto;Categoria;Região;Unidades;Receita;Custos\n' +
      '2025-01-15;Produto A;Varejo;Brasil;-10;1500,50;900,00',
    );
    const result = validateImport('sales', table, suggestMapping('sales', table.headers), 'br');

    expect(result.issues.length).toBeGreaterThan(0);
    expect(result.records.sales).toHaveLength(0);
  });

  it('deduplicates employees while preserving distinct project allocations', () => {
    const table = parseCsv(
      'Identificador;Departamento;Sexo;Salário;Dependentes;Projeto;Horas\n' +
      'EMP-001;Operações;Feminino;4500,00;1;Projeto A;40\n' +
      'EMP-001;Operações;Feminino;4500,00;1;Projeto B;20',
    );
    const result = validateImport('hr', table, suggestMapping('hr', table.headers), 'br');

    expect(result.issues).toEqual([]);
    expect(result.records.employees).toHaveLength(1);
    expect(result.records.assignments).toHaveLength(2);
    expect(result.records.assignments.reduce((sum, item) => sum + item.hours, 0)).toBe(60);
  });

  it('rejects duplicate employee and project allocations', () => {
    const table = parseCsv(
      'Identificador;Departamento;Sexo;Salário;Dependentes;Projeto;Horas\n' +
      'EMP-001;Operações;Feminino;4500,00;1;Projeto A;40\n' +
      'EMP-001;Operações;Feminino;4500,00;1;Projeto A;20',
    );
    const result = validateImport('hr', table, suggestMapping('hr', table.headers), 'br');

    expect(result.issues.some(issue => issue.field === 'Alocação')).toBe(true);
  });
});
