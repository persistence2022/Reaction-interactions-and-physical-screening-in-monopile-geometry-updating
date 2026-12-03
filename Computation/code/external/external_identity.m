function identity=external_identity(stage,analysisFolder)
code=fullfile(stage,'code');out=fullfile(stage,'results','external',analysisFolder);
names={fullfile(out,'frozen_calibration.json'),fullfile(out,'evaluation_targets.csv'),...
 fullfile(stage,'reference','Li_test_metadata.csv'),fullfile(stage,'verification','reference','Li_sensor_geometry.csv'),...
 fullfile(code,'core_write.m'),fullfile(code,'core_hash.m'),fullfile(code,'core_accepted_evidence.m')};
functions={'run_external_laser','external_predict','external_model','external_laser_value','export_external_precision','external_identity','external_guard'};
for k=1:numel(functions),names{end+1}=fullfile(code,'external',[functions{k} '.m']);end
f=dir(fullfile(code,'model','pisa_model','*.m'));for k=1:numel(f),names{end+1}=fullfile(f(k).folder,f(k).name);end
f=dir(fullfile(stage,'reference','Li2022_SI','*_observations.csv'));for k=1:numel(f),names{end+1}=fullfile(f(k).folder,f(k).name);end
names=sort(string(names));items=struct([]);combined="";
for k=1:numel(names)
 path=names(k);assert(isfile(path));fid=fopen(path,'rb');bytes=fread(fid,Inf,'*uint8');fclose(fid);
 relative=erase(path,string(stage)+filesep);relative=replace(relative,string(['results' filesep 'external' filesep analysisFolder]),string(['results' filesep 'external' filesep '<active>']));
 hash=core_hash(bytes);items=[items;struct('path',relative,'sha256',string(hash))];combined=combined+relative+hash;
end
identity=struct('items',items,'sha256',core_hash(unicode2native(char(combined),'UTF-8')));
end
