import tempfile
import unittest
from pathlib import Path
from town import new_world, simulate, apply_month, EnvironmentAgent, MockEnvironmentLLM, broadcast

class TownTests(unittest.TestCase):
    def test_initial(self):
        w = new_world()
        self.assertEqual(len(w['stores']), 5)
        self.assertEqual(sum(d['population'] for d in w['districts'].values()), 5000)
        self.assertTrue(all(s['name'].startswith("McDonald's") for s in w['stores']))

    def test_broadcast_and_money(self):
        w = new_world()
        ps = [{'store_id': s['id'], 'action': 'hold', 'value': 0, 'reason': 'test'} for s in w['stores']]
        env = EnvironmentAgent(MockEnvironmentLLM()).adjudicate(w, ps)
        nxt, ev = apply_month(w, ps, env)
        self.assertEqual(len(broadcast(ev)['judgments']), 5)
        self.assertAlmostEqual(sum(x['revenue'] for x in ev['ledger']), ev['total_revenue'], places=1)
        self.assertEqual(len(ev['district_flows']), 25)
        for store, row in zip(nxt['stores'], ev['ledger']):
            self.assertAlmostEqual(store['cash'], 50000+row['net_profit'], places=1)

    def test_reject_unsafe_action(self):
        w = new_world()
        ps = [{'store_id': s['id'], 'action': 'set_price', 'value': 999, 'reason': ''} for s in w['stores']]
        env = EnvironmentAgent(MockEnvironmentLLM()).adjudicate(w, ps)
        nxt, ev = apply_month(w, ps, env)
        self.assertTrue(all(s['price'] == 13.0 for s in nxt['stores']))
        self.assertTrue(all(not j['approved'] for j in ev['judgments']))

    def test_run(self):
        with tempfile.TemporaryDirectory() as d:
            simulate(months=2, output_dir=d)
            for key in ['initial_world.json', 'final_world.json', 'events.jsonl', 'summary.json']:
                self.assertTrue((Path(d)/key).exists())
            all_messages = [(Path(d)/'messages'/f'MCD-{i+1}.jsonl').read_text() for i in range(5)]
            self.assertTrue(all(x == all_messages[0] for x in all_messages))

if __name__ == '__main__':
    unittest.main()
