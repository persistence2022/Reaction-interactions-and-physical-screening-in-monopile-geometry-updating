from pathlib import Path
import argparse, shutil, subprocess, sys

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('destination',type=Path)
    args=parser.parse_args()
    source=Path(__file__).resolve().parents[1]
    destination=args.destination.resolve()
    assert not destination.exists(), 'Choose a new directory for reproduction'
    assert not source.is_relative_to(destination) and not destination.is_relative_to(source), 'Use a separate sibling directory'
    destination.mkdir(parents=True)
    (destination/'results'/'midas').mkdir(parents=True)
    for name in ['code','plotting','reference','h3/code']:
        shutil.copytree(source/name,destination/name)
    for name in ['h3/Protocol.md','Figure_Register.csv']:
        if (source/name).is_file():
            (destination/name).parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(source/name,destination/name)
    for folder in ['core','mechanism','external','midas','h3','reference']:
        for p in (source/'verification'/folder).rglob('*'):
            if not p.is_file():continue
            keep=p.suffix in ['.m','.py'] or p.name in ['analysis_protocol.md','locked_protocol.md','analysis_protocol.json','locked_protocol.sha256']
            keep=keep or folder=='reference'
            if keep:
                q=destination/p.relative_to(source);q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
    for relative in ['code/external/prepare_laser_data.py','code/midas/prepare_midas.py']:
        subprocess.run([sys.executable,str(destination/relative)],check=True)
    print('Prepared fresh scientific inputs at '+str(destination))

if __name__=='__main__':
    main()
