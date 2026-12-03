# Frozen protocol for the MIDAS transfer experiment

This protocol is specified after source inspection and the earlier source-quality review, but before fitting the current model or inspecting its new evaluation predictions. It is an exploratory research extension with a prospectively fixed computational evaluation within this extension, not a preregistered experiment. Existing PISA mechanics and all original source values are retained.

## Question and independence

The test asks whether a one-scale effective calibration on one physical configuration transfers to new diameters and configurations, and whether updating the reaction-law diameter improves prediction relative to retaining the original law diameter. The MIDAS experiment programme postdates and is distinct from the original 2020 PISA calibration. It is not independent of later MIDAS models, which are therefore not presented as blind alternative predictors here.

M4 is the only calibration test. M8 is a same-diameter development diagnostic and may not determine the fitted scale, law shape, target selection, acceptance threshold or final policy. The primary dense-dry geometry evaluation contains M1, M2, M3, M7, M9 and M10. M1, M2 and M10 share a source date and are a common conservative batch cluster. M11 is a density-transfer challenge. M5, M6 and M12 are saturated-medium challenges, reported separately. Reused instrumented piles and shared laboratory resources remain documented. Individual time points are not independent samples.

## Source handling and target loads

Use the official selected monotonic CSV files and their original chronological order. Model-scale lengths are multiplied by g, forces by g squared and moments by g cubed. Rotation and material moduli are unchanged. Read both directly recorded LVDTs and the supplied derived mudline quantities. Reconstruct the latter as an observation-processing check, not an additional independent measurement.

Define the initial loading segment before model prediction. Stop at the first unloading excursion exceeding 5% of the full recorded positive maximum load, if one occurs before the first global maximum. The stop is the preceding running-maximum point. Otherwise stop at the first global maximum. Preserve all later records and document why they are not represented by a monotonic model. Within the retained interval, define targets at the first upward crossing of 10%, 20%, through 90% of that interval's maximum load. Interpolate between the two chronological samples at that first crossing. Do not sort by force or use a post-unloading envelope.

Fit only the first five M4 targets, corresponding to 10% through 50% of the initial-segment maximum. Keep the remaining four M4 targets as same-configuration high-load diagnostics. Both raw LVDT channels enter the fitting loss with equal channel weight after scaling by each calibration channel's maximum absolute target displacement. No evaluation response enters fitting or model selection. All nine targets per evaluation test remain in the results, including numerical failures and out-of-range responses.

## Model and calibration

Use the existing four-channel PISA sand reaction formulas without clipping density, geometry or coefficients. Preserve the exact annular section, measured aluminium Young modulus and source geometry. Use Poisson ratio 0.30 and shear factor 0.50, with explicit numerical sensitivity checks. Input stress follows the actual source medium. Dry unit weight is rho_d times gravity. Saturated effective unit weight is (Gs−1)/(1+e) times water density times gravity. No equivalent centrifuge g is invented.

The effective small-strain-modulus profile is

G0(z) = Gref [f(e)/f(e_cal)] [sigma_v_prime(z)/100 kPa]^(1/2)

where f(e)=(2.97−e)^2/(1+e). This is a declared stress and void-ratio scaling assumption. Gref is the single fitted response scale at the reference stress and calibration void ratio, not an independent G0 measurement. Keep the exponent and void-ratio rule fixed before prediction. Fit log10(Gref/Pa) on a 15-point grid from 6 to 9.5, followed by bounded scalar refinement around the best interior grid point. Preserve the full objective history and any boundary optimum.

M1 uses the actual diameter in every reaction law. M0 uses the M4 reference diameter in the reaction laws while retaining the target actual beam, length, loading, material and soil inputs. This specifically tests diameter-law updating, not every possible refitted or simplified law.

Calibration-box violations are explicit external extrapolation flags. They do not automatically make equations invalid. Independently test positive stiffness and limits and the conic admissibility conditions. If those fail, report no admissible prediction. Do not repair them by coefficient clipping. Use 40 beam elements and the existing 1e−9 residual tolerance. Loading continuation and a fixed finer-continuation retry may resolve numerical failures but cannot change the model.

## Metrics and decisions

Primary predictive metrics are per-test normalised RMSE in the two raw displacement channels and paired change from M0 to M1. Report derived mudline displacement and rotation separately, including signed bias and absolute errors. Normalise each evaluation channel by its own maximum absolute observed target value. Report all test results and aggregate equal weights at the conservative date-cluster level. Do not turn time points into independent confidence intervals.

Strain-derived bending profiles are a secondary observation. Interpolate the original moment columns using the same two chronological rows and weights as each target. Preserve their original signed values and upward vertical coordinate, converted to prototype units. Compare the underground beam curvature prediction and the analytic above-ground moment at the recorded depths without fitting these observations. The source mudline rotation operator is minus the section rotation plus H/GA, matching its two-LVDT Euler–Bernoulli reconstruction. It is distinct from a directly measured section rotation.

The declared numerical adequacy benchmark is at most 10% normalised RMSE in both raw LVDT channels, complete admissible predictions and their response-range flags. This is a prediction-quality benchmark, not an engineering safety limit. Diameter consistency is supported as an improvement only where paired error decreases and absolute errors remain acceptable under that benchmark. Neutral, negative, incomplete-computability and mixed results remain valid outcomes. No positive general-transfer conclusion is required.

Report published calibration ranges, coefficient admissibility, solver convergence, source-observed response ranges and predicted response ranges separately. A failure of transfer cannot uniquely identify missing soil stiffness, curve shape, installation or observation effects from this experiment alone.

## Verification and sensitivity

Before calibration, test the centrifuge transformations, exact section, sensor map at ground and load height, and source mudline reconstruction. Run a small complete M4 prediction. After freezing Gref, check 40 versus 80 elements and source load continuation on the M4 and M8 configurations. Freeze two additional modulus-exponent alternatives, 0.35 and 0.65, each fitted only to the same five M4 targets, as a model-form sensitivity family. Evaluate all variants without selecting the best variant using held-out errors.

Save source hashes, code hashes, fixed configuration, calibration identity and all results with full precision. The final evaluation must refuse a changed frozen calibration or dependency identity. Plotting and language changes do not require unrelated equilibrium reruns.
