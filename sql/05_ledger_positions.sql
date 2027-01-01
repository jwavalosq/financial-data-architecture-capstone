SELECT trade_id, SUM(debit)-SUM(credit) imbalance FROM fact_ledger GROUP BY trade_id HAVING ABS(imbalance)>0.000001;
SELECT * FROM fact_position_daily ORDER BY date DESC LIMIT 1;
