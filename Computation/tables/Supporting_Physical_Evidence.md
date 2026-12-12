# Table 5. Supporting experimental transfer under a frozen effective stiffness.

| test | role | D_m | L_over_D | h_over_D | planned_targets | available_targets | NRMSE_pct | RMSE_m | maximum_absolute_error_m | response_range_exceedances | geometry_in_published_box | interpretation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T7 | development_fit | 5 | 5 | 10 | 9 | 9 | 5.6416 | 0.0122 | 0.0197 | 0 | True | Calibration target |
| T5 | development_diagnostic | 5 | 5 | 5 | 9 | 9 | 4.1999 | 0.0374 | 0.0587 | 2 | True | Same-diameter response diagnostic |
| T1 | source_quality_diagnostic | 5 | 5 | 10 | 9 | 9 | 48.3459 | 0.3060 | 0.5878 | 0 | True | Force and strain-derived moment inconsistency |
| T4 | heldout_exploratory | 5 | 3 | 10 | 9 | 9 | 32.9443 | 0.2123 | 0.3935 | 2 | True | Frozen transfer evaluation |
| T2 | heldout_exploratory | 5 | 7 | 10 | 9 | 0 | Not available | Not available | Not available | Not evaluated | False | Original reaction coefficients inadmissible |
| T3 | heldout_exploratory | 5 | 9 | 10 | 9 | 0 | Not available | Not available | Not available | Not evaluated | False | Original reaction coefficients inadmissible |
| T6 | heldout_exploratory | 5 | 5 | 15 | 9 | 9 | 7.1660 | 0.0538 | 0.1112 | 2 | True | Frozen transfer evaluation |

Laser 1 is measured 4 m above the mudline. One effective modulus scale of 18.5248 MPa is fitted only to the nine T7 targets and then frozen. NRMSE divides RMSE by the maximum absolute observed Laser 1 displacement over all nine targets in that test. Four geometry configurations were planned for exploratory transfer and two have computable predictions. T1 remains a source-quality diagnostic. Unavailable predictions retain their planned denominator and are not assigned a zero error. Response-range checks are not evaluated when no prediction is available. The zero count in the computational CSV for T2 and T3 represents an empty evaluated set. Tests share experimental resources and their load targets are dependent. Data are from Li, Blanc and Thorel with DOI 10.17632/mkmv4mdxxs.2.
