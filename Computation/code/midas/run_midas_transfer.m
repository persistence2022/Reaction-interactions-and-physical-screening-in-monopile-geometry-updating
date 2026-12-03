function run_midas_transfer(mode)
if nargin<1,mode='checks';end
here=fileparts(mfilename('fullpath'));root=fileparts(fileparts(here));
addpath(here,fullfile(root,'code'),fullfile(root,'code','model','pisa_model'));
assert(strcmp(which('solve_pisa'),fullfile(root,'code','model','pisa_model','solve_pisa.m')),'Model function shadowed.');
out=fullfile(root,'results','midas');val=fullfile(root,'verification','midas');
diary(fullfile(val,[mode '_run.log']));finish=onCleanup(@()diary('off'));rng(1202,'twister');
meta=readtable(fullfile(root,'reference','midas_transfer','metadata.csv'),'TextType','string');
data=readtable(fullfile(root,'reference','midas_transfer','targets.csv'),'TextType','string');
bm=readtable(fullfile(root,'reference','midas_transfer','moment_targets.csv'),'TextType','string');
[key,identity]=midas_identity(root);cal=meta(meta.test_id=="M4",:);dcal=data(data.test_id=="M4"&data.target_index<=5,:);
exponents=[.5 .35 .65];labels=["primary","lower_exponent","higher_exponent"];
if strcmp(mode,'checks')
 checks=midas_checks(meta);writejson(fullfile(val,'module_checks.json'),checks);
 P=midas_predict(cal,dcal.H_N(1:2),1e8,.5,cal.D_m);assert(all(P.status=="ok"));
 save(fullfile(val,'smoke.mat'),'P');writejson(fullfile(val,'smoke.json'),struct('points',2,'all_converged',true,'max_residual',max(P.residual),'code_key',key));
 fprintf('MIDAS_CHECKS_AND_SMOKE_PASSED\n');
elseif strcmp(mode,'fit')
 assert(height(dcal)==5&&all(dcal.test_id=="M4"));
 fits=struct([]);history=struct([]);
 for variant=1:3
  exponent=exponents(variant);cache=containers.Map('KeyType','char','ValueType','double');grid=linspace(6,9.5,15);loss=zeros(size(grid));
  for j=1:numel(grid),loss(j)=objective(grid(j));end
  [best,i]=min(loss);assert(isfinite(best),'No admissible calibration scale.');
  if i==1||i==numel(grid),opt=grid(i);else,opt=fminbnd(@objective,grid(i-1),grid(i+1),optimset('TolX',.0005,'MaxFunEvals',40,'Display','off'));end
  score=objective(opt);r=struct('variant',char(labels(variant)),'exponent',exponent,'Gref_Pa',10^opt,'loss',score,'grid_boundary',i==1||i==numel(grid),'fit_test','M4','fit_targets',5,'fit_channels',2,'code_input_key',key);
  fits=[fits;r];fprintf('MIDAS_CALIBRATION_FROZEN %s Gref=%.17g objective=%.17g\n',r.variant,r.Gref_Pa,r.loss);
 end
 F=struct('fits',fits,'identity',identity,'code_input_key',key,'calibration_input_scope','M4 first five force targets and both raw LVDTs','matlab',version);
 writejson(fullfile(out,'frozen_calibration.json'),F);save(fullfile(out,'calibration.mat'),'F','history','dcal');core_write(history,fullfile(out,'calibration_search.csv'));core_write(identity,fullfile(val,'input_code_manifest.csv'));
 fprintf('MIDAS_FIT_COMPLETE variants=3\n');
elseif strcmp(mode,'evaluate')
 F=jsondecode(fileread(fullfile(out,'frozen_calibration.json')));if ~strcmp(key,F.code_input_key),core_accepted_evidence(root,'midas',key);end
 allR=table;allB=table;profiles=struct;ids=unique(meta.test_id,'stable');
 for variant=1:numel(F.fits)
  fit=F.fits(variant);vl=string(fit.variant);
  for it=1:numel(ids)
   id=ids(it);m=meta(meta.test_id==id,:);d=data(data.test_id==id,:);z=bm(bm.test_id==id,:);
   for model=["M0","M1"]
    lawD=cal.D_m;if model=="M1",lawD=m.D_m;end
    P=midas_predict(m,d.H_N,fit.Gref_Pa,fit.exponent,lawD);
    T=d;T.variant=repmat(vl,height(d),1);T.model=repmat(model,height(d),1);T.exponent=repmat(fit.exponent,height(d),1);T.Gref_Pa=repmat(fit.Gref_Pa,height(d),1);
    T.predicted_lvdt1_m=P.lvdt1;T.predicted_lvdt2_m=P.lvdt2;T.predicted_v0_m=P.v0;T.predicted_section_theta_rad=P.section_theta_rad;T.predicted_observation_rotation_deg=P.observed_rotation_deg;
    T.residual=P.residual;T.status=P.status;T.failure_message=P.message;T.runtime_s=P.runtime_s;T.load_steps=P.load_steps;
    T.published_domain=P.domain;T.predicted_response_range=P.response_range;T.observed_response_range=abs(T.observed_v0_m)/m.D_m<=.1;
    allR=[allR;T];z.variant=repmat(vl,height(z),1);z.model=repmat(model,height(z),1);z.predicted_M_Nm=nan(height(z),1);z.status=strings(height(z),1);
    for j=1:height(z)
     ind=find(d.target_index==z.target_index(j));z.status(j)=P.status(ind);
     if P.status(ind)=="ok",z.predicted_M_Nm(j)=moment_at(P.states{ind},z.z_up_m(j),z.H_N(j),m.h_m);end
    end
    allB=[allB;z];profiles.(char(vl)).(char(id)).(char(model))=P;
    fprintf('MIDAS_EVALUATION %s %s %s %d/9\n',vl,id,model,sum(P.status=="ok"));
   end
  end
  save(fullfile(out,'evaluation_checkpoint.mat'),'allR','allB','profiles','F','key','-v7');
 end
 core_write(allR,fullfile(out,'predictions.csv'));core_write(allB,fullfile(out,'moment_predictions.csv'));
 save(fullfile(out,'evaluation.mat'),'allR','allB','profiles','F','key','-v7');
 writejson(fullfile(val,'execution_summary.json'),struct('planned_prediction_rows',height(allR),'successful_rows',sum(allR.status=="ok"),'failed_rows',sum(allR.status~="ok"),'moment_rows',height(allB),'code_input_key',key,'matlab',version));
 fprintf('MIDAS_EVALUATION_COMPLETE rows=%d\n',height(allR));
elseif strcmp(mode,'verify')
 F=jsondecode(fileread(fullfile(out,'frozen_calibration.json')));if ~strcmp(key,F.code_input_key),core_accepted_evidence(root,'midas',key);end;fit=F.fits(1);A=table;
 for id=["M4","M8"]
  m=meta(meta.test_id==id,:);d=data(data.test_id==id,:);d=d(ismember(d.target_index,[1 5 9]),:);
  base=midas_predict(m,d.H_N,fit.Gref_Pa,fit.exponent,m.D_m);
  settings=[80 .3 .5;40 .35 .5;40 .3 .6];names=["mesh80","nu035","kappa060"];
  for k=1:3
   P=midas_predict(m,d.H_N,fit.Gref_Pa,fit.exponent,m.D_m,settings(k,1),settings(k,2),settings(k,3));
   T=table(repmat(id,height(d),1),d.target_index,repmat(names(k),height(d),1),d.H_N,base.lvdt1,P.lvdt1,base.lvdt2,P.lvdt2,base.v0,P.v0,base.observed_rotation_deg,P.observed_rotation_deg,P.status,...
    'VariableNames',{'test_id','target_index','check','H_N','baseline_lvdt1','check_lvdt1','baseline_lvdt2','check_lvdt2','baseline_v0','check_v0','baseline_rotation_deg','check_rotation_deg','status'});A=[A;T];
  end
 end
 core_write(A,fullfile(val,'sensitivity.csv'));checks=midas_checks(meta);writejson(fullfile(val,'module_checks.json'),checks);
 L=load(fullfile(out,'evaluation.mat'));T=readtable(fullfile(out,'predictions.csv'),'TextType','string');numeric=varfun(@isnumeric,T,'OutputFormat','uniform');
 assert(isequaln(T{:,numeric},L.allR{:,numeric}),'CSV differs from MAT.');
 writejson(fullfile(val,'final_verification.json'),struct('csv_mat_exact',true,'prediction_rows',height(T),'all_numeric_columns',sum(numeric),'code_input_key',key,'sensitivity_rows',height(A),'checks',checks));
 fprintf('MIDAS_VERIFICATION_COMPLETE\n');
else,error('Use checks fit evaluate or verify');end
 function loss=objective(x)
  ck=sprintf('%.15g',x);if isKey(cache,ck),loss=cache(ck);return,end
  tick=tic;P=midas_predict(cal,dcal.H_N,10^x,exponent,cal.D_m);
  if all(P.status=="ok")
   e1=(P.lvdt1-dcal.lvdt1_m)/max(abs(dcal.lvdt1_m));e2=(P.lvdt2-dcal.lvdt2_m)/max(abs(dcal.lvdt2_m));loss=mean([e1;e2].^2);
  else,loss=Inf;end
  r=struct('variant',char(labels(variant)),'exponent',exponent,'log10_Gref',x,'Gref_Pa',10^x,'loss',loss,'successful_points',sum(P.status=="ok"),'runtime_s',toc(tick));history=[history;r];cache(ck)=loss;
  fprintf('MIDAS_FIT %s logG=%.8g loss=%.8g\n',r.variant,x,loss);
 end
end
function M=moment_at(s,zup,H,h)
if zup>=0,M=H*max(h-zup,0);return,end
z=-zup;le=s.L/s.ne;e=min(s.ne,max(1,floor(z/le)+1));ss=(z-(e-1)*le)/le;
assert(z<=s.L+1e-10);[~,~,b]=pisa_shape(ss,le);idx=[2*e-1,2*e,2*(s.ne+1)+e,2*e+1,2*e+2];M=s.EI*b*s.q(idx);
end
function writejson(path,obj)
fid=fopen(path,'w');assert(fid>0);fprintf(fid,'%s',jsonencode(obj,PrettyPrint=true));fclose(fid);
end
