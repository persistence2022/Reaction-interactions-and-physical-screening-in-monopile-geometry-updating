# Scientific computation and data

## Start here

[Computation/Run_Guide.md](Computation/Run_Guide.md) gives the software requirements, execution order, units, solver settings, data conventions and figure export commands. Use the supplied `Computation/` directory to check the reported results. Use a new sibling directory for a fresh calculation.

In MATLAB, with `Computation/` as the current directory, run

```matlab
addpath('code')
run_project('verify')
addpath('Publication')
run_decision_diagnostics('read_mesh')
```

To check the stability bound, run `python Order_Sensitivity/check_rank_stability.py` from `Computation/`. The independent procedure uses NumPy. For a fresh calculation with publication figures, start from `Computation/` in a terminal and run the following command once. Continue with the module checks in the run guide.

```text
python Publication/prepare_publication_reproduction.py ../Reproduction
```

[Artwork_Guide.md](Artwork_Guide.md) explains the self-contained numbered figure export and the optional illustration sources in the complete local collection. Use the schematic files supplied with the manuscript supplement for the six illustrations. The programs skip any schematic whose three files differ from the publication map. The 34 quantitative figures and all numerical results are independent of these illustrations.

## Locate the evidence

| Resource | Contents |
| --- | --- |
| [Data_Provenance.csv](Data_Provenance.csv) | Origin and processing of source observations, source-derived quantities, prepared inputs, predictions and plotting arrays |
| [Data_Catalog.csv](Data_Catalog.csv) | Tabular files, row counts and columns |
| [Supplementary_Mapping.csv](Supplementary_Mapping.csv) | Supplementary sections, figures, tables, equations and their relationship to data, code and main-text findings |
| `Data/Li/Source_workbooks/` | Four unchanged workbooks containing prototype-scale measurements and derived quantities |
| `Computation/reference/` | Li observation tables, MIDAS model-scale histories, transformed input tables and test metadata |
| `Computation/results/` | Core equilibria, reaction-law interventions, observation predictions and fitted stiffness scales |
| `Computation/h3/results/` | Numerical and physical screening, query costs and capacity intervals |
| `Computation/Reaction_Shares/` | Reaction balance, output shares and paired leaders in Table 4 |
| `Computation/Order_Sensitivity/` | Update orders, mesh solutions, one-sided element maxima and sharp stability tests for Section 2.5, Table 4 and Section S7 |
| `Computation/Screening_Contrasts/` | Paired losses, group omissions and proportional changes to the decision limits in Table 8 and Section S9 |
| `Computation/Observation_Error_Decomposition/` | Two-channel reconstruction of M10 mudline error at nine targets per model |
| `Computation/Publication/Figure_Publication_Map.csv` | Main and supplementary figure numbers and native files for the 34 quantitative figures and six schematics |

Keep each observation with its test identifier, load target and sensor or gauge. The targets within each configuration share one loading history. The Li records use prototype quantities. For MIDAS, both the source histories and `complete_source_timeseries.csv` retain model scale. The target tables contain prototype lengths, forces and moments. The source rotation column remains in degrees. Retain unavailable predictions in the planned set and use paired predictions for matched comparisons.

## External data sources

The Li, Blanc and Thorel source workbooks accompany the [Mendeley Data dataset](https://doi.org/10.17632/mkmv4mdxxs.2). The dataset is distributed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). The four supplied workbooks are retained unchanged. Prepared observation exports and analysis outputs are identified separately in `Data_Provenance.csv`.

The Wang and colleagues source histories accompany the [MIDAS centrifuge dataset](https://doi.org/10.4121/fa710994-f591-453a-b9c8-2759d6cd2f21.v3). The dataset is distributed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). The supplied source histories are retained unchanged. The source plotting program is attributed to HWa as identified in the released program. The original program remains available with the cited dataset. Prototype transformations, observation reconstructions and model calculations are identified separately in `Data_Provenance.csv`.

These dataset licences apply to their respective source materials. They do not assign a licence to the research code developed for the present analysis.
