from pathlib import Path
import json
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter
ROOT=Path(__file__).resolve().parents[1]
summary=json.loads((ROOT/"results/summary.json").read_text())
snap=pd.read_csv(ROOT/"data/modeled/mart_company_snapshot.csv")
risk=pd.read_csv(ROOT/"data/modeled/mart_risk.csv")
pos=pd.read_csv(ROOT/"data/modeled/fact_position_daily.csv")
checks=pd.read_csv(ROOT/"results/checks.csv")

readme=f"""# Financial Data Architecture Capstone

A point in time financial data platform for reference data,
company fundamentals, market risk, a paper portfolio ledger,
and governed analytics.

As of Dec 31, 2026. Education project. Paper portfolio only.
Not investment advice.

## Headline results

- SEC reference rows reconciled: {summary['sec_rows']:,}
- Nasdaq directory rows reconciled locally: {summary['nasdaq_directory_rows']:,}
- Security master rows: {summary['master_rows']:,}
- Selected Nasdaq companies: AAPL, MSFT, NVDA, AMZN, GOOGL, META, AVGO, TSLA
- Point in time fundamental facts retained: {summary['fundamental_rows']:,}
- Market history: {summary['market_start']} to {summary['market_end']}, {summary['market_rows']:,} rows
- Latest Nasdaq-100 index level in modeled data: {summary['latest_nasdaq100']:,.2f}
- Latest S&P 500 index level in modeled data: {summary['latest_sp500']:,.2f}
- Paper portfolio final value: ${summary['paper_final_value']:,.2f}
- Checks passed: {summary['checks_passed']} of {summary['checks_total']}

## Architecture

Bronze: source snapshots with hashes and fetch script.
Silver: security master, entity resolution, point in time
fundamentals with period_end and known_at, market daily facts.
Gold: company snapshot, risk mart, paper positions, ledger,
semantic metrics.
Faces: SQL warehouse, Colab notebook, R Markdown report,
Excel workbook, Power BI semantic model and dashboard spec,
story page. Same modeled tables and checks in every face.

## Run

python3 scripts/fetch_sources.py
python3 scripts/build_pipeline.py
python3 scripts/build_faces.py

Raw Nasdaq directory data is reconciled locally and is not
redistributed in the public package. SEC and FRED source notes
are in docs/data-sources.md.

## Limits

Index levels are proxies, not tradable prices. Paper portfolio
uses monthly contributions, 80 percent index proxy, 20 percent
cash, modeled 5 basis point trade fees, no taxes, no dividends
separately modeled, no corporate action price adjustment.
Fundamentals use selected XBRL concepts and latest annual flow
facts known by the as-of date. Balance sheet facts use latest
period known by the as-of date. This proves architecture and
risk discipline, not a trading edge.
"""
(ROOT/"README.md").write_text(readme)

arch="""# Architecture and design decisions

## Grain
dim_security: one row per security key, entity plus ticker.
fact_fundamental_pit: one row per company, concept, unit,
period, and filing version. period_end is economic time.
known_at is public knowledge time. As-of queries filter
known_at first, then choose latest period and version.
fact_market_daily: one row per calendar date in modeled range.
fact_ledger: one row per ledger line. Debits equal credits
per trade_id.
fact_position_daily: one row per paper portfolio date.

## Controls
Bronze hashes, source manifest, entity resolution flags,
version retention, ledger balance check, position reconciliation,
weight check, risk observation check, semantic definitions.
Unknown stays unknown. Missing liabilities remain missing.

## Cloud route
Local SQLite proves the model. Fabric route: OneLake Bronze
files, Silver Delta tables, Gold semantic model, SQL endpoint,
Power BI report. Colab runs Python and SQL. Posit Cloud runs
R Markdown. Excel serves manager scenarios. GitHub stores code,
modeled extracts, checks, charts, and story page.

## AI readiness
Semantic metrics define terms, units, and source tables.
Grounded answers must cite table, as-of date, known_at rule,
and limits. Refuse questions needing private account data,
live prices, or personalized investment advice.
"""
(ROOT/"docs/architecture.md").write_text(arch)
(ROOT/"docs/data-sources.md").write_text("""# Data sources

SEC company tickers exchange file and XBRL company facts:
public reference and fundamentals, fetched Jan 1, 2027,
modeled as of Dec 31, 2026.
Nasdaq Trader symbol directory snapshot: reconciled locally
for security master validation. Raw file not redistributed.
FRED series NASDAQ100, SP500, DGS10, VIXCLS: index, rate,
and volatility context. Index levels are proxies.
Paper transactions: deterministic rules in build_pipeline.py.
""")
(ROOT/"checks.md").write_text("# Checks\n\n| Check | Passed | Detail |\n|---|---|---|\n"+"\n".join(f"| {r.check} | {r.passed} | {r.detail} |" for r in checks.itertuples())+"\n")

sql="""-- As-of fundamentals: known_at prevents lookahead
SELECT ticker, metric, period_end, known_at, value
FROM fact_fundamental_pit
WHERE ticker='NVDA' AND metric IN ('revenue','net_income')
  AND known_at <= '2026-12-31'
ORDER BY metric, period_end, known_at;

-- Ledger balance by trade
SELECT trade_id, SUM(debit)-SUM(credit) AS imbalance
FROM fact_ledger GROUP BY trade_id HAVING ABS(imbalance)>0.000001;

-- Latest paper position
SELECT * FROM fact_position_daily ORDER BY date DESC LIMIT 1;

-- Risk windows
SELECT * FROM mart_risk ORDER BY window, asset;

-- Security master reconciliation
SELECT in_sec, in_nasdaq_directory, COUNT(*) AS securities
FROM dim_security GROUP BY in_sec, in_nasdaq_directory;
"""
(ROOT/"sql/01_architecture_queries.sql").write_text(sql)

def md(s): return {"cell_type":"markdown","metadata":{},"source":s.splitlines(True)}
def code(s): return {"cell_type":"code","execution_count":None,"metadata":{},"outputs":[],"source":s.splitlines(True)}
cells=[md("# Financial Data Architecture Capstone\n\nColab face. Upload modeled CSV files or clone repo, then run. Paper portfolio only, not investment advice.\n"),
code("import pandas as pd\nsnap=pd.read_csv('../data/modeled/mart_company_snapshot.csv')\nrisk=pd.read_csv('../data/modeled/mart_risk.csv')\npos=pd.read_csv('../data/modeled/fact_position_daily.csv',parse_dates=['date'])\nprint(snap[['ticker','revenue','net_income','net_margin']])\nprint(risk)\nprint(pos.tail())\n"),
md("## Exercise\n\nExplain period_end versus known_at. Why does filtering known_at prevent lookahead? Which check proves ledger balance?\n"),
code("checks=pd.read_csv('../results/checks.csv')\nassert checks.passed.all()\nprint(f\"checks {checks.passed.sum()} of {len(checks)} passed\")\n")]
nb={"cells":cells,"metadata":{"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}},"nbformat":4,"nbformat_minor":5}
(ROOT/"notebooks/capstone_colab.ipynb").write_text(json.dumps(nb,indent=2))

rmd="""---
title: "Financial Data Architecture Capstone"
output: html_document
---

```{r setup, include=FALSE}
knitr::opts_chunk$set(echo=TRUE, message=FALSE, warning=FALSE)
library(readr); library(dplyr); library(ggplot2)
snap <- read_csv("../data/modeled/mart_company_snapshot.csv")
risk <- read_csv("../data/modeled/mart_risk.csv")
pos <- read_csv("../data/modeled/fact_position_daily.csv")
checks <- read_csv("../results/checks.csv")
```

## Company snapshot

```{r}
snap %>% select(ticker, revenue, net_income, net_margin, equity_ratio)
ggplot(snap, aes(x=reorder(ticker, net_margin), y=net_margin)) +
  geom_col() + coord_flip() + labs(title="Latest annual net margin known by Dec 31, 2026", x=NULL, y="Net margin")
```

## Risk

```{r}
risk
```

## Paper portfolio

```{r}
ggplot(pos, aes(x=date, y=portfolio_value)) + geom_line() +
  labs(title="Paper portfolio value", y="USD")
stopifnot(all(checks$passed))
```
"""
(ROOT/"r/capstone_report.Rmd").write_text(rmd)

dax="""Portfolio Value = MAX(fact_position_daily[portfolio_value])
Cash Weight = MAX(fact_position_daily[cash_weight])
Proxy Weight = MAX(fact_position_daily[proxy_weight])
Nasdaq Drawdown = MIN(fact_market_daily[nasdaq100_drawdown])
Latest Nasdaq 100 = MAX(fact_market_daily[nasdaq100])
Companies = DISTINCTCOUNT(mart_company_snapshot[ticker])
Checks Passed = CALCULATE(COUNTROWS(checks), checks[passed]=TRUE)
"""
(ROOT/"powerbi/measures.dax").write_text(dax)
(ROOT/"powerbi/dashboard-spec.md").write_text("""# Power BI dashboard spec

Import modeled CSV tables or connect Fabric Gold semantic model.
Pages: Executive architecture, Security master reconciliation,
Point in time fundamentals, Market risk, Paper ledger and
positions, Semantic layer and checks.
Measures are in measures.dax. Check page must show 10 of 10.
Screenshots use charts folder until Desktop build is verified.
Do not type headline numbers into visuals.
""")
(ROOT/"powerbi/semantic-model.tmdl").write_text("""model FinancialArchitecture
  culture en-US
  table fact_position_daily
  table fact_market_daily
  table mart_company_snapshot
  table mart_risk
  table dim_security_selected
  table semantic_metrics
""")

# Excel workbook with formulas
wb=Workbook(); ws=wb.active; ws.title="README"
ws["A1"]="Financial Data Architecture Capstone"; ws["A1"].font=Font(bold=True,size=16)
ws["A3"]="Paper portfolio only. Not investment advice."; ws["A4"]=f"Checks passed {summary['checks_passed']} of {summary['checks_total']}"
for name,frame in [("Company snapshot",snap),("Risk",risk),("Checks",checks)]:
    sh=wb.create_sheet(name)
    for c,col in enumerate(frame.columns,1):
        cell=sh.cell(row=1,column=c,value=col); cell.font=Font(bold=True,color="FFFFFF")
        cell.fill=PatternFill("solid",fgColor="1F4E79"); sh.column_dimensions[get_column_letter(c)].width=18
    for r,row in enumerate(frame.itertuples(index=False),2):
        for c,val in enumerate(row,1): sh.cell(row=r,column=c,value=val)
sh=wb.create_sheet("Monte Carlo scenario")
sh["A1"]="Input"; sh["B1"]="Value"; sh["A2"]="Starting value"; sh["B2"]=summary["paper_final_value"]
sh["A3"]="Annual return assumption"; sh["B3"]=0.08; sh["A4"]="Annual volatility"; sh["B4"]=0.23
sh["A5"]="Years"; sh["B5"]=10; sh["A7"]="Scenario"; sh["B7"]="Ending value formula"
for i,(label,z) in enumerate([("10th percentile",-1.2816),("Median",0),("90th percentile",1.2816)],8):
    sh.cell(row=i,column=1,value=label)
    sh.cell(row=i,column=2,value=f"=$B$2*EXP(($B$3-0.5*$B$4^2)*$B$5+$B$4*SQRT($B$5)*{z})")
sh["A12"]="Teaching scenario, not a forecast or advice."
for col in "AB": sh.column_dimensions[col].width=28
wb.save(ROOT/"excel/capstone_workbook.xlsx")

html=f"""<!doctype html><html><head><meta charset='utf-8'><title>Financial Data Architecture Capstone</title>
<style>body{{font-family:Arial,sans-serif;max-width:1000px;margin:40px auto;padding:0 20px;line-height:1.55;color:#17202a}}img{{max-width:100%}}.kpi{{display:inline-block;margin:10px 18px 10px 0}}.kpi b{{font-size:28px;display:block}}</style></head>
<body><h1>Financial Data Architecture Capstone</h1>
<p>Point in time reference data, fundamentals, market risk, paper ledger, and governed analytics. As of Dec 31, 2026. Paper portfolio only, not investment advice.</p>
<div><span class='kpi'><b>{summary['master_rows']:,}</b>security master rows</span>
<span class='kpi'><b>{summary['fundamental_rows']:,}</b>point in time facts</span>
<span class='kpi'><b>${summary['paper_final_value']:,.0f}</b>paper final value</span>
<span class='kpi'><b>{summary['checks_passed']}/{summary['checks_total']}</b>checks passed</span></div>
<h2>Market growth</h2><img src='../charts/01_index_growth.png'>
<h2>Drawdown</h2><img src='../charts/02_drawdown.png'>
<h2>Volatility</h2><img src='../charts/03_volatility.png'>
<h2>Paper portfolio</h2><img src='../charts/04_paper_portfolio.png'>
<h2>Company margins</h2><img src='../charts/05_net_margin.png'>
<h2>Design rule</h2><p>period_end is economic time. known_at is public knowledge time. As-of queries filter known_at first. That prevents lookahead.</p>
</body></html>"""
(ROOT/"docs/index.html").write_text(html)
print("faces built")
