function run_h3_capacity_linprog
here=fileparts(mfilename('fullpath'));root=fileparts(fileparts(here));out=fullfile(root,'h3','results','formal');
diary(fullfile(here,'h3_capacity_linprog.log'));finish=onCleanup(@()diary('off'));
assert(license('test','Optimization_Toolbox'));
nodes=readtable(fullfile(out,'capacity_bound_inputs.csv'),'TextType','string');
bound=readtable(fullfile(out,'capacity_bounds.csv'),'TextType','string');
keys=unique(nodes(:,{'id','elements'}),'rows');rows=struct([]);
options=optimoptions('linprog','Display','none');
for k=1:height(keys)
 s=nodes(nodes.id==keys.id(k)&nodes.elements==keys.elements(k),:);
 target=bound(bound.id==keys.id(k)&bound.elements==keys.elements(k),:);assert(height(target)==1);
 z=s.depth_m;capacity=s.force_capacity_N;H=s.target_force_N(1);rotation=s.rotation_capacity_Nm(1);scale=max(capacity);
 [xmin,lo,exitlo]=linprog(z,[],[],ones(1,numel(z)),H/scale,-capacity/scale,capacity/scale,options);
 [xmax,negativehi,exithi]=linprog(-z,[],[],ones(1,numel(z)),H/scale,-capacity/scale,capacity/scale,options);
 assert(exitlo>0&&exithi>0);
 low=lo*scale-rotation;high=-negativehi*scale+rotation;
 discrepancy=max(abs([low-target.lower_moment_Nm high-target.upper_moment_Nm]))/max(abs([low high]));
 residual=max(abs([sum(xmin)*scale-H sum(xmax)*scale-H]))/max(abs(H),1);
 assert(discrepancy<1e-8&&residual<1e-8);
 rows=[rows;struct('id',keys.id(k),'elements',keys.elements(k),'LP_minimum_Nm',low,'LP_maximum_Nm',high,'relative_bound_discrepancy',discrepancy,'relative_force_residual',residual,'lower_exitflag',exitlo,'upper_exitflag',exithi)];
end
T=struct2table(rows);writetable(T,fullfile(here,'h3_capacity_linprog.csv'));save(fullfile(here,'h3_capacity_linprog.mat'),'T','options');
fprintf('H3_INDEPENDENT_LINPROG_PASSED cases=%d max_relative_discrepancy=%.17g\n',height(T),max(T.relative_bound_discrepancy));
end
