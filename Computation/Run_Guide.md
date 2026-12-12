# Computational reproduction

## Package organisation and software

The `Computation/` directory contains the scientific code, source observations, prepared inputs, numerical results, saved states and verification programs. MATLAB R2024b, release 24.2.0.2712019 on 64-bit Windows, was used for the reported numerical calculations. Base MATLAB supplies the beam solver, sparse algebra, tables and Java-based SHA-256 identities. Optimization Toolbox 24.2 is required by the independent general linear-programming capacity check. Python with NumPy and pandas prepares the source observations and checks numerical tables. The supplementary table checks were executed with Python 3.12.14, NumPy 2.3.5 and pandas 3.0.1. The calculations use serial loops. The original MIDAS plotting program also requires Matplotlib. The analysis and figure-export commands below use the MATLAB and Python dependencies listed above.

The `code/` directory contains the unified entry, model implementations, observation preparation and summarisation. `reference/` contains the raw observation histories and scientific input tables. `results/` contains core, mechanism and physical-transfer outputs. `h3/code/` and `h3/results/` contain screening and capacity calculations. `verification/` contains the scientific checking programs, observation geometry, protocols, execution configurations and file identities. `Observation_Error_Decomposition/` contains the separately executed M10 error decomposition. `plotting/` contains the quantitative figure programs. The figure deliverable retains the native MATLAB graphics. For the exact schematic artwork, use `Schematic_Sources/` from the manuscript supplement. Numerical analyses and the quantitative figure programs use no PowerPoint files.

## Verify the supplied numerical evidence

Open a fresh MATLAB session with `Computation/` as the current directory. Keep Java enabled because the identity checks use SHA-256. Run

```matlab
addpath('code')
run_project('verify')
```

The following message indicates that the dependency checks have passed.

```text
RESEARCH_BASELINE_IDENTITIES_AND_MODULE_CHECKS_PASSED
```

This mode checks the scientific inputs, code and configuration identities for the core, four-channel, sensor, MIDAS and screening calculations. It checks the associated file digests where required and tests the MIDAS observation equations. It leaves the fitted parameters, equilibria and figures unchanged.

The dependency records include saved states and cached calculations. Their verification requires the execution configurations, calibration files and scientific protocols as well as the tabular results. In particular, `verification/reference/Li_sensor_geometry.csv`, the formal core and mechanism `run_configuration.json` files, the external `input_identity.json`, the MIDAS source manifests and the H3 `execution.json` participate in the dependency chain. Removing a required file or changing its contents invalidates that check. The package retains these scientific dependencies at their relative paths.

## Prepare a clean calculation directory

From `Computation/`, run the following command once in a terminal. It prepares a new directory for analysis and publication figures.

```text
python Publication/prepare_publication_reproduction.py ../Reproduction
```

Choose a new sibling directory. The publication command calls `code/prepare_reproduction.py` and then adds `Publication/`, matching files from `Schematic_Sources/`, `Reaction_Shares/`, `Screening_Contrasts/`, `Order_Sensitivity/` and this guide. For the core analyses without the matched diagnostics and publication exports, use `python code/prepare_reproduction.py ../Reproduction` instead. The two commands are alternative starting points and require an unused destination. The preparation program copies scientific code, source observations, protocols and checking programs, then regenerates the prepared Li and MIDAS observation inputs. It does not copy calculated results, saved fitted parameters or calculation caches. The supplied results remain in `Computation/`, while the new calculation produces its own arrays, identities and measured times in `Reproduction/`.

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

After `h3_verify`, run the continuation check, the independent linear programmes for both moment bounds and the observation-map sensitivity analysis.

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

Re-enter MATLAB and call `run_project('verify')` to check the identities of the newly generated calculations. Refit and evaluate each affected model after any change to a scientific input.

## Reaction dominance, discretisation and physical screening

With the supplied results or after the mechanism and physical screening runs, use MATLAB from `Computation/`.

```matlab
addpath('Publication')
run_decision_diagnostics
```

The default command computes three reaction-share tables, two update-order tables and six physical screening tables. The `Results/` subdirectory of each analysis contains its outputs. Use a working copy to retain the supplied files. Table 4 and Section S7 use the equilibrium vertices and moment balances. Each of the 54 contexts has four outputs. The absolute allocation shares are normalised separately for each output. Pair the displacement and peak bending leaders by path identifier. For the five-node displacement criterion, join the path identifier to `response_domain` in `results/core/formal/prediction_results.csv` once per path. For the intervention check, require a positive response_range flag at every vertex of the same path in `results/mechanism/formal/vertex_responses.csv`.

Table 8 and Section S9 use `h3/results/physical/physical_decisions.csv`. Match test and target before comparing the two models. Retain unavailable predictions in the coverage table. For the paired comparison, omit each entire test or date in turn. Divide the magnitudes of displacement and rotation by their respective limits. Joint utilisation is the larger of the two ratios. A strict pass requires both responses below their limits. The multiplier profile uses open lower endpoints and closed finite upper endpoints. The last interval has no finite upper bound.

The loss comparison in `Screening_Contrasts/Results/Decision_loss.csv` counts each load target once within its scope. Subtract the relative cost of a false rejection times `added_FR` and the relative cost of an abstention times `added_abstentions` from `avoided_FA`. A positive total favours the updated model. All costs use one false acceptance as the unit of loss.

### Update orders and stability of the leading law

`Order_Sensitivity/Results/Order_effects.csv` contains one record for each of 54 cases, four outputs and 24 permutations. The letters p, m, Hb and Mb denote distributed lateral force, distributed moment, base shear and base moment. The marginal columns retain the signed change when each law is updated in the indicated order. The gap is the difference between the two largest absolute marginal effects divided by the largest absolute output over the 16 equilibria. `Order_stability.csv` gives the leading law by absolute mean contribution and the number of orders that agree with it. The final three counts refer to different displacement and peak leaders, force followed by moment in the two output rankings, and simultaneous agreement with both mean leaders.

To solve all 16 interventions again on each of the 40, 80 and 160 element meshes, use the following MATLAB call after the core and physical calculations. The common relative residual tolerance is 1e-7. The 40 element repeat separates the tolerance effect from mesh refinement. Each mesh is computed from zero load. No saved mesh state is reused.

```matlab
addpath('Publication')
run_decision_diagnostics('refine')
```

To analyse the supplied mesh solutions without repeating the solves, use `run_decision_diagnostics('read_mesh')` in a working copy of the supplied directory. Use `'refine'` whenever data, solver settings or discretisation change. `Mesh_40.csv`, `Mesh_80.csv` and `Mesh_160.csv` contain sampled and elementwise peak moments in N m. The signed first and last Gauss values are ordered from the end giving the largest absolute moment. The end values follow by linear extrapolation within each element. Relative force and moment imbalances use the applied magnitudes. `Mesh_comparison.csv` scales each vertex error by the maximum absolute output over the 16 reference vertices of that case before taking the largest value across cases. Rows compare the primary solution, the common-tolerance repeat and the two progressively finer meshes. `Mesh_stability.csv` and `Peak_recovery.csv` give the corresponding case-level counts.

In `Rank_stability.csv`, `primary_to_mesh` compares the 40 element primary solution at 1e-9 with the three common-tolerance solutions. `sample_to_endpoint` compares two peak definitions on the same solution. `primary_to_endpoint` compares the primary sampled peak with each elementwise peak. The radius and the range of the signed output differences have the units of the response. Their ratio, range divided by radius, must be strictly below one for a guarantee. A value of one or above requires direct comparison of the two rankings. The tie sign identifies the sum (+1) or difference (−1) of the allocations. Each group uses the same 16 subset masks, with bit weights 1, 2, 4 and 8 in channel order.

The independent Python calculation enumerates 65,536 binary patterns, constructs the coefficients from permutations and checks all 972 comparisons. From the same directory run

```text
python Order_Sensitivity/check_rank_stability.py
```

## Random states, caches, units and output interpretation

The default numerical random state is Twister with seed 1202. Random query rankings use individual streams with seeds 1202 through 1221. The principal core configuration uses 40 elements, four Gauss points per element, 40 load levels including zero and a relative residual tolerance of $10^{-9}$. The path nodes are $0$, $0.25$, $0.50$, $0.75$ and $1$. The primary relative output criterion is $0.01$. Complete design values and output scales are defined in `code/core_config.m`.

Core path caches and mechanism vertex states are keyed by their code, input and configuration identities. Matching saved states can be reused when those modules are rerun. The H3 routine performs its candidate loop afresh and writes its combined saved states after calculation. The MIDAS evaluation checkpoint records progress but does not replace the stated command sequence with automatic restart. A new sibling calculation avoids inherited caches when measuring complete computational cost. New runtimes belong to the new execution and are compared separately from the retained manuscript timing records.

Geometry, displacement and depth use metres. Section rotation uses radians. The reported source angle is converted from degrees through its observation map. Forces use newtons and moments use newton metres. Distributed lateral and distributed moment reactions have units of $\mathrm{N\,m^{-1}}$ and $\mathrm N$, respectively. Elastic moduli use pascals, effective soil unit weight uses $\mathrm{N\,m^{-3}}$ and time uses seconds. For MIDAS, multiply model-scale lengths, forces and moments by the acceleration factor, its square and its cube, respectively. Convert kilonewtons to newtons and kilonewton metres to newton metres. The angle is invariant under centrifuge scaling. Convert `observed_theta_deg` to radians before reconstructing section rotation. In the numerical screening records, `M_Nm` stores a moment magnitude. The applied generalised mudline moment has the opposite sign for positive horizontal load and positive load height. The Li workbooks already provide prototype quantities and are used without an additional centrifuge multiplier. Original histories, target-selection rules and full-precision calculated values are retained.

The Cowden strength and stiffness profiles are in `code/model/soil_profiles/offshore_profiles_0p05m.csv`. The central profile is interpolated at the quadrature points and toe. The table also retains the graphical reading bounds.

The combined history `reference/midas_transfer/complete_source_timeseries.csv` retains model-scale lengths in metres, loads in kilonewtons, source rotation in degrees and pressures in kilopascals. The target tables already contain prototype displacements in metres, forces in newtons and moments in newton metres. The source rotation remains in degrees. Apply the scale transformations once.

In `reference/midas_transfer/`, join `metadata.csv` and `targets.csv` by `test_id`. The fields `source_row_low`, `source_row_high` and `interpolation_weight` identify each first upward crossing. Source row positions start at zero. In `results/midas/predictions.csv`, the `model` field distinguishes frozen and updated laws. The `test_id` field identifies the physical configuration. Select the same variant, test and target when pairing models. Use `status` to distinguish unavailable predictions from zero responses.

The principal output tables are `results/core/formal/factorial_results.csv`, the mechanism vertex and effect tables, `results/external/laser/` outputs, `results/midas/predictions.csv` and `h3/results/formal/decision_metrics.csv`. The capacity endpoints and force-node inputs are `h3/results/formal/capacity_bounds.csv` and `h3/results/formal/capacity_bound_inputs.csv`. Physical decisions and paired summaries are in `h3/results/physical/`. Recorded unavailable states remain in the tables. The data catalogue identifies each table and its columns. The supplementary mapping identifies the associated calculations.

## Reconstruct the M10 observation error

Copy `Computation/Observation_Error_Decomposition/` from the supplied package to a separate working location. This standalone calculation has its own `Data/` directory. Start MATLAB in the copy and run

```matlab
summary = run_observation_error_decomposition
```

This base-MATLAB calculation uses 18 saved prediction rows and the two sensor heights. It checks the target-level observation identity with an absolute tolerance of $10^{-12}\,\mathrm m$ and the mean-square identity with an absolute tolerance of $10^{-12}\,\mathrm{m^2}$. It writes `Results/Error_decomposition.csv` and `Results/Target_errors.csv`. It performs no calibration, equilibrium solve or random sampling. The two weighted squared-error terms and their signed uncentred cross-product use the same nine targets per model.

## Export the figures

Start MATLAB in the supplied `Computation/` directory or in a completed `Reproduction/` prepared with the publication command. The publication entry generates 34 quantitative figures from their associated results. It copies each of the six schematic sets when the SHA-256 values of its native source and both exports match the publication map. Input preparation and export skip missing or unmatched sets and identify the corresponding figure numbers. The exported map lists only the figures produced. For the manuscript artwork use the complete `Schematic_Sources/` folder supplied with the article. The complete set contains 17 main and 23 supplementary figures. Choose a new destination

```matlab
addpath('Publication')
run_publication_figures(fullfile(pwd,'Publication_Figures'))
```

The entry calls `run_project('plot')`, which checks scientific identities and exports native MATLAB figures, PDF and EMF. `Figure_Register.csv` maps stable scientific identifiers to numbering and source data. `Publication/Figure_Publication_Map.csv` maps these identifiers to the numbered Main and Supplementary exports. `Scientific_Exports` retains the regenerated plotting arrays and files under scientific identifiers. PowerPoint maintains the geometry and logical relationships of the six schematics. Numerical reproduction, native-object integrity and final-size graphical inspection are separate checks.

For quantitative graphics under their scientific identifiers alone, run the following alternative in a fresh MATLAB session in the completed calculation directory. Choose an unused output folder.

```matlab
addpath('code')
setappdata(groot,'WritingBaselineOutputRoot',fullfile(pwd,'Figure_Reproduction'))
run_project('plot')
rmappdata(groot,'WritingBaselineOutputRoot')
```

The optional `plotting/extract_signed_reaction_data.py` script extracts the signed balance example from the core tables. Run `python plotting/extract_signed_reaction_data.py --results results/core/formal --out Reaction_Balance` in the calculation directory. It creates the example data without a new equilibrium solve.






## Peak resolution and changes in the leading law

The mesh diagnostics include a separate calculation for G3 clay at full load with a 10 percent diameter reduction. The command `run_decision_diagnostics('refine')` computes the main three meshes and repeats all 16 states on 80 elements at residual tolerance 1e-8 with 40, 80 and 160 load levels. The command `run_decision_diagnostics('read_mesh')` reads the supplied solutions. The peak check uses a linear fit to the four bending moments in each element to recover both end values.

`Peak_resolution.csv` contains the 48 extra solutions and `Peak_resolution_summary.csv` gives the signed percentage point difference between the absolute allocation shares of the distributed force and distributed moment. `Peak_pair_weights.csv` also includes the original 80 element comparison at tolerance 1e-7. For each setting, the four base masks select neither toe law, the force, the moment or both. The two increments in each pair give the elementwise minus sampled peak for the exclusive update of p or m at the same toe assignment. Multiplying their difference by the listed weight and summing over the four assignments gives the change in the signed allocation gap in newton metres. This check uses all 16 responses at each setting.
