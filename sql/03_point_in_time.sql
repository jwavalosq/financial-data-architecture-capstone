SELECT ticker, metric, period_end, known_at, value FROM fact_fundamental_pit WHERE known_at<='2026-12-31' ORDER BY ticker, metric, period_end, known_at;
