from decimal import Decimal
from app.tax.services.income_tax import calculate_income_tax

def test_calculate_income_tax_zero_income():
    result = calculate_income_tax(Decimal("0"), "new")
    assert result.total_tax_payable == Decimal("0")
    assert result.effective_rate_percent == 0.0

def test_calculate_income_tax_rebate_limit():
    # Income up to 7L is tax-free under New Regime (87A rebate)
    result = calculate_income_tax(Decimal("700000"), "new")
    assert result.total_tax_payable == Decimal("0")

def test_calculate_income_tax_above_rebate():
    # Income 7,00,001 -> Tax applies on slabs
    # Slab 3-7L @ 5% = 20,000
    # Slab 7L-7,00,001 @ 10% = 0.1
    # Total = 20,000.1 + Cess (4%)
    result = calculate_income_tax(Decimal("700001"), "new")
    assert result.total_tax_payable > Decimal("0")
    assert result.total_tax_payable > Decimal("20000")

def test_calculate_income_tax_high_income():
    # 15L income
    result = calculate_income_tax(Decimal("1500000"), "new")
    # Expected tax roughly 1.5L (approx check)
    assert result.total_tax_payable > Decimal("100000")
