from pathlib import Path
import hashlib, json
import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
read=lambda p:pd.read_csv(ROOT/p,float_precision='round_trip')
close=lambda a,b:np.isclose(a,b,rtol=1e-11,atol=1e-13,equal_nan=True)
binding=json.loads((ROOT/'verification/accepted_input_bindings.json').read_text())
checked=0
for group in binding['domains'].values():
    for row in group['files']:
        assert hashlib.sha256((ROOT/row['path']).read_bytes()).hexdigest()==row['sha256']
        checked+=1

counts={}
P=read('results/core/formal/prediction_results.csv')
T=read('tables/Approximation_Performance.csv')
for r in T.itertuples():
    d=P[(P.geometry_id==3)&(P.quantity==r.output)&(P.method==r.method)]
    if r.domain=='within_response_domain':d=d[d.response_domain==1]
    assert len(d)==r.evaluated_paths and r.planned_G3_paths==36
    assert d.pass_1pct.sum()==r.pass_1pct and d.pass_5pct.sum()==r.pass_5pct
    values=d.output_scaled_error.to_numpy()*100
    assert close(np.median(values),r.median_error_pct) and close(np.quantile(values,.9),r.p90_error_pct)
    worst=d.loc[d.output_scaled_error.idxmax()]
    assert close(values.max(),r.maximum_error_pct) and close(worst.absolute_error,r.worst_absolute_error)
    assert worst.path_id==r.worst_case
counts['Approximation_Performance']=len(T)

S=read('results/mechanism/formal/context_summary.csv');A=read('results/mechanism/formal/channel_allocation.csv')
T=read('tables/Reaction_Update_Contributions.csv')
for r in T.itertuples():
    d=S[S.quantity==r.output];a=A[A.quantity==r.output].copy();a['magnitude']=abs(a.allocation)
    largest=a.loc[a.groupby('path_id').magnitude.idxmax()].channel.value_counts()
    assert len(d)==r.contexts
    for channel in ['p','m','Hb','Mb']:assert largest.get(channel,0)==getattr(r,channel+'_largest_absolute_allocation')
    high=100*d.absolute_higher_order/d.absolute_all_contrasts
    assert close(high.min(),r.higher_order_absolute_share_min_pct) and close(high.max(),r.higher_order_absolute_share_max_pct)
    assert close(d.cancellation_index.max(),r.maximum_cancellation_index)
counts['Reaction_Update_Contributions']=len(T)

S=read('results/external/laser/external_test_summary.csv');P=read('results/external/laser/external_predictions.csv')
T=read('tables/Supporting_Physical_Evidence.csv')
for r in T.itertuples():
    s=S[S.test_id==r.test].iloc[0];d=P[P.test_id==r.test]
    assert r.planned_targets==s.planned_points and r.available_targets==s.valid_points
    assert close(r.NRMSE_pct,100*s.scaled_RMSE) and close(r.RMSE_m,s.RMSE_m)
    assert close(r.maximum_absolute_error_m,s.max_error_m)
    assert r.response_range_exceedances==((d.status=='ok')&(d.response_in_pisa_domain==0)).sum()
counts['Supporting_Physical_Evidence']=len(T)

P=read('results/midas/prediction_metrics.csv');T=read('tables/Physical_Transfer_Errors.csv')
for r in T.itertuples():
    for model in ['M0','M1']:
        for output in ['lvdt1','lvdt2','mudline_displacement','derived_rotation']:
            d=P[(P.variant=='primary')&(P.scope=='all_targets')&(P.test_id==r.test_id)&(P.model==model)&(P.output==output)]
            assert len(d)==1 and close(d.normalised_RMSE_pct.iloc[0],getattr(r,model+'_'+output+'_NRMSE_pct'))
counts['Physical_Transfer_Errors']=len(T)

P=read('h3/results/formal/decision_metrics.csv');T=read('tables/Screening_Cost_and_Coverage.csv')
for r in T.itertuples():
    d=P[(P.geometry_id==r.geometry_id)&(P.policy==r.policy)&(P.seed==r.seed)&(P.budget==r.budget)]
    assert len(d)==1 and r.nominal_group=='N'+str(r.geometry_id)
    for col in P.columns:
        if col in T.columns and pd.api.types.is_numeric_dtype(P[col]):assert close(d[col].iloc[0],getattr(r,col))
counts['Screening_Cost_and_Coverage']=len(T)

T=read('tables/Physical_Decision_Comparison.csv')
pairs=read('h3/results/physical/physical_paired_metrics.csv')
full=read('h3/results/physical/physical_decision_summary.csv')
sens=read('verification/midas/physical_observation_sensitivity/aggregate_summary.csv')
for r in T.itertuples():
    if r.analysis_part=='primary' and r.scope=='common_available':
        d=pairs[(pairs.criterion==r.criterion)&(pairs.model==r.model)]
    elif r.analysis_part=='primary':
        d=full[(full.level=='all')&(full.criterion==r.criterion)&(full.model==r.model)]
    else:
        d=sens[(sens.nu==r.nu)&(sens.kappa==r.kappa)&(sens.model==r.model)&(sens.scope==r.scope)]
    assert len(d)==1
    for col in ['false_accept','false_reject','observed_pass','observed_reject']:assert getattr(r,col)==d[col].iloc[0]
counts['Physical_Decision_Comparison']=len(T)
methods=read('tables/Method_Comparison.csv');assert set(methods.Label)=={'M0','M1','T1','FRC1','FRC2','Full warm Newton','Full zero-start solve'}
counts['Method_Comparison']=len(methods)
essential=read('tables/Essential_Verification.csv');assert len(essential)==17
counts['Essential_Verification']=len(essential)
continuation=read('verification/midas/independent_continuation.csv')
assert len(continuation)==90 and not continuation.duplicated(['test_id','target_index','load_steps','output']).any()
assert set(continuation.test_id)=={'M4','M8'} and set(continuation.target_index)=={1,5,9}
assert set(continuation.load_steps)=={40,80,160}
assert np.allclose(continuation.relative_difference,
                   continuation.max_absolute_difference/continuation.normalising_baseline_magnitude,
                   rtol=1e-12,atol=1e-15)
assert continuation.relative_tolerance.eq(1e-6).all()
assert (continuation.relative_difference<=continuation.relative_tolerance).all()
assert continuation.passed.eq(1).all() and (continuation.max_equilibrium_residual<1e-9).all()
b=read('h3/results/formal/capacity_bounds.csv');failed=b[b.reference_available==0]
report={'accepted_files_unchanged_after_plotting':checked,'table_rows_checked':counts,
 'numeric_comparison_relative_tolerance':1e-11,'numeric_comparison_absolute_tolerance':1e-13,
 'method_table_review':'Definitions checked against residual, derivative and correction routines',
 'verification_table_review':'17 source entries retained. The saved 90-row continuation table is checked directly, without requiring a prior audit summary. Other implementation and physical-source checks have separate checking programs. Recorded numerical values remain distinct from new execution measurements.',
 'saved_continuation_rows_checked':len(continuation),
 'capacity_two_mesh_minimum_deficit_MNm':failed.moment_deficit_Nm.min()/1e6,
 'capacity_two_mesh_maximum_deficit_MNm':failed.moment_deficit_Nm.max()/1e6,
 'passed':True}
(ROOT/'verification/scientific_table_audit.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report,indent=2))
