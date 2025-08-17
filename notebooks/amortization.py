#%%
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import numpy as np

# %%
def amortization(principal: float, interest: float, period: int) -> float:
    """
    Purpose: This function is produces the monthly cost of a mortgage for further experiementation.
    Status: Incomplete
    Details: Let:
        p = prinicpal, r = interest rate, n = time period in months
        Equation:
            Montly Payments = p * { [ r( 1 + r)^n ] / (1 + r)^n - 1 }
    """
    p = principal
    r = interest/12
    n = period
    blocked_r = (1+ r)**n
    numerator = (r*blocked_r)
    denominator = (blocked_r - 1)
    m = p * (numerator/ denominator)
    return round(m,2)

#%%
# 360 months is 30 year period
print(amortization(400000, 0.0675, 360))