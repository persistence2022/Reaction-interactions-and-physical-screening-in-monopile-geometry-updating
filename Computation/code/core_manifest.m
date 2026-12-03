function [manifest,identity]=core_manifest(codeRoot,C)
files=[dir(fullfile(codeRoot,'core_*.m'));dir(fullfile(codeRoot,'run_core.m'));...
 dir(fullfile(codeRoot,'model','**','*.m'));dir(fullfile(codeRoot,'model','**','*.csv'))];
stage=fileparts(codeRoot);names=string(fullfile({files.folder},{files.name}));[~,ix]=sort(names);files=files(ix);
manifest=struct([]);identity="";
for k=1:numel(files)
 p=fullfile(files(k).folder,files(k).name);fid=fopen(p,'rb');bytes=fread(fid,Inf,'*uint8');fclose(fid);
 h=core_hash(bytes);relative=erase(p,[stage filesep]);
 manifest=[manifest;struct('path',string(relative),'sha256',string(h),'bytes',numel(bytes))];
 identity=identity+string(relative)+h;
 if endsWith(p,'.m')
  [~,fn]=fileparts(p);resolved=which(fn);
  assert(strcmpi(resolved,p),'project:ShadowedDependency','Dependency %s resolves outside the reviewed source tree.',fn);
 end
end
identity=core_hash(unicode2native(char(identity+jsonencode(C)),'UTF-8'));
end
