"""NDVI y NDMI mensuales de Landsat 5, 7 y 8 (30 m) para toda la zona, desde Google Earth Engine.

Uso: python gee/ndvi_gee.py ID_DEL_PROYECTO
Se descargan mapas de la zona completa y el cruce con los lotes se hace en el equipo: no se envía ninguna ubicación de lote."""
import os, sys, time, ee, pandas as pd, requests
from concurrent.futures import ThreadPoolExecutor
ee.Initialize(project=sys.argv[1]); ZONA = ee.Geometry.Rectangle([-76.36, 3.95, -76.11, 4.27]); os.makedirs("privado/landsat", exist_ok=True)
def limpia(im, nir, red, swir):                      # reflectancia de superficie, sin nubes, sombras ni píxeles saturados
    q = im.select("QA_PIXEL"); ok = q.bitwiseAnd(0b11111).eq(0).And(im.select("QA_RADSAT").eq(0)); r = im.select([nir, red, swir], ["n", "r", "s"]).multiply(2.75e-5).add(-.2)
    ok = ok.And(r.reduce(ee.Reducer.min()).gt(0)); return r.normalizedDifference(["n", "r"]).rename("ndvi").addBands(r.normalizedDifference(["n", "s"]).rename("ndmi")).updateMask(ok).copyProperties(im, ["system:time_start"])
def col(i, b): return ee.ImageCollection(f"LANDSAT/{i}/C02/T1_L2").filterBounds(ZONA).map(lambda im: limpia(im, *b))
L57, L8 = ("SR_B4", "SR_B3", "SR_B5"), ("SR_B5", "SR_B4", "SR_B6"); C = ee.ImageCollection(col("LT05", L57).merge(col("LE07", L57)).merge(col("LC08", L8)))
def baja(m):
    f = f"privado/landsat/{m}.tif"
    if os.path.exists(f): return
    c = C.filterDate(f"{m}-01", str(m + 1) + "-01")
    if c.size().getInfo() == 0: return print(m, "sin imágenes")
    im = c.median().multiply(1e4).round().unmask(-32768).toInt16()
    for k in range(5):
        try:
            r = requests.get(im.getDownloadURL({"region": ZONA, "scale": 30, "crs": "EPSG:32618", "format": "GEO_TIFF"}), timeout=280); r.raise_for_status(); open(f, "wb").write(r.content); return
        except Exception as e: print(m, str(e)[:150]); time.sleep(5 * (k + 1))
with ThreadPoolExecutor(8) as ex: list(ex.map(baja, pd.period_range("2009-07", "2019-09", freq="M")))
print("meses descargados:", len(os.listdir("privado/landsat")))
