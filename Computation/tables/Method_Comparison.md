# Table 1. Models and numerical approximations under matched inputs.

| Label | Role | Reaction-law geometry | Computation | Output meaning | Cost accounting |
| --- | --- | --- | --- | --- | --- |
| M0 | Frozen reaction-law model | Original nominal diameter | Converged equilibrium at the actual target beam | Common initial state | Counted for every method |
| M1 | Updated reaction-law model | Actual target diameter | Converged equilibrium at the actual target beam | Target response definition | Complete solution cost reported separately |
| T1 | Initial output tangent | Derivative at original law geometry | Frozen output plus finite increment times initial derivative | First-order output approximation | Derivative and output evaluation included |
| FRC1 | One target Newton correction | Actual target diameter | One target residual and Jacobian solve from M0 | Corrected state and outputs | Posterior residual and output evaluation included |
| FRC2 | Two target Newton corrections | Actual target diameter | Two consecutive target corrections from M0 | Corrected state and outputs | Both steps and posterior residual and outputs included |
| Full warm Newton | Converged comparison | Actual target diameter | Same M0 start with line search to the prescribed residual | Common-start complete reference | All residual and Jacobian solves and outputs included |
| Full zero-start solve | Reference implementation check | Actual target diameter | Independent load continuation from zero load | Numerical consistency check of the warm reference | Reported separately from the approximation comparison |

Actual beam geometry, applied load, soil profile, material properties, numerical discretisation and selected output are identical within each paired comparison. M0 and M1 identify reaction-law choices. T1, FRC1 and FRC2 identify approximations to the M1 output. The main response study uses a relative residual tolerance of 1.0000e-9 for a complete solve. None of the comparisons changes the target inputs or refits a competing model.
