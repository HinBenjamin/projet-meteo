import subprocess
import sys
from pathlib import Path

# on défini le dossie où se situe le fichier
dossier = Path(__file__).parent

# on crée la liste des scripts
scripts = ["extract", "transform", "load", "requete"]

# on execute le workflow
for script in scripts : 
    subprocess.run([sys.executable,f"{script}.py"], check=True, cwd=dossier)
