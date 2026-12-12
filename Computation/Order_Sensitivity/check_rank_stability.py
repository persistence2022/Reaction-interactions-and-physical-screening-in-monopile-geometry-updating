from pathlib import Path
import csv
import itertools
import numpy as np

def read(path):
    with path.open(encoding='utf-8-sig',newline='') as stream:
        return list(csv.DictReader(stream))

def weights():
    total = np.zeros((4,16),dtype=np.int64)
    for order in itertools.permutations(range(4)):
        a = 0
        for j in order:
            b = a + (1 << j)
            total[j,b] += 1
            total[j,a] -= 1
            a = b
    assert np.all(total.sum(axis=1)==0)
    codes = np.arange(1 << 16,dtype=np.uint32)[:,None]
    corners = ((codes >> np.arange(16)) & 1).astype(np.int64)
    samples = corners @ total.T
    for j,k in itertools.combinations(range(4),2):
        assert abs(samples[:,j]-samples[:,k]).max()==24
        assert abs(samples[:,j]+samples[:,k]).max()==32
    return total/24

def main():
    here = Path(__file__).resolve().parent
    out = here/'Results'
    channels = ['p','m','Hb','Mb']
    fields = dict(displacement='displacement_m',rotation='rotation_rad',fixed_moment='fixed_moment_Nm',max_moment='max_moment_Nm')
    U = weights()
    original = {}
    for row in read(here.parent/'results'/'mechanism'/'formal'/'vertex_responses.csv'):
        key = row['path_id'],row['quantity']
        original.setdefault(key,np.full(16,np.nan))[int(row['mask'])] = float(row['response'])
    assert len(original)==216 and all(np.isfinite(z).all() for z in original.values())
    mesh = {}
    for n in [40,80,160]:
        for row in read(out/f'Mesh_{n}.csv'):
            key = row['path_id'],n
            mesh.setdefault(key,{})[int(row['mask'])] = row
    assert len(mesh)==162 and all(len(z)==16 for z in mesh.values())
    records = read(out/'Rank_stability.csv')
    assert len(records)==972
    seen = set()
    for row in records:
        test,p,n,q = row['comparison'],row['path_id'],int(row['elements']),row['quantity']
        assert (test,p,n,q) not in seen
        seen.add((test,p,n,q))
        d = mesh[p,n]
        selected = np.array([float(d[b][fields[q]]) for b in range(16)])
        end = np.array([float(d[b]['endpoint_moment_Nm']) for b in range(16)])
        x = selected if test=='sample_to_endpoint' else original[p,q]
        y = selected if test=='primary_to_mesh' else end
        a = U@x
        before = abs(a).argmax()
        after = abs(U@y).argmax()
        assert channels[before]==row['leader'] and channels[after]==row['perturbed_leader']
        assert int(row['leader_changed'])==int(before!=after)
        dmax = np.ptp(y-x)
        distances = {}
        for k in set(range(4))-{before}:
            for sign in [1,-1]:
                vector = U[before]+sign*U[k]
                width = abs(vector).sum()/2
                distances[k,sign] = abs(vector@x)/width
        radius = min(distances.values())
        assert np.isclose(radius,float(row['radius']),rtol=1e-9,atol=1e-12)
        assert np.isclose(dmax,float(row['oscillation']),rtol=1e-9,atol=1e-12)
        assert int(dmax<radius)==int(row['certified'])
        assert not (dmax<radius and before!=after)
        k,sign = min(distances,key=distances.get)
        w = U[before]+sign*U[k]
        delta = -np.sign(w@x)*np.sign(w)*radius/2
        tie = abs(U@(x+delta))
        assert abs(tie[before]-tie[k])<1e-12*max(abs(x))
        assert tie.max()-tie[k]<1e-12*max(abs(x))
    runs = read(out/'Peak_resolution.csv')
    checks = read(out/'Peak_resolution_summary.csv')
    pairs = read(out/'Peak_pair_weights.csv')
    assert len(runs)==48 and len(checks)==3 and len(pairs)==16
    case = 'S1_G3_H3_D1'
    for steps,tol in [(40,1e-7),(40,1e-8),(80,1e-8),(160,1e-8)]:
        if tol==1e-7:
            vals = mesh[case,80]
            x = np.array([float(vals[i]['max_moment_Nm']) for i in range(16)])
            y = np.array([float(vals[i]['endpoint_moment_Nm']) for i in range(16)])
        else:
            a = {int(v['mask']):v for v in runs if int(v['load_levels'])==steps and v['path_id']==case}
            assert len(a)==16 and all(float(q['relative_residual'])<=tol for q in a.values())
            x = np.array([float(a[i]['sampled_Nm']) for i in range(16)])
            y = np.array([float(a[i]['elementwise_Nm']) for i in range(16)])
            summary = next(q for q in checks if int(q['load_levels'])==steps)
            def leaders(t):
                out = []
                for order in itertools.permutations(range(4)):
                    gains = np.zeros(4)
                    mask = 0
                    for law in order:
                        after = mask | (1<<law)
                        gains[law] = t[after]-t[mask]
                        mask = after
                    out.append(np.argmax(abs(gains)))
                return np.array(out)
            assert np.sum(leaders(x)!=leaders(y))==int(summary['changed_orders'])
            for t,label in ((x,'sampled'),(y,'elementwise')):
                effect = U@t
                gap = 100*(abs(effect[0])-abs(effect[1]))/np.sum(abs(effect))
                assert np.isclose(gap,float(summary[label+'_p_minus_m_pp']),rtol=1e-8,atol=1e-10)
                assert channels[np.argmax(abs(effect))]==summary[label+'_leader']
        diff = (U[0]-U[1])
        p = [a for a in pairs if int(a['load_levels'])==steps and float(a['tolerance'])==tol]
        assert len(p)==4 and len(set(v['base_mask'] for v in p))==4
        gaps = np.array([diff@x,diff@y])
        for a in p:
            u,v = int(a['p_mask']),int(a['m_mask'])
            assert u==int(a['base_mask'])+1 and v==u+1
            assert abs(diff[u]-float(a['weight']))<1e-14 and abs(diff[u]+diff[v])<1e-14
            assert np.allclose([y[u]-x[u],y[v]-x[v],*gaps],[float(a[k]) for k in ['p_increment_Nm','m_increment_Nm','sampled_gap_Nm','elementwise_gap_Nm']],rtol=1e-8,atol=1e-5)
        assert abs(sum(float(a['weighted_gap_shift_Nm']) for a in p)-np.diff(gaps)[0])<1e-5
    print('Checked the peak comparison at 48 additional equilibria and 16 weighted changes.')
    print('Checked 65536 perturbation patterns and',len(seen),'response comparisons.')

if __name__=='__main__':
    main()
