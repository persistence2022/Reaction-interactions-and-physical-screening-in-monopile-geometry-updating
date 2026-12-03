from pathlib import Path
import csv
import hashlib
import io
import json
import math
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SRC = ROOT / 'reference/midas_source'
PREP = ROOT / 'reference/midas_transfer'


def coefficient_margins(D, L, dr):
                                                                          
    r = np.array([0., L / D])
    s = np.array([0., 1.])
    ld = L / D
    packs = {
        'p': [146.1 - 92.11 * dr + 0 * r,
              8.731 - .6982 * dr - .9178 * r,
              .917 + .06193 * dr + 0 * r,
              .3667 + 25.89 * dr + (.3375 - 8.900 * dr) * s],
        'm': [(.2605 + (-.1989 + .2019 * dr) * s) / 17,
              17 + 0 * r, 0 * r, .2605 + (-.1989 + .2019 * dr) * s],
        'H': [.5150 + 2.883 * dr + (.1695 - .7018 * dr) * ld,
              6.505 - 2.985 * dr + (-.007969 - .4299 * dr) * ld,
              .09978 + .7974 * dr + (.004994 - .07005 * dr) * ld,
              .09952 + .7996 * dr + (.03988 - .1606 * dr) * ld],
        'M': [44.89, .3515, .300 + .4986 * dr,
              .09981 + .3710 * dr + (.01998 - .09041 * dr) * ld],
    }
    invalid = []
    for channel, v in packs.items():
        xu, k, n, yu = [np.asarray(a) for a in v]
        if not (np.all(xu > 0) and np.all(k > 0) and np.all(yu > 0)
                and np.all(n >= 0) and np.all(n <= 1)
                and np.all(xu * k >= yu * (1 - 1e-12))):
            invalid.append(channel)
    return ','.join(invalid)


def main():
    meta = pd.read_csv(PREP / 'metadata.csv').set_index('test_id')
    targets = pd.read_csv(PREP / 'targets.csv')
    moments = pd.read_csv(PREP / 'moment_targets.csv')
    source_audits, target_audits, moment_audits = [], [], []
    for path in sorted(SRC.glob('*.csv')):
        lines = path.read_text(encoding='utf-8-sig').splitlines()
        i = next(k for k, line in enumerate(lines) if line == '# Test Metadata')
        j = next(k for k, line in enumerate(lines) if line.startswith('# Monotonic Loading Results'))
        k = next(k for k, line in enumerate(lines) if line.startswith('# Bending Moment by Depth'))
        m = dict(csv.reader(line for line in lines[i+2:j] if line))
        raw = pd.read_csv(io.StringIO('\n'.join(lines[j+1:k])))
        bm = pd.read_csv(io.StringIO('\n'.join(lines[k+1:])))
        sid = path.stem.split('_')[0]
        pm = meta.loc[sid]
        g = float(m['Centrifuge g-level [g]'])
        D = float(m['Pile Diameter [m]'])
        t = float(m['Wall Thickness [m]'])
        E = float(m["Young's Modulus [kPa]"]) * 1000
        I = math.pi / 64 * (D**4 - (D-2*t)**4)
        area = math.pi / 4 * (D**2 - (D-2*t)**2)
        EI = E*I
        source_EI = float(m['Flexural Stiffness EI [kNm2]'])*1000
        source_G = float(m['Shear Modulus [kPa]'])*1000
        a, b = float(m['Height of LVDT1 [m]']), float(m['Height of LVDT2 [m]'])
        h = float(m['Loading Eccentricity [m]'])
        force = raw['LoadCell [kN]'].to_numpy()*1000
        u1, u2 = raw['LVDT1 [m]'].to_numpy(), raw['LVDT2 [m]'].to_numpy()
                                                                          
        bend1 = force / EI * (h*a*a/2 - a**3/6)
        bend2 = force / EI * (h*b*b/2 - b**3/6)
        slope = ((u1-bend1) - (u2-bend2)) / (a-b)
        v = u1 - bend1 - slope*a
        theta = slope*180/math.pi
        raw_v = raw['Mudline Displacement [m]'].to_numpy()
        raw_theta = raw['Mudline Rotation [deg]'].to_numpy()
        rowmax = int(np.argmax(force))
        drawdown = np.maximum.accumulate(force)-force
        event = np.flatnonzero((drawdown > .05*force.max()) & (np.arange(len(force)) <= rowmax))
        stop = int(np.argmax(force[:event[0]+1])) if len(event) else rowmax
        rho = float(m['Sand Density [g/cm3]'])*1000
        e = float(m['Void Ratio [-]'])
        Gs = float(m['Specific Gravity (Gs)'])
        dryrho = Gs/(1+e)*1000
        subrho = (Gs-1)/(1+e)*1000
        metadata_expected = {
            'D_m': D*g, 'L_m': float(m['Pile Length [m]'])*g,
            't_m': t*g, 'h_m': h*g, 'a1_m': a*g, 'a2_m': b*g,
            'E_Pa': E, 'Dr': float(m['Sand Relative Density [-]']),
            'void_ratio': e, 'Gs': Gs,
            'gamma_eff_N_m3': (rho if pm.medium=='dry' else subrho)*9.81,
        }
        metadata_relative_error = max(abs(pm[label]-value)/max(abs(value),1e-14)
                                      for label,value in metadata_expected.items())
        source_audits.append(dict(test_id=sid,raw_rows=len(raw),
            source_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
            date=pm['date'],pile_id=pm.pile_id,medium=pm.medium,
            prepared_metadata_max_relative_error=metadata_relative_error,
            exact_annulus_EI_relative_error=abs(EI-source_EI)/source_EI,
            elastic_G_relative_error=abs(source_G-E/(2*1.3))/source_G,
            source_v_reconstruction_max_error_m=float(np.max(abs(v-raw_v))),
            source_rotation_reconstruction_max_error_deg=float(np.max(abs(theta-raw_theta))),
            prototype_EI_Nm2=EI*g**4,prototype_GA_N=source_G*area*.5*g*g,
            reported_density_kg_m3=rho,theoretical_dry_density_kg_m3=dryrho,
            theoretical_submerged_density_kg_m3=subrho,
            nearest_density_kind='dry' if abs(rho-dryrho)<abs(rho-subrho) else 'submerged',
            initial_segment_last_row=stop,first_global_peak_row=rowmax,
            max_prepeak_drawdown_fraction=float(drawdown[:rowmax+1].max()/force.max()),
            negative_increments=int((np.diff(force)<0).sum()),
            coefficient_invalid_channels_actual_D=coefficient_margins(pm.D_m,pm.L_m,pm.Dr),
            coefficient_invalid_channels_reference_D=coefficient_margins(6.,pm.L_m,pm.Dr)))
        for _, r in targets[targets.test_id == sid].iterrows():
            f = float(r.force_fraction)*force[stop]
            hi = next(q for q in range(stop+1) if force[q]>=f)
            lo = hi-1
            w = (f-force[lo])/(force[hi]-force[lo])
            expected = {
                'H_N': f*g*g,
                'lvdt1_m': ((1-w)*u1[lo]+w*u1[hi])*g,
                'lvdt2_m': ((1-w)*u2[lo]+w*u2[hi])*g,
                'observed_v0_m': ((1-w)*raw_v[lo]+w*raw_v[hi])*g,
                'observed_theta_deg': (1-w)*raw_theta[lo]+w*raw_theta[hi],
            }
            item = dict(test_id=sid,target_index=int(r.target_index),
                brackets_match=(lo==r.source_row_low and hi==r.source_row_high),
                crossing_is_upward=bool(force[hi]>force[lo]),
                first_crossing=bool(np.all(force[:hi]<f)),
                interpolation_weight_error=abs(w-r.interpolation_weight),
                calibration_flag_matches=bool(r.calibration_used == (sid=='M4' and r.target_index<=5)))
            for label, expected_value in expected.items():
                item[label+'_relative_error'] = abs(expected_value-r[label])/max(abs(expected_value),1e-14)
            target_audits.append(item)
            cols = [f'Step {int(raw.Step.iloc[q])} [kNm]' for q in (lo,hi)]
            wanted = ((1-w)*bm[cols[0]]+w*bm[cols[1]]).to_numpy()*1000*g**3
            saved = moments[(moments.test_id==sid)&(moments.target_index==r.target_index)]
            z = bm['Depth [m]'].to_numpy()*g
            assert len(saved)==len(wanted)
            moment_audits.append(dict(test_id=sid,target_index=int(r.target_index),
                moment_scaling_relative_max_error=float(np.max(abs(saved.observed_M_Nm.to_numpy()-wanted))/max(np.max(abs(wanted)),1e-14)),
                moment_depth_max_error_m=float(np.max(abs(saved.z_up_m.to_numpy()-z))),
                source_gauge_count=len(wanted)))
    sa,ta,ma=map(pd.DataFrame,(source_audits,target_audits,moment_audits))
    sa.to_csv(HERE/'independent_source_and_section_audit.csv',index=False)
    ta.to_csv(HERE/'independent_target_audit.csv',index=False)
    ma.to_csv(HERE/'independent_moment_scaling_audit.csv',index=False)
    numeric_error_cols=[c for c in ta if c.endswith('_error')]
    summary=dict(source_count=len(sa),target_count=len(ta),moment_target_count=len(ma),
        metadata_relative_max_error=float(sa.prepared_metadata_max_relative_error.max()),
        EI_relative_max_error=float(sa.exact_annulus_EI_relative_error.max()),
        G_relative_max_error=float(sa.elastic_G_relative_error.max()),
        source_v_max_error_m=float(sa.source_v_reconstruction_max_error_m.max()),
        source_rotation_max_error_deg=float(sa.source_rotation_reconstruction_max_error_deg.max()),
        targets_max_relative_error=float(ta[numeric_error_cols].max().max()),
        target_brackets_all_match=bool(ta.brackets_match.all()),
        target_crossings_all_valid=bool((ta.crossing_is_upward & ta.first_crossing).all()),
        calibration_flags_all_match=bool(ta.calibration_flag_matches.all()),
        moment_relative_max_error=float(ma.moment_scaling_relative_max_error.max()),
        moment_depth_max_error_m=float(ma.moment_depth_max_error_m.max()),
        all_source_time_units='model scale',all_prepared_length_force_moment_units='prototype SI',
        fitted_or_evaluated_model=False,
        scope='Preparation arithmetic only. Prediction, physical adequacy and H2 conclusions not yet assessed.')
    assert summary['source_count']==12 and summary['target_count']==108
    assert summary['metadata_relative_max_error']<1e-12
    assert summary['EI_relative_max_error']<1e-12 and summary['G_relative_max_error']<1e-12
    assert summary['source_v_max_error_m']<1e-12 and summary['source_rotation_max_error_deg']<1e-10
    assert summary['targets_max_relative_error']<1e-10
    assert summary['target_brackets_all_match'] and summary['target_crossings_all_valid']
    assert summary['calibration_flags_all_match']
    assert summary['moment_relative_max_error']<1e-10 and summary['moment_depth_max_error_m']<1e-12
    summary['arithmetic_checks_passed']=True
    (HERE/'independent_preparation_audit.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
    print(json.dumps(summary,indent=2))
    print(sa[['test_id','coefficient_invalid_channels_actual_D','coefficient_invalid_channels_reference_D','max_prepeak_drawdown_fraction','nearest_density_kind']].to_string(index=False))


if __name__=='__main__':
    main()
