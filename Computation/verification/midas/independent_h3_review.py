from pathlib import Path
import json
import numpy as np
import pandas as pd

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
H3=ROOT/'h3'
OUT=H3/'results/formal'
read=lambda path:pd.read_csv(path,float_precision='round_trip')


def main():
    bounds=read(OUT/'capacity_bounds.csv')
    nodes=read(OUT/'capacity_bound_inputs.csv')
    f=read(OUT/'features.csv');r=read(OUT/'reference.csv')
    assert f.id.equals(r.id) and len(f)==192
    lp=[]
    external_lp=read(HERE/'h3_capacity_linprog.csv')
    for (sid,ne),d in nodes.groupby(['id','elements']):
        z=d.depth_m.to_numpy();cap=d.force_capacity_N.to_numpy();H=float(d.target_force_N.iloc[0]);rotation=float(d.rotation_capacity_Nm.iloc[0])
        assert np.all(cap>0) and rotation>0
                                                                                      
        solution=external_lp[(external_lp.id==sid)&(external_lp.elements==ne)].iloc[0]
        assert solution.lower_exitflag>0 and solution.upper_exitflag>0
        expectedlo=float(solution.LP_minimum_Nm);expectedhi=float(solution.LP_maximum_Nm)
        saved=bounds[(bounds.id==sid)&(bounds.elements==ne)].iloc[0]
        err=max(abs(expectedlo-saved.lower_moment_Nm),abs(expectedhi-saved.upper_moment_Nm))/max(abs(expectedlo),abs(expectedhi))
        assert err<1e-11
        original=f[f.id==sid].iloc[0]
        assert abs(saved.requested_generalized_moment_Nm+original.M_Nm)<1e-6
        assert saved.requested_generalized_moment_Nm<expectedlo
        lp.append(dict(id=sid,elements=int(ne),LP_minimum_Nm=expectedlo,LP_maximum_Nm=expectedhi,relative_bound_discrepancy=err,
            moment_deficit_Nm=expectedlo-saved.requested_generalized_moment_Nm,force_feasible=True,necessary_moment_condition_failed=True))
    assert len(lp)==20
    for ne in [40,80]:
        failed=bounds[(bounds.elements==ne)&(bounds.reference_available==0)]
        assert len(failed)==10 and failed.excluded_by_necessary_bound.eq(1).all()
    assert bounds.loc[bounds.reference_available==1,'excluded_by_necessary_bound'].eq(0).all()
                                                                                
    p=read(ROOT/'results/midas/predictions.csv')
    p=p[(p.variant=='primary')&(p.role=='geometry_evaluation')]
    meta=read(ROOT/'reference/midas_transfer/metadata.csv').set_index('test_id')
    decisions=read(H3/'results/physical/physical_decisions.csv')
    assert len(p)==108 and len(decisions)==324
    records=[]
    for _,row in p.iterrows():
        m=meta.loc[row.test_id]
        area=np.pi/4*(m.D_m**2-(m.D_m-2*m.t_m)**2)
        GA=m.E_Pa/(2*1.3)*area*.5
        theta=-row.observed_theta_deg*np.pi/180+row.H_N/GA
        obs=[abs(row.observed_v0_m)/.2,abs(theta)/(.5*np.pi/180)]
        pred=[abs(row.predicted_v0_m)/.2,abs(row.predicted_section_theta_rad)/(.5*np.pi/180)]
        for criterion,ob,pr in [('displacement',obs[0],pred[0]),('rotation',obs[1],pred[1]),('joint',max(obs),max(pred))]:
            available=row.status=='ok' and np.isfinite(pr)
            flags=dict(observed_pass=ob<1,predicted_pass=available and pr<1,prediction_available=available,
                false_accept=available and pr<1 and ob>=1,false_reject=available and pr>=1 and ob<1,abstain=not available)
            saved=decisions[(decisions.test_id==row.test_id)&(decisions.model==row.model)&(decisions.target_index==row.target_index)&(decisions.criterion==criterion)].iloc[0]
            for key,value in flags.items():assert int(saved[key])==int(value)
            assert abs(saved.observed_section_theta_rad-theta)<1e-13
            assert abs(saved.observed_utilisation-ob)<1e-12
            assert not available or abs(saved.predicted_utilisation-pr)<1e-12
            records.append(dict(test_id=row.test_id,model=row.model,target_index=int(row.target_index),criterion=criterion,verified=True))
    summary=read(H3/'results/physical/physical_decision_summary.csv')
    for _,row in summary.iterrows():
        d=decisions[(decisions.model==row.model)&(decisions.criterion==row.criterion)]
        if row.level=='test':d=d[d.test_id==row.group]
        elif row.level=='date_cluster':d=d[d.batch==row.group]
        else:assert row.level=='all'
        assert row.planned==len(d)
        for field in ['observed_pass','false_accept','false_reject','abstain']:assert row[field]==d[field].sum()
        assert row.observed_reject==len(d)-d.observed_pass.sum() and row.evaluable==d.prediction_available.sum()
    pairs=read(H3/'results/physical/physical_paired_metrics.csv')
    for _,row in pairs.iterrows():
        d=decisions[(decisions.criterion==row.criterion)&(decisions.test_id!='M2')&(decisions.model==row.model)]
        assert row.paired_count==len(d)==45
        for field in ['observed_pass','false_accept','false_reject']:assert row[field]==d[field].sum()
        assert row.observed_reject==len(d)-d.observed_pass.sum()
                                                                            
    ranks=read(OUT/'query_rankings.csv');times=read(OUT/'ranking_cost.csv');metrics=read(OUT/'decision_metrics.csv')
    scales=np.array([.2,.5*np.pi/180])
    reference=abs(r[['v_ref_m','theta_ref_rad']].to_numpy())/scales
    approximate=abs(f[['v_two_m','theta_two_rad']].to_numpy())/scales
    refok=np.isfinite(reference).all(axis=1)&(r.relative_residual.to_numpy()<1e-9)
    available=np.isfinite(approximate).all(axis=1)
    true=reference.max(axis=1)<1;pred=approximate.max(axis=1)<1
    cost=r.warm_s.to_numpy().copy();hasfrozen=np.isfinite(f.v_frozen_m.to_numpy())
    fallback=(r.warm_converged.to_numpy()==0)&hasfrozen
    cost[fallback]+=r.target_from_zero_s.to_numpy()[fallback]
    cost[~hasfrozen]=r.target_from_zero_s.to_numpy()[~hasfrozen]
    ids={value:i for i,value in enumerate(f.id)}
    maxcost=0
    for _,row in metrics.iterrows():
        rank=ranks[(ranks.geometry_id==row.geometry_id)&(ranks.policy==row.policy)&(ranks.seed==row.seed)].sort_values('rank')
        assert len(rank)==48 and np.array_equal(rank['rank'].to_numpy(),np.arange(1,49))
        queried=np.array([ids[s] for s in rank.id.iloc[:int(row.budget)]],dtype=int)
        ix=f.geometry_id.to_numpy()==row.geometry_id
        d=pred.copy();k=available.copy();d[queried]=true[queried];k[queried]=refok[queried]
        valid=ix&refok&k
        expected={
            'planned':int(ix.sum()),'reference_available':int((ix&refok).sum()),'reference_unavailable':int((ix&~refok).sum()),
            'prediction_unavailable':int((ix&~k).sum()),'joint_evaluable':int(valid.sum()),
            'false_accept':int((valid&d&~true).sum()),'false_reject':int((valid&~d&true).sum())}
        for field,value in expected.items():assert row[field]==value
        timing=times[(times.geometry_id==row.geometry_id)&(times.policy==row.policy)&(times.seed==row.seed)].iloc[0]
        total=float(np.sum(f.frozen_s.to_numpy()[ix]+f.two_step_s.to_numpy()[ix])+timing.ranking_s+sum(cost[queried]))
        allcost=float(np.sum(f.frozen_s.to_numpy()[ix]+cost[ix]))
        err=abs(total-row.total_s)/max(total,1e-12);maxcost=max(maxcost,err)
        assert err<1e-12 and abs(allcost-row.solve_all_s)/allcost<1e-12
    result=dict(LP_capacity_checks=len(lp),LP_max_relative_discrepancy=max(x['relative_bound_discrepancy'] for x in lp),
        physical_decision_rows=len(records),physical_summary_rows=len(summary),physical_paired_metric_rows=len(pairs),
        policy_metric_rows=len(metrics),cost_max_relative_discrepancy=maxcost,
        planned_numerical_candidates=len(f),converged_numerical_references=int(refok.sum()),
        planned_physical_targets=54,M0_physical_available=54,M1_physical_available=45,paired_physical_targets=45,
        passed=True,scope='Independent arithmetic and LP verification. No field safety or economic claim follows from these checks.')
    pd.DataFrame(lp).to_csv(HERE/'independent_h3_capacity_LP.csv',index=False,float_format='%.17g')
    (HERE/'independent_h3_review.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
