# Financial Data Architecture Capstone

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

- SEC reference rows: 9,390
- Nasdaq directory rows reconciled: 5,578
- Security master rows: 10,681
- Selected companies: AAPL, MSFT, NVDA, AMZN, GOOGL, META, AVGO, TSLA
- Point in time fundamental facts: 8,727
- Market history: 2017-01-02 to 2026-12-31, 2,609 rows
- Latest Nasdaq-100 index level: 27,264.36
- Latest S&P 500 index level: 7,331.44
- Paper portfolio final value: $132,221.21
- Checks passed: 10 of 10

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
