function run_project(mode)
if nargin<1,mode='verify';end
code=fileparts(mfilename('fullpath'));stage=fileparts(code);addpath(code,fullfile(code,'model','pisa_model'),fullfile(code,'model','code'));
switch string(mode)
 case {"checks","smoke","formal"}
  C=core_config(char(mode));actual=pisa_config('cowden');
  assert(C.residual_tolerance==actual.relative_tolerance,'project:ProtocolSolverMismatch','Protocol and actual solver tolerances disagree. Use consistent solver settings.');
  assert(C.primary_predictor_output_error==.01&&isequal(C.path_nodes,[0 .25 .5 .75 1]),'project:ProtocolRuleMismatch','The specified design requires the 1 percent rule and the five-node Simpson grid.');
  run_core(char(mode));
 case "plot"
  run_project('verify');
  addpath(fullfile(stage,'plotting'));plot_core(stage);plot_mechanism_extensions(stage);
  plot_external_evidence(stage);plot_calibration_sensitivity(stage);
  if exist('plot_four_channel_mechanism','file'),plot_four_channel_mechanism(stage);end
  plot_midas_transfer(stage);
  addpath(fullfile(stage,'h3','code'));plot_h3;plot_h3_physical;
 case "derive"
  addpath(fullfile(stage,'plotting'));extract_mechanism_profiles(stage);extract_reaction_branches(stage);
 case {"external","external_fit"}
  addpath(fullfile(code,'external'));
  if mode=="external_fit",run_external_laser('fit','laser');else,run_external_laser('evaluate','laser');end
 case {"mechanism","mechanism_checks","mechanism_smoke"}
  addpath(fullfile(code,'mechanism'));submode='formal';
  if mode=="mechanism_checks",submode='checks';elseif mode=="mechanism_smoke",submode='smoke';end
  project_mechanism_guard(stage,submode);run_channel_factorial(submode);
 case {"midas_checks","midas_fit","midas_evaluate","midas_verify"}
  addpath(fullfile(code,'midas'));run_midas_transfer(char(extractAfter(string(mode),'midas_')));
 case {"h3_smoke","h3_formal"}
  addpath(fullfile(stage,'h3','code'));run_h3(char(extractAfter(string(mode),'h3_')));
  if string(mode)=="h3_formal",plan_h3_queries;evaluate_h3;end
 case "h3_verify"
  addpath(fullfile(stage,'h3','code'));run_h3('mesh80');run_h3('mesh80_tol1e8');capacity_h3;physical_screening_h3;
 case "verify"
  addpath(fullfile(code,'midas'),fullfile(code,'mechanism'),fullfile(code,'external'),fullfile(stage,'h3','code'));
  [~,coreKey]=core_manifest(code,core_config('formal'));
  coreExecution=jsondecode(fileread(fullfile(stage,'verification','core','formal','run_configuration.json')));
  if ~strcmp(coreKey,coreExecution.cache_key),core_accepted_evidence(stage,'core_formal',coreKey);end
  [key,~]=midas_identity(stage);F=jsondecode(fileread(fullfile(stage,'results','midas','frozen_calibration.json')));
  if ~strcmp(key,F.code_input_key),core_accepted_evidence(stage,'midas',key);end
  h3_guard();project_mechanism_guard(stage,'formal');external_guard(stage,'laser');
  midas_checks(readtable(fullfile(stage,'reference','midas_transfer','metadata.csv'),'TextType','string'));
  fprintf('RESEARCH_BASELINE_IDENTITIES_AND_MODULE_CHECKS_PASSED\n');
 otherwise
  error('project:UnknownMode','See code/README.md for core, mechanism, MIDAS, H3 and verification modes.');
end
end
