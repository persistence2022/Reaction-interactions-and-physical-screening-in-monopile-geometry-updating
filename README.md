# Scientific computation and data

The accompanying Supplementary Information defines the full mechanics, observation operators, numerical evaluation and screening criteria. Section S11 gives the command sequence for checking these arrays and generating a new calculation in a separate directory.

Open MATLAB R2024b in `Computation/` and run

```matlab
addpath('code')
run_project('verify')
```

Use `python code/prepare_reproduction.py ../Reproduction` from `Computation/` to prepare a new calculation directory. Then follow Section S11 in dependency order. The general linear-programming check requires Optimization Toolbox. The separate M10 error-decomposition entry is in `Computation/Observation_Error_Decomposition/`.

`Data/Li/Source_workbooks/` contains the four original released workbooks. `Computation/reference/` contains source histories and prepared physical inputs. `Computation/results/` and `Computation/h3/results/` contain the complete numerical arrays and saved states. `Data_Catalog.csv` lists the tabular data, row counts and columns. `Supplementary_Mapping.csv` links each supplement section to its data, computation and main-text argument.

`Data_Provenance.csv` distinguishes unchanged source files, prepared observations, source-calculated quantities, model predictions and derived plotting arrays. Source workbooks and MIDAS CSV histories remain separate from calculated results. Tabular exports retain sheet, configuration or source-row correspondence as applicable. The source-calculated workbook quantities retain their supplied data category.

`Computation/Schematic_Sources/` preserves the six native PowerPoint sources and their corresponding PDF and EMF exports. The publication contains 17 main figures and 23 supplementary figures. All 34 quantitative figures retain native MATLAB sources, PDF, EMF and plotting data. The unified plotting route regenerates these quantitative figures after the scientific calculations have been completed.

For publication numbering, add `Publication/` to the MATLAB path and call `run_publication_figures` with a new export directory. `Computation/Publication/Figure_Publication_Map.csv` links each stable scientific identifier to its main or supplementary number. The entry regenerates quantitative figures through `run_project('plot')` and copies the separately supplied PowerPoint schematics and exports. `python Publication/prepare_publication_reproduction.py ../Reproduction` prepares a fresh scientific calculation with the publication map and schematic sources.

All numeric source and result files retain full precision. Units and observation scale are defined in Sections S1, S3, S8 and S11. The Li workbooks supply prototype quantities. The MIDAS source histories supply model-scale quantities and use the stated centrifuge transformations. Load targets and sensor channels remain linked to their original configurations.

## External data sources

The Li, Blanc and Thorel source workbooks accompany the [Mendeley Data dataset](https://doi.org/10.17632/mkmv4mdxxs.2). The dataset is distributed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). The four supplied workbooks are retained unchanged. Prepared observation exports and analysis outputs are identified separately in `Data_Provenance.csv`.

The Wang and colleagues source histories accompany the [MIDAS centrifuge dataset](https://doi.org/10.4121/fa710994-f591-453a-b9c8-2759d6cd2f21.v3). The dataset is distributed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). The supplied source histories are retained unchanged. The source plotting program is attributed to HWa as identified in the released program. Its executable expressions are retained, while its comments and introductory documentation are omitted from this distribution. The original program remains available with the cited dataset. Prototype transformations, observation reconstructions and model calculations are identified separately in `Data_Provenance.csv`.

These dataset licences apply to their respective source materials. They do not assign a licence to the research code developed for the present analysis.

## Software and program parameters

MATLAB R2024b 24.2.0.2712019 on 64-bit Windows supplies the scientific implementation. Optimization Toolbox 24.2 supports the separate linear-programming check. Python 3.12.14 with NumPy 2.3.5 and pandas 3.0.1 supplies data preparation and table checks. `Computation/Run_Guide.md` gives the full dependency order, parameters, units, module checks and scientific evaluation conditions. `Computation/code/core_config.m` defines the prescribed finite-update paths, solver tolerances and random state.

`Computation/Observation_Error_Decomposition/run_observation_error_decomposition.m` reconstructs the M10 mudline error from the two observed LVDT channels. Lengths are in metres and mean squares are in square metres. Its cross-product uses uncentred errors at nine dependent load targets.

The publication figure exporter retains the complete native canvas and physical margin so that glyphs and legends remain inside the export. Vector PDF export embeds the actual fonts and uses a white vector background. Figure labels use Times New Roman, with italic Greek variables and upright Delta. `Computation/plotting/extract_signed_reaction_data.py` extracts the published reaction-balance example from completed analysis tables without parameter fitting or a new mechanical solution. Run it with `--results PATH_TO_CORE_FORMAL --out OUTPUT_DIR`.

The original MIDAS source plotting program also requires Matplotlib. It is retained as accompanying source software. The quantitative manuscript figures are generated by the MATLAB plotting route described above.
