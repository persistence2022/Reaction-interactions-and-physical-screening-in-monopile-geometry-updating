# Publication figure export

Figure_Publication_Map.csv links stable scientific identifiers to Figures 1 to 17 and Figures S1 to S23. The identifier controls the source arrays and drawing program. The figure number controls its place in the manuscript or supplementary information.

In MATLAB R2024b, with Computation as the working directory, run

```matlab
addpath('code','Publication')
run_project('verify')
run_decision_diagnostics
run_publication_figures(fullfile(pwd,'Publication_Figures'))
```

Choose a destination that does not exist. The entry calls run_project('plot'), which verifies the scientific dependencies and redraws 34 quantitative figures from the supplied results. Scientific_Exports contains the generated figures and plotting arrays under stable scientific identifiers. Main and Supplementary contain the publication-numbered native sources, PDF and EMF. Each PowerPoint schematic and its two exports are copied as a set only if the three SHA-256 values match Figure_Publication_Map.csv. The program skips other schematics and identifies the omitted figures. The destination map covers the exported figures. For all six illustrations use Schematic_Sources from the manuscript supplement. Figure export reads the supplied numerical results. For mesh refinement and the independent verification of the rank bound, follow the Run Guide.

To prepare a fresh scientific calculation with this export capability, run the following from Computation and follow the calculation sequence in Run_Guide.md.

```text
python Publication/prepare_publication_reproduction.py ../Reproduction
```

The preparation calls the existing scientific input preparation and adds the publication map, matching schematic files, paired comparisons and order sensitivity programs. The destination must not exist. The subsequent calculations generate the results and caches.


