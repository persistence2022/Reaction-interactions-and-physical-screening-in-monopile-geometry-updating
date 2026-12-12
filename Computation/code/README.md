# MATLAB entry point

The complete procedure, software requirements, data units and output locations are in [Run_Guide.md](../Run_Guide.md) in the supplied computation directory. For a numerical-only working copy, consult the guide in the original package.

Open MATLAB in the parent directory of `code/` and run `addpath('code')`. Select each mode with `run_project('mode')`, replacing `mode` with a name below. The default `run_project` call selects `verify`.

| Purpose | Modes in execution order |
| --- | --- |
| Check the supplied scientific dependencies | `verify` |
| Test modules and small cases in a clean working directory | `checks`, `smoke`, `mechanism_checks`, `midas_checks`, `h3_smoke` |
| Solve the core paths and extract depth profiles | `formal`, `derive` |
| Solve the four-channel interventions | `mechanism_smoke`, `mechanism` |
| Fit and evaluate the supporting laser observations | `external_fit`, `external` |
| Fit and evaluate the MIDAS configurations | `midas_fit`, `midas_evaluate`, `midas_verify` |
| Evaluate the screening policies, refined meshes, capacity and physical decisions | `h3_formal`, `h3_verify` |
| Export quantitative figures after the separate checks and summaries | `plot` |

The run guide specifies the separate MATLAB and Python calculations for continuation, linear programming, observation sensitivity, derived tables and M10 error decomposition. The publication export uses manuscript figure numbers and includes the matching schematic sets from the manuscript supplement.

For the four-law order analysis, mesh refinement and screening loss, use `addpath('Publication')` and `run_decision_diagnostics('refine')` after the formal calculations. Check the ranking bound with `python Order_Sensitivity/check_rank_stability.py`.
