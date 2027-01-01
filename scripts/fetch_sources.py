"""Fetch public sources. Set SEC_USER_AGENT with name and email."""
from pathlib import Path
import json, os, time, urllib.request
ROOT=Path(__file__).resolve().parents[1]; RAW=ROOT/"data/raw"; (RAW/"sec").mkdir(parents=True,exist_ok=True)
UA=os.environ.get("SEC_USER_AGENT","Portfolio Research contact@example.com")
def get(url,path,headers=None):
    req=urllib.request.Request(url,headers=headers or {"User-Agent":UA})
    with urllib.request.urlopen(req,timeout=60) as r: Path(path).write_bytes(r.read())
    print(path)
get("https://www.sec.gov/files/company_tickers_exchange.json",RAW/"sec_company_tickers_exchange.json")
get("https://www.nasdaqtrader.com/dynamic/SymDir/nasdaqlisted.txt",RAW/"nasdaqlisted.txt",{"User-Agent":"Mozilla/5.0"})
for code in ["NASDAQ100","SP500","DGS10","VIXCLS"]:
    get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={code}",RAW/f"fred_{code}.csv")
data=json.loads((RAW/"sec_company_tickers_exchange.json").read_text())["data"]
want={"AAPL","MSFT","NVDA","AMZN","GOOGL","META","AVGO","TSLA"}
for cik,name,ticker,exchange in data:
    if ticker in want:
        get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json",RAW/f"sec/{ticker}.json")
        time.sleep(0.2)
