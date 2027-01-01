-- As-of fundamentals: known_at prevents lookahead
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
