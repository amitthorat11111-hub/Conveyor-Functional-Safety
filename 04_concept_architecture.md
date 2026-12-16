# 04 | Realization concept (not built)

```mermaid
flowchart LR
    A[Two NC E-stop contacts] --> B[Safety relay / certified safety controller]
    C[Manual reset] --> B
    D[Contactor feedback] --> B
    B --> E[Monitored final switching elements]
    E --> F[Conveyor motor power]
    B --> G[Diagnostics / indication]
```

*E-stop contact channels*: dual-channel design reduces single wiring/contact faults when independently monitored and installed correctly.  
*Final switching elements*: contactors sized for load; output monitoring and suitable architecture depend on selected required safety integrity.  
*Manual reset*: reset by itself does not start motor.  
*Diagnostic response*: discrepancy/fault -> safe inhibit with required handling; real machine design and test needed.  
*Software*: state machine only models sequences for teaching. A basic Arduino or Python program alone cannot serve as the industrial protective circuit.

**Still required**: wiring diagrams, bill of materials, part datasheets, stop time and category, quantitative analysis, and measured verification.
