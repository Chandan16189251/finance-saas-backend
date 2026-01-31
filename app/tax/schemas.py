from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, Field


class IncomeTaxRequest(BaseModel):
    """
    Request model for income tax calculation.
    """
    annual_income: Decimal = Field(..., gt=0, description="Total annual income")
    age: int = Field(..., ge=18, le=100, description="Age of the taxpayer")
    regime: str = Field("new", pattern="^(new|old)$", description="Tax regime: 'new' or 'old'")


class TaxBreakdownResponse(BaseModel):
    """
    Detailed breakdown of tax calculation.
    """
    taxable_income: Decimal
    tax_on_income: Decimal
    cess: Decimal
    total_tax_payable: Decimal
    effective_rate_percent: float


class GSTRequest(BaseModel):
    """
    Request model for GST calculation.
    """
    amount: Decimal = Field(..., gt=0)
    gst_rate: Decimal = Field(..., ge=0, le=28, description="GST Rate in % (e.g., 5, 12, 18, 28)")


class GSTResponse(BaseModel):
    net_amount: Decimal
    gst_amount: Decimal
    total_amount: Decimal
