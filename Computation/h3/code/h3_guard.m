function h3_guard(mode)
if nargin<1,mode='formal';end
root=fileparts(fileparts(mfilename('fullpath')));path=fullfile(root,'results',mode,'execution.json');
assert(isfile(path),'Required H3 computation is absent');meta=jsondecode(fileread(path));current=h3_identity();
if ~isfield(meta,'model_key')||~strcmp(current,meta.model_key),core_accepted_evidence(fileparts(root),'h3',current);end
end
