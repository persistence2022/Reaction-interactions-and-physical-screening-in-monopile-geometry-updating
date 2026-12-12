from pathlib import Path
import subprocess,sys,shutil,csv,hashlib

def main():
    if len(sys.argv)!=2:raise SystemExit('Usage: python Publication/prepare_publication_reproduction.py DESTINATION')
    source=Path(__file__).resolve().parents[1]
    destination=Path(sys.argv[1]).resolve()
    subprocess.run([sys.executable,str(source/'code/prepare_reproduction.py'),str(destination)],check=True)
    shutil.copytree(source/'Publication',destination/'Publication')
    with (source/'Publication'/'Figure_Publication_Map.csv').open(encoding='utf-8-sig',newline='')as handle:
        for row in csv.DictReader(handle):
            if row['category']!='schematic':continue
            stem=Path('Schematic_Sources')/row['figure_id']/row['figure_id']
            files={stem.with_suffix(Path(row[k]).suffix):row['sha256_'+k] for k in ('native_source','pdf','emf')}
            if all((source/p).is_file() and hashlib.sha256((source/p).read_bytes()).hexdigest()==h for p,h in files.items()):
                for p in files:
                    (destination/p).parent.mkdir(parents=True,exist_ok=True)
                    shutil.copy2(source/p,destination/p)
            else:
                print(row['figure']+' omitted. Use the matching Schematic_Sources folder supplied with the manuscript.')
    for name in ('Reaction_Shares','Screening_Contrasts','Order_Sensitivity'):
        shutil.copytree(source/name,destination/name,ignore=shutil.ignore_patterns('Results'))
    shutil.copy2(source/'Run_Guide.md',destination/'Run_Guide.md')
    print('Scientific and publication inputs prepared at '+str(destination))

if __name__=='__main__':main()
