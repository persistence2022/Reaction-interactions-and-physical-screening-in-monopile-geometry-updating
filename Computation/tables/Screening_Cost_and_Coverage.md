# Table 7. Numerical screening coverage and common-start costs.

|nominal_group|geometry_id|policy|seed|budget|planned|reference_available|reference_unavailable|prediction_unavailable|joint_evaluable|false_accept|false_reject|disagreement|query_count|query_saving_fraction|total_s|solve_all_s|time_saving_fraction|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|N1|1|correction_risk|0|0|48|38|10|12|36|0|0|0|0|1.0000|6.4063|10.3855|0.3831|
|N1|1|correction_risk|0|16|48|38|10|10|38|0|0|0|16|0.6667|10.3960|10.3855|-0.0010|
|N1|1|margin|0|0|48|38|10|12|36|0|0|0|0|1.0000|6.3848|10.3855|0.3852|
|N1|1|margin|0|16|48|38|10|10|38|0|0|0|16|0.6667|10.3735|10.3855|0.0012|
|N2|2|correction_risk|0|0|48|48|0|0|48|0|0|0|0|1.0000|2.7047|2.7273|0.0083|
|N2|2|margin|0|0|48|48|0|0|48|0|0|0|0|1.0000|2.7044|2.7273|0.0084|
|N3|3|correction_risk|0|0|48|48|0|0|48|0|0|0|0|1.0000|2.7420|2.7614|0.0070|
|N3|3|margin|0|0|48|48|0|0|48|0|0|0|0|1.0000|2.7419|2.7614|0.0071|
|N4|4|correction_risk|0|0|48|48|0|0|48|0|0|0|0|1.0000|2.8626|2.8813|0.0065|
|N4|4|margin|0|0|48|48|0|0|48|0|0|0|0|1.0000|2.8626|2.8813|0.0065|

Each nominal group contains 48 planned numerical candidates. The fraction of queries saved is one minus the query count divided by 48. Time savings include the costs of corrections, ranking and query attempts. Total time includes frozen solves, corrections, ranking, reference queries and failed-start fallback. At zero query budget N1 covers 36 of the 38 available references. A budget of 16 restores coverage to all 38. Time comparisons used to claim a benefit must retain the same reference coverage. N2 through N4 have all 48 references available without queries.
