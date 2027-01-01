import json, unittest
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
