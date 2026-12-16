
# Conveyor Belt Emergency Stop – Functional Safety

## Project Information

- **University:** Hochschule Harz
- **Course:** Functional Safety
- **Semester:** Winter Semester 2026/27
- **Lecturer:** Prof. Jörg Fochtmann
- **Project:** Conveyor Belt Emergency Stop System

## Project Team

| Team Member | Student ID |
|---|---|
| Jesika Jariwala | U40274 |
| Amit Thorat | U40803 |
| Sharda Narwade | U40704 |
| Harshita Jadhav | U40701 |
| Srushti Umbarje | U40705 |
| Shreyash Warungse | U40778 |

## 1. Project Overview

This academic project presents a functional safety concept for an industrial conveyor belt emergency stop system.

The project focuses on hazard identification, risk assessment, safety requirements, conceptual system architecture, verification and validation, and Python-based simulation of emergency stop logic.

## 2. Project Objectives

- Identify potential conveyor system hazards.
- Develop preliminary safety goals and requirements.
- Define a conceptual safety system architecture.
- Demonstrate emergency stop and controlled restart logic.
- Establish traceability between hazards, requirements and test cases.
- Evaluate simulated system behavior through automated testing.

## 3. Safety Functions

- Emergency stop activation
- Prevention of unintended restart
- Controlled manual reset
- Input channel monitoring
- Simulated fault detection
- Transition to a safe state

## 4. Methodology

The project follows a functional safety lifecycle approach:

1. System definition
2. Hazard identification and risk assessment
3. Safety requirements specification
4. Conceptual system architecture
5. Software logic simulation
6. Verification and validation
7. Documentation and traceability

## 5. Repository Structure

| File | Description |
|---|---|
| 00_system_scope.md | System definition and scope |
| 01_hazard_and_risk.md | Preliminary hazard and risk assessment |
| 02_safety_goals_and_srs.md | Safety goals and requirements |
| 03_traceability.csv | Requirements traceability matrix |
| 04_concept_architecture.md | Conceptual system architecture |
| 05_safety_plan.md | Functional safety plan |
| 06_integrity_metrics.md | Safety integrity evaluation methodology |
| 07_v_and_v_plan.md | Verification and validation plan |
| 08_lifecycle_register.csv | Safety lifecycle documentation |
| 09_pending_evidence.md | Outstanding validation evidence |
| demo_logic.py | Python simulation |
| test_demo_logic.py | Automated unit tests |
| pc_demo_results.csv | Simulation results |
| coverage_report.txt | Code coverage report |
| unit_test_output.txt | Unit test results |
| unit_test_rerun.txt | Recorded test rerun results |

## 6. Software Demonstration

The Python simulation demonstrates the expected behavior of the conceptual emergency stop logic under selected operating and fault conditions.

### Run the simulation

```bash
python demo_logic.py
```

### Run the unit tests

```bash
python -m unittest discover -s . -v
```

## 7. Verification Results

The previously recorded software demonstration reports show:

| Parameter | Result |
|---|---|
| Automated unit tests | 4 |
| Passed tests | 4 |
| Failed tests | 0 |
| Reported code coverage | 92% |

These results apply only to the Python simulation.

## 8. Tools and Technologies

- Python
- Python unittest
- GitHub
- Markdown
- CSV
- Microsoft PowerPoint

## 9. Project Status and Future Work

The preliminary safety concept, supporting documentation, Python simulation and initial software verification results are available.

Further development includes:

- Detailed risk assessment and SIL/PL determination
- Safety component selection
- Safety integrity calculations
- Hardware implementation and validation
- Integration and system-level testing
- Collection of additional verification evidence

## 10. Conclusion

This project demonstrates the application of functional safety principles to a conveyor belt emergency stop concept.

It connects hazard analysis, safety requirements, conceptual design, software simulation and verification through structured engineering documentation.

## Disclaimer

This repository is intended exclusively for academic and educational purposes. The Python simulation is not a certified safety controller and must not be used to operate real industrial machinery. Hardware safety validation and compliance assessment remain outside the demonstrated results.
