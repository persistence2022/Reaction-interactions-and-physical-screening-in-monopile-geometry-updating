function run_independent_continuation
here=fileparts(mfilename('fullpath'));root=fileparts(fileparts(here));
addpath(fullfile(root,'code'),fullfile(root,'code','midas'),fullfile(root,'code','model','pisa_model'));
diary(fullfile(here,'independent_continuation_run.log'));finish=onCleanup(@()diary('off'));
F=jsondecode(fileread(fullfile(root,'results','midas','frozen_calibration.json')));
[key,~]=midas_identity(root);
if ~strcmp(key,F.code_input_key),core_accepted_evidence(root,'midas',key);end
fit=F.fits(1);assert(strcmp(fit.variant,'primary'));
meta=readtable(fullfile(root,'reference','midas_transfer','metadata.csv'),'TextType','string');
data=readtable(fullfile(root,'reference','midas_transfer','targets.csv'),'TextType','string');
bm=readtable(fullfile(root,'reference','midas_transfer','moment_targets.csv'),'TextType','string');
records=struct([]);raw=struct([]);index=0;tolerance=1e-6;
for sid=["M4","M8"]
 m=meta(meta.test_id==sid,:);d=data(data.test_id==sid&ismember(data.target_index,[1 5 9]),:);
 cfg=midas_model(m,fit.Gref_Pa,fit.exponent,m.D_m,40);a=pisa_assemble(cfg,m.D_m,m.t_m,m.L_m);
 for j=1:height(d)
  H=d.H_N(j);z=bm(bm.test_id==sid&bm.target_index==d.target_index(j),:);
  baseline=[];
  for ns=[40 80 160]
   loading=struct('H_N',linspace(0,H,ns)','M_Nm',-m.h_m*linspace(0,H,ns)');
   tick=tic;r=solve_pisa(cfg,m.D_m,m.t_m,m.L_m,loading);elapsed=toc(tick);
   v=r.response.head_w_m(end);theta=r.response.head_theta_rad(end);q=r.all_dofs(:,end);
   lv1=midas_sensor(v,theta,H,m.h_m,m.a1_m,a.EI,a.GA);
   lv2=midas_sensor(v,theta,H,m.h_m,m.a2_m,a.EI,a.GA);
   source_rotation=rad2deg(-theta+H/a.GA);
   M=zeros(height(z),1);
   for k=1:height(z)
    if z.z_up_m(k)>=0
     M(k)=H*max(m.h_m-z.z_up_m(k),0);
    else
     depth=-z.z_up_m(k);le=m.L_m/cfg.n_elements;e=min(cfg.n_elements,max(1,floor(depth/le)+1));s=(depth-(e-1)*le)/le;
     assert(depth<=m.L_m+1e-10);[~,~,b]=pisa_shape(s,le);
     idx=[2*e-1,2*e,2*(cfg.n_elements+1)+e,2*e+1,2*e+2];M(k)=a.EI*b*q(idx);
    end
   end
   values={lv1,lv2,v,source_rotation,M};names={"lvdt1_m","lvdt2_m","mudline_displacement_m","source_rotation_deg","moment_profile_Nm"};
   if ns==40,baseline=values;end
   index=index+1;entry_raw=struct('test_id',sid,'target_index',d.target_index(j),'load_steps',ns,'H_N',H,'values',{values},'moment_depths_up_m',z.z_up_m,'max_residual',max(r.response.relative_residual),'runtime_s',elapsed,'dofs',q);
   raw=[raw;entry_raw];
   for k=1:numel(values)
    delta=max(abs(values{k}-baseline{k}));scale=max(max(abs(baseline{k})),1e-12);relative=delta/scale;
    entry=struct('test_id',sid,'target_index',d.target_index(j),'H_N',H,'load_steps',ns,'output',names{k},'max_absolute_difference',delta,'normalising_baseline_magnitude',scale,'relative_difference',relative,'relative_tolerance',tolerance,'passed',relative<=tolerance,'max_equilibrium_residual',max(r.response.relative_residual),'runtime_s',elapsed);
    records=[records;entry];
   end
   fprintf('CONTINUATION_CHECK %s target=%d steps=%d residual=%.17g\n',sid,d.target_index(j),ns,max(r.response.relative_residual));
  end
 end
end
T=struct2table(records);core_write(T,fullfile(here,'independent_continuation.csv'));
save(fullfile(here,'independent_continuation.mat'),'raw','T','F','key','tolerance');
summary=struct('runs',numel(raw),'comparisons',height(T),'all_passed',all(T.passed),'relative_tolerance',tolerance,'max_relative_difference',max(T.relative_difference),'max_equilibrium_residual',max(T.max_equilibrium_residual),'code_input_key',key,'matlab',version,'scope','Fixed primary calibration on M4 and M8 targets 1 5 9 with 40 80 160 source load steps');
fid=fopen(fullfile(here,'independent_continuation.json'),'w');assert(fid>0);fprintf(fid,'%s',jsonencode(summary,PrettyPrint=true));fclose(fid);
assert(summary.all_passed,'Continuation discrepancy exceeded the declared tolerance.');
fprintf('INDEPENDENT_CONTINUATION_PASSED maximum_relative_difference=%.17g\n',summary.max_relative_difference);
end
