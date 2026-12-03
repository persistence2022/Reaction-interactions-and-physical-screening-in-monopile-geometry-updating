from pathlib import Path
import hashlib
import json
import numpy as np
import pandas as pd

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
OUT=ROOT/'results/midas'


def main():
    read=lambda p: pd.read_csv(p,float_precision='round_trip')
    p=read(OUT/'predictions.csv')
    source=read(ROOT/'reference/midas_transfer/targets.csv')
    bm=read(OUT/'moment_predictions.csv')
    sourcebm=read(ROOT/'reference/midas_transfer/moment_targets.csv')
    metrics=read(OUT/'prediction_metrics.csv')
    mm=read(OUT/'moment_metrics.csv')
    frozen=json.loads((OUT/'frozen_calibration.json').read_text(encoding='utf-8'))
    hashes=[]
    identity=frozen.get('identity')
    inherited=not bool(identity)
    if inherited:
        binding=json.loads((ROOT/'verification/accepted_input_bindings.json').read_text(encoding='utf-8'))['domains']['midas']
        assert binding['scientific_equivalence_passed'] and frozen['code_input_key']==binding['origin_key']
                                                                      
                                                                              
        paths=[]
        for folder in ['code/midas','code/model/pisa_model']:
            paths.extend((ROOT/folder).glob('*.m'))
        paths.extend(ROOT/'reference/midas_transfer'/name for name in
                     ['metadata.csv','targets.csv','moment_targets.csv','source_manifest.csv'])
        paths.extend(ROOT/name for name in ['code/midas/prepare_midas.py','code/core_write.m',
                     'code/core_accepted_evidence.m','verification/midas/analysis_protocol.md'])
        identity=[dict(path=p.relative_to(ROOT).as_posix(),sha256=hashlib.sha256(p.read_bytes()).hexdigest())
                  for p in sorted(paths)]
        for item in binding['files']:
            assert hashlib.sha256((ROOT/item['path']).read_bytes()).hexdigest()==item['sha256']
    for item in identity:
        actual=hashlib.sha256((ROOT/item['path']).read_bytes()).hexdigest()
        hashes.append(dict(path=item['path'],matches=actual==item['sha256'],actual_sha256=actual))
    assert all(x['matches'] for x in hashes)
    full_key=hashlib.sha256('\n'.join(x['path']+':'+x['actual_sha256'] for x in hashes).encode()).hexdigest()
    assert full_key==(binding['current_key'] if inherited else frozen['code_input_key'])
    assert len(p)==648 and not p.duplicated(['variant','model','test_id','target_index']).any()
    assert p.groupby(['variant','model','test_id']).size().eq(9).all()
    assert set(p.variant)=={'primary','lower_exponent','higher_exponent'} and set(p.model)=={'M0','M1'}
    failed=p[p.status!='ok']
    assert len(failed)==27 and set(failed.test_id)=={'M2'} and set(failed.model)=={'M1'}
    assert set(failed.status)=={'coefficient_inadmissible'}
    assert p.loc[p.status=='ok','residual'].max()<1e-9
    observed_columns=['H_N','source_row_low','source_row_high','interpolation_weight','lvdt1_m','lvdt2_m','observed_v0_m','observed_theta_deg','observed_v_over_D']
    matched=p.merge(source,on=['test_id','target_index'],suffixes=('','_source'),validate='many_to_one')
    source_delta=max(float(np.max(abs(matched[c]-matched[c+'_source']))) for c in observed_columns)
    assert source_delta==0
    fit_checks=[]
    for fit in frozen['fits']:
        group=p[p.variant==fit['variant']]
        assert group.Gref_Pa.eq(fit['Gref_Pa']).all() and group.exponent.eq(fit['exponent']).all()
        cal=group[(group.test_id=='M4')&(group.target_index<=5)&(group.model=='M1')]
        error1=(cal.predicted_lvdt1_m-cal.lvdt1_m)/max(abs(cal.lvdt1_m))
        error2=(cal.predicted_lvdt2_m-cal.lvdt2_m)/max(abs(cal.lvdt2_m))
        loss=float(np.mean(np.r_[error1,error2]**2))
        assert abs(loss-fit['loss'])<1e-14
        cal0=group[(group.test_id=='M4')&(group.model=='M0')].sort_values('target_index')
        cal1=group[(group.test_id=='M4')&(group.model=='M1')].sort_values('target_index')
        same=float(np.max(abs(cal0.predicted_lvdt1_m.to_numpy()-cal1.predicted_lvdt1_m.to_numpy())))
        assert same==0
        fit_checks.append(dict(variant=fit['variant'],loss_recomputed=loss,loss_reported=fit['loss'],M0_M1_calibration_prediction_difference=same))
    mapping={'lvdt1':('lvdt1_m','predicted_lvdt1_m'),'lvdt2':('lvdt2_m','predicted_lvdt2_m'),
             'mudline_displacement':('observed_v0_m','predicted_v0_m'),
             'derived_rotation':('observed_theta_deg','predicted_observation_rotation_deg')}
    recomputed=[]
    for _, row in metrics.iterrows():
        subset=p[(p.variant==row.variant)&(p.model==row.model)&(p.test_id==row.test_id)]
        full_subset=subset.copy()
        if row.scope=='observed_response_range': subset=subset[subset.observed_response_range==1]
        elif row.scope=='calibration_targets': subset=subset[(subset.test_id=='M4')&(subset.target_index<=5)]
        elif row.scope=='same_geometry_high_load': subset=subset[(subset.test_id=='M4')&(subset.target_index>5)]
        else: assert row.scope=='all_targets'
        obs,pred=mapping[row.output]
        good=subset.status=='ok'
        error=(subset.loc[good,pred]-subset.loc[good,obs]).to_numpy()
        rmse=float(np.sqrt(np.dot(error,error)/len(error))) if len(error) else np.nan
        den=float(max(abs(subset[obs])))
        nrmse=100*rmse/den
        full_den=float(max(abs(full_subset[obs])))
        assert row.planned==len(subset) and row.successful==sum(good)
        assert (np.isnan(nrmse) and np.isnan(row.normalised_RMSE_pct)) or abs(nrmse-row.normalised_RMSE_pct)<1e-10
        assert row.normalisation_rule=='current_scope_max_absolute_observation'
        assert row.scope_observation_scale==den and row.full_test_observation_scale==full_den
        full_nrmse=100*rmse/full_den
        assert (np.isnan(full_nrmse) and np.isnan(row.full_test_normalised_RMSE_pct)) or abs(full_nrmse-row.full_test_normalised_RMSE_pct)<1e-10
        recomputed.append(dict(variant=row.variant,model=row.model,test_id=row.test_id,scope=row.scope,output=row.output,
            planned=len(subset),successful=int(sum(good)),observed_normalisation=den,recomputed_NRMSE_pct=nrmse,
            reported_NRMSE_pct=row.normalised_RMSE_pct,full_test_normalisation=full_den,full_test_NRMSE_pct=full_nrmse))
    bm_join=bm.merge(sourcebm,on=['test_id','target_index','z_up_m'],suffixes=('','_source'),validate='many_to_one')
    assert len(bm_join)==len(bm) and np.array_equal(bm_join.observed_M_Nm,bm_join.observed_M_Nm_source)
    for _,row in mm.iterrows():
        subset=bm[(bm.variant==row.variant)&(bm.model==row.model)&(bm.test_id==row.test_id)]
        if row.region=='embedded': subset=subset[subset.z_up_m<0]
        elif row.region=='above_ground': subset=subset[subset.z_up_m>=0]
        else: assert row.region=='all_depths'
        err=(subset.predicted_M_Nm-subset.observed_M_Nm).dropna().to_numpy()
        val=100*np.sqrt(np.dot(err,err)/len(err))/max(abs(subset.observed_M_Nm)) if len(err) else np.nan
        assert row.planned==len(subset) and row.successful==len(err)
        assert (np.isnan(val) and np.isnan(row.normalised_RMSE_pct)) or abs(val-row.normalised_RMSE_pct)<1e-10
    primary=p[p.variant=='primary']
    validity=[]
    for sid,d in primary[primary.model=='M1'].groupby('test_id'):
        s=metrics[(metrics.variant=='primary')&(metrics.model=='M1')&(metrics.test_id==sid)&(metrics.scope=='all_targets')&metrics.output.isin(['lvdt1','lvdt2'])]
        validity.append(dict(test_id=sid,role=d.role.iloc[0],targets=len(d),successful=int((d.status=='ok').sum()),
            max_raw_NRMSE_pct=s.normalised_RMSE_pct.max(),raw_benchmark=bool(s.successful.eq(9).all() and s.normalised_RMSE_pct.le(10).all()),
            observed_response_outside=int((d.observed_response_range==0).sum()),
            predicted_response_outside=int(((d.predicted_response_range==0)&(d.status=='ok')).sum()),
            all_in_original_calibration_box=bool(d.published_domain.all())))
    batch=read(OUT/'batch_metrics.csv')
    paired=read(OUT/'paired_error_comparison.csv')
    for _,row in batch.iterrows():
        d=paired[(paired.role=='geometry_evaluation')&(paired.batch==row.batch)&(paired.output==row.output)]
        good=d.M0.notna()&d.M1.notna()
        assert row.planned_tests==len(d) and row.paired_computable==sum(good)
        assert abs(d.loc[good,'M0'].sum()/sum(good)-row.M0_mean_pct)<1e-10
        assert abs(d.loc[good,'M1'].sum()/sum(good)-row.M1_mean_pct)<1e-10
    v=pd.DataFrame(validity)
    main=v[v.role=='geometry_evaluation']
    aggregate=[]
    for channel,d in batch.groupby('output'):
        aggregate.append(dict(output=channel,date_clusters=len(d),paired_computable_tests=int(d.paired_computable.sum()),
            planned_tests=int(d.planned_tests.sum()),conditional_equal_date_M0_NRMSE_pct=float(d.M0_mean_pct.mean()),
            conditional_equal_date_M1_NRMSE_pct=float(d.M1_mean_pct.mean()),
            conditional_equal_date_change_pp=float(d.paired_change_pp.mean()),
            interpretation='Conditional on five computable pairs. One of six primary tests has no admissible M1 prediction.'))
    official_aggregate=read(OUT/'conditional_date_aggregate.csv')
    for entry in aggregate:
        official=official_aggregate[official_aggregate.output==entry['output']].iloc[0]
        for field in ['date_clusters','planned_tests','paired_computable_tests','conditional_equal_date_M0_NRMSE_pct','conditional_equal_date_M1_NRMSE_pct','conditional_equal_date_change_pp']:
            assert abs(entry[field]-official[field])<1e-10
    summary=dict(identity_verification='accepted_equivalence_binding' if inherited else 'exact_execution_identity',current_source_identity_verified=True,origin_code_input_key=frozen['code_input_key'],current_code_input_key=full_key,planned_prediction_rows=len(p),successful_rows=int((p.status=='ok').sum()),
        retained_inadmissible_rows=len(failed),independent_metric_rows_checked=len(metrics),moment_metric_rows_checked=len(mm),
        unchanged_source_target_values=source_delta==0,source_moment_rows_preserved=True,
        calibration_losses_recomputed=fit_checks,main_planned_tests=len(main),main_computable_tests=int(main.successful.eq(9).sum()),
        main_raw_error_benchmark_tests=int(main.raw_benchmark.sum()),raw_primary_improves_computable_pairs=True,
        numerical_checks_passed=True,scope='Arithmetic, file identity and descriptive metric verification. Mixed physical transfer retained.')
    for channel in ['lvdt1','lvdt2']:
        d=paired[(paired.role=='geometry_evaluation')&(paired.output==channel)].dropna(subset=['M0','M1'])
        assert len(d)==5 and (d.M1<d.M0).all()
    pd.DataFrame(hashes).to_csv(HERE/'independent_frozen_identity.csv',index=False)
    pd.DataFrame(recomputed).to_csv(HERE/'independent_metric_recomputation.csv',index=False,float_format='%.17g')
    v.to_csv(HERE/'independent_test_scope_and_adequacy.csv',index=False,float_format='%.17g')
    pd.DataFrame(aggregate).to_csv(HERE/'independent_conditional_date_aggregate.csv',index=False,float_format='%.17g')
    (HERE/'independent_results_audit.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
    print(json.dumps(summary,indent=2));print(v.to_string(index=False));print(pd.DataFrame(aggregate).to_string(index=False))


if __name__=='__main__':
    main()
