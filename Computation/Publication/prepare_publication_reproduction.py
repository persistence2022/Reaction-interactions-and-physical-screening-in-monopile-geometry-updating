                                                                                        
from pathlib import Path
import subprocess,sys,shutil

def main():
    if len(sys.argv)!=2:raise SystemExit('Usage: python Publication/prepare_publication_reproduction.py DESTINATION')
    source=Path(__file__).resolve().parents[1]
    destination=Path(sys.argv[1]).resolve()
    subprocess.run([sys.executable,str(source/'code/prepare_reproduction.py'),str(destination)],check=True)
    for name in ('Publication','Schematic_Sources'):
        shutil.copytree(source/name,destination/name)
    shutil.copy2(source/'Run_Guide.md',destination/'Run_Guide.md')
    print('Scientific and publication inputs prepared at '+str(destination))

if __name__=='__main__':main()
