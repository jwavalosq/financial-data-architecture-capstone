# Data dictionary

## bronze_manifest.csv

Rows in snapshot are verified by tests. Columns: file, bytes, sha256.

- `file`: modeled field, see pipeline code for derivation.
- `bytes`: modeled field, see pipeline code for derivation.
- `sha256`: modeled field, see pipeline code for derivation.

## dim_security.csv

Rows in snapshot are verified by tests. Columns: cik, sec_name, ticker, exchange, cik10, nasdaq_name, market_category, test_issue, financial_status, is_etf, entity_key, security_key, in_sec, in_nasdaq_directory, snapshot_date, source_note.

- `cik`: modeled field, see pipeline code for derivation.
- `sec_name`: modeled field, see pipeline code for derivation.
- `ticker`: modeled field, see pipeline code for derivation.
- `exchange`: modeled field, see pipeline code for derivation.
- `cik10`: modeled field, see pipeline code for derivation.
- `nasdaq_name`: modeled field, see pipeline code for derivation.
- `market_category`: modeled field, see pipeline code for derivation.
- `test_issue`: modeled field, see pipeline code for derivation.
- `financial_status`: modeled field, see pipeline code for derivation.
- `is_etf`: modeled field, see pipeline code for derivation.
- `entity_key`: modeled field, see pipeline code for derivation.
- `security_key`: modeled field, see pipeline code for derivation.
- `in_sec`: modeled field, see pipeline code for derivation.
- `in_nasdaq_directory`: modeled field, see pipeline code for derivation.
- `snapshot_date`: modeled field, see pipeline code for derivation.
- `source_note`: modeled field, see pipeline code for derivation.

## dim_security_selected.csv

Rows in snapshot are verified by tests. Columns: cik, sec_name, ticker, exchange, cik10, nasdaq_name, market_category, test_issue, financial_status, is_etf, entity_key, security_key, in_sec, in_nasdaq_directory, snapshot_date, source_note.

- `cik`: modeled field, see pipeline code for derivation.
- `sec_name`: modeled field, see pipeline code for derivation.
- `ticker`: modeled field, see pipeline code for derivation.
- `exchange`: modeled field, see pipeline code for derivation.
- `cik10`: modeled field, see pipeline code for derivation.
- `nasdaq_name`: modeled field, see pipeline code for derivation.
- `market_category`: modeled field, see pipeline code for derivation.
- `test_issue`: modeled field, see pipeline code for derivation.
- `financial_status`: modeled field, see pipeline code for derivation.
- `is_etf`: modeled field, see pipeline code for derivation.
- `entity_key`: modeled field, see pipeline code for derivation.
- `security_key`: modeled field, see pipeline code for derivation.
- `in_sec`: modeled field, see pipeline code for derivation.
- `in_nasdaq_directory`: modeled field, see pipeline code for derivation.
- `snapshot_date`: modeled field, see pipeline code for derivation.
- `source_note`: modeled field, see pipeline code for derivation.

## fact_fundamental_pit.csv

Rows in snapshot are verified by tests. Columns: ticker, cik10, entity_name, concept, metric, unit, period_start, period_end, known_at, form, fiscal_year, fiscal_period, accession, frame, value, version_rank, is_latest_known_version.

- `ticker`: modeled field, see pipeline code for derivation.
- `cik10`: modeled field, see pipeline code for derivation.
- `entity_name`: modeled field, see pipeline code for derivation.
- `concept`: modeled field, see pipeline code for derivation.
- `metric`: modeled field, see pipeline code for derivation.
- `unit`: modeled field, see pipeline code for derivation.
- `period_start`: modeled field, see pipeline code for derivation.
- `period_end`: modeled field, see pipeline code for derivation.
- `known_at`: modeled field, see pipeline code for derivation.
- `form`: modeled field, see pipeline code for derivation.
- `fiscal_year`: modeled field, see pipeline code for derivation.
- `fiscal_period`: modeled field, see pipeline code for derivation.
- `accession`: modeled field, see pipeline code for derivation.
- `frame`: modeled field, see pipeline code for derivation.
- `value`: modeled field, see pipeline code for derivation.
- `version_rank`: modeled field, see pipeline code for derivation.
- `is_latest_known_version`: modeled field, see pipeline code for derivation.

## fact_ledger.csv

Rows in snapshot are verified by tests. Columns: date, trade_id, account, debit, credit, memo.

- `date`: modeled field, see pipeline code for derivation.
- `trade_id`: modeled field, see pipeline code for derivation.
- `account`: modeled field, see pipeline code for derivation.
- `debit`: modeled field, see pipeline code for derivation.
- `credit`: modeled field, see pipeline code for derivation.
- `memo`: modeled field, see pipeline code for derivation.

## fact_market_daily.csv

Rows in snapshot are verified by tests. Columns: date, nasdaq100, sp500, us10y, vix, nasdaq100_return, nasdaq100_drawdown, sp500_return, sp500_drawdown, nasdaq_vol_21d, nasdaq_vol_63d.

- `date`: modeled field, see pipeline code for derivation.
- `nasdaq100`: modeled field, see pipeline code for derivation.
- `sp500`: modeled field, see pipeline code for derivation.
- `us10y`: modeled field, see pipeline code for derivation.
- `vix`: modeled field, see pipeline code for derivation.
- `nasdaq100_return`: modeled field, see pipeline code for derivation.
- `nasdaq100_drawdown`: modeled field, see pipeline code for derivation.
- `sp500_return`: modeled field, see pipeline code for derivation.
- `sp500_drawdown`: modeled field, see pipeline code for derivation.
- `nasdaq_vol_21d`: modeled field, see pipeline code for derivation.
- `nasdaq_vol_63d`: modeled field, see pipeline code for derivation.

## fact_position_daily.csv

Rows in snapshot are verified by tests. Columns: date, cash, units, proxy_price, position_value, portfolio_value, cash_weight, proxy_weight, daily_return.

- `date`: modeled field, see pipeline code for derivation.
- `cash`: modeled field, see pipeline code for derivation.
- `units`: modeled field, see pipeline code for derivation.
- `proxy_price`: modeled field, see pipeline code for derivation.
- `position_value`: modeled field, see pipeline code for derivation.
- `portfolio_value`: modeled field, see pipeline code for derivation.
- `cash_weight`: modeled field, see pipeline code for derivation.
- `proxy_weight`: modeled field, see pipeline code for derivation.
- `daily_return`: modeled field, see pipeline code for derivation.

## mart_company_snapshot.csv

Rows in snapshot are verified by tests. Columns: ticker, assets, cash, eps_diluted, equity, liabilities, net_income, operating_cash_flow, revenue, net_margin, equity_ratio, cash_to_assets, as_of.

- `ticker`: modeled field, see pipeline code for derivation.
- `assets`: modeled field, see pipeline code for derivation.
- `cash`: modeled field, see pipeline code for derivation.
- `eps_diluted`: modeled field, see pipeline code for derivation.
- `equity`: modeled field, see pipeline code for derivation.
- `liabilities`: modeled field, see pipeline code for derivation.
- `net_income`: modeled field, see pipeline code for derivation.
- `operating_cash_flow`: modeled field, see pipeline code for derivation.
- `revenue`: modeled field, see pipeline code for derivation.
- `net_margin`: modeled field, see pipeline code for derivation.
- `equity_ratio`: modeled field, see pipeline code for derivation.
- `cash_to_assets`: modeled field, see pipeline code for derivation.
- `as_of`: modeled field, see pipeline code for derivation.

## mart_risk.csv

Rows in snapshot are verified by tests. Columns: window, asset, observations, annualized_return, annualized_volatility, sharpe_zero_cash, var95_daily, expected_shortfall95_daily, beta_vs_sp500.

- `window`: modeled field, see pipeline code for derivation.
- `asset`: modeled field, see pipeline code for derivation.
- `observations`: modeled field, see pipeline code for derivation.
- `annualized_return`: modeled field, see pipeline code for derivation.
- `annualized_volatility`: modeled field, see pipeline code for derivation.
- `sharpe_zero_cash`: modeled field, see pipeline code for derivation.
- `var95_daily`: modeled field, see pipeline code for derivation.
- `expected_shortfall95_daily`: modeled field, see pipeline code for derivation.
- `beta_vs_sp500`: modeled field, see pipeline code for derivation.

## semantic_metrics.csv

Rows in snapshot are verified by tests. Columns: metric, definition, unit, source_table.

- `metric`: modeled field, see pipeline code for derivation.
- `definition`: modeled field, see pipeline code for derivation.
- `unit`: modeled field, see pipeline code for derivation.
- `source_table`: modeled field, see pipeline code for derivation.
