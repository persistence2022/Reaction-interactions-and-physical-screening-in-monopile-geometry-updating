function run_decision_diagnostics(mode)
if nargin==0, mode = "primary"; end
assert(isscalar(string(mode)) && ismember(string(mode),["primary","refine","read_mesh"]));
root = fileparts(fileparts(mfilename('fullpath')));
original = path;
guard = onCleanup(@() path(original));
addpath(fullfile(root,'code'),fullfile(root,'Reaction_Shares'),fullfile(root,'Screening_Contrasts'),fullfile(root,'Order_Sensitivity'));
run_reaction_shares;
run_screening_contrasts;
run_decision_loss;
if string(mode)=="refine", run_order_mesh; end
withMeshes = string(mode)~="primary";
run_order_sensitivity(withMeshes);
if withMeshes, run_peak_recovery; run_rank_stability; check_peak_resolution(mode); end
end

