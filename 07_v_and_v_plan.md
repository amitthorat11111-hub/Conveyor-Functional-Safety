# 07 | Verification and validation plan

## Module testing
Test initial state, start conditions, E-stop asserted, dual-channel mismatch, fault latch, manual reset and no automatic restart. Track expected and observed results per test ID; measure statement and branch coverage on the implemented model. The recorded test evidence applies only to PC Boolean logic.

## Integration testing (OPEN)
E-stop contacts -> safety logic -> switching elements; wire fault injection; output feedback / stuck contactor; reset circuit; machine diagnostics; timing. Compare real sensor and actuator signals and limits.

## System validation (OPEN)
Validate operator use cases, all relevant scenarios, foreseeable misuse, fault reaction and stopping time. Check safety-related requirements against observed response and documented sign-offs.

## Evidence reporting
Unique test ID, requirement ID, date, code revision, inputs, expected output, actual output, PASS/FAIL, evidence location, reviewer. Unexecuted tests must be marked OPEN, never PASS.

## Coverage
PC model coverage has been measured; see `coverage_report.txt` at the repository root. Real firmware coverage is still open. Plan line/statement/branch and appropriate decision-path testing consistent with required rigor. On actual embedded code, evaluate tooling and necessary formal/non-formal methods, including flowcharts and state diagrams.
