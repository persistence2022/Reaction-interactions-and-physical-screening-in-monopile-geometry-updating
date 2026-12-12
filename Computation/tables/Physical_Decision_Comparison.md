# Table 8. Physical screening errors, coverage and sensitivity to observation mapping and group omission.

Displacement-only acceptance requires absolute mudline displacement below 0.2 m. Rotation-only acceptance requires absolute section rotation below 0.5 degrees. Joint acceptance requires both strict inequalities. Equality to either limit is a rejection for the corresponding criterion. These limits define the diagnostic comparison.

|criterion|model|paired_count|false_accept|false_reject|observed_pass|observed_reject|
|---|---|---|---|---|---|---|
|displacement|M0|45|8|1|33|12|
|displacement|M1|45|5|0|33|12|
|rotation|M0|45|12|1|18|27|
|rotation|M1|45|1|2|18|27|
|joint|M0|45|12|1|18|27|
|joint|M1|45|1|2|18|27|

## Joint decisions under observation-map perturbations

|Poisson ratio|Shear factor|Targets|M0 FA / FR / A|M1 FA / FR / A|Changed observed classes|Nearest joint boundary distance (%)|
|---|---|---|---|---|---|---|
|0.30|0.50|54 planned|13 / 1 / 0|1 / 2 / 9|0|3.9653|
|0.30|0.50|45 common|12 / 1 / 0|1 / 2 / 0|0|5.8101|
|0.30|0.60|54 planned|13 / 1 / 0|1 / 2 / 9|0|4.2341|
|0.30|0.60|45 common|12 / 1 / 0|1 / 2 / 0|0|5.2589|
|0.35|0.50|54 planned|13 / 1 / 0|1 / 2 / 9|0|3.9032|
|0.35|0.50|45 common|12 / 1 / 0|1 / 2 / 0|0|5.9373|
|0.35|0.60|54 planned|13 / 1 / 0|1 / 2 / 9|0|4.1824|
|0.35|0.60|45 common|12 / 1 / 0|1 / 2 / 0|0|5.3649|

FA denotes false acceptance, FR denotes false rejection and A denotes abstention. This post-evaluation check varies only the source-to-section rotation map. Frozen predictions, observed mudline displacement and the initial-response limits remain unchanged. Each combination retains six geometry tests and four test-date categories. No target classification or error identity changes within any test or date category. The largest observation rotation shift is 0.0062 degrees. The all-combination minimum joint boundary distance is 3.9032%.

The test-date summaries are descriptive. Each test contributes multiple related targets.

## Omitting one configuration or date

Counts compare the two models on the same retained load targets. A positive FA reduction indicates fewer false acceptances with M1. A positive FR increase indicates more false rejections with M1.

|Omitted group|Paired|FA reduction|FR increase|
|---|---|---|---|
|None|45|11|1|
|M1|36|9|1|
|M2|45|11|1|
|M3|36|6|0|
|M7|36|8|1|
|M9|36|10|1|
|M10|36|11|1|
|C1|27|9|1|
|C2|36|8|1|
|C3|36|10|1|
|C4|36|6|0|

Each configuration contributes nine targets. M2 has no paired predictions. Date groups C1 to C4 are defined in `Screening_Contrasts/Results/Joint_targets.csv`.

## Decision loss

For equally weighted targets, one false acceptance is the unit of loss. On the 45 common targets, the gain is 11 minus the cost of one false rejection. On all 54 targets, the gain is 12 minus the cost of one false rejection and nine abstentions. The counts for each omission are in `Screening_Contrasts/Results/Decision_loss.csv`.
