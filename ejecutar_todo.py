"""Repite todo el análisis: python ejecutar_todo.py (requiere los datos originales; ver docs/MANUAL_TECNICO.md)."""
import os, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
RS = os.environ.get("RSCRIPT") or shutil.which("Rscript") or "Rscript"; os.chdir(os.path.dirname(os.path.abspath(__file__)))
for c in ("privado", "datos", "resultados", "figuras"): os.makedirs(c, exist_ok=True)
def corre(f):
    t = time.time(); r = subprocess.run([sys.executable, "-X", "utf8", *f.split()] if ".py" in f else [RS, f], capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(f"{f}: {'listo' if r.returncode == 0 else 'FALLÓ'} ({time.time() - t:.0f} s)", flush=True)
    if r.returncode: print(r.stderr[-1500:]); os._exit(1)
for f in ("python/01_preparar.py", "python/02_clima.py"): corre(f)
with ThreadPoolExecutor(3) as ex: list(ex.map(corre, ["R/01_temporal.R", "R/04_barrenadores.R", "R/03_espacial.R", "R/05_lluvia.R", "R/06_espacio_tiempo.R"]))
s2 = os.path.isdir(os.environ.get("CANA_S2", "E:/cana_insumos/sentinel2")); sat = os.path.isdir("privado/landsat")      # solo si ya se descargaron las imágenes con gee/
for f in ("R/02_clima.R", "R/07_suelo.R", "python/03_prediccion.py", "R/09_sadie.R", "python/04_kernel.py", *(["R/11_satelite.R", "python/03_prediccion.py --satelite"] if sat else []), *(["R/12_sentinel.R", "python/06_sentinel.py"] if s2 else []), "R/08_figuras.R", "R/10_mapas.R", "python/05_animacion.py"): corre(f)
