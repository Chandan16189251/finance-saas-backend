from decimal import Decimal
import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.tax.services.income_tax import calculate_income_tax

def test_tax_calculation():
    print("Running Tax Calculation Verification...")
    
    # Case 1: Income 5L (New Regime)
    # 0-3L: 0
    # 3-5L: 5% of 2L = 10,000
    # Rebate u/s 87A: Since < 7L, Tax = 0
    income = Decimal("500000")
    result = calculate_income_tax(income)
    print(f"Income: {income}, Tax: {result.total_tax_payable}, Expected: 0.00")
    assert result.total_tax_payable == Decimal("0.00")
    
    # Case 2: Income 9L (New Regime)
    # 0-3L: 0
    # 3-7L: 5% of 4L = 20,000
    # 7-9L: 10% of 2L = 20,000
    # Total Tax = 40,000
    # Cess 4% = 1,600
    # Total Payable = 41,600
    income = Decimal("900000")
    result = calculate_income_tax(income)
    print(f"Income: {income}, Tax: {result.total_tax_payable}, Expected: 41600.00")
    assert result.total_tax_payable == Decimal("41600.00")

    # Case 3: Income 15L (New Regime)
    # 0-3: 0
    # 3-7: 20k
    # 7-10: 30k
    # 10-12: 30k
    # 12-15: 60k
    # Total Tax = 1,40,000
    # Cess 4% = 5,600
    # Total = 1,45,600
    income = Decimal("1500000")
    result = calculate_income_tax(income)
    print(f"Income: {income}, Tax: {result.total_tax_payable}, Expected: 145600.00")
    assert result.total_tax_payable == Decimal("145600.00")

    print("\n✅ All Tax Tests Passed!")

if __name__ == "__main__":
    test_tax_calculation()
