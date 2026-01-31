from decimal import Decimal
from app.tax.schemas import GSTResponse

def calculate_gst(amount: Decimal, rate: Decimal) -> GSTResponse:
    """
    Calculates GST (Exclusive). 
    If amount is 100, Rate 18%:
    GST = 18
    Total = 118
    """
    gst_amount = amount * (rate / Decimal("100"))
    total = amount + gst_amount
    
    return GSTResponse(
        net_amount=amount,
        gst_amount=gst_amount.quantize(Decimal("0.01")),
        total_amount=total.quantize(Decimal("0.01"))
    )
