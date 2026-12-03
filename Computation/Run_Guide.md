# Computational reproduction

## S11.1 Package organisation and software

The `Computation/` directory contains the scientific code, source observations, prepared inputs, numerical results, saved states and verification programs. MATLAB R2024b, release 24.2.0.2712019 on 64-bit Windows, was used for the accepted numerical calculations. Base MATLAB supplies the beam solver, sparse algebra, tables and Java-based SHA-256 identities. Optimization Toolbox 24.2 is required by the independent general linear-programming capacity check. Python with NumPy and pandas prepares the source observations and checks numerical tables. The supplementary table checks were executed with Python 3.12.14, NumPy 2.3.5 and pandas 3.0.1. The calculations use serial loops.

The `code/` directory contains the unified entry, model implementations, observation preparation and summarisation. `reference/` contains the raw observation histories and scientific input tables. `results/` contains core, mechanism and physical-transfer outputs. `h3/code/` and `h3/results/` contain screening and capacity calculations. `verification/` contains the scientific checking programs, observation geometry, protocols, execution configurations and accepted file bindings. `Observation_Error_Decomposition/` contains the separately executed M10 error decomposition. `plotting/` contains the quantitative figure programs. The figure deliverable retains the native MATLAB graphics. `Schematic_Sources/` contains the six PowerPoint schematic sources.

## S11.2 Verify the supplied numerical evidence

Open a fresh MATLAB session with `Computation/` as the current directory. Keep Java enabled because the identity checks use SHA-256. Run

```matlab
addpath('code')
run_project('verify')
```

The following message indicates that the dependency checks have passed.

```text
RESEARCH_BASELINE_IDENTITIES_AND_MODULE_CHECKS_PASSED
```

The command checks the identities of the scientific inputs, code and configurations, the SHA-256 of their associated results and the applicable physical observation identities. It reads the supplied numerical evidence without fitting parameters, solving a new equilibrium or regenerating figures.

The dependency records include saved states and cached calculations. Their verification requires the execution configurations, calibration files and scientific protocols as well as the tabular results. In particular, `verification/reference/Li_sensor_geometry.csv`, the formal core and mechanism `run_configuration.json` files, the external `input_identity.json`, the MIDAS source manifests and the H3 `execution.json` participate in the dependency chain. Removing a required file or changing its contents invalidates that check. The package retains these scientific dependencies at their relative paths.

## S11.3 Prepare a clean calculation directory

Run the following command from `Computation/` in a terminal using the intended Python environment

```text
python code/prepare_reproduction.py ../Reproduction
```

The destination must not exist and must be a separate sibling directory. The preparation program copies scientific code, source observations, protocols and checking programs, then regenerates the prepared Li and MIDAS observation inputs. It does not copy calculated results, saved fitted parameters or calculation caches. The supplied evidence remains in `Computation/`, while the new calculation produces its own arrays, identities and measured times in `Reproduction/`.

Start a fresh MATLAB session in `Reproduction/`. Execute the key-module checks and small workflows first

```matlab
addpath('code')
run_project('checks')
run_project('smoke')
run_project('mechanism_checks')
run_project('midas_checks')
run_project('h3_smoke')
```

The core smoke workflow contains four finite-update paths. The physical check uses two M4 targets. The screening smoke workflow contains two candidates. Proceed to the formal calculations in their dependency order

```matlab
run_project('formal')
run_project('derive')
run_project('mechanism_smoke')
run_project('mechanism')
run_project('external_fit')
run_project('external')
run_project('midas_fit')
run_project('midas_evaluate')
run_project('midas_verify')
run_project('h3_formal')
run_project('h3_verify')
```

The core analysis calculates 108 finite-update paths. The four-channel extension evaluates 16 vertices in each of 54 contexts. The Li fit uses nine T7 laser targets. The MIDAS fit uses the first five M4 targets and both original LVDT channels. The three prescribed stress exponents remain fixed. MIDAS evaluation retains all 648 prediction rows, including inadmissible outcomes. H3 calculates the 192 numerical candidates and the rankings at the eight query budgets. Its verification route runs both 80-element tolerance settings, derives the necessary capacity bounds and constructs the physical screening records.

The general linear-programming verification is a separate call. It is not included in `h3_verify`. Run the continuation, general capacity and observation-sensitivity calculations after their parent results exist

```matlab
addpath('verification/midas')
run_independent_continuation
run_h3_capacity_linprog
addpath('verification/midas/physical_observation_sensitivity')
run_observation_sensitivity
```

Then create the derived summaries and perform the table-level checks from the terminal in `Reproduction/`

```text
python code/summarize_core.py
python code/external/summarize_external.py
python code/midas/summarize_midas.py
python verification/midas/audit_moment_orientation.py
python verification/midas/independent_results_audit.py
python verification/h3/audit_numerical.py
python verification/mechanism/independent_allocation.py
python verification/midas/independent_preparation_audit.py
python verification/midas/independent_h3_review.py
python verification/midas/physical_observation_sensitivity/independent_audit.py
```

Re-enter MATLAB and call `run_project('verify')` to check the identities of the newly generated calculations. A changed scientific input requires its corresponding fit and evaluation to be regenerated. The original fitted parameters are not relabelled as a new fit.

## S11.4 Random states, caches, units and output interpretation

The default numerical random state is Twister with seed 1202. Random query rankings use individual streams with seeds 1202 through 1221. The principal core configuration uses 40 elements, four Gauss points per element, 40 load levels including zero and a relative residual tolerance of $10^{-9}$. The path nodes are $0$, $0.25$, $0.50$, $0.75$ and $1$. The primary relative output criterion is $0.01$. Complete design values and output scales are defined in `code/core_config.m`.

Core path caches and mechanism vertex states are keyed by their code, input and configuration identities. Matching saved states can be reused when those modules are rerun. The H3 routine performs its candidate loop afresh and writes its combined saved states after calculation. The MIDAS evaluation checkpoint records progress but does not replace the stated command sequence with automatic restart. A new sibling calculation avoids inherited caches when measuring complete computational cost. New runtimes belong to the new execution and are compared separately from the retained manuscript timing records.

Geometry, displacement and depth use metres. Section rotation uses radians. The reported source angle is converted from degrees through its observation map. Forces use newtons and moments use newton metres. Distributed lateral and distributed moment reactions have units of $\mathrm{N\,m^{-1}}$ and $\mathrm N$, respectively. Elastic moduli use pascals, effective soil unit weight uses $\mathrm{N\,m^{-3}}$ and time uses seconds. Model-scale MIDAS lengths, forces and moments are multiplied by the acceleration scale, its square and its cube, respectively. The Li workbooks already provide prototype quantities and are used without an additional centrifuge multiplier. Original histories, target-selection rules and full-precision calculated values are retained.

The principal output tables are `results/core/formal/factorial_results.csv`, the mechanism vertex and effect tables, `results/external/laser/` outputs, `results/midas/predictions.csv` and `h3/results/formal/decision_metrics.csv`. The capacity endpoints and force-node inputs are `h3/results/formal/capacity_bounds.csv` and `capacity_bound_inputs.csv`. Physical decisions and paired summaries are in `h3/results/physical/`. Recorded unavailable states remain in the tables. The data catalogue identifies each table and its columns. The supplementary mapping identifies the associated calculations.

For the separate M10 error decomposition, make a working copy of `Observation_Error_Decomposition/`, open MATLAB in that copy and run

```matlab
summary = run_observation_error_decomposition
```

This base-MATLAB calculation uses 18 saved prediction rows and the two sensor heights. It checks the target-level observation identity with an absolute tolerance of $10^{-12}\,\mathrm m$ and the mean-square identity with an absolute tolerance of $10^{-12}\,\mathrm{m^2}$. It writes `Results/Error_decomposition.csv` and `Results/Target_errors.csv`. It performs no calibration, equilibrium solve or random sampling. The two weighted squared-error terms and their signed uncentred cross-product use the same nine targets per model.

## S11.5 Regenerate quantitative figures

After the calculations and derived summaries are complete, the publication entry generates 34 quantitative figures from their associated results and copies the six editable schematic sources with their exports. The complete set contains 17 main and 23 supplementary figures. Choose a new destination

```matlab
addpath('Publication')
run_publication_figures(fullfile(pwd,'Publication_Figures'))
```

The entry calls `run_project('plot')`, which checks scientific identities and exports native MATLAB figures, PDF and EMF. `Figure_Register.csv` maps stable scientific identifiers to numbering and source data. `Publication/Figure_Publication_Map.csv` maps these identifiers to the numbered Main and Supplementary exports. `Scientific_Exports` retains the regenerated plotting arrays and files under scientific identifiers. PowerPoint maintains the geometry and logical relationships of the six schematics. Numerical reproduction, native-object integrity and final-size graphical inspection are separate checks.

When preparing a fresh calculation that also includes publication export, use `python Publication/prepare_publication_reproduction.py ../Reproduction`. It calls the scientific preparation in Section S11.3 and additionally copies the Publication directory, editable schematic sources and this guide. The scientific preparation alone remains valid for numerical reproduction.
