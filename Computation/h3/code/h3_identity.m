function [key,records]=h3_identity()
root=fileparts(fileparts(mfilename('fullpath')));closure=fileparts(root);
names={'h3/code/run_h3.m','h3/code/h3_identity.m','h3/Protocol.md','code/core_config.m','code/core_correct.m','code/core_outputs.m','code/core_write.m','code/core_accepted_evidence.m','code/model/code/design_config.m','code/model/soil_profiles/offshore_profiles_0p05m.csv'};
for n={'pisa_assemble','pisa_beam_curvature','pisa_config','pisa_conic','pisa_dunkirk_soil','pisa_parameters','pisa_reactions','pisa_residual','pisa_shape','pisa_soil_at','solve_pisa'}
 names{end+1}=['code/model/pisa_model/' n{1} '.m'];
end
names=sort(names);records=struct([]);chunks=strings(numel(names),1);
for k=1:numel(names)
 path=fullfile(closure,names{k});fid=fopen(path,'rb');assert(fid>0,'Missing H3 scientific dependency');b=fread(fid,Inf,'*uint8');fclose(fid);
 h=sha(b);records=[records;struct('path',string(names{k}),'sha256',string(h))];chunks(k)=string(names{k})+"="+h;
end
key=sha(uint8(char(join(chunks,newline))));
end
function h=sha(b)
md=java.security.MessageDigest.getInstance('SHA-256');md.update(b);h=lower(reshape(dec2hex(typecast(md.digest(),'uint8'),2).',1,[]));
end
