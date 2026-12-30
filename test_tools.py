import unittest
from datetime import date
from marketing import Campaign
from insurance import calculate
from crm import prioritize
from distributor import Distributor

class Tests(unittest.TestCase):
    def test_marketing(self):
        plan = Campaign("SMEs", "demo", "save time").plan()
        self.assertEqual([s["day"] for s in plan["steps"]], [0, 4, 10])
        self.assertTrue(plan["guardrails"])
    def test_marketing_validation(self):
        with self.assertRaises(ValueError):
            Campaign("", "demo", "save time").plan()
    def test_insurance(self):
        result = calculate([dict(premium=80,target=100,renewed=9,due=10,wins=2,opportunities=5)])
        self.assertEqual(result["target_attainment_pct"], 80)
        self.assertEqual(result["policy_renewal_pct"], 90)
        self.assertEqual(result["conversion_pct"], 40)
    def test_insurance_empty(self):
        self.assertIsNone(calculate([])["policy_renewal_pct"])
    def test_insurance_bounds(self):
        with self.assertRaises(ValueError):
            calculate([dict(premium=1,target=2,renewed=3,due=2,wins=1,opportunities=2)])
    def test_crm_filters_and_order(self):
        leads = [dict(id="A",stage="new",follow_up="2026-01-01"),
                 dict(id="B",stage="proposal",follow_up="2026-01-04"),
                 dict(id="C",stage="won",follow_up="2026-01-01"),
                 dict(id="D",stage="new",follow_up="2026-01-20"),
                 dict(id="E",stage="qualified",follow_up="2026-01-01",do_not_contact=True)]
        self.assertEqual([x["id"] for x in prioritize(leads,date(2026,1,5))], ["B","A"])
    def test_distributor_cancel(self):
        engine = Distributor({"A":10})
        self.assertEqual(engine.place("1","A",3,"2.50")["total"], "7.50")
        self.assertEqual(engine.stock["A"],7)
        engine.transition("1","cancelled")
        self.assertEqual(engine.stock["A"],10)
        with self.assertRaises(ValueError):
            engine.transition("1","cancelled")
    def test_distributor_invalid_stock(self):
        engine = Distributor({"A":1})
        with self.assertRaises(ValueError):
            engine.place("1","A",2,"2")
        self.assertEqual(engine.stock["A"],1)
    def test_distributor_delivery(self):
        engine=Distributor({"A":2})
        engine.place("1","A",1,"1")
        for stage in ("confirmed","dispatched","delivered"):
            engine.transition("1",stage)
        self.assertEqual(engine.orders["1"]["status"],"delivered")
        with self.assertRaises(ValueError):
            engine.transition("1","cancelled")

if __name__ == "__main__":
    unittest.main()
