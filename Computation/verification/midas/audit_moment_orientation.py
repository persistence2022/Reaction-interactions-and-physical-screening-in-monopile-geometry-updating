from pathlib import Path
import csv
import hashlib
import io
import json
import numpy as np
import pandas as pd

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
SRC=ROOT/'reference/midas_source'
OUT=ROOT/'results/midas'


def main():
    audit=[]
    for path in sorted(SRC.glob('*.csv')):
        lines=path.read_text(encoding='utf-8-sig').splitlines()
        a=next(i for i,line in enumerate(lines) if line=='# Test Metadata')
        b=next(i for i,line in enumerate(lines) if line.startswith('# Monotonic Loading Results'))
        c=next(i for i,line in enumerate(lines) if line.startswith('# Bending Moment by Depth'))
        meta=dict(csv.reader(line for line in lines[a+2:b] if line))
        ts=pd.read_csv(io.StringIO('\n'.join(lines[b+1:c])))
        bm=pd.read_csv(io.StringIO('\n'.join(lines[c+1:])))
        h=float(meta['Loading Eccentricity [m]'])
        above=bm[(bm['Depth [m]']>=0)&(bm['Depth [m]']<h)]
        assert len(above)>0
        force=ts['LoadCell [kN]'].to_numpy()
        expected=(h-above['Depth [m]'].to_numpy()[:,None])*force[None,:]
        observed=above[[f'Step {int(n)} [kNm]' for n in ts.Step]].to_numpy()
                                                                                   
        use=force>=.1*max(force)
        x=expected[:,use].reshape(-1);y=observed[:,use].reshape(-1)
        factor=float(np.sign(np.dot(x,y)))
        assert factor in (-1,1)
        correlation=float(np.corrcoef(x,y)[0,1])
        coefficient=float(np.dot(x,y)/np.dot(x,x))
        raw_error=float(np.sqrt(np.mean((y-x)**2))/max(abs(y))*100)
        oriented_error=float(np.sqrt(np.mean((factor*y-x)**2))/max(abs(y))*100)
        audit.append(dict(test_id=path.stem.split('_')[0],above_ground_gauges=len(above),
            full_source_time_rows=len(ts),source_rows_for_sign=int(sum(use)),
            scalar_moment_orientation_factor=factor,observed_vs_static_origin_slope=coefficient,
            signed_correlation=correlation,raw_signed_static_NRMSE_pct=raw_error,
            oriented_static_NRMSE_pct=oriented_error,
            source_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
            basis='Single sign from above-ground H times lever arm. No soil-model prediction used.'))
    A=pd.DataFrame(audit)
    assert set(A[A.scalar_moment_orientation_factor<0].test_id)=={'M11'}
    A.to_csv(HERE/'moment_orientation_audit.csv',index=False,float_format='%.17g')
    B=pd.read_csv(OUT/'moment_predictions.csv',float_precision='round_trip')
    B=B.merge(A[['test_id','scalar_moment_orientation_factor']],on='test_id',validate='many_to_one')
    B['observed_M_Nm_oriented']=B.observed_M_Nm*B.scalar_moment_orientation_factor
    B.to_csv(OUT/'moment_predictions_oriented.csv',index=False,float_format='%.17g')
    results=[]
    for keys,data in B.groupby(['variant','model','test_id'],sort=False):
        for region in ['all_depths','embedded','above_ground']:
            d=data if region=='all_depths' else data[data.z_up_m<0] if region=='embedded' else data[data.z_up_m>=0]
            error=(d.predicted_M_Nm-d.observed_M_Nm_oriented).to_numpy()
            good=np.isfinite(error)
            scale=max(abs(d.observed_M_Nm_oriented))
            value=float(100*np.sqrt(np.mean(error[good]**2))/scale) if good.any() else np.nan
            results.append(dict(variant=keys[0],model=keys[1],test_id=keys[2],region=region,
                planned=len(d),successful=int(sum(good)),scalar_moment_orientation_factor=data.scalar_moment_orientation_factor.iloc[0],
                normalised_RMSE_pct=value,max_absolute_error_Nm=float(max(abs(error[good]))) if good.any() else np.nan))
    M=pd.DataFrame(results)
    M.to_csv(OUT/'moment_metrics_oriented.csv',index=False,float_format='%.17g')
    plot=SRC/'MIDAS_MONOTONIC_PLOT_BM.py'
    record=dict(stage='Post-evaluation observation-coordinate audit',reason='One source test uses an opposite signed bending convention',
        changed_test='M11',factor=-1,raw_observations_unchanged=True,fitted_parameters_unchanged=True,
        soil_predictions_unchanged=True,pointwise_absolute_value_used=False,
        inference_inputs='All source above-ground moment records and load-cell force with geometry. Soil predictions excluded.',
        source_plot_script=str(plot.relative_to(ROOT)).replace('\\','/'),source_plot_sha256=hashlib.sha256(plot.read_bytes()).hexdigest(),
        source_plot_evidence='Line 107 plots abs of source moments for comparison with positive load times lever arm.',
        limitation='The global orientation is determined by above-ground statics. This does not recalibrate strain gauges or establish moment measurement uncertainty.',
        max_oriented_source_static_NRMSE_pct=float(A.oriented_static_NRMSE_pct.max()))
    (HERE/'moment_coordinate_correction.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
    print(A[['test_id','scalar_moment_orientation_factor','observed_vs_static_origin_slope','signed_correlation','raw_signed_static_NRMSE_pct','oriented_static_NRMSE_pct']].to_string(index=False))
    print(M[(M.variant=='primary')&(M.model=='M1')&(M.test_id=='M11')].to_string(index=False))


if __name__=='__main__':
    main()
