"""Execute notebook code cells in separate Python namespaces; no kernel dependency."""
from pathlib import Path
import json
import os
ROOT=Path(__file__).resolve().parents[1]
def verify():
    os.chdir(ROOT)
    for path in sorted((ROOT/'labs').glob('*.ipynb')):
        namespace={'__name__':'__main__'}
        notebook=json.loads(path.read_text())
        assert notebook['nbformat']==4
        count=0
        for cell in notebook['cells']:
            if cell['cell_type']=='code':
                exec(compile(''.join(cell['source']),str(path),'exec'),namespace)
                count+=1
        print(f'PASS {path.name}: {count} code cells')
if __name__=='__main__': verify()
