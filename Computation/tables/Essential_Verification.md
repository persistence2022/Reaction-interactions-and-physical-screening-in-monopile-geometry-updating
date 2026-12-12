# Table 2. Numerical and observation checks supporting the evaluation.

| check | criterion | observed | status | scope |
| --- | --- | --- | --- | --- |
| Core solved derivative | 1e-4 relative | 3.2259e-6 relative | Passed | Solved centred perturbations under the prescribed soil and geometry checks |
| Core 40 versus 80 elements | Discretisation contrast | 0.0958% maximum displacement | Reported | Matched 40-element and 80-element outputs for the prescribed mesh-check cases |
| Core warm versus zero start | 1e-6 relative | 1.7280e-8 relative | Passed | The same 108 target paths with distinct initialisation and continuation |
| Four-channel algebra closure | 1e-10 relative | 2.7004e-15 relative | Passed | All 54 complete intervention contexts and four outputs |
| Four-channel 24-order enumeration | 1e-10 relative | 1.5615e-16 relative | Passed | All 24 update orders for each context and output |
| MIDAS source displacement reconstruction | 1e-10 m | 2.0296e-16 m | Passed | Source model scale |
| MIDAS source rotation reconstruction | 1e-10 degrees | 5.7732e-14 degrees | Passed | Source reconstruction |
| MIDAS continuation 40 80 160 | 1e-6 relative | 2.6286e-9 relative | Passed | 18 actual runs and 90 comparisons |
| MIDAS 40 versus 80 elements | Discretisation contrast | 0.0053% maximum primary-output change | Reported | M4 and M8 targets 1 5 9 |
| H3 warm versus zero start | 1e-6 relative | 2.1445e-8 relative | Passed | New numerical groups |
| H3 mesh screening | Decision invariance | 0 flips in 182 common states | Passed | Strict and relaxed fine-mesh tolerances distinguished |
| H3 40 versus 80 elements | Discretisation contrast | 0.2840% displacement and 0.2995% rotation | Reported | 182 common references |
| Capacity primal versus dual | 1e-10 relative | 5.6938e-15 relative | Passed | 20 failure and mesh combinations |
| Capacity versus independent linprog | 1e-10 relative | 4.5372e-15 relative | Passed | 20 candidate–mesh combinations, 40 bound solves |
| Physical observation-map arithmetic | 1e-12 relative and 1e-14 absolute | 5.5511e-17 rad and 5.3291e-15 utilisation | Passed | 432 decision rows and 168 summaries including 64 date-cluster rows |
| Physical observation-map decisions | Classification sensitivity | 0 changes in 54 target classes and all error identities across four combinations | Reported | Frozen predictions with 45 common targets and four date clusters |
| Physical observation-map perturbation | Observed perturbation range | 0.0062 degrees maximum shift and 3.9032% minimum joint boundary distance | Reported | Post-evaluation observation assumptions with no full-model uncertainty claim |

The listed checks distinguish numerical implementation, discretisation differences and observation transformations. The 1e-10 relative criteria for four-channel closure and update-order enumeration are reporting criteria for the saved errors. The two-level mesh comparisons quantify the executed resolution change.
