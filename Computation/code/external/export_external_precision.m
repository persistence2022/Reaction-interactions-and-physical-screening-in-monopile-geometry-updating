function export_external_precision(stage,analysisFolder)
addpath(fullfile(stage,'code'));
if nargin<2,analysisFolder='laser';end
out=fullfile(stage,'results','external',analysisFolder);val=fullfile(stage,'verification','external',analysisFolder);
X=load(fullfile(out,'external_evaluation.mat'));
assert(ismember('response_in_pisa_domain',X.allR.Properties.VariableNames),'The saved evaluator must define the response-domain flag.');
core_write(table2struct(X.allR),fullfile(out,'external_predictions.csv'));
core_write(table2struct(X.allS),fullfile(out,'external_test_summary.csv'));
core_write(table2struct(X.allSensors),fullfile(out,'sensor_predictions.csv'));
core_write(table2struct(X.A),fullfile(val,'development_sensitivity.csv'));
Y=readtable(fullfile(out,'external_predictions.csv'),'TextType','string');
assert(isequaln(Y.H_N,X.allR.H_N));assert(isequaln(Y.predicted_laser1_m,X.allR.predicted_laser1_m));
assert(isequaln(Y.observed_laser1_m,X.allR.observed_laser1_m));
fprintf('EXTERNAL_FULL_PRECISION_EXPORT rows=%d roundtrip_exact=1\n',height(Y));
end
