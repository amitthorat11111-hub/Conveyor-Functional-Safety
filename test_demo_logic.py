"""These test ONLY the toy PC model, not a safety controller."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from demo_logic import Inputs, DemoController, demo_scenarios

class DemoTests(unittest.TestCase):
    def test_all_scenario_expectations(self):
        for row in demo_scenarios():
            with self.subTest(test_id=row[0]):
                self.assertEqual(row[-1],'PASS')

    def test_reset_does_not_start(self):
        c=DemoController()
        out=c.cycle(Inputs(reset_pressed=True,start_pressed=True))
        self.assertFalse(out.motor_command)
        self.assertEqual(out.state,'STOPPED')

    def test_no_restart_after_release(self):
        c=DemoController()
        c.cycle(Inputs(reset_pressed=True))
        self.assertTrue(c.cycle(Inputs(start_pressed=True)).motor_command)
        self.assertFalse(c.cycle(Inputs(channel_a_closed=False,channel_b_closed=False)).motor_command)
        self.assertFalse(c.cycle(Inputs()).motor_command)

    def test_fault_latches_until_reset(self):
        c=DemoController()
        c.cycle(Inputs(reset_pressed=True))
        self.assertEqual(c.cycle(Inputs(watchdog_ok=False)).state,'FAULT')
        self.assertEqual(c.cycle(Inputs(start_pressed=True)).state,'FAULT')
        self.assertEqual(c.cycle(Inputs(reset_pressed=True)).state,'STOPPED')

if __name__ == '__main__':unittest.main()
