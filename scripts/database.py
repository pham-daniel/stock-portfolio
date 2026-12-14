from moomoo import *
import pandas as pd
import sqlite3
from datetime import *
from time import *
from currency_converter import CurrencyConverter

conn = sqlite3.connect("historical_transactions.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS past_transactions(
deal_id INTEGER PRIMARY KEY,
trade_side TEXT,
code TEXT,
qty INTEGER,
change DECIMAL,
timestamp TEXT
);
""")

conn = sqlite3.connect("historical_transactions.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS funding_history(
id INTEGER PRIMARY KEY,
funding_side TEXT,
amount DECIMAL,
date TEXT
);
""")

trade_context = OpenSecTradeContext(filter_trdmarket=TrdMarket.US, host="127.0.0.1",port=11111)
end_date = date.today()
start_date = datetime.strptime("2024-1-1", "%Y-%m-%d").date()
conversion_rate = CurrencyConverter().convert(1,"USD","AUD")

while start_date < end_date:
    ret, data = trade_context.history_deal_list_query(start=str(end_date-timedelta(days=180)),end=str(end_date))
    if ret == RET_OK and data.shape[0] > 0:
        entry = pd.DataFrame({
            "deal_id": data["deal_id"],
            "trade_side": data["trd_side"],
            "code": data["code"].str[3:],
            "qty": data["qty"],
            "change": (data["qty"] * data["price"] * conversion_rate).round(2),
            "timestamp": data["create_time"]
        })
        
        existing_ids = pd.read_sql("SELECT deal_id FROM past_transactions", conn)["deal_id"]
        
        new_rows = entry[~entry["deal_id"].isin(existing_ids)]
        
        if new_rows.empty:
            break
        
        new_rows.to_sql(
            name = "past_transactions",
            con = conn,
            if_exists = "append",
            index = False
        )
        
    elif ret == RET_ERROR:
        print('history_deal_list_query error: ', data)
        break
    
    end_date -= timedelta(days=180)
    sleep(2)

trade_context.close()
conn.commit()
conn.close()