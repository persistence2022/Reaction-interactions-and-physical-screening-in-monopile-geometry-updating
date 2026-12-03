function project_mechanism_guard(stage,mode)
[ok,location]=fileattrib(stage);assert(ok,'project:MissingStage','The analysis directory is missing.');stage=location.Name;
val=fullfile(stage,'verification','mechanism',mode);config=fullfile(val,'run_configuration.json');
if ~isfile(config),return,end
code=fullfile(stage,'code');folder=fullfile(code,'mechanism');
files=[dir(fullfile(folder,'*.m'));dir(fullfile(code,'model','**','*.m'));dir(fullfile(code,'model','**','*.csv'))];
names=string(fullfile({files.folder},{files.name}));
extra={fullfile(code,'core_config.m'),fullfile(code,'core_outputs.m'),fullfile(code,'core_hash.m'),fullfile(code,'core_write.m'),...
 fullfile(stage,'results','core','formal','factorial_results.csv'),fullfile(stage,'results','core','formal','design_matrix.csv'),...
 fullfile(stage,'verification','mechanism','analysis_protocol.md'),fullfile(code,'core_accepted_evidence.m')};
names=sort(unique([names(:);string(extra(:))]));identity="";
for k=1:numel(names)
 p=char(names(k));fid=fopen(p,'rb');assert(fid>0,'project:MissingMechanismDependency','A reviewed dependency is missing.');raw=fread(fid,Inf,'*uint8');fclose(fid);
 relative=string(erase(p,[stage filesep]));identity=identity+relative+string(core_hash(raw));
 if endsWith(p,'.m')
  [~,fn]=fileparts(p);assert(strcmpi(which(fn),p),'project:MechanismShadow','A mechanism dependency resolves outside its reviewed source tree.');
 end
end
actual=core_hash(unicode2native(char(identity+jsonencode(core_config('formal'))+mode),'UTF-8'));
prior=jsondecode(fileread(config));
if ~strcmp(prior.cache_key,actual),core_accepted_evidence(stage,['mechanism_' mode],actual);end
end
