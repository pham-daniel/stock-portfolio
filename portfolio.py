from moomoo import *
import pandas as pd
from currency_converter import CurrencyConverter

def get_individual_holdings(trade_context):
    conversion_rate = CurrencyConverter().convert(1,"USD","AUD")
    ret, data = trade_context.position_list_query()
    if ret == RET_OK:
        return pd.DataFrame({
        "Symbol": data["code"].str[3:],
        "Current Price": (data["average_cost"] * conversion_rate).round(2),
        "Qty": data["qty"],
        "Market Value": (data["market_val"] * conversion_rate).round(2),
        "Profit / Loss": (data["pl_val"] * conversion_rate).round(2),
        "Profit% / Loss%": data["pl_ratio_avg_cost"]
        })
    
trade_context = OpenSecTradeContext(filter_trdmarket=TrdMarket.US, host="127.0.0.1",port=11111)
individual_holdings = get_individual_holdings(trade_context)

print(individual_holdings)
trade_context.close()
