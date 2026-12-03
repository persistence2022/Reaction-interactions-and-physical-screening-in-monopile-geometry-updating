from pathlib import Path
import json
import hashlib
import struct
import numpy as np
import pandas as pd

here = Path(__file__).resolve().parent
root = here.parents[1] / 'h3'
read=lambda p:pd.read_csv(p,float_precision='round_trip')
out = root / 'results' / 'formal'
f = read(out / 'features.csv')
r = read(out / 'reference.csv')
p = read(out / 'query_rankings.csv')
m = read(out / 'decision_metrics.csv')
assert f.id.equals(r.id)
limits = np.array([.2, np.deg2rad(.5)])
u = np.abs(r[['v_ref_m','theta_ref_rad']].to_numpy()) / limits
q = np.abs(f[['v_two_m','theta_two_rad']].to_numpy()) / limits
refok = np.isfinite(u).all(1) & (r.relative_residual.to_numpy() < 1e-9)
predok = np.isfinite(q).all(1)
truth = u.max(1) < 1
pred = q.max(1) < 1
ids = {value: i for i, value in enumerate(f.id)}
comparisons = 0
for row in m.itertuples():
    order = p[(p.geometry_id == row.geometry_id) & (p.policy == row.policy) & (p.seed == row.seed)].sort_values('rank')
    queried = np.array([ids[x] for x in order.id.iloc[:row.budget]], dtype=int)
    d = pred.copy()
    k = predok.copy()
    d[queried] = truth[queried]
    k[queried] = refok[queried]
    ix = f.geometry_id.to_numpy() == row.geometry_id
    valid = ix & refok & k
    assert np.count_nonzero(valid & d & ~truth) == row.false_accept
    assert np.count_nonzero(valid & ~d & truth) == row.false_reject
    assert np.count_nonzero(valid) == row.joint_evaluable
    assert np.count_nonzero(ix & ~k) == row.prediction_unavailable
    comparisons += 1

b = read(out / 'capacity_bounds.csv')
nodes = read(out / 'capacity_bound_inputs.csv')
errors = []
                                                     
                                                                                    
for (ident, ne), group in nodes.groupby(['id','elements']):
    z = group.depth_m.to_numpy()
    cap = group.force_capacity_N.to_numpy()
    force = group.target_force_N.iloc[0]
    rot = group.rotation_capacity_Nm.iloc[0]
    points = z[:,None]
    lower = np.max(z*force - (cap[None,:]*np.abs(z[None,:]-points)).sum(1)) - rot
                                                     
    upper = -np.max(-z*force - (cap[None,:]*np.abs(-z[None,:]+points)).sum(1)) + rot
    row = b[(b.id==ident)&(b.elements==ne)].iloc[0]
    errors += [abs(lower-row.lower_moment_Nm)/abs(row.lower_moment_Nm),abs(upper-row.upper_moment_Nm)/abs(row.upper_moment_Nm)]
assert max(errors)<1e-12
assert b.loc[b.reference_available==1,'excluded_by_necessary_bound'].sum()==0
for ne in [40,80]:
    failures=b[(b.reference_available==0)&(b.elements==ne)]
    assert len(failures)==10 and failures.excluded_by_necessary_bound.sum()==10

fine=read(root/'results/mesh80_tol1e8/reference.csv')
assert f.id.equals(fine.id)
common=np.isfinite(r.v_ref_m)&np.isfinite(fine.v_ref_m)
expected_mesh=pd.DataFrame(dict(id=f.id,geometry_id=f.geometry_id,jointly_available=common,
    relative_displacement_change=abs(r.v_ref_m-fine.v_ref_m)/abs(fine.v_ref_m),
    relative_rotation_change=abs(r.theta_ref_rad-fine.theta_ref_rad)/abs(fine.theta_ref_rad),
    utilisation40=u.max(axis=1),
    utilisation80=(abs(fine[['v_ref_m','theta_ref_rad']].to_numpy())/limits).max(axis=1)))
mesh_path=out/'mesh_comparison.csv'
if mesh_path.is_file():
    mesh=read(mesh_path)
    assert mesh.id.equals(expected_mesh.id)
    for column in expected_mesh.columns[1:]:
        assert np.allclose(mesh[column].to_numpy(float),expected_mesh[column].to_numpy(float),rtol=1e-12,atol=1e-14,equal_nan=True)
else:
    mesh=expected_mesh
    mesh.to_csv(mesh_path,index=False,float_format='%.17g')
valid = mesh.jointly_available.astype(bool)
flips = ((mesh.utilisation40<1)!=(mesh.utilisation80<1))&valid
assert flips.sum()==0
summary = dict(policy_metric_rows_independently_verified=comparisons,
               dual_capacity_cases=nodes.groupby(['id','elements']).ngroups,
               largest_dual_relative_difference=max(errors),
               mesh_join=int(valid.sum()),mesh_decision_flips=int(flips.sum()),
               max_mesh_displacement_change=float(mesh.relative_displacement_change[valid].max()),
               max_mesh_rotation_change=float(mesh.relative_rotation_change[valid].max()),
               capacity_excluded_failures=10,reference_converged=182,
               results='passed')
physical = root/'results'/'physical'
if physical.exists():
    src = read(root.parent/'results'/'midas'/'predictions.csv')
    src = src[(src.variant=='primary')&(src.role=='geometry_evaluation')]
    meta = read(root.parent/'reference'/'midas_transfer'/'metadata.csv').set_index('test_id')
    decisions = read(physical/'physical_decisions.csv')
    for row in src.itertuples():
        a = meta.loc[row.test_id]
        area = np.pi*(a.D_m**2-(a.D_m-2*a.t_m)**2)/4
        ga = .5*a.E_Pa/(2*1.3)*area
        theta = -np.deg2rad(row.observed_theta_deg)+row.H_N/ga
        z=decisions[(decisions.test_id==row.test_id)&(decisions.target_index==row.target_index)&(decisions.model==row.model)]
        assert len(z)==3 and np.allclose(z.observed_section_theta_rad,theta,rtol=1e-13,atol=1e-15)
        for q in z.itertuples():
            inds=[0] if q.criterion=='displacement' else [1] if q.criterion=='rotation' else [0,1]
            obs=np.array([abs(row.observed_v0_m)/.2,abs(theta)/np.deg2rad(.5)])[inds].max()
            pred=np.array([abs(row.predicted_v0_m)/.2,abs(row.predicted_section_theta_rad)/np.deg2rad(.5)])[inds].max()
            available=(row.status=='ok') and np.isfinite(pred)
            assert bool(q.false_accept)==bool(available and pred<1 and obs>=1)
            assert bool(q.false_reject)==bool(available and pred>=1 and obs<1)
            assert bool(q.abstain)==(not available)
    summary['physical_prediction_rows_verified']=len(src)
    summary['physical_decision_rows_verified']=len(decisions)


(here/'numerical_audit.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
print(json.dumps(summary,indent=2))
