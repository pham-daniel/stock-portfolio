from moomoo import *
import pandas as pd
import sqlite3
from datetime import *
from time import *

trade_context = OpenSecTradeContext(filter_trdmarket=TrdMarket.US, host="127.0.0.1",port=11111)
end_date = date.today()
start_date = datetime.strptime("2024-1-1", "%Y-%m-%d").date()
while start_date < end_date:
    ret, data = trade_context.history_deal_list_query(start=str(end_date-timedelta(days=180)),end=str(end_date))
    if ret == RET_OK and data.shape[0] > 0:
        print(data)
    elif ret == RET_ERROR:
        print('history_deal_list_query error: ', data)
        break
    end_date -= timedelta(days=180)
    sleep(2)

trade_context.close()