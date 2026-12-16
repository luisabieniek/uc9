import sys
from pathlib import Path

raiz = Path(__file__).parent
aula10 = raiz.parent / 'aula10'

for p in (str(raiz), str(aula10)):
    if p not in sys.path:
        sys.path.insert(0, p)
