function report=midas_checks(meta)
cal=meta(meta.test_id=="M4",:);cfg=midas_model(cal,1e8,.5,cal.D_m,40);a=pisa_assemble(cfg,cal.D_m,cal.t_m,cal.L_m);
v=.02;theta=-.01;H=1e6;h=cal.h_m;
u0=midas_sensor(v,theta,H,h,0,a.EI,a.GA);uh=midas_sensor(v,theta,H,h,h,a.EI,a.GA);
u1=midas_sensor(v,theta,H,h,cal.a1_m,a.EI,a.GA);u2=midas_sensor(v,theta,H,h,cal.a2_m,a.EI,a.GA);
th=(u1-u2)/(cal.a1_m-cal.a2_m)-H/(6*a.EI)*(3*h*(cal.a1_m+cal.a2_m)-(cal.a1_m^2+cal.a1_m*cal.a2_m+cal.a2_m^2));
vr=u1-th*cal.a1_m-H/a.EI*(h*cal.a1_m^2/2-cal.a1_m^3/6);
errors=[abs(u0-v),abs(uh-(v-theta*h+H*h^3/(3*a.EI)+H*h/a.GA)),abs(vr-v),abs(th-(-theta+H/a.GA))];
assert(max(errors)<1e-12);
g=cal.g_level;um=midas_sensor(v/g,theta,H/g^2,h/g,cal.a1_m/g,a.EI/g^4,a.GA/g^2);
err=abs(g*um-u1);assert(err<1e-12);
report=struct('ground_map_error',errors(1),'load_height_error',errors(2),'mudline_reconstruction_error',errors(3),'rotation_operator_error',errors(4),'centrifuge_mapping_error',err,'passed',true);
end
