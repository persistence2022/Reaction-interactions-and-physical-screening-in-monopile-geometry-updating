# Figure export and editable artwork

## Standalone research package

The manuscript supplement contains the inputs for the numerical and physical analyses and all 40 numbered figures. The [run guide](Computation/Run_Guide.md) covers software installation requirements, fresh calculations, quantitative exports and the signed-reaction example. The supplied results also support figure export directly.

Start MATLAB in `Computation/`. Select an unused output directory.

```matlab
addpath('code','Publication')
run_project('verify')
run_publication_figures(fullfile(pwd,'Publication_Figures'))
```

The publication entry regenerates 34 quantitative figures and copies the six editable PowerPoint schematics and their vector exports from `Schematic_Sources/`. For each schematic the native slide, PDF and EMF must match the three SHA-256 values in the publication map. If any file is absent or differs, the program skips that schematic, identifies its figure number and continues with the quantitative exports. For all 40 figures use the complete Schematic_Sources folder from the manuscript supplement. The output map lists the figures produced. PowerPoint is needed only to edit or redraw a schematic. The output folders `Main/` and `Supplementary/` contain the native sources, PDF and EMF exports. The [publication map](Computation/Publication/Figure_Publication_Map.csv) connects each figure number to its scientific identifier.

In MATLAB, open a quantitative FIG file to inspect the plotted data and editable axes. The figure programs in `plotting/` and `h3/code/` define the graphical encodings. In PowerPoint, select a group and then an individual member to edit text, connectors or shapes. Use the Office equation editor for mathematical objects.

## Optional drawing sources in the complete local collection

The complete local collection includes the drawing sources for Figure 1 and the graphical abstract alongside Data and Code. These optional files support changes to the illustrations. The standalone calculations and numbered figure exports above are independent of these directories.

| Artwork | Source directory in the local collection | Editable output |
| --- | --- | --- |
| Figure 1 | `Figure_1_Methodology_final/source/` | `Figure_1_Methodology.pptx` |
| Graphical abstract | `graphical_abstract_final/source/` | `graphical_abstract_final.pptx` |

The same drawing sources appear in the corresponding directories under `Figures_Final/`. Work on a copy of one complete artwork directory. The drawing scripts write PPTX, PDF and EMF files to the parent of `source/` and use the operating system temporary directory for intermediate files. They require Windows, desktop Microsoft PowerPoint, PowerShell, Python with lxml, Times New Roman and Cambria Math.

### Figure 1

From the copied methodology `source/` directory, run

```powershell
./create_methodology.ps1 -PythonExe python
```

The command reads `scene.json`. If the geometry or text is edited in `create_scene.py`, first run `python create_scene.py` to rebuild the scene. This replaces the scene description in the working copy.

### Graphical abstract

From the copied graphical abstract `source/` directory, run

```powershell
./create_graphical_abstract.ps1 -PythonExe python
```

The drawing reads `scene.json`. The numerical context counts are recorded in `dominant_update_by_context.csv` and the physical classifications in `physical_decision_grid.csv`. The displayed counts and denominators are summarised in `graphical_abstract_data.csv`. The context arcs are freeform shapes. Changes to a data table require corresponding updates to the scene geometry and labels before drawing.

Both commands accept the local Python executable through `-PythonExe`. The PowerPoint drawing step creates the native shapes, `office_math.py` inserts the editable equations and `export_powerpoint.ps1` exports the artwork. Re-export both vector formats after editing the slide. Compare each output with the source at its intended reading size.
