# Functional Safety Portfolio | Conveyor Belt Emergency Stop

Course: Functional Safety, Hochschule Harz, WS 2026  
Lecturer: Prof. Jörg Fochtmann  
Assignment: Functional Safety Portfolio, dated 03 December 2026

## Scope and status
This is a **simple example portfolio** for a conveyor-belt emergency stop. It includes a lecture-aligned 10-15 minute presentation, a concise preliminary risk assessment, draft safety requirements, conceptual architecture, traceability, a safety plan, test planning, and a **PC-only toy logic simulation** with repeatable automated tests.

**Not a certified safety system. Do not use this code to control a real machine, motor, relay, or emergency-stop circuit.** A real installation must use properly engineered and validated safety components, independent protection circuits, and specialist review. The demo's simulated input bits do not provide a protective function.

### Professor's original examples vs our choice
The lecturer mentions airbag, burner, and point-of-care analyzer as example topics. The portfolio brief describes work for a safety-relevant **product or process**. This conveyor example is a proposed alternative, not an explicitly approved class project. Confirm topic acceptance and the chosen team scope with Prof. Fochtmann.

### Quick start (PC demo)
```
python src/demo_logic.py
python -m unittest discover -s tests -v
```
The test output log and scenario table are saved under `reports/`. No actual board, safety relay, contactors, sensors, CAN bus, or failure-rate measurement has been tested.

### Repository map
- `docs/00_system_scope.md`: functionality, operating limits, block diagram
- `docs/01_hazard_and_risk.md`: short risk assessment, target SIL **not yet derived**
- `docs/02_safety_goals_and_srs.md`: safety goals and requirements
- `docs/03_traceability.csv`: hazard -> safety goal -> requirement -> test
- `docs/04_concept_architecture.md`: HW/SW architecture and mechanisms
- `docs/05_safety_plan.md`: responsibilities, milestones, controls
- `docs/06_integrity_metrics.md`: SFF, DC, PFD, PFH, CC models and missing data
- `docs/07_v_and_v_plan.md`: module, integration, system test design and coverage
- `docs/08_lifecycle_register.csv`: lifecycle inputs, outputs, owner and revisions
- `docs/09_pending_evidence.md`: items to complete before claiming compliance
- `src/demo_logic.py`: stand-alone **non-safety** Boolean state machine
- `tests/test_demo_logic.py`: automated demonstration checks
- `reports/pc_demo_results.csv` and `reports/unit_test_output.txt`: model-only evidence
- The presentation is provided separately to avoid publishing student IDs.
- `meeting_notes/`: actual team meeting minutes to be added

### Project status and Future work
1. Confirm selected system and team members/roles.
2. Establish operational scenarios and a justified target SIL/PL with an appropriate machinery risk-assessment method.
3. Select real safety devices and obtain their reliable datasheets/failure data.
4. Complete SFF, DC, PFH/PFD (when applicable), CCF and architectural evidence at safety-function level.
5. Perform hardware, integration and system tests, output feedback tests, timings and documented coverage; collect actual logs.
6. Add source code / test results from the actual prototype, along with reviews, meeting minutes and revision history.
7. Update presentation and submit complete dataset on Stud.IP.

**Do not post the lecturer's slides or portfolio PDF in a public GitHub repository without permission.** Keep the project repository private until the group and instructor agree.
