# 00 | System boundaries

**Proposed item:** A single conveyor belt in a training/lab cell. During normal use, motor motion is permitted only after operator start. If the emergency stop is actuated, hazardous motion must stop and remain prevented until a deliberate manual reset followed by a separate start command.

**Inputs:** Two independently monitored normally-closed emergency-stop contacts (proposed), start pushbutton, reset pushbutton, contactor auxiliary feedback, controller diagnostic signal.

**Safety hardware concept:** dual-channel safety relay / suitably rated safety controller, redundant power-interruption paths (where justified by risk assessment), feedback monitoring of final switching elements, controlled reset. Exact configuration requires engineering and validation.

**Non-safety teaching demo:** a Python Boolean state machine represents closed/open channels and a motor command bit. It has no physical motor, actuator, verified timing, motor stop category, and no credible ability to enforce safety.

**Hazardous states:** continued motion after an E-stop request; uncontrolled restart after E-stop release or reset; failure of shutdown due to welded contactor / wiring fault.
