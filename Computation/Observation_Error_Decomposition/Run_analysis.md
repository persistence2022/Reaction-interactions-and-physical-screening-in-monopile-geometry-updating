# Observation error decomposition

This calculation explains the reconstructed mudline displacement error for test M10. It uses the existing primary predictions for models M0 and M1 at the same nine load targets. The calculation applies the sensor observation map to saved errors without fitting parameters or solving a new equilibrium.

Open MATLAB R2024b, change the current folder to this directory and run

```matlab
summary = run_observation_error_decomposition;
```

The function locates its input files relative to its own location. Only base MATLAB is required. The calculation is deterministic and uses no random sampling.

`Data/M10_predictions.csv` contains 18 rows. Each model has targets 1 through 9, corresponding to force fractions from 0.1 through 0.9. The primary stiffness exponent is 0.5. Force is in newtons and displacement is in metres. The two models share the observed responses and applied forces.

`Data/M10_sensor_geometry.csv` gives the prototype sensor heights above the mudline. The first and second heights are 21.5 m and 11.5 m. The mudline error is the weighted sum of the two LVDT errors, with weights −1.15 and 2.15. Each error is the predicted value minus its corresponding observed value. Common exposed-beam bending terms cancel when the observation equations are subtracted between the prediction and observation.

The mean-square decomposition contains the two weighted squared-error means and twice their signed cross-product mean. Every mean uses the same nine targets with divisor nine. The uncentred cross-product enters the expansion of the mean squared reconstruction error directly. The targets are dependent points on one loading history.

The function checks the target-level observation identity with an absolute tolerance of 1e−12 m and the mean-square identity with an absolute tolerance of 1e−12 square metres. The directly evaluated mudline mean square is compared with the sum of the three weighted terms.

The output files are `Results/Error_decomposition.csv` and `Results/Target_errors.csv`. They retain 17 significant digits. Displacement errors and root-mean-square errors are in metres. Squares and cross-products are in square metres. The weights, force fractions and counts are dimensionless. Running the function replaces these numerical outputs with the values calculated from the included data.
