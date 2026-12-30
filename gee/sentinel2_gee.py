"""NDVI, NDRE y NDMI de Sentinel-2 por quincena (20 m) para toda la zona, desde Google Earth Engine.

Uso: python gee/sentinel2_gee.py ID_DEL_PROYECTO
Se usa reflectancia al tope de la atmósfera (nivel 1C) en toda la serie, porque la corregida no está completa en la zona antes de 2019.
Las nubes se quitan con Cloud Score+. No se envía ninguna ubicación de lote."""
import os, sys, time, ee, requests
from concurrent.futures import ThreadPoolExecutor
ee.Initialize(project=sys.argv[1]); ZONA = ee.Geometry.Rectangle([-76.32, 3.96, -76.15, 4.26]); DIR = os.environ.get("CANA_S2", "E:/cana_insumos/sentinel2"); os.makedirs(DIR, exist_ok=True)
def indices(im):
    im = im.updateMask(im.select("cs_cdf").gte(.6)); nd = lambda a, b, n: im.normalizedDifference([a, b]).rename(n)
    return nd("B8A", "B4", "ndvi").addBands(nd("B8A", "B5", "ndre")).addBands(nd("B8A", "B11", "ndmi")).copyProperties(im, ["system:time_start"])
C = ee.ImageCollection("COPERNICUS/S2_HARMONIZED").filterBounds(ZONA).linkCollection(ee.ImageCollection("GOOGLE/CLOUD_SCORE_PLUS/V1/S2_HARMONIZED"), ["cs_cdf"]); C = ee.ImageCollection(C.map(indices))
def baja(q):
    a, m, k = q; f = f"{DIR}/{a}-{m:02d}-{k}.tif"; ini = f"{a}-{m:02d}-{1 if k == 1 else 16:02d}"; fin = f"{a}-{m:02d}-16" if k == 1 else f"{a + m // 12}-{m % 12 + 1:02d}-01"
    if os.path.exists(f): return
    for i in range(5):
        try:
            c = C.filterDate(ini, fin)
            if c.size().getInfo() == 0: return print(ini, "sin imágenes")
            r = requests.get(c.median().multiply(1e4).round().unmask(-32768).toInt16().getDownloadURL({"region": ZONA, "scale": 20, "crs": "EPSG:32618", "format": "GEO_TIFF"}), timeout=280); r.raise_for_status(); open(f, "wb").write(r.content); return
        except Exception as e: print(ini, str(e)[:150]); time.sleep(5 * (i + 1))
Q = [(a, m, k) for a in range(2016, 2020) for m in range(1, 13) for k in (1, 2) if (a, m) <= (2019, 9)]
with ThreadPoolExecutor(8) as ex: list(ex.map(baja, Q))
print("quincenas descargadas:", len(os.listdir(DIR)), "de", len(Q))
