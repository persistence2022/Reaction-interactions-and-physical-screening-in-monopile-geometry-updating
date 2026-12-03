function report=check_channel_contrasts()
coeff=(1:16)'.^2/137;coeff(1)=2;coeff(3:2:end)=-coeff(3:2:end);
Q=zeros(16,1);
for mask=0:15
 for subset=0:mask
  if bitand(subset,mask)==subset,Q(mask+1)=Q(mask+1)+coeff(subset+1);end
 end
end
[effects,allocation]=channel_contrasts(Q);
permutations=perms(1:4);marginal=zeros(4,1);
for k=1:size(permutations,1)
 mask=0;
 for j=1:4
  factor=permutations(k,j);next=bitset(mask,factor);
  marginal(factor)=marginal(factor)+Q(next+1)-Q(mask+1);mask=next;
 end
end
marginal=marginal/24;
report=struct('analytic_transform_error',max(abs(effects-coeff)),...
 'permutation_allocation_error',max(abs(allocation-marginal)),...
 'efficiency_error',abs(sum(allocation)-(Q(end)-Q(1))),'tolerance',1e-12);
assert(max([report.analytic_transform_error,report.permutation_allocation_error,report.efficiency_error])<report.tolerance);
end
