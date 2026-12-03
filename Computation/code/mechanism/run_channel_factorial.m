function run_channel_factorial(mode)
if nargin<1,mode='formal';end
thisDir=fileparts(mfilename('fullpath'));codeRoot=fileparts(thisDir);stageRoot=fileparts(codeRoot);
addpath(codeRoot,thisDir,fullfile(codeRoot,'model','code'),fullfile(codeRoot,'model','pisa_model'));
out=fullfile(stageRoot,'results','mechanism',mode);val=fullfile(stageRoot,'verification','mechanism',mode);
if ~isfolder(out),mkdir(out);end;if ~isfolder(val),mkdir(val);end
diary(fullfile(val,'matlab_run.log'));finishDiary=onCleanup(@()diary('off'));
fprintf('CHANNEL_FACTORIAL_START %s %s\n',mode,version);
check=check_channel_contrasts();save(fullfile(val,'analytic_checks.mat'),'check');
writejson(fullfile(val,'analytic_checks.json'),check);
if strcmp(mode,'checks'),fprintf('CHANNEL_CHECKS_PASSED\n');return,end
C=core_config('formal');rng(C.seed,'twister');
factorPath=fullfile(stageRoot,'results','core','formal','factorial_results.csv');
designPath=fullfile(stageRoot,'results','core','formal','design_matrix.csv');
old=readtable(factorPath,'TextType','string');design=readtable(designPath,'TextType','string');
contexts=old(old.quantity=="displacement",:);
if strcmp(mode,'smoke')
 contexts=contexts(contexts.geometry_id==3&contexts.load_fraction==1,:);
 contexts=contexts([1 2 3 4],:);
elseif ~strcmp(mode,'formal'),error('Unknown mode');end
files=[dir(fullfile(thisDir,'*.m'));dir(fullfile(codeRoot,'model','**','*.m'));dir(fullfile(codeRoot,'model','**','*.csv'))];
extras={fullfile(codeRoot,'core_config.m'),fullfile(codeRoot,'core_outputs.m'),fullfile(codeRoot,'core_hash.m'),fullfile(codeRoot,'core_write.m'),factorPath,designPath,fullfile(stageRoot,'verification','mechanism','analysis_protocol.md'),fullfile(codeRoot,'core_accepted_evidence.m')};
names=strings(0,1);
for k=1:numel(files),names(end+1)=string(fullfile(files(k).folder,files(k).name));end
names=[names(:);string(extras(:))];names=sort(unique(names));manifest=struct([]);identity="";
for k=1:numel(names)
 p=char(names(k));fid=fopen(p,'rb');raw=fread(fid,Inf,'*uint8');fclose(fid);h=core_hash(raw);relative=string(erase(p,[stageRoot filesep]));
 manifest=[manifest;struct('path',relative,'sha256',string(h),'bytes',numel(raw))];identity=identity+relative+string(h);
end
key=core_hash(unicode2native(char(identity+jsonencode(C)+mode),'UTF-8'));
core_write(manifest,fullfile(val,'input_code_manifest.csv'));
writejson(fullfile(val,'run_configuration.json'),struct('mode',mode,'version',version,'release',version('-release'),...
 'cache_key',key,'configuration',C,'contexts',height(contexts),'planned_vertices',16*height(contexts),...
 'classification','exploratory numerical mechanism extension','started',char(datetime('now'))));
cache=fullfile(out,'cache',key);if ~isfolder(cache),mkdir(cache);end
vertices=struct([]);effects=struct([]);allocation=struct([]);summaries=struct([]);comparisons=struct([]);failures=struct([]);
quantities=["displacement","rotation","fixed_moment","max_moment"];units=["m","rad","N m","N m"];channels=["p","m","Hb","Mb"];
startAll=tic;
for i=1:height(contexts)
 r=contexts(i,:);id=char(r.path_id);d=design(design.soil_id==r.soil_id&design.geometry_id==r.geometry_id,:);
 [base,~]=design_config(r.soil_case);base.n_elements=C.n_elements;
 g=[d.D0_m,d.wall_m,d.L_m,d.h_m];D=r.D_actual_m;D0=r.D0_m;
 loading=struct('H_N',linspace(0,r.H_N,C.load_steps)','M_Nm',-r.h_m*linspace(0,r.H_N,C.load_steps)');
 Q=nan(16,4);allOK=true;
 for mask=0:15
  stateFile=fullfile(cache,sprintf('%s_mask%02d.mat',id,mask));reused=isfile(stateFile);work=tic;
  try
   if reused
    loaded=load(stateFile,'state');state=loaded.state;assert(strcmp(state.cache_key,key)&&state.mask==mask&&strcmp(state.path_id,id));
   else
    cfg=base;cfg.soil_diameter_m=D;cfg.channel_diameters_m=D0+double(bitget(mask,1:4))*(D-D0);
    cfg.allow_extrapolation=false;sol=solve_pisa(cfg,D,g(2),g(3),loading);a=pisa_assemble(cfg,D,g(2),g(3));
    [response,~,peak]=core_outputs(a,sol.all_dofs(:,end),C);
    state=struct('cache_key',key,'path_id',id,'mask',mask,'channel_diameters_m',cfg.channel_diameters_m,...
      'response',response,'peak_depth_m',peak,'q',sol.all_dofs(:,end),'runtime_s',sol.runtime_seconds,...
      'relative_residual',max(sol.response.relative_residual),'parameter_domain',sol.domain.all_in_domain);
    save(stateFile,'state','-v7');
   end
   Q(mask+1,:)=state.response';
   for j=1:4
    row=common(r,quantities(j),units(j));row.mask=mask;row.update_p=bitget(mask,1);row.update_m=bitget(mask,2);row.update_Hb=bitget(mask,3);row.update_Mb=bitget(mask,4);
    row.response=Q(mask+1,j);row.relative_residual=state.relative_residual;row.parameter_domain=state.parameter_domain;
    row.response_range=abs(state.response(1))/D<=.1;row.runtime_s=state.runtime_s;row.cache_reused=reused;vertices=[vertices;row];
   end
  catch ex
   allOK=false;failures=[failures;struct('path_id',string(id),'mask',mask,'message',string(ex.message))];
   fprintf('CHANNEL_FAILED %s %d %s\n',id,mask,ex.message);
  end
 end
 if ~allOK,continue,end
 [contrast,phi,order]=channel_contrasts(Q);
 dimensionScale=[D,1,abs(r.H_N*r.h_m),abs(r.H_N*r.h_m)];
 for j=1:4
  scale=max(abs(Q(end,j)),dimensionScale(j));
  delta=Q(end,j)-Q(1,j);gapScale=max(abs(delta),1e-8*scale);
  for mask=1:15
   row=common(r,quantities(j),units(j));row.mask=mask;row.interaction_order=order(mask+1);row.contrast=contrast(mask+1,j);
   row.signed_gap_scaled=contrast(mask+1,j)/gapScale;effects=[effects;row];
  end
  for factor=1:4
   row=common(r,quantities(j),units(j));row.channel=channels(factor);row.allocation=phi(factor,j);row.signed_gap_scaled=phi(factor,j)/gapScale;allocation=[allocation;row];
  end
  row=common(r,quantities(j),units(j));row.total_update=delta;row.gap_scale=gapScale;row.small_gap=abs(delta)<1e-8*scale;
  row.first_order=sum(contrast(order==1,j));row.second_order=sum(contrast(order==2,j));row.third_order=sum(contrast(order==3,j));row.fourth_order=sum(contrast(order==4,j));
  row.absolute_higher_order=sum(abs(contrast(order>=2,j)));row.absolute_all_contrasts=sum(abs(contrast(2:end,j)));
  row.cancellation_index=1-abs(delta)/max(row.absolute_all_contrasts,realmin);
  row.contrast_closure=abs(sum(contrast(2:end,j))-delta)/max(abs(delta),scale*1e-12);
  row.allocation_closure=abs(sum(phi(:,j))-delta)/max(abs(delta),scale*1e-12);
  summaries=[summaries;row];
  prior=old(old.path_id==r.path_id&old.quantity==quantities(j),:);assert(height(prior)==1);
  expected=[prior.Q00,prior.Q10,prior.Q01,prior.Q11];actual=Q([1 2 15 16],j)';
  row=common(r,quantities(j),units(j));row.maximum_corner_absolute_difference=max(abs(actual-expected));
  row.maximum_corner_relative_difference=max(abs(actual-expected)./max(abs(expected),scale*1e-8));comparisons=[comparisons;row];
 end
 fprintf('CHANNEL_CONTEXT_COMPLETED %s 16 vertices\n',id);
end
core_write(vertices,fullfile(out,'vertex_responses.csv'));core_write(effects,fullfile(out,'interaction_contrasts.csv'));
core_write(allocation,fullfile(out,'channel_allocation.csv'));core_write(summaries,fullfile(out,'context_summary.csv'));
core_write(comparisons,fullfile(val,'existing_corner_comparison.csv'));
if ~isempty(failures),core_write(failures,fullfile(out,'failures.csv'));end
save(fullfile(out,'all_results.mat'),'vertices','effects','allocation','summaries','comparisons','failures','check','C','key','-v7');
report=struct('contexts_planned',height(contexts),'contexts_complete',numel(summaries)/4,'vertices_complete',numel(vertices)/4,...
 'failed_vertices',numel(failures),'maximum_corner_relative_difference',max([comparisons.maximum_corner_relative_difference]),...
 'maximum_contrast_closure',max([summaries.contrast_closure]),'maximum_allocation_closure',max([summaries.allocation_closure]),...
 'maximum_equilibrium_residual',max([vertices.relative_residual]),'elapsed_s',toc(startAll));
writejson(fullfile(val,'verification_summary.json'),report);
assert(isempty(failures),'Incomplete channel contexts remain visible and require diagnosis.');
assert(report.maximum_corner_relative_difference<1e-6&&report.maximum_contrast_closure<1e-8&&report.maximum_allocation_closure<1e-8);
fprintf('CHANNEL_%s_COMPLETED contexts=%d vertices=%d\n',upper(mode),report.contexts_complete,report.vertices_complete);
end
function row=common(r,quantity,unit)
row=struct('path_id',r.path_id,'soil_id',r.soil_id,'soil_case',r.soil_case,'geometry_id',r.geometry_id,...
 'load_fraction',r.load_fraction,'diameter_step',r.diameter_step,'quantity',quantity,'unit',unit,...
 'D0_m',r.D0_m,'D_actual_m',r.D_actual_m,'L_m',r.L_m,'h_m',r.h_m,'H_N',r.H_N);
end
function writejson(path,value)
fid=fopen(path,'w');cleanup=onCleanup(@()fclose(fid));fprintf(fid,'%s',jsonencode(value,PrettyPrint=true));
end
