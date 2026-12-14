import unittest
from scripts.generate_logs import events
from scripts.check_alert import evaluate
class MonitoringTests(unittest.TestCase):
    def test_normal(self): self.assertTrue(all(x['status_code']==200 for x in events(12)))
    def test_incident_scope(self):
        logs=list(events(12,True));self.assertEqual(sum(x['status_code']==503 for x in logs),4)
        self.assertTrue(all(x['service']=='payments-api' for x in logs if x['status_code']==503))
    def test_unique_ids(self): self.assertEqual(len({x['event_id'] for x in events(30)}),30)
    def test_error_alert(self): self.assertEqual(evaluate(100,10,200)['status'],'ALERT')
    def test_latency_alert(self): self.assertEqual(evaluate(100,0,1000)['exit_code'],2)
    def test_healthy(self): self.assertEqual(evaluate(100,0,200)['exit_code'],0)
    def test_no_data(self): self.assertEqual(evaluate(0,0,None)['exit_code'],3)
