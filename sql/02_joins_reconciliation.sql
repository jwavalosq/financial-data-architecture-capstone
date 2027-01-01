SELECT in_sec, in_nasdaq_directory, COUNT(*) n FROM dim_security GROUP BY 1,2;
