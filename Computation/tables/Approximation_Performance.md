# Table 3. Approximation errors for the complete and response-range G3 evaluations.

| domain | output | method | planned_G3_paths | evaluated_paths | finite_predictions | pass_1pct | pass_5pct | median_error_pct | p90_error_pct | maximum_error_pct | worst_absolute_error | unit | worst_case |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| all | displacement | T1 | 36 | 36 | 36 | 23 | 34 | 0.4390 | 3.7671 | 14.7210 | 0.1804 | m | S1_G3_H3_D1 |
| all | displacement | FRC1 | 36 | 36 | 36 | 30 | 34 | 0.1184 | 2.0057 | 12.6811 | 0.1554 | m | S1_G3_H3_D1 |
| all | displacement | FRC2 | 36 | 36 | 36 | 34 | 36 | 0.0001 | 0.0259 | 1.8341 | 0.0225 | m | S1_G3_H3_D1 |
| all | rotation | T1 | 36 | 36 | 36 | 28 | 34 | 0.2163 | 2.4713 | 10.1929 | 0.0055 | rad | S1_G3_H3_D1 |
| all | rotation | FRC1 | 36 | 36 | 36 | 31 | 34 | 0.0698 | 1.3609 | 8.7782 | 0.0047 | rad | S1_G3_H3_D1 |
| all | rotation | FRC2 | 36 | 36 | 36 | 35 | 36 | 0.0001 | 0.0169 | 1.2748 | 0.0007 | rad | S1_G3_H3_D1 |
| all | fixed_moment | T1 | 36 | 36 | 36 | 36 | 36 | 0.0156 | 0.1317 | 0.2460 | 18057269.4050 | N m | S3_G3_H3_D1 |
| all | fixed_moment | FRC1 | 36 | 36 | 36 | 36 | 36 | 0.0059 | 0.0647 | 0.1130 | 6012573.5801 | N m | S2_G3_H3_D1 |
| all | fixed_moment | FRC2 | 36 | 36 | 36 | 36 | 36 | 2.5964e-05 | 0.0007 | 0.0117 | 420672.1616 | N m | S1_G3_H3_D4 |
| all | max_moment | T1 | 36 | 36 | 36 | 36 | 36 | 0.0025 | 0.0229 | 0.0584 | 473711.9820 | N m | S3_G3_H1_D1 |
| all | max_moment | FRC1 | 36 | 36 | 36 | 36 | 36 | 0.0003 | 0.0068 | 0.0208 | 812439.6494 | N m | S1_G3_H3_D1 |
| all | max_moment | FRC2 | 36 | 36 | 36 | 36 | 36 | 7.2289e-07 | 0.0001 | 0.0026 | 100242.7699 | N m | S1_G3_H3_D4 |
| within_response_domain | displacement | T1 | 36 | 33 | 33 | 23 | 32 | 0.3718 | 2.2267 | 14.2107 | 0.0711 | m | S1_G3_H3_D4 |
| within_response_domain | displacement | FRC1 | 36 | 33 | 33 | 30 | 32 | 0.0843 | 0.7918 | 9.9276 | 0.0497 | m | S1_G3_H3_D4 |
| within_response_domain | displacement | FRC2 | 36 | 33 | 33 | 32 | 33 | 0.0001 | 0.0069 | 1.0919 | 0.0055 | m | S1_G3_H3_D4 |
| within_response_domain | rotation | T1 | 36 | 33 | 33 | 28 | 32 | 0.1763 | 1.3760 | 8.9265 | 0.0022 | rad | S1_G3_H3_D4 |
| within_response_domain | rotation | FRC1 | 36 | 33 | 33 | 30 | 32 | 0.0445 | 0.4915 | 6.2488 | 0.0015 | rad | S1_G3_H3_D4 |
| within_response_domain | rotation | FRC2 | 36 | 33 | 33 | 33 | 33 | 0.0001 | 0.0037 | 0.6864 | 0.0002 | rad | S1_G3_H3_D4 |
| within_response_domain | fixed_moment | T1 | 36 | 33 | 33 | 33 | 33 | 0.0115 | 0.0645 | 0.2175 | 15480380.2272 | N m | S3_G3_H3_D4 |
| within_response_domain | fixed_moment | FRC1 | 36 | 33 | 33 | 33 | 33 | 0.0053 | 0.0235 | 0.0771 | 5488338.1445 | N m | S3_G3_H3_D4 |
| within_response_domain | fixed_moment | FRC2 | 36 | 33 | 33 | 33 | 33 | 1.4463e-05 | 0.0005 | 0.0117 | 420672.1616 | N m | S1_G3_H3_D4 |
| within_response_domain | max_moment | T1 | 36 | 33 | 33 | 33 | 33 | 0.0024 | 0.0180 | 0.0584 | 473711.9820 | N m | S3_G3_H1_D1 |
| within_response_domain | max_moment | FRC1 | 36 | 33 | 33 | 33 | 33 | 0.0002 | 0.0033 | 0.0143 | 558230.7945 | N m | S1_G3_H3_D4 |
| within_response_domain | max_moment | FRC2 | 36 | 33 | 33 | 33 | 33 | 6.0214e-07 | 3.7446e-05 | 0.0026 | 100242.7699 | N m | S1_G3_H3_D4 |

All rows use G3 with 36 prescribed related paths. The response-domain subset retains 33 paths for which every solved path node satisfies the displacement condition. The response-domain flag applies consistently to all output rows. Counts use the stated subset denominator while the planned count remains 36. Relative output error uses the complete updated response with the small-response safeguard in E10. Percentiles use linear interpolation between adjacent ordered finite errors at rank 1 + (n - 1) times the probability, with ranks starting at one. The largest relative-error case and its absolute error are reported together. Fixed moment is evaluated at z/L = 0.37. Maximum moment is a sampled moving target. The within-range FRC2 displacement exception is retained. CSV values preserve full available precision.
