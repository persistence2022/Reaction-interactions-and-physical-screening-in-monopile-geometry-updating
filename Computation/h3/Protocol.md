# Numerical screening of monopile geometries

## Loads, limits and designs

The design uses initial mudline deflection below 0.2 m and initial tilt below 0.5 degrees from Arany et al. (2017), Table 4. Table 10, case E3, provides the unfactored force of 3.79 MN and moment of 236.4 MN m. These values give an eccentricity of 62.3746701847 m. The published ultimate load combination supplies the forcing scale for the numerical sensitivity analysis. Multipliers of 0.5, 1, 1.5 and 2 scale both load components at fixed eccentricity.

Nominal diameters of 5.6, 6.7, 7.8 and 8.9 m correspond to embedment ratios of 3.2, 3.8, 4.4 and 5.0. Each group combines three numerical soil profiles with the four loads and diameter increments of −10%, −5%, 5% and 10%. Wall thickness follows the nominal diameter and soil configuration and remains fixed within an update. The 48 candidates in each group share a nominal geometry. Report each group separately.

## Query selection

The numerical screening design preceded the response calculations. Each ranking uses the same frozen equilibrium and the same one-step and two-step corrections. The correction-risk ranking orders candidates by decreasing ratio of the change between corrections to the criterion margin. The margin ranking uses increasing distance to the decision boundary. The 20 random rankings use seeds 1202 through 1221. Query budgets per group are 0, 1, 2, 4, 8, 16, 24 and 48. The ranking table uses approximate responses. Reference decisions enter after selection. Missing approximations have first priority, and identifiers resolve ties.

The reference is the converged equilibrium of the complete model with updated reaction laws. A query replaces the approximation with that solution or gives an abstention if the query fails. Acceptance requires both initial response ratios to be strictly below one. The primary outcome is the false-acceptance count at equal budget. Report false rejections, total disagreement, availability, jointly evaluable counts, query count and total computational cost. Summarise random rankings by their mean and range. Retain all planned candidates, with explicit indicators for response range, unavailable reference and unavailable prediction.

## Continuation and cost

After an initial line search failed and before ranking evaluation, the continuation rule was set to 40, 80 and 160 load levels in succession. Apply this rule to frozen and target solves on the same candidate matrix. A failed warm query incurs both the attempted warm solution and the cold fallback. A candidate without a frozen solution starts with the cold sequence. Count every attempted query at its measured cost.

All rankings incur the frozen solve, both corrections, ranking and query costs. The solve-all comparator starts from the same frozen state and solves the target directly. An additional independent solve from zero supplies a numerical check. Its cost enters a policy only when the query requires cold continuation. Compare the 40-element solutions with both stopping tolerances on 80 elements at fixed design and fixed policies.
