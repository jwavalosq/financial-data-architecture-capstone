"""Build financial data architecture capstone from public sources.

Sources: SEC company tickers and XBRL company facts, Nasdaq symbol
directory snapshot for local reconciliation, FRED index and rate
series. Paper portfolio only. No investment advice.
"""
from pathlib import Path
import hashlib, json, sqlite3
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw"; MODELED = ROOT / "data/modeled"; CHARTS = ROOT / "charts"; RESULTS = ROOT / "results"
for d in [MODELED, CHARTS, RESULTS]: d.mkdir(parents=True, exist_ok=True)
AS_OF = pd.Timestamp("2026-12-31")
SELECTED = ["AAPL","MSFT","NVDA","AMZN","GOOGL","META","AVGO","TSLA"]

# Bronze manifest
manifest=[]
for p in sorted(RAW.rglob("*")):
    if p.is_file():
        manifest.append({"file":str(p.relative_to(ROOT)),"bytes":p.stat().st_size,
                         "sha256":hashlib.sha256(p.read_bytes()).hexdigest()})
pd.DataFrame(manifest).to_csv(MODELED/"bronze_manifest.csv",index=False)

# Reference data and entity resolution
sec_raw=json.loads((RAW/"sec_company_tickers_exchange.json").read_text())
sec=pd.DataFrame(sec_raw["data"],columns=["cik","sec_name","ticker","exchange"])
sec["cik10"]=sec.cik.map(lambda x:f"{int(x):010d}")
nasdaq=pd.read_csv(RAW/"nasdaqlisted.txt",sep="|",dtype=str)
file_time=nasdaq[nasdaq.Symbol.str.startswith("File Creation Time",na=False)]
nasdaq=nasdaq[~nasdaq.Symbol.str.startswith("File Creation Time",na=False)].copy()
nasdaq=nasdaq.rename(columns={"Symbol":"ticker","Security Name":"nasdaq_name","Market Category":"market_category",
                              "Test Issue":"test_issue","Financial Status":"financial_status","ETF":"is_etf"})
master=sec.merge(nasdaq[["ticker","nasdaq_name","market_category","test_issue","financial_status","is_etf"]],
                 on="ticker",how="outer",indicator=True)
master["entity_key"]="SEC:"+master.cik10.fillna("UNKNOWN")
master["security_key"]=master.entity_key+":"+master.ticker
master["in_sec"]=master._merge.isin(["left_only","both"])
master["in_nasdaq_directory"]=master._merge.isin(["right_only","both"])
master["snapshot_date"]=AS_OF.date().isoformat()
master["source_note"]="SEC public reference plus Nasdaq directory snapshot reconciled locally"
master=master.drop(columns=["_merge"])
master.to_csv(MODELED/"dim_security.csv",index=False)
selected=master[master.ticker.isin(SELECTED)].copy()
selected.to_csv(MODELED/"dim_security_selected.csv",index=False)

# Point in time fundamentals from SEC XBRL
concepts={
 "RevenueFromContractWithCustomerExcludingAssessedTax":"revenue",
 "Revenues":"revenue_alt","NetIncomeLoss":"net_income","ProfitLoss":"net_income","Assets":"assets",
 "Liabilities":"liabilities","StockholdersEquity":"equity",
 "CashAndCashEquivalentsAtCarryingValue":"cash",
 "NetCashProvidedByUsedInOperatingActivities":"operating_cash_flow",
 "EarningsPerShareDiluted":"eps_diluted"}
rows=[]
for ticker in SELECTED:
    payload=json.loads((RAW/f"sec/{ticker}.json").read_text())
    cik=f"{payload['cik']:010d}"; entity=payload.get("entityName")
    gaap=payload.get("facts",{}).get("us-gaap",{})
    for concept,metric in concepts.items():
        if concept not in gaap: continue
        for unit,obs in gaap[concept].get("units",{}).items():
            for o in obs:
                if not o.get("end") or not o.get("filed"): continue
                rows.append({"ticker":ticker,"cik10":cik,"entity_name":entity,"concept":concept,"metric":metric,
                             "unit":unit,"period_start":o.get("start"),"period_end":o.get("end"),
                             "known_at":o.get("filed"),"form":o.get("form"),"fiscal_year":o.get("fy"),
                             "fiscal_period":o.get("fp"),"accession":o.get("accn"),"frame":o.get("frame"),
                             "value":o.get("val")})
fund=pd.DataFrame(rows)
for c in ["period_start","period_end","known_at"]: fund[c]=pd.to_datetime(fund[c],errors="coerce")
fund=fund[(fund.known_at<=AS_OF)&(fund.period_end>="2015-01-01")].copy()
fund["version_rank"]=fund.sort_values("known_at").groupby(
    ["ticker","concept","unit","period_start","period_end"],dropna=False).cumcount()+1
fund["is_latest_known_version"]=fund.version_rank==fund.groupby(
    ["ticker","concept","unit","period_start","period_end"],dropna=False).version_rank.transform("max")
fund=fund.sort_values(["ticker","metric","period_end","known_at"])
fund.to_csv(MODELED/"fact_fundamental_pit.csv",index=False)

# Latest annual snapshot known by AS_OF, duration near one year for flow metrics
annual=fund[fund.form.isin(["10-K","10-K/A","10-Q","10-Q/A"])].copy()
annual["duration_days"]=(annual.period_end-annual.period_start).dt.days
flow=["revenue","revenue_alt","net_income","operating_cash_flow","eps_diluted"]
annual=annual[((annual.metric.isin(flow))&(annual.form.isin(["10-K","10-K/A"]))&(annual.duration_days.between(300,400)))|(~annual.metric.isin(flow))]
annual=annual.sort_values("known_at").groupby(["ticker","concept","unit","period_start","period_end"],dropna=False,as_index=False).tail(1)
annual["metric"]=annual.metric.replace({"revenue_alt":"revenue"})
annual=annual.sort_values(["period_end","known_at"]).groupby(["ticker","metric"],as_index=False).tail(1)
snap=annual.pivot_table(index="ticker",columns="metric",values="value",aggfunc="first").reset_index()
if "revenue" not in snap: snap["revenue"]=np.nan
for c in ["revenue","net_income","assets","liabilities","equity","cash","operating_cash_flow","eps_diluted"]:
    if c not in snap: snap[c]=np.nan
snap["net_margin"]=snap.net_income/snap.revenue
snap["equity_ratio"]=snap.equity/snap.assets
snap["cash_to_assets"]=snap.cash/snap.assets
snap["as_of"]=AS_OF.date().isoformat()
snap.to_csv(MODELED/"mart_company_snapshot.csv",index=False)

# Market modeled tables from FRED
series={"NASDAQ100":"nasdaq100","SP500":"sp500","DGS10":"us10y","VIXCLS":"vix"}
market=None
for code,name in series.items():
    d=pd.read_csv(RAW/f"fred_{code}.csv")
    d.columns=["date",name]; d.date=pd.to_datetime(d.date); d[name]=pd.to_numeric(d[name],errors="coerce")
    market=d if market is None else market.merge(d,on="date",how="outer")
market=market.sort_values("date")
market=market[(market.date>="2017-01-01")&(market.date<=AS_OF)].copy()
for c in ["nasdaq100","sp500"]:
    market[c+"_return"]=market[c].pct_change(fill_method=None)
    market[c+"_drawdown"]=market[c]/market[c].cummax()-1
market["nasdaq_vol_21d"]=market.nasdaq100_return.rolling(21).std()*np.sqrt(252)
market["nasdaq_vol_63d"]=market.nasdaq100_return.rolling(63).std()*np.sqrt(252)
market.to_csv(MODELED/"fact_market_daily.csv",index=False)

# Paper portfolio ledger: monthly contribution, 80 percent Nasdaq100 proxy, 20 percent cash.
# Index is a proxy, not a tradable price. Fees modeled as 5 bps on trades.
px=market.dropna(subset=["nasdaq100"]).copy().reset_index(drop=True)
px["month"]=px.date.dt.to_period("M")
trade_dates=px.groupby("month").tail(1).date.tolist()
cash=0.0; units=0.0; ledger=[]; positions=[]; trade_id=0
for _,row in px.iterrows():
    date=row.date; price=row.nasdaq100
    if date in trade_dates and date>=pd.Timestamp("2020-01-01"):
        contribution=1000.0; cash+=contribution; trade_id+=1
        ledger += [
            {"date":date,"trade_id":trade_id,"account":"Cash","debit":contribution,"credit":0,"memo":"Monthly paper contribution"},
            {"date":date,"trade_id":trade_id,"account":"Owner capital","debit":0,"credit":contribution,"memo":"Monthly paper contribution"}]
        target_units=(cash+units*price)*0.80/price
        delta=target_units-units; gross=abs(delta*price); fee=gross*0.0005
        if abs(delta)>1e-9:
            trade_id+=1; cash-=delta*price+fee; units+=delta
            ledger += [
                {"date":date,"trade_id":trade_id,"account":"Index proxy position","debit":max(delta*price,0),"credit":max(-delta*price,0),"memo":"Rebalance to 80 percent proxy"},
                {"date":date,"trade_id":trade_id,"account":"Cash","debit":max(-delta*price,0),"credit":max(delta*price,0),"memo":"Rebalance settlement"},
                {"date":date,"trade_id":trade_id,"account":"Fees","debit":fee,"credit":0,"memo":"Modeled 5 bps fee"},
                {"date":date,"trade_id":trade_id,"account":"Cash","debit":0,"credit":fee,"memo":"Modeled fee payment"}]
    if date>=pd.Timestamp("2020-01-01"):
        value=cash+units*price
        positions.append({"date":date,"cash":cash,"units":units,"proxy_price":price,
                          "position_value":units*price,"portfolio_value":value,
                          "cash_weight":cash/value if value else np.nan,
                          "proxy_weight":units*price/value if value else np.nan})
ledger=pd.DataFrame(ledger); pos=pd.DataFrame(positions)
pos["daily_return"]=pos.portfolio_value.pct_change(fill_method=None)
# contribution days distort return; risk uses index returns and portfolio weights separately
ledger.to_csv(MODELED/"fact_ledger.csv",index=False); pos.to_csv(MODELED/"fact_position_daily.csv",index=False)

# Risk mart
ret=market.dropna(subset=["nasdaq100_return","sp500_return"]).copy()
def risk_stats(r):
    r=r.dropna(); ann=r.mean()*252; vol=r.std()*np.sqrt(252)
    sharpe=ann/vol if vol else np.nan
    var95=np.quantile(r,0.05); es95=r[r<=var95].mean()
    return ann,vol,sharpe,var95,es95
rows=[]
for label,frame in [("2017-2026",ret),("2020-2026",ret[ret.date>="2020-01-01"]),("2022",ret[ret.date.dt.year==2022])]:
    for asset,col in [("Nasdaq-100","nasdaq100_return"),("S&P 500","sp500_return")]:
        ann,vol,sharpe,var95,es95=risk_stats(frame[col])
        beta=np.cov(frame[col],frame.sp500_return)[0,1]/np.var(frame.sp500_return,ddof=1) if asset!="S&P 500" else 1.0
        rows.append({"window":label,"asset":asset,"observations":len(frame),"annualized_return":ann,
                     "annualized_volatility":vol,"sharpe_zero_cash":sharpe,"var95_daily":var95,
                     "expected_shortfall95_daily":es95,"beta_vs_sp500":beta})
risk=pd.DataFrame(rows); risk.to_csv(MODELED/"mart_risk.csv",index=False)

# Semantic layer
semantic=pd.DataFrame([
 ["portfolio_value","Cash plus position value at modeled proxy price","USD","fact_position_daily"],
 ["proxy_weight","Position value divided by portfolio value","ratio","fact_position_daily"],
 ["known_at","Date a fundamental fact became public in a filing","date","fact_fundamental_pit"],
 ["period_end","Economic period end for a fundamental fact","date","fact_fundamental_pit"],
 ["var95_daily","Fifth percentile of daily returns in window","ratio","mart_risk"],
 ["expected_shortfall95_daily","Mean daily return at or below VaR95","ratio","mart_risk"],
 ["net_margin","Net income divided by revenue, latest annual known by as-of","ratio","mart_company_snapshot"],
],columns=["metric","definition","unit","source_table"])
semantic.to_csv(MODELED/"semantic_metrics.csv",index=False)

# SQLite warehouse
db=ROOT/"data/finance_warehouse.db"
if db.exists(): db.unlink()
con=sqlite3.connect(db)
for name,frame in [("dim_security",master),("dim_security_selected",selected),
                   ("fact_fundamental_pit",fund),("mart_company_snapshot",snap),
                   ("fact_market_daily",market),("fact_ledger",ledger),
                   ("fact_position_daily",pos),("mart_risk",risk),("semantic_metrics",semantic)]:
    frame.to_sql(name,con,index=False,if_exists="replace")
con.close()

# Charts
plt.figure(figsize=(11,6))
plt.plot(market.date,market.nasdaq100/market.nasdaq100.dropna().iloc[0]*100,label="Nasdaq-100 indexed")
plt.plot(market.date,market.sp500/market.sp500.dropna().iloc[0]*100,label="S&P 500 indexed")
plt.title("Growth of 100, index levels, 2017 to 2026"); plt.ylabel("Indexed level"); plt.legend(); plt.tight_layout()
plt.savefig(CHARTS/"01_index_growth.png",dpi=180); plt.close()
plt.figure(figsize=(11,5)); plt.fill_between(market.date,market.nasdaq100_drawdown*100,0)
plt.title("Nasdaq-100 drawdown from prior peak"); plt.ylabel("Percent"); plt.tight_layout()
plt.savefig(CHARTS/"02_drawdown.png",dpi=180); plt.close()
plt.figure(figsize=(11,5)); plt.plot(market.date,market.nasdaq_vol_21d*100,label="21 day")
plt.plot(market.date,market.nasdaq_vol_63d*100,label="63 day")
plt.title("Nasdaq-100 rolling annualized volatility"); plt.ylabel("Percent"); plt.legend(); plt.tight_layout()
plt.savefig(CHARTS/"03_volatility.png",dpi=180); plt.close()
plt.figure(figsize=(11,6)); plt.plot(pos.date,pos.portfolio_value,label="Paper portfolio value")
plt.plot(pos.date,pos.cash,label="Cash")
plt.title("Paper portfolio, monthly contribution, 80 percent index proxy"); plt.ylabel("USD"); plt.legend(); plt.tight_layout()
plt.savefig(CHARTS/"04_paper_portfolio.png",dpi=180); plt.close()
plot_snap=snap.sort_values("net_margin")
plt.figure(figsize=(10,5)); plt.barh(plot_snap.ticker,plot_snap.net_margin*100)
plt.title("Latest annual net margin known by Dec 31, 2026"); plt.xlabel("Percent"); plt.tight_layout()
plt.savefig(CHARTS/"05_net_margin.png",dpi=180); plt.close()

# Checks
ledger_balance=ledger.groupby("trade_id").debit.sum()-ledger.groupby("trade_id").credit.sum()
checks=[
 ("selected securities resolved",len(selected)==8,len(selected)),
 ("security keys unique",master.security_key.is_unique,master.security_key.nunique()),
 ("fundamental known_at not after as-of",bool((fund.known_at<=AS_OF).all()),str(fund.known_at.max())),
 ("fundamental versions retained",bool((fund.version_rank>1).any()),int((fund.version_rank>1).sum())),
 ("market dates unique",market.date.is_unique,len(market)),
 ("ledger trades balance",bool((ledger_balance.abs()<1e-6).all()),float(ledger_balance.abs().max())),
 ("position value reconciles",bool(np.allclose(pos.portfolio_value,pos.cash+pos.position_value)),float((pos.portfolio_value-pos.cash-pos.position_value).abs().max())),
 ("weights sum to one",bool(np.allclose((pos.cash_weight+pos.proxy_weight).dropna(),1)),float((pos.cash_weight+pos.proxy_weight-1).abs().max())),
 ("risk observations positive",bool((risk.observations>100).all()),int(risk.observations.min())),
 ("snapshot eight companies",len(snap)==8,len(snap)),
]
checks_df=pd.DataFrame(checks,columns=["check","passed","detail"])
checks_df.to_csv(RESULTS/"checks.csv",index=False)
summary={
 "as_of":str(AS_OF.date()),"sec_rows":int(len(sec)),"nasdaq_directory_rows":int(len(nasdaq)),
 "master_rows":int(len(master)),"selected":SELECTED,"fundamental_rows":int(len(fund)),
 "market_rows":int(len(market)),"market_start":str(market.date.min().date()),"market_end":str(market.date.max().date()),
 "latest_nasdaq100":float(market.dropna(subset=["nasdaq100"]).iloc[-1].nasdaq100),
 "latest_sp500":float(market.dropna(subset=["sp500"]).iloc[-1].sp500),
 "paper_final_value":float(pos.iloc[-1].portfolio_value),"paper_cash":float(pos.iloc[-1].cash),
 "paper_proxy_weight":float(pos.iloc[-1].proxy_weight),"checks_passed":int(checks_df.passed.sum()),
 "checks_total":int(len(checks_df))}
(RESULTS/"summary.json").write_text(json.dumps(summary,indent=2))
print(json.dumps(summary,indent=2)); print(checks_df.to_string(index=False))
assert checks_df.passed.all()
