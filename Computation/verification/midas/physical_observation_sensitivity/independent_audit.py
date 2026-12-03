from pathlib import Path
import hashlib,json
import numpy as np
import pandas as pd
OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[2]
P=pd.read_csv(ROOT/'results/midas/predictions.csv',float_precision='round_trip')
P=P[(P.variant=='primary')&(P.role=='geometry_evaluation')].copy()
M=pd.read_csv(ROOT/'reference/midas_transfer/metadata.csv',float_precision='round_trip').set_index('test_id')
T=pd.read_csv(OUT/'all_decisions.csv',float_precision='round_trip')
S=pd.read_csv(OUT/'decision_summary.csv',float_precision='round_trip')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
input_fields={'results/midas/predictions.csv':'prediction_sha256',
              'reference/midas_transfer/metadata.csv':'metadata_sha256',
              'h3/results/physical/physical_decisions.csv':'baseline_decision_sha256'}
if (OUT/'execution_record.json').is_file():
    run=json.loads((OUT/'execution_record.json').read_text('utf-8-sig'))
    expected={path:run[field] for path,field in input_fields.items()}
    identity_basis='Current observation-sensitivity execution record'
else:
    binding=json.loads((ROOT/'verification/accepted_input_bindings.json').read_text('utf-8-sig'))
    accepted={entry['path']:entry['sha256'] for group in binding['domains'].values() for entry in group['files']}
    expected={path:accepted[path] for path in input_fields}
    identity_basis='Supplied accepted scientific input bindings'
for path,value in expected.items():assert sha(ROOT/path)==value
independent=[]
for row in P.itertuples():
    m=M.loc[row.test_id]
    area=np.pi/4*(m.D_m*m.D_m-(m.D_m-2*m.t_m)**2)
    base_ga=.5*m.E_Pa/(2*(1+.3))*area
    base_theta=-row.observed_theta_deg*np.pi/180+row.H_N/base_ga
    base_u=max(abs(row.observed_v0_m)/.2,abs(base_theta)/(.5*np.pi/180))
    pred_u=max(abs(row.predicted_v0_m)/.2,abs(row.predicted_section_theta_rad)/(.5*np.pi/180))
    available=row.status=='ok' and np.isfinite(pred_u)
    for nu,kappa in [(.3,.5),(.3,.6),(.35,.5),(.35,.6)]:
        label=f'nu_{nu:.2f}_kappa_{kappa:.2f}'
        ga=kappa*m.E_Pa/(2*(1+nu))*area
        theta=-row.observed_theta_deg*np.pi/180+row.H_N/ga
        u=max(abs(row.observed_v0_m)/.2,abs(theta)/(.5*np.pi/180))
        independent.append(dict(configuration=label,test_id=row.test_id,batch=row.batch,target_index=row.target_index,model=row.model,
           observed_section_theta_rad=theta,observed_utilisation=u,baseline_observed_utilisation=base_u,
           theta_change_rad=theta-base_theta,observed_pass=u<1,prediction_available=available,
           false_accept=available and pred_u<1 and u>=1,false_reject=available and pred_u>=1 and u<1,
           abstain=not available,observed_class_changed=(u<1)!=(base_u<1)))
V=pd.DataFrame(independent)
keys=['configuration','test_id','target_index','model']
Q=T.merge(V,on=keys,suffixes=('_matlab','_python'),validate='one_to_one')
assert len(Q)==432
errors={}
for col in ['observed_section_theta_rad','observed_utilisation','baseline_observed_utilisation','theta_change_rad']:
    a=Q[col+'_matlab'].to_numpy();b=Q[col+'_python'].to_numpy()
    assert np.allclose(a,b,rtol=1e-12,atol=1e-14)
    errors[col]=float(np.abs(a-b).max())
for col in ['observed_pass','prediction_available','false_accept','false_reject','abstain','observed_class_changed']:
    assert np.array_equal(Q[col+'_matlab'].astype(bool),Q[col+'_python'].astype(bool))
base=V[V.configuration=='nu_0.30_kappa_0.50']
common=base.pivot(index=['test_id','target_index'],columns='model',values='prediction_available').all(axis=1)
common_keys=set(common[common].index)
V['common_available_target']=[(x.test_id,x.target_index) in common_keys for x in V.itertuples()]
for row in S.itertuples():
    d=V[(V.configuration==row.configuration)&(V.model==row.model)]
    if row.scope=='common_available':d=d[d.common_available_target]
    if row.level=='test':d=d[d.test_id==row.group]
    if row.level=='date':d=d[d.batch==row.group]
    assert len(d)==row.planned
    for field in ['false_accept','false_reject','abstain']:
        assert int(d[field].sum())==getattr(row,field)
    assert int(d.prediction_available.sum())==row.evaluable
    assert int(d.observed_class_changed.sum())==row.changed_observed_targets
    assert row.changed_error_targets==0
    assert np.isclose(np.abs(d.observed_utilisation-1).min(),row.nearest_joint_boundary_distance,rtol=1e-12,atol=1e-14)
assert not V.observed_class_changed.any()
assert len(pd.read_csv(OUT/'changed_observed_targets.csv'))==0
assert len(pd.read_csv(OUT/'changed_error_targets.csv'))==0
obs=V[V.model=='M0'].copy()
obs['boundary_distance']=abs(obs.observed_utilisation-1)
nearest=obs.loc[obs.boundary_distance.idxmin()]
report={'status':'passed','independent_rows':len(V),'summary_rows_checked':len(S),'date_summary_rows_checked':int((S.level=='date').sum()),
  'input_identity_basis':identity_basis,'input_sha256':expected,
  'all_original_inputs_unchanged':True,'prediction_rerun_or_refit':False,'numeric_max_absolute_differences':errors,
  'configuration_count':4,'unique_targets_per_configuration':54,'common_targets_per_configuration':45,'conservative_date_clusters':4,
  'classification_flips_all_combinations':0,'error_count_or_identity_changes':0,
  'nearest_joint_boundary_distance':float(nearest.boundary_distance),'nearest_configuration':nearest.configuration,
  'nearest_test':nearest.test_id,'nearest_target_index':int(nearest.target_index),
  'maximum_rotation_shift_rad':float(obs.theta_change_rad.abs().max()),
  'maximum_rotation_shift_degrees':float(np.rad2deg(obs.theta_change_rad.abs().max())),
  'scope':'Observation mapping only with fixed predictions. Not a model refit or a total uncertainty interval.'}
(OUT/'independent_audit.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
V.to_csv(OUT/'independent_recomputed_decisions.csv',index=False,float_format='%.17g')
                                                                                  
table=[]
for (config,scope),d in S[S.level=='all'].groupby(['configuration','scope'],sort=False):
    a=d[d.model=='M0'].iloc[0];b=d[d.model=='M1'].iloc[0]
    table.append(dict(nu=a.nu,kappa=a.kappa,scope=scope,planned_targets=a.planned,M0_false_accept=a.false_accept,M0_false_reject=a.false_reject,M0_abstain=a.abstain,M1_false_accept=b.false_accept,M1_false_reject=b.false_reject,M1_abstain=b.abstain,changed_observed_targets=a.changed_observed_targets,nearest_boundary_distance_pct=100*a.nearest_joint_boundary_distance))
pd.DataFrame(table).to_csv(OUT/'Main_Table_Observation_Map_Sensitivity.csv',index=False,float_format='%.17g')
S[S.level=='date'].to_csv(OUT/'date_cluster_summary.csv',index=False,float_format='%.17g')
S[S.level=='test'].to_csv(OUT/'test_summary.csv',index=False,float_format='%.17g')
print(json.dumps(report,indent=2))
