# MIDAS geometry transfer

## Calibration and test roles

The MIDAS comparison uses experiments distinct from the original PISA calibration. The source records were inspected before the transfer design was fixed. Test roles and fitting criteria preceded calibration and evaluation. The transfer question concerns the diameter in the reaction laws at fixed calibration.

M4 supplies all calibration data. Four higher loads in M4 and the separate test M8 assess predictions at the calibration diameter. The primary dense dry geometry tests are M1, M2, M3, M7, M9 and M10. Tests M1, M2 and M10 share a date and form one group for date-level summaries. M3, M7 and M9 define the other three groups. M11 changes density. M5, M6 and M12 change the pore medium. Preserve the relationships among measurements at different loads, reused piles and common acquisition dates.

## Measurements

Read the 12 selected monotonic records in time order. For a centrifuge acceleration factor N, convert lengths by N, forces by N squared and moments by N cubed. Rotation and elastic moduli retain their values. Compare the supplied mudline quantities with their reconstruction from the two displacement transducers.

Find the first recorded maximum positive load. If the force first falls more than 5% of this maximum below its running peak before that maximum, end the initial segment at the preceding running peak. Otherwise use the first maximum. Within this segment use the first upward crossings of 10% to 90% of the segment maximum at 10 percentage point intervals. Interpolate between the bounding rows. The same rows and weights define both channels and the strain-derived moment profiles. Retain the complete histories and the original signed moments and upward coordinate.

## Model

The exact annular beam uses the measured aluminium modulus, source geometry, Poisson ratio 0.30 and shear factor 0.50. Dry sand uses the recorded dry density times gravity. For a saturated test the effective unit weight is (Gs − 1)/(1 + e) times water density times gravity. The small-strain modulus profile is

G0(z) = Gref [f(e)/f(e_cal)] [sigma_v_prime(z)/(100 kPa)]^alpha

with f(e) = (2.97 − e)^2/(1 + e). Gref is a fitted response scale at the calibration void ratio and reference stress. The primary exponent is 0.50. Fit exponents 0.35 and 0.65 separately as sensitivity cases.

Each profile uses the first five M4 targets and equal weights for the two channels, each scaled by its own largest absolute observation among these targets. Search log10(Gref/Pa) over 15 equally spaced values from 6 to 9.5, then refine between adjacent points around the best interior value. Retain every objective value and flag boundary optima. Freeze all three scales and evaluate every family at all nine loads in each test.

The updated model M1 uses the actual diameter throughout. M0 retains the M4 reaction-law diameter and the target beam, embedment, load, material and soil. Use the original sand coefficients, 40 elements and relative tolerance 1e−9. Check the calibration domain, positive slopes and limits, conic admissibility, convergence and observed and predicted response ranges separately. Record inadmissibility or a failed solution as an unavailable prediction.

## Evaluation

Compute each channel root mean square error relative to its largest absolute observation over the nine targets. Report changes from M0 to M1. The dual-channel benchmark requires admissible predictions at every target and normalised errors of at most 10% for both channels. Keep each planned geometry in the denominator. Report bias and absolute errors for the derived movement and rotation. The two-sensor slope equals negative section rotation plus H/Ks, where Ks is the shear factor times the shear modulus and annular area. The bending comparison combines the curvature prediction in the embedded beam with the analytic moment above the mudline. Bending data enter evaluation only.

Check scale transformations, annular section properties, the sensor map at ground and load height and mudline reconstruction before fitting. Use the M4 smoke calculation, then compare 40 and 80 elements and load continuation for M4 and M8 at fixed scale. Report per-test and date-group summaries. Each fitted prediction set uses the same numerical and source identities as its calibration.
