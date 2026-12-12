function external_guard(stage,analysisFolder)
path=fullfile(stage,'verification','external',analysisFolder,'input_identity.json');
assert(isfile(path),'project:ExternalIdentityMissing','Missing calibration identity. Prepare the laser targets and fit the T7 scale first.');
baseline=jsondecode(fileread(path));actual=external_identity(stage,analysisFolder);
if ~strcmp(baseline.identity.sha256,actual.sha256),core_accepted_evidence(stage,'external',actual.sha256);end
end
