# Table 4. Output sensitivity to diameter updates and the distribution of resistance.

|Output|Contexts|Stable in all 24 orders|p largest|m largest|Hb largest|Mb largest|Higher-order absolute share (%)|Maximum cancellation|
|---|---|---|---|---|---|---|---|---|
|Mudline displacement|54|51|48|6|0|0|2.4611–39.8079|0.4003|
|Mudline rotation|54|43|47|7|0|0|1.8422–40.0119|0.4042|
|Fixed-section moment|54|51|10|42|0|2|0.8417–11.4291|0.9653|
|Maximum absolute moment|54|54|1|53|0|0|0.2846–27.5992|0.8558|

Each count identifies the law with the largest absolute symmetric allocation in one of 54 related numerical contexts. Every context contains all 16 complete-equilibrium geometry-law combinations. The higher-order share is the sum of absolute contrasts of order two to four divided by the sum of absolute nonempty contrasts. The cancellation index is one minus the absolute net output change divided by that latter sum. Fixed-section moment is evaluated at z/L=0.37. The maximum moment is a sampled moving target. The 24 orders within each deterministic scenario share the same 16 equilibria.

The factors retain all reaction channels and update complete geometry laws. The sand moment law includes its selected-geometry lateral-force coupling. Largest output-change allocation is distinct from largest physical reaction. Full-precision values accompany the display table.

## Moment balance and allocation shares

G3 clay at full load with a 10% increase in diameter. Moment shares refer to the updated equilibrium about the mudline. The other rows normalise the four absolute Shapley allocations for each output. All entries are percentages.

|Quantity|p|m|Hb|Mb|
|---|---|---|---|---|
|Moment balance|77.0919|3.3146|17.3493|2.2443|
|Displacement|77.3073|8.4905|7.0380|7.1642|
|Fixed moment|62.1271|24.0909|6.7771|7.0050|
|Peak moment|38.2998|51.1879|5.1989|5.3133|

Across all 54 contexts, displacement and peak bending have different leaders in 47. The distributed moment leads for both in six and the distributed force leads for both in one. The context-level records are in `Reaction_Shares/Results/Update_Dominance.csv`.

All 24 orders give different leading laws for displacement and peak bending in the same 44 cases across all three meshes and both peak definitions. Of the 45 cases satisfying the response criterion throughout, 39 have different leading laws by absolute mean allocation and 37 have different leading laws in every order.

Within a mesh, 161 of 162 comparisons between sampled and elementwise peak moments satisfy the strict stability bound. On 80 elements the G3 clay case with a 10% decrease at full load changes from distributed force to distributed moment. The complete comparison is in `Order_Sensitivity/Results/Rank_stability.csv`.
