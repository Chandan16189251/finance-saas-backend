from decimal import Decimal
from app.tax.schemas import TaxBreakdownResponse

def calculate_new_regime_tax(income: Decimal) -> Decimal:
    """
    Calculates tax based on New Regime Slabs (FY 2024-25).
    Slabs:
    - 0 to 3L: Nil
    - 3L to 7L: 5%
    - 7L to 10L: 10%
    - 10L to 12L: 15%
    - 12L to 15L: 20%
    - Above 15L: 30%
    """
    tax = Decimal("0.00")
    
    # Slabs configuration (limit, rate)
    slabs = [
        (Decimal("300000"), Decimal("0.00")),
        (Decimal("700000"), Decimal("0.05")),
        (Decimal("1000000"), Decimal("0.10")),
        (Decimal("1200000"), Decimal("0.15")),
        (Decimal("1500000"), Decimal("0.20")),
    ]
    
    previous_limit = Decimal("0.00")
    remaining_income = income

    for limit, rate in slabs:
        if income > limit:
            taxable_slab = limit - previous_limit
            tax += taxable_slab * rate
            previous_limit = limit
        else:
            taxable_slab = income - previous_limit
            if taxable_slab > 0:
                tax += taxable_slab * rate
            return tax
            
    # Handle income above last slab (15L)
    if income > Decimal("1500000"):
        tax += (income - Decimal("1500000")) * Decimal("0.30")
        
    return tax

def calculate_income_tax(income: Decimal, regime: str = "new") -> TaxBreakdownResponse:
    """
    Main entry point for tax calculation.
    """
    tax = Decimal("0.00")
    
    # 1. Standard Deduction (New Regime FY 24-25 allows 75k? Let's check. 
    # For simplicity in this step, let's assume 'income' passed is ALREADY taxable income after deductions, 
    # OR we apply a flat standard deduction.
    # Let's assume input is "Gross Total Income" and we apply Standard Deduction of 50,000 (Standard for salaried) 
    # NOTE: In real app, we would ask "Salaried?"
    # let's keep it simple: Input is Net Taxable Income for now to avoid complexity of deductions yet.
    
    if regime == "new":
        tax = calculate_new_regime_tax(income)
        
        # Rebate u/s 87A: If income <= 7L, Tax is 0
        if income <= Decimal("700000"):
            tax = Decimal("0.00")

    # Cess 4%
    cess = tax * Decimal("0.04")
    total_tax = tax + cess
    
    return TaxBreakdownResponse(
        taxable_income=income,
        tax_on_income=tax.quantize(Decimal("0.01")),
        cess=cess.quantize(Decimal("0.01")),
        total_tax_payable=total_tax.quantize(Decimal("0.01")),
        effective_rate_percent=float((total_tax / income * 100).quantize(Decimal("0.01"))) if income > 0 else 0.0
    )
