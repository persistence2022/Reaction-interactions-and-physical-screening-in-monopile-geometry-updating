# Table 8. Physical decision errors and observation-map sensitivity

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

FA denotes false acceptance, FR denotes false rejection and A denotes abstention. This post-evaluation check varies only the source-to-section rotation map. Frozen predictions, observed mudline displacement and the initial-response limits remain unchanged. Each combination retains six geometry tests and four test-date categories. No target classification or error identity changes within any test or date category. The largest observation rotation shift is 0.0062 degrees. The all-combination minimum joint boundary distance is 3.9032%. These results describe the stated observation assumptions and do not define a full-model uncertainty interval.

The test-date summaries are descriptive. Exclusion from effective-stiffness fitting does not establish independent physical specimens.
