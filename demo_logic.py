"""PC-only, non-safety demonstration: NEVER connect to any real motor or E-stop."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Inputs:
    channel_a_closed: bool = True
    channel_b_closed: bool = True
    start_pressed: bool = False
    reset_pressed: bool = False
    watchdog_ok: bool = True
    feedback_ok: bool = True

@dataclass(frozen=True)
class Outputs:
    motor_command: bool
    fault_lamp: bool
    state: str
    reset_required: bool

class DemoController:
    def __init__(self):
        self.state = 'STOPPED'
        self.reset_required = True
        self.fault_latched = False

    def cycle(self, i: Inputs) -> Outputs:
        # Single fault behavior here is a toy simplification, not real machine safety logic.
        mismatch = i.channel_a_closed != i.channel_b_closed
        unhealthy = not i.watchdog_ok or not i.feedback_ok
        e_stop_open = not i.channel_a_closed or not i.channel_b_closed
        if mismatch or unhealthy:
            self.fault_latched = True
            self.reset_required = True
            self.state = 'FAULT'
        elif e_stop_open:
            self.reset_required = True
            self.state = 'STOPPED'
        elif i.reset_pressed:
            self.fault_latched = False
            self.reset_required = False
            self.state = 'STOPPED'  # Reset does not cause restart.
        elif self.fault_latched or self.reset_required:
            self.state = 'FAULT' if self.fault_latched else 'STOPPED'
        elif i.start_pressed:
            self.state = 'RUNNING'
        return Outputs(self.state == 'RUNNING' and not self.reset_required and not self.fault_latched,
                       self.reset_required or self.fault_latched,
                       self.state, self.reset_required)


def demo_scenarios():
    cases=[]
    # test id, setup steps, evaluated stimulus, expected motor, expected state
    cases.append(('TC-01', [], Inputs(), False, 'STOPPED', 'Initial power-up; no start'))
    cases.append(('TC-02', [Inputs(reset_pressed=True)], Inputs(start_pressed=True), True, 'RUNNING', 'Separate reset then start'))
    cases.append(('TC-03', [Inputs(reset_pressed=True),Inputs(start_pressed=True)], Inputs(channel_a_closed=False, channel_b_closed=False), False, 'STOPPED', 'E-stop pressed'))
    cases.append(('TC-04', [Inputs(reset_pressed=True),Inputs(start_pressed=True)], Inputs(channel_a_closed=False, channel_b_closed=True), False, 'FAULT', 'Channel disagreement'))
    cases.append(('TC-05', [Inputs(reset_pressed=True),Inputs(start_pressed=True), Inputs(channel_a_closed=False,channel_b_closed=False)], Inputs(), False, 'STOPPED', 'Release without reset must not restart'))
    cases.append(('TC-06', [Inputs(reset_pressed=True),Inputs(start_pressed=True)], Inputs(watchdog_ok=False), False, 'FAULT', 'Watchdog fault bit'))
    cases.append(('TC-07', [Inputs(reset_pressed=True),Inputs(start_pressed=True)], Inputs(feedback_ok=False), False, 'FAULT', 'Feedback fault bit'))
    cases.append(('TC-08', [Inputs(channel_a_closed=False,channel_b_closed=False)], Inputs(channel_a_closed=False,channel_b_closed=False, reset_pressed=True), False, 'STOPPED', 'Cannot reset while E-stop open'))
    for test_id, setup, stimulus, expected_motor, expected_state, desc in cases:
        c=DemoController()
        for step in setup:c.cycle(step)
        out=c.cycle(stimulus)
        ok=out.motor_command == expected_motor and out.state == expected_state
        yield (test_id,desc,expected_motor,expected_state,out.motor_command,out.state, 'PASS' if ok else 'FAIL')

if __name__ == '__main__':
    import csv, sys
    w=csv.writer(sys.stdout)
    w.writerow(['test_id','scenario','expected_motor','expected_state','actual_motor','actual_state','result'])
    for row in demo_scenarios():w.writerow(row)
