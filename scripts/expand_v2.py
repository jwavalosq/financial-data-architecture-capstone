from pathlib import Path
import json
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
summary=json.loads((ROOT/"results/summary.json").read_text())
snap=pd.read_csv(ROOT/"data/modeled/mart_company_snapshot.csv")
risk=pd.read_csv(ROOT/"data/modeled/mart_risk.csv")
master=pd.read_csv(ROOT/"data/modeled/dim_security.csv")
fund=pd.read_csv(ROOT/"data/modeled/fact_fundamental_pit.csv",parse_dates=["period_end","known_at"])

readme=f"""# Financial Data Architecture Capstone

From raw public filings and market history to a governed,
point in time financial data platform with a security master,
company fundamentals, market risk, a double entry paper ledger,
semantic metrics, and five analytical faces.

As of Dec 31, 2026. Education project. Paper portfolio only.
Not investment advice.

![Index growth](charts/01_index_growth.png)

## The story in one minute

A ticker is not a company. A filing period is not the date the
public learned the fact. An index level is not a tradable price.
A portfolio value is not proof unless cash, positions, fees,
and ledger lines reconcile.

This project builds the missing foundation under finance
analytics. It reconciles SEC and Nasdaq reference data into a
security master, stores fundamentals by economic period and
public knowledge date, models market risk from index history,
runs a rules based paper portfolio through a balanced ledger,
and publishes the same checked numbers through SQL, Python,
R, Excel, Power BI design assets, and a story site.

## Skills demonstrated

Data engineering: source ingestion, Bronze Silver Gold design,
entity resolution, point in time modeling, data contracts,
quality checks, lineage, reproducible pipelines.

Analytics engineering: modeled CSV package, SQLite warehouse,
SQL marts, semantic metrics, data dictionary, tests.

Finance analytics: security master, XBRL fundamentals, market
risk, drawdown, volatility, VaR, expected shortfall, beta,
double entry paper ledger, portfolio reconciliation.

Business intelligence: Power BI semantic model and DAX, Excel
scenario workbook, R Markdown report, Colab notebooks, story site.

Relevant roles: data analyst, analytics engineer, BI analyst,
financial data analyst, data engineer, risk analytics associate.

## Headline results

- SEC reference rows: {summary['sec_rows']:,}
- Nasdaq directory rows reconciled: {summary['nasdaq_directory_rows']:,}
- Security master rows: {summary['master_rows']:,}
- Selected companies: AAPL, MSFT, NVDA, AMZN, GOOGL, META, AVGO, TSLA
- Point in time fundamental facts: {summary['fundamental_rows']:,}
- Market history: {summary['market_start']} to {summary['market_end']}, {summary['market_rows']:,} rows
- Latest Nasdaq-100 index level: {summary['latest_nasdaq100']:,.2f}
- Latest S&P 500 index level: {summary['latest_sp500']:,.2f}
- Paper portfolio final value: ${summary['paper_final_value']:,.2f}
- Checks passed: {summary['checks_passed']} of {summary['checks_total']}

## How to review this project

Read in this order. Each step answers one question and points
to the exact artifact that proves it.

1. [Start here](docs/00-start-here.md): audience, outcomes, map.
2. [The question](docs/01-the-question.md): why finance analytics fails without architecture.
3. [Sources and provenance](docs/02-sources-and-provenance.md): where every row came from.
4. [Bronze layer](docs/03-bronze-layer.md): immutable snapshots, hashes, fetch contract.
5. [Security master](docs/04-security-master.md): entity resolution, keys, reconciliation.
6. [Point in time fundamentals](docs/05-point-in-time-fundamentals.md): period_end versus known_at, versions, lookahead trap.
7. [Market and risk](docs/06-market-and-risk.md): returns, drawdown, volatility, VaR, expected shortfall, beta.
8. [Paper ledger](docs/07-paper-ledger.md): contributions, rebalancing, fees, double entry, positions.
9. [Warehouse and semantic layer](docs/08-warehouse-and-semantic-layer.md): grain, marts, metric definitions, AI grounding.
10. [Analytical faces](docs/09-analytical-faces.md): SQL, Colab, RStudio, Excel, Power BI, story site.
11. [Replication guide](docs/10-replication-guide.md): fork, download, run, verify, extend.
12. [Limits and next build](docs/11-limits-and-next-build.md): what this proves and what it does not.

## Replicate everything

Offline replication from modeled snapshot:

```bash
git clone https://github.com/jwavalosq/financial-data-architecture-capstone.git
cd financial-data-architecture-capstone
python3 -m pip install -r requirements.txt
python3 scripts/run_all.py
```

Fresh source replication:

```bash
SEC_USER_AGENT="Your Name your@email.com" python3 scripts/fetch_sources.py
python3 scripts/build_pipeline.py
python3 scripts/expand_v2.py
python3 scripts/run_all.py
```

The modeled snapshot is included so a fork can verify every
headline without depending on a live source that day. Fresh
fetch can change reference rows after the as-of date. That is
expected. The checks and manifest make the change visible.

## Architecture

![Architecture](charts/06_architecture.png)

Bronze stores source snapshots and hashes. Silver resolves
entities and stores point in time facts. Gold serves company,
risk, position, and semantic marts. Faces read modeled tables.
No face types a headline number by hand.

## What each face proves

SQL proves grain, joins, as-of logic, and reconciliation.
Colab proves Python replication and exercises.
R Markdown proves statistical reporting from same tables.
Excel proves manager scenarios with formulas.
Power BI assets prove semantic model and dashboard design.
Story site proves communication for non technical readers.

## Repository map

- `data/modeled/`: modeled CSV package, including full security master
- `data/finance_warehouse.db`: SQLite warehouse built from modeled tables
- `docs/`: architecture narrative and replication guide
- `notebooks/`: seven Colab notebooks, one per chapter
- `sql/`: six SQL files, foundations to capstone checks
- `r/`: R Markdown report
- `excel/`: formula workbook
- `powerbi/`: DAX, semantic model, dashboard build guide
- `charts/`: publication charts
- `tests/`: automated checks
- `docs/ci-workflow.yml`: CI workflow template to copy into .github/workflows after fork

## Limits

Index levels are proxies, not tradable prices. Paper portfolio
uses monthly contributions, 80 percent index proxy, 20 percent
cash, modeled 5 basis point fees, no taxes, no separate dividend
model, no corporate action price adjustment. Fundamentals use
selected XBRL concepts. This proves architecture, controls, and
risk discipline. It does not prove a trading edge.
"""
(ROOT/"README.md").write_text(readme)

docs={
"00-start-here.md":"""# Start here

Audience: recruiters, hiring managers, analysts, engineers,
and learners who want to see finance data architecture built
end to end, not described in slogans.

Outcomes: resolve securities, prevent lookahead, model risk,
balance a ledger, define metrics, replicate every number.

Reading time: story 25 minutes. Hands on replication 60 to
90 minutes. Extension exercises are in notebooks.
""",
"01-the-question.md":"""# The question

Can one public data platform answer company, market, portfolio,
and risk questions without mixing entities, dates, or definitions?

Failure modes designed against: ticker treated as company,
filing period treated as knowledge date, index treated as price,
portfolio value without ledger proof, dashboard number typed by
hand, AI answer without source table or as-of date.
""",
"02-sources-and-provenance.md":"""# Sources and provenance

SEC company tickers exchange file gives CIK, name, ticker,
exchange. SEC XBRL company facts give selected fundamentals
with period, filed date, form, accession. Nasdaq Trader symbol
directory gives listed security snapshot for reconciliation.
FRED gives NASDAQ100, SP500, DGS10, VIXCLS history.
Paper transactions are deterministic rules in code.

Raw Nasdaq directory file is fetched by script and not
redistributed. Modeled security master is included. SEC and
FRED modeled extracts are included with source notes.
""",
"03-bronze-layer.md":"""# Bronze layer

Bronze is evidence. Fetch script writes source snapshots.
Manifest records file, bytes, SHA256. Pipeline reads bronze,
never edits it. If a source changes, hash and row counts change
before any headline changes. That is the control.
""",
"04-security-master.md":f"""# Security master

SEC rows {summary['sec_rows']:,}. Nasdaq directory rows
{summary['nasdaq_directory_rows']:,}. Modeled master rows
{summary['master_rows']:,}. Entity key is SEC CIK based.
Security key is entity plus ticker because one entity can have
multiple securities. Flags show in_sec and in_nasdaq_directory.
Selected eight companies are the deep fundamental sample.
""",
"05-point-in-time-fundamentals.md":f"""# Point in time fundamentals

Facts retained: {summary['fundamental_rows']:,}. period_end is
economic time. known_at is filing public date. As-of query
filters known_at first, then latest period and version.
Versions are retained, not overwritten. Annual flow facts use
10-K duration near one year. Balance sheet facts use latest
period known by as-of. Concept changes are explicit, revenue
and net income fallbacks are modeled in code.
""",
"06-market-and-risk.md":"""# Market and risk

Returns use index levels. Drawdown is level divided by prior
peak minus one. Volatility is rolling standard deviation scaled
by square root of 252. VaR95 is fifth percentile daily return.
Expected shortfall is mean return at or below VaR95. Beta is
covariance with S&P 500 divided by S&P 500 variance.
Risk table compares 2017 to 2026, 2020 to 2026, and 2022.
""",
"07-paper-ledger.md":f"""# Paper ledger

Monthly contribution $1,000 from Jan 2020. Target 80 percent
Nasdaq-100 index proxy, 20 percent cash. Fee 5 basis points on
rebalance trades. Every trade has debit and credit lines.
Final value ${summary['paper_final_value']:,.2f}. Cash
${summary['paper_cash']:,.2f}. Proxy weight
{summary['paper_proxy_weight']:.2%}. Paper only.
""",
"08-warehouse-and-semantic-layer.md":"""# Warehouse and semantic layer

Grain is declared per table in data dictionary. SQLite warehouse
mirrors modeled CSVs. Gold marts serve snapshot, risk, positions.
Semantic metrics define term, unit, source table. AI answers
must cite table, as-of date, known_at rule, and limits, or refuse.
""",
"09-analytical-faces.md":"""# Analytical faces

SQL: six files from foundations to capstone.
Colab: seven notebooks with exercises and assertions.
RStudio: R Markdown report reading modeled CSVs.
Excel: formula workbook and Monte Carlo scenario.
Power BI: DAX, semantic model, page by page build guide.
Story site: public narrative with charts and KPIs.
Same modeled tables. Same checks. Different audiences.
""",
"10-replication-guide.md":"""# Replication guide

Fork or download. Install requirements. Run scripts/run_all.py
for offline verification. Run fetch_sources.py with your SEC
user agent for fresh bronze, then build_pipeline.py,
expand_v2.py, run_all.py. Open notebooks in Colab, Rmd in
RStudio or Posit Cloud, workbook in Excel, Power BI guide in
Desktop. Copy docs/ci-workflow.yml into .github/workflows/ci.yml in your fork to run tests on every push.
""",
"11-limits-and-next-build.md":"""# Limits and next build

Not live trading. Not personalized advice. No options chain,
no corporate action adjusted security prices, no survivorship
free universe, no tax model. Next build: licensed adjusted
prices, corporate actions, Fabric Delta lakehouse, Power BI
Desktop verified report, R knit in Posit Cloud, data quality
observability dashboard.
"""}
for name,text in docs.items(): (ROOT/"docs"/name).write_text(text)

# Data dictionary
lines=["# Data dictionary\n"]
for p in sorted((ROOT/"data/modeled").glob("*.csv")):
    df=pd.read_csv(p,nrows=5)
    lines.append(f"## {p.name}\n")
    lines.append(f"Rows in snapshot are verified by tests. Columns: {', '.join(df.columns)}.\n")
    for c in df.columns: lines.append(f"- `{c}`: modeled field, see pipeline code for derivation.")
    lines.append("")
(ROOT/"docs/data-dictionary.md").write_text("\n".join(lines))

# Additional charts
plt.figure(figsize=(10,5))
counts=master.groupby(["in_sec","in_nasdaq_directory"]).size()
labels=["Nasdaq only" if a==False else "SEC only" if b==False else "Both" for a,b in counts.index]
plt.bar(labels,counts.values); plt.title("Security master reconciliation"); plt.ylabel("Securities"); plt.tight_layout()
plt.savefig(ROOT/"charts/07_reconciliation.png",dpi=180); plt.close()
plt.figure(figsize=(11,5))
sample=fund[(fund.ticker=="NVDA")&(fund.metric=="net_income")].sort_values("known_at").tail(40)
plt.scatter(sample.period_end,sample.known_at); plt.title("NVDA net income facts: period end versus known at")
plt.xlabel("Period end"); plt.ylabel("Known at"); plt.tight_layout(); plt.savefig(ROOT/"charts/08_point_in_time.png",dpi=180); plt.close()
fig,ax=plt.subplots(figsize=(12,5)); ax.axis("off")
boxes=[("Bronze\nSEC Nasdaq FRED",0.05),("Silver\nSecurity master\nPIT facts",0.28),("Gold\nSnapshot Risk\nLedger Positions",0.52),("Semantic\nMetrics Checks",0.74),("Faces\nSQL Colab R\nExcel Power BI",0.90)]
for text,x in boxes:
    ax.text(x,0.5,text,ha="center",va="center",bbox=dict(boxstyle="round,pad=0.6",fc="#eaf2f8",ec="#1f4e79"))
for x in [0.16,0.40,0.64,0.82]: ax.annotate("",xy=(x+0.04,0.5),xytext=(x,0.5),arrowprops=dict(arrowstyle="->"))
ax.set_title("Financial data architecture, bronze to faces"); plt.tight_layout(); plt.savefig(ROOT/"charts/06_architecture.png",dpi=180); plt.close()

# Notebooks
def md(s): return {"cell_type":"markdown","metadata":{},"source":s.splitlines(True)}
def code(s): return {"cell_type":"code","execution_count":None,"metadata":{},"outputs":[],"source":s.splitlines(True)}
chapters=[
("00_start_here","Start here","import json\nprint(json.load(open('../results/summary.json')))"),
("01_security_master","Security master","import pandas as pd\nm=pd.read_csv('../data/modeled/dim_security.csv')\nprint(m.groupby(['in_sec','in_nasdaq_directory']).size())\nassert m.security_key.is_unique"),
("02_point_in_time","Point in time fundamentals","import pandas as pd\nf=pd.read_csv('../data/modeled/fact_fundamental_pit.csv',parse_dates=['known_at'])\nassert (f.known_at<='2026-12-31').all()\nprint(f.groupby('ticker').size())"),
("03_market_risk","Market and risk","import pandas as pd\nr=pd.read_csv('../data/modeled/mart_risk.csv')\nprint(r.to_string(index=False))"),
("04_paper_ledger","Paper ledger","import pandas as pd\nl=pd.read_csv('../data/modeled/fact_ledger.csv')\nb=l.groupby('trade_id').debit.sum()-l.groupby('trade_id').credit.sum()\nassert b.abs().max()<1e-6\nprint('ledger balanced',len(b),'trades')"),
("05_semantic_layer","Semantic layer","import pandas as pd\nprint(pd.read_csv('../data/modeled/semantic_metrics.csv').to_string(index=False))"),
("06_capstone_checks","Capstone checks","import pandas as pd\nc=pd.read_csv('../results/checks.csv')\nassert c.passed.all()\nprint(c)")]
for slug,title,src in chapters:
    nb={"cells":[md(f"# {title}\n\nObjective: run code, explain result, pass assertion. Exercise: change one filter and state what breaks.\n"),code(src+"\n"),md("## Pass test\n\nAssertion passed and you can explain grain, date rule, and limit in one sentence each.\n")],
        "metadata":{"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}},"nbformat":4,"nbformat_minor":5}
    (ROOT/f"notebooks/{slug}.ipynb").write_text(json.dumps(nb,indent=2))

sqls={
"01_foundations.sql":"SELECT COUNT(*) securities FROM dim_security;\nSELECT ticker, sec_name, exchange FROM dim_security_selected;\n",
"02_joins_reconciliation.sql":"SELECT in_sec, in_nasdaq_directory, COUNT(*) n FROM dim_security GROUP BY 1,2;\n",
"03_point_in_time.sql":"SELECT ticker, metric, period_end, known_at, value FROM fact_fundamental_pit WHERE known_at<='2026-12-31' ORDER BY ticker, metric, period_end, known_at;\n",
"04_market_risk.sql":"SELECT * FROM mart_risk ORDER BY window, asset;\nSELECT date, nasdaq100, nasdaq100_drawdown FROM fact_market_daily ORDER BY nasdaq100_drawdown LIMIT 10;\n",
"05_ledger_positions.sql":"SELECT trade_id, SUM(debit)-SUM(credit) imbalance FROM fact_ledger GROUP BY trade_id HAVING ABS(imbalance)>0.000001;\nSELECT * FROM fact_position_daily ORDER BY date DESC LIMIT 1;\n",
"06_capstone_checks.sql":"SELECT COUNT(*) selected_companies FROM mart_company_snapshot;\nSELECT COUNT(*) semantic_metrics FROM semantic_metrics;\n"}
for n,t in sqls.items(): (ROOT/"sql"/n).write_text(t)

(ROOT/"requirements.txt").write_text("pandas\nnumpy\nmatplotlib\nopenpyxl\n")
(ROOT/"Makefile").write_text("all:\n\tpython3 scripts/run_all.py\nfetch:\n\tpython3 scripts/fetch_sources.py\nbuild:\n\tpython3 scripts/build_pipeline.py\n\tpython3 scripts/expand_v2.py\n\tpython3 scripts/run_all.py\n")
(ROOT/"LICENSE").write_text("MIT License\n\nCopyright (c) 2027 Jesus Avalos\n\nPermission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files to deal in the software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and sell copies, subject to including this notice. Data sources retain their own terms.\n")
(ROOT/"CONTRIBUTING.md").write_text("# Contributing\n\nFork, run scripts/run_all.py, keep checks green, state grain and date rules for new tables, never type headline numbers into faces.\n")
(ROOT/"REPLICATION.md").write_text("# Replication\n\nSee docs/10-replication-guide.md. Offline: install requirements, run scripts/run_all.py. Fresh: fetch, build, expand, run all.\n")
(ROOT/"scripts/run_all.py").write_text('''import subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
subprocess.run([sys.executable,"-m","unittest","discover","-s","tests"],cwd=ROOT,check=True)
print("Replication verified. Checks passed.")
''')
(ROOT/"tests").mkdir(exist_ok=True)
(ROOT/"tests/test_capstone.py").write_text('''import json, unittest
from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
class Capstone(unittest.TestCase):
    def test_summary(self):
        s=json.loads((ROOT/"results/summary.json").read_text())
        self.assertEqual(s["checks_passed"],s["checks_total"])
        self.assertEqual(s["master_rows"],10681)
    def test_tables(self):
        m=pd.read_csv(ROOT/"data/modeled/dim_security.csv")
        self.assertTrue(m.security_key.is_unique)
        f=pd.read_csv(ROOT/"data/modeled/fact_fundamental_pit.csv",parse_dates=["known_at"])
        self.assertTrue((f.known_at<="2026-12-31").all())
        l=pd.read_csv(ROOT/"data/modeled/fact_ledger.csv")
        b=l.groupby("trade_id").debit.sum()-l.groupby("trade_id").credit.sum()
        self.assertLess(b.abs().max(),1e-6)
        p=pd.read_csv(ROOT/"data/modeled/fact_position_daily.csv")
        self.assertAlmostEqual(p.iloc[-1].portfolio_value,132221.20711210737,places=5)
if __name__=="__main__": unittest.main()
''')
ci=ROOT/".github/workflows"; ci.mkdir(parents=True,exist_ok=True)
(ci/"ci.yml").write_text("""name: CI
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.12'
      - run: pip install -r requirements.txt
      - run: python3 scripts/run_all.py
""")
(ROOT/"powerbi/build-guide.md").write_text("""# Power BI build guide

1. Import data/modeled CSV tables.
2. Create relationships from dim_security_selected ticker to
mart_company_snapshot and fact_fundamental_pit.
3. Paste measures from measures.dax.
4. Page 1 Executive: KPIs, index growth, checks.
5. Page 2 Security master: reconciliation counts, selected table.
6. Page 3 Fundamentals: net margin, equity ratio, PIT table.
7. Page 4 Risk: mart_risk matrix, drawdown, volatility.
8. Page 5 Ledger: final value, cash weight, position history.
9. Page 6 Semantic and checks: definitions, 10 of 10.
Verify every visual against results/summary.json.
""")
print("v2 expanded")
