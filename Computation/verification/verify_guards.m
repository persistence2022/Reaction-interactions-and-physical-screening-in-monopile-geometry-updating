function verify_guards(fixture)
here=fileparts(mfilename('fullpath'));root=fileparts(here);
if nargin<1,fixture=fullfile(here,'guard_fixture');end
assert(~isfolder(fixture),'Choose a new directory for the isolated verification copy.');
mkdir(fixture);savedPath=path;restorePath=onCleanup(@()path(savedPath));
folders={'code','reference','results',fullfile('h3','code'),fullfile('h3','results')};
for k=1:numel(folders)
 target=fullfile(fixture,folders{k});parent=fileparts(target);if ~isfolder(parent),mkdir(parent);end
 assert(copyfile(fullfile(root,folders{k}),target));
end
assert(copyfile(fullfile(root,'h3','Protocol.md'),fullfile(fixture,'h3','Protocol.md')));
for name={'core','mechanism','external','midas','reference'}
 target=fullfile(fixture,'verification',name{1});parent=fileparts(target);if ~isfolder(parent),mkdir(parent);end
 assert(copyfile(fullfile(here,name{1}),target));
end
assert(copyfile(fullfile(here,'accepted_input_bindings.json'),fullfile(fixture,'verification','accepted_input_bindings.json')));
addpath(fullfile(fixture,'code'));run_project;
resultPass=reject(fullfile(fixture,'results','core','formal','prediction_results.csv'),'project:AcceptedEvidenceChanged');
codePass=reject(fullfile(fixture,'code','core_config.m'),'project:EvidenceIdentityChanged');
run_project;
record=struct('matlab',version,'computer',computer,'relocated_default_entry_passed',true,...
 'result_mutation_rejected',resultPass,'code_mutation_rejected',codePass,'restored_copy_passed',true,...
 'primary_source_and_evidence_mutated',false,'verification_source_sha256',filehash([mfilename('fullpath') '.m']));
fid=fopen(fullfile(here,'guard_checks.json'),'w');fprintf(fid,'%s',jsonencode(record,PrettyPrint=true));fclose(fid);
fprintf('PORTABLE_ACCEPTANCE_POSITIVE_AND_NEGATIVE_CHECKS_PASSED\n');
end
function passed=reject(file,expected)
fid=fopen(file,'rb');bytes=fread(fid,Inf,'*uint8');fclose(fid);finish=onCleanup(@()restore(file,bytes));
fid=fopen(file,'ab');fwrite(fid,uint8(10));fclose(fid);passed=false;
try,run_project;catch ex,passed=strcmp(ex.identifier,expected);assert(passed,'Unexpected guard rejection');end
assert(passed,'Mutation was not rejected');
end
function restore(file,bytes)
fid=fopen(file,'wb');fwrite(fid,bytes,'uint8');fclose(fid);
end
function value=filehash(file)
fid=fopen(file,'rb');b=fread(fid,Inf,'*uint8');fclose(fid);
md=java.security.MessageDigest.getInstance('SHA-256');md.update(b);value=lower(reshape(dec2hex(typecast(md.digest(),'uint8'),2).',1,[]));
end
