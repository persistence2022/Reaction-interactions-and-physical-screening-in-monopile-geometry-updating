from pathlib import Path
import csv,json,itertools,math
stage=Path(__file__).resolve().parents[2];folder=stage/'results/mechanism/formal'
def read(name):
    with (folder/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
vertices=read('vertex_responses.csv');alloc=read('channel_allocation.csv');summ=read('context_summary.csv');effects=read('interaction_contrasts.csv')
groups={}
for r in vertices:groups.setdefault((r['path_id'],r['quantity']),{})[int(r['mask'])]=float(r['response'])
channels=['p','m','Hb','Mb'];expected={(r['path_id'],r['quantity'],r['channel']):float(r['allocation']) for r in alloc}
max_scaled=0.;max_mobius=0.;minimum_cancel=1.;maximum_cancel=0.
for key,q in groups.items():
    assert set(q)==set(range(16))
    p=[0.]*4
    for permutation in itertools.permutations(range(4)):
        mask=0
        for j in permutation:
            next_mask=mask|(1<<j);p[j]+=(q[next_mask]-q[mask])/24;mask=next_mask
    scale=max(max(map(abs,q.values())),1e-12)
    for j,name in enumerate(channels):max_scaled=max(max_scaled,abs(p[j]-expected[key+(name,)])/scale)
    for r in (r for r in effects if (r['path_id'],r['quantity'])==key):
        mask=int(r['mask']);value=math.fsum((-1)**(mask.bit_count()-s.bit_count())*q[s] for s in range(16) if s&mask==s)
        max_mobius=max(max_mobius,abs(value-float(r['contrast']))/scale)
for r in summ:
    c=float(r['cancellation_index']);minimum_cancel=min(minimum_cancel,c);maximum_cancel=max(maximum_cancel,c)
assert max_scaled<1e-12 and max_mobius<1e-12 and minimum_cancel>=-1e-12 and maximum_cancel<=1+1e-12
result={'contexts_outputs':len(groups),'independent_permutations_per_context':24,
        'max_shapley_response_scaled_difference':max_scaled,'max_mobius_response_scaled_difference':max_mobius,
        'cancellation_index_range':[minimum_cancel,maximum_cancel],
        'scope':'Independent arithmetic check from saved vertices, not independent physical validation'}
(Path(__file__).parent/'independent_mechanism_check.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result))
