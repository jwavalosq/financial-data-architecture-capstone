# Architecture and design decisions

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
