# 02 | Safety goals and SRS (draft; thresholds to be completed)

| Goal | Linked hazard | Safety goal |
|---|---|---|
| SG-01 | H-01 / H-03 | Stop hazardous conveyor motion on emergency-stop demand and inhibit further motion while active. |
| SG-02 | H-02 | Prevent automatic restart after E-stop release and require separate reset and start actions. |
| SG-03 | H-03 | Detect relevant channel discrepancy and final switching element faults, with defined protective response. |

| Requirement | Proposed requirement | Verification |
|---|---|---|
| SR-01 | When either E-stop channel is open, motor power demand is removed in the demo. | TC-03, TC-04 |
| SR-02 | After E-stop is released, reset must be deliberate and motor start must be separate. | TC-05 |
| SR-03 | Disagreement between channels moves demo to latched fault. | TC-04 |
| SR-04 | In the model, watchdog/feedback faults inhibit motor command and latch fault. | TC-06, TC-07 |
| SR-05 | Use suitably rated dual-channel safety hardware and final switching element monitoring in the real architecture. | Hardware test: OPEN |
| SR-06 | Specify and verify emergency-stop reaction and total stopping time for the real conveyor. | Timing test: OPEN |
| SR-07 | Maintain requirements-to-design-to-test traceability, versioned evidence and peer review. | Documentation review: OPEN |

**Important:** SR-01 to SR-04 only specify the non-safety PC demo behavior. Real industrial safety requirements need verified timing, failures, interfaces, diagnostics, stop category and standards selection.
