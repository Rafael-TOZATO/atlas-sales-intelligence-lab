import { describe, expect, it } from 'vitest';
import { salesData, filterSales, initialFilters, total } from '@/lib/sales-data';

describe('sales dashboard dataset', () => {
  it('loads the CSV sales records and retains the prior-year comparison baseline', () => {
    const years = new Set(salesData.map(row => row.year));

    expect(salesData).toHaveLength(3600);
    expect(years).toEqual(new Set([2024, 2025]));
    expect(salesData.every(row => row.month >= 0 && row.month <= 11)).toBe(true);
  });

  it('calculates the annual comparison from the loaded data', () => {
    const current = total(filterSales(initialFilters, 2025));
    const prior = total(filterSales(initialFilters, 2024));

    expect(current.sales).toBeGreaterThan(0);
    expect(prior.sales).toBeGreaterThan(0);
    expect(current.margin).toBeGreaterThan(0);
    expect(prior.margin).toBeGreaterThan(0);
  });
});
