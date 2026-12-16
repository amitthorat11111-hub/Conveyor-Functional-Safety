# 06 | SFF, DC, PFD, PFH and common cause (CC)

Professor specifically asks for calculations **based on available datasheets**, plus verification of the derived SIL. This project has **not** selected components and therefore does not have defensible numeric results.

| Measure | Meaning | Required inputs / approach |
|---|---|---|
| SFF | Safe Failure Fraction | Failure mode rates: safe, dangerous detected, dangerous undetected; e.g. (lambda_S + lambda_DD)/lambda_total, under the selected model |
| DC | Diagnostic Coverage | Detected and undetected dangerous failure rates; e.g. lambda_DD/(lambda_DD + lambda_DU) |
| PFDavg | Probability of failure on demand (low-demand mode) | Appropriate demand mode, proof test interval, lambda_DU, proof-test coverage, architecture and repair assumptions |
| PFH | Dangerous failure frequency per hour (high/continuous demand) | Component failure data, architecture, detection/repair times, common-cause considerations |
| CC / CCF | Common-cause failures | Shared wiring, environment, power, diagnostics, separation; justified assessment or beta factor |

**Do not invent failure-rate numbers or present a one-channel PFD formula as a conveyor safety certification.** First perform task-specific risk assessment and set target SIL/PL; select devices and document failure data; build the whole protective-function model and independently check results. IEC 62061 and ISO 13849 are relevant machinery standards; IEC 61508 lecture metrics are included because the professor explicitly requires them.
