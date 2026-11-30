import os
from pathlib import Path

chemin = Path(".")
dossiers = [item for item in chemin.iterdir() if item.is_dir()]

for dossier in dossiers:
    print(dossier.name)
