import csv, json, math, statistics
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
R=ROOT/'results/core/formal'; V=ROOT/'verification/core/formal'
def rows(p):
    return list(csv.DictReader(p.open(encoding='utf-8-sig'))) if p.exists() else []
def write(name,data):
    if not data:return
    with (R/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
def quantile(vals,p):
    a=sorted(vals)
    if not a:return None
    pos=(len(a)-1)*p;i=int(pos)
    return a[i]+(a[min(i+1,len(a)-1)]-a[i])*(pos-i)
P=rows(R/'prediction_results.csv');C=rows(R/'cost_results.csv');N=rows(V/'numerical_checks.csv');F=rows(R/'factorial_results.csv');S=rows(R/'step_scaling.csv');D=rows(R/'mechanism_diagnostics.csv')
summary=[]
for role in ['all','development','numerical_check','heldout_geometry']:
 for domain in ['all','within_response_domain']:
  for quantity in ['displacement','rotation','fixed_moment','max_moment']:
   for method in ['T1','FRC1','FRC2']:
    subset=[r for r in P if (role=='all' or r['role']==role) and r['quantity']==quantity and r['method']==method and (domain=='all' or r['response_domain']=='1')]
    vals=[float(r['output_scaled_error']) for r in subset if math.isfinite(float(r['output_scaled_error']))]
    planned=108 if role=='all' else 36
    summary.append(dict(role=role,domain=domain,quantity=quantity,method=method,planned_paths=planned,available_reference_paths=len(subset),finite_predictions=len(vals),method_failures=len(subset)-len(vals),median_error=quantile(vals,.5),p90_error=quantile(vals,.9),max_error=max(vals,default=None),pass_1pct_count=sum(float(r['pass_1pct'])==1 for r in subset),pass_5pct_count=sum(float(r['pass_5pct'])==1 for r in subset),pass_1pct_of_reference=sum(float(r['pass_1pct'])==1 for r in subset)/len(subset) if subset else None,pass_1pct_of_planned=sum(float(r['pass_1pct'])==1 for r in subset)/planned))
write('prediction_summary.csv',summary)
orders=[]
groups={}
for r in S:groups.setdefault((r['path_id'],r['quantity']),{})[round(float(r['soil_step']),4)]=r
for (path,q),group in groups.items():
 for small,big in [(.025,.05),(.05,.1)]:
  a=float(group[small]['absolute_remainder']);b=float(group[big]['absolute_remainder'])
  orders.append(dict(path_id=path,quantity=q,role=group[small]['role'],soil_id=group[small]['soil_id'],load_fraction=group[small]['load_fraction'],small_step=small,big_step=big,small_remainder=a,big_remainder=b,observed_order=math.log(b/a,2) if a>0 and b>0 else None))
write('step_orders.csv',orders)
factor=[]
for r in F:
    d=float(r['Q11'])-float(r['Q00']);scale=max(abs(float(r['Q11'])),1e-30)
    factor.append({**{k:r[k] for k in ['path_id','soil_id','geometry_id','role','load_fraction','diameter_step','quantity']},'p_fraction':float(r['p_main'])/d if d else None,'other_fraction':float(r['other_main'])/d if d else None,'interaction_fraction':float(r['interaction'])/d if d else None,'interaction_output_scaled':abs(float(r['interaction']))/scale})
write('factorial_fractions.csv',factor)
valid_paths={r['path_id'] for r in P if r['parameter_domain']=='1' and r['response_domain']=='1'}
stats={'actual_software':'MATLAB 24.2.0.2712019 (R2024b)', 'planned_paths':108,'successful_paths':len(C),'path_solve_failures':len(rows(R/'failures.csv')),'path_states':len(rows(R/'path_states.csv'))//4,'all_parameter_domain':all(r['parameter_domain']=='1' for r in P),'response_domain_paths':len(valid_paths),'method_failure_rows':sum(r['method_status']!='finite' for r in P),'module_checks_passed':all(r['passed']=='1' for r in rows(V/'module_checks.csv')),'solved_fd_max_relative_error':max(float(r['value']) for r in N if r['check']=='adjoint_solved_fd'),'mesh_max_by_quantity':{q:max(float(r['value']) for r in N if r['check'].startswith('mesh') and r['quantity']==q) for q in ['displacement','rotation','fixed_moment','max_moment']},'warm_converged':sum(r['warm_converged']=='1' for r in C),'warm_max_relative_output_difference':max(float(r['warm_max_output_error']) for r in C),'warm_linear_solves_range':[min(int(r['warm_linear_solves']) for r in C),max(int(r['warm_linear_solves']) for r in C)],'warm_linear_solves_median':statistics.median(int(r['warm_linear_solves']) for r in C),'maximum_path_residual':max(float(r['relative_residual']) for r in rows(R/'path_states.csv')),'formal_compute_wall_s_sum':sum(float(r['wall_s']) for r in C),'cache_reused_paths':sum(r['cache_reused']=='1' for r in C),'independent_physical_observations':0,'h2_physical_verification':'Not supplied by this core branch','h3_recalibration_benefit':'Not evaluated by this core branch'}
stats['path_work_time_sum_s']=stats.pop('formal_compute_wall_s_sum')
stats['path_work_time_scope']='Path calculations and checkpoint saving, excludes repeated CSV exports and nominal reference solves'
timing=V/'execution_timestamps.json'
if timing.exists():stats['formal_diary_window']=json.loads(timing.read_text(encoding='utf-8-sig'))
(R/'core_metrics.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(stats,ensure_ascii=True,indent=2))
