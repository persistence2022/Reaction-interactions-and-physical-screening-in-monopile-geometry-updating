# Finite diameter updates

## Numerical design

Exploratory calculations informed the core design. The geometry roles, outputs and error criteria were fixed before evaluating the complete matrix. The three soil scenarios combine with nominal diameters of 6.5, 8 and 9 m, corresponding embedment ratios of 3, 4.2 and 5.2 and load-height ratios of 6, 9 and 12. The nominal wall ratios follow the soil-specific thin-wall models. G1 supports development, G2 provides numerical checks and G3 tests transfer to a new geometry within the prescribed model families.

For each nominal configuration, displacement control at v0/D0 = 0.08 defines the load scale Href. Use load fractions of 0.1, 0.5 and 1. Diameter increments are −10%, 2.5%, 5% and 10%. The actual beam stays fixed within each path while the soil-law diameter changes over five nodes. The 108 paths contain 540 related states.

## Predictions and checks

The primary responses are mudline displacement and section rotation. Secondary and diagnostic responses are bending at z/L = 0.37, maximum absolute moment and its depth. The maximum can switch between sampling locations. The initial tangent T1, one Newton correction FRC1 and two corrections FRC2 use the same frozen state. The complete target solution is the reference. Check the full warm-start solution against a solution starting from zero.

Report absolute error and absolute error divided by the larger of the target magnitude and 1e−8 times the dimensional output scale. The 1% and 5% criteria measure numerical accuracy. For the secondary update-relative error, retain the near-zero denominator flag. Report distributions, maxima and paired differences over the specified paths.

Three-node and five-node Simpson integration check derivatives and quadrature along the solved path. Symmetric source and transmission terms partition the endpoint derivative change. Cross contractions combine endpoint quantities algebraically. The four combinations of the distributed force update and all remaining updates use the two signed 10% paths. Every law remains active. The sand moment law evaluates its internal lateral response at its own assigned diameter.

For step scaling on the 10% increase path, start at s = 0, 0.5 and 0.75 and end at s = 1. The corresponding increments of 10%, 5% and 2.5% of D0 retain the same beam and force. Separate complete design paths use their respective actual beam diameters.

Check equal-diameter recovery, hybrid tangent differences, smooth output derivatives, beam bending and shear rigidities and the zero-update correction. Check solved derivatives at full load on the G1 positive 10% paths. Compare mesh resolutions at both G2 full-load endpoints for each signed 10% increment. Retain all failures and domain indicators with their stopping tolerances.

Timing includes the common frozen solve and distinguishes each correction, the target solution from zero and the full warm-start solution. Report solve counts alongside measured times. Account for development, reference calculation and operational cost separately.
