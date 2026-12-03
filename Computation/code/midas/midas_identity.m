function [key,records]=midas_identity(root)
dirs={fullfile(root,'code','midas'),fullfile(root,'code','model','pisa_model')};paths={};
for j=1:numel(dirs)
 d=dir(fullfile(dirs{j},'*.m'));for k=1:numel(d),paths{end+1}=fullfile(d(k).folder,d(k).name);end
end
for n={'metadata.csv','targets.csv','moment_targets.csv','source_manifest.csv'}
 paths{end+1}=fullfile(root,'reference','midas_transfer',n{1});
end
paths{end+1}=fullfile(root,'code','midas','prepare_midas.py');paths{end+1}=fullfile(root,'code','core_write.m');
paths{end+1}=fullfile(root,'code','core_accepted_evidence.m');
paths{end+1}=fullfile(root,'verification','midas','analysis_protocol.md');paths=sort(paths);
records=struct([]);chunks=strings(numel(paths),1);
for k=1:numel(paths)
 fid=fopen(paths{k},'rb');assert(fid>0);b=fread(fid,Inf,'*uint8');fclose(fid);
 digest=java.security.MessageDigest.getInstance('SHA-256');digest.update(b);h=lower(reshape(dec2hex(typecast(digest.digest(),'uint8'),2).',1,[]));
 rel=erase(paths{k},[root filesep]);records(k).path=strrep(rel,'\','/');records(k).sha256=h;chunks(k)=records(k).path+":"+h;
end
digest=java.security.MessageDigest.getInstance('SHA-256');digest.update(uint8(char(join(chunks,newline))));key=lower(reshape(dec2hex(typecast(digest.digest(),'uint8'),2).',1,[]));
end
