function core_accepted_evidence(root,domain,currentKey)
path=fullfile(root,'verification','accepted_input_bindings.json');
assert(isfile(path),'project:EvidenceIdentityMissing','A changed dependency requires a new computation or a verified equivalence binding.');
binding=jsondecode(fileread(path));
assert(isfield(binding.domains,domain),'project:EvidenceDomainMissing','The requested analysis has no verified equivalence binding.');
B=binding.domains.(domain);
assert(strcmp(B.current_key,currentKey)&&B.scientific_equivalence_passed,'project:EvidenceIdentityChanged','Scientific dependencies do not match the verified equivalence binding.');
for k=1:numel(B.files)
 p=fullfile(root,B.files(k).path);fid=fopen(p,'rb');assert(fid>0,'An accepted evidence file is missing.');
 bytes=fread(fid,Inf,'*uint8');fclose(fid);
 assert(strcmp(core_hash(bytes),B.files(k).sha256),'project:AcceptedEvidenceChanged','An accepted evidence file changed after equivalence verification.');
end
end
