# Table 6. Physical transfer errors, configuration coverage and observation-map effects.

|test_id|role|Test date|D_m|L_m|medium|M0_lvdt1_NRMSE_pct|M0_lvdt2_NRMSE_pct|M0_mudline_displacement_NRMSE_pct|M0_derived_rotation_NRMSE_pct|M1_lvdt1_NRMSE_pct|M1_lvdt2_NRMSE_pct|M1_mudline_displacement_NRMSE_pct|M1_derived_rotation_NRMSE_pct|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|M10|geometry_evaluation|01 Jul 2022|8.0000|30.0000|dry|10.7477|10.1790|8.5627|14.8272|6.8013|8.2016|11.4878|4.2072|
|M11|density_challenge|16 Aug 2023|6.0000|18.0000|dry|1.4161|1.5631|1.8191|1.3817|1.4161|1.5631|1.8191|1.3817|
|M12|saturation_challenge|06 Sep 2023|6.0000|18.0000|viscous_fluid|31.6952|32.4148|33.2123|30.9391|31.6952|32.4148|33.2123|30.9391|
|M1|geometry_evaluation|01 Jul 2022|4.0000|13.0000|dry|29.5400|31.1840|34.6903|29.8345|17.4111|19.0969|23.8279|16.0355|
|M2|geometry_evaluation|01 Jul 2022|2.5000|18.7500|dry|17.8012|20.4411|26.2401|19.6881|Not available|Not available|Not available|Not available|
|M3|geometry_evaluation|29 Apr 2022|1.8000|5.4000|dry|41.1383|42.2269|43.1809|40.5913|4.1945|4.6678|5.5743|4.3515|
|M4|calibration|04 May 2022|6.0000|18.0000|dry|5.1460|6.5200|8.4555|3.3798|5.1460|6.5200|8.4555|3.3798|
|M5|saturation_challenge|25 Jul 2022|6.0000|18.0000|water|15.5502|16.4306|17.2328|14.7224|15.5502|16.4306|17.2328|14.7224|
|M6|saturation_challenge|02 Mar 2023|6.0000|18.0000|viscous_fluid|9.6867|11.0781|12.9020|7.6557|9.6867|11.0781|12.9020|7.6557|
|M7|geometry_evaluation|03 Mar 2022|1.8000|9.0000|dry|34.6117|37.0685|40.5864|32.9573|12.2120|14.0665|17.4693|8.5845|
|M8|development|15 Mar 2022|6.0000|30.0000|dry|2.8431|4.5904|9.5118|2.3718|2.8431|4.5904|9.5118|2.3718|
|M9|geometry_evaluation|24 Aug 2022|4.0000|15.0000|dry|24.1767|25.4546|27.8885|22.6664|6.8708|7.8703|10.3141|4.8150|

Dimensions D and L are in prototype metres. Each test has nine planned load targets. NRMSE is expressed as a percentage of the maximum absolute observed value among those nine targets for the same test and channel. Both models use that same denominator. The first two channels are raw LVDT displacement measurements and the mudline responses derive from those same channels. Six geometry configurations are planned and five yield paired predictions. M2 remains unavailable for the updated model. Recorded dates are descriptive categories and physical-specimen independence is not established. Model labels M0 and M1 are distinct from experimental test identifiers.

Model-scale configuration context

|Test|Source pile label|Acceleration multiplier|Model diameter, m|Model embedment, m|Model wall thickness, m|Relation to M4|
|---|---|---|---|---|---|---|
|M4|Pile-3|100|0.0600|0.1800|0.0020|Effective-scale calibration|
|M1|Pile-1|100|0.0400|0.1300|0.0020|Different model diameter|
|M2|Pile-2|62.5|0.0400|0.3000|0.0020|Different model diameter and unavailable updated prediction|
|M3|Pile-3|30|0.0600|0.1800|0.0020|Same recorded model geometry with changed acceleration|
|M7|Pile-1|30|0.0600|0.3000|0.0020|Same model diameter with different embedment and acceleration|
|M9|Pile-1|50|0.0800|0.3000|0.0030|Different model diameter|
|M10|Pile-1|100|0.0800|0.3000|0.0030|Different model diameter|

The labels reproduce source metadata and are not global specimen identifiers. Model dimensions are obtained by reversing the declared centrifuge length scaling. A post-evaluation descriptive check of the frozen predictions retains M1, M2, M9 and M10 as the different-model-diameter group. Both raw channels improve in all three computable configurations. Two of the four planned configurations meet the 10% benchmark and M2 remains unavailable. The primary six-configuration denominator is unchanged.
