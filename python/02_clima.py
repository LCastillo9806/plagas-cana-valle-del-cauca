"""Clima mensual: lluvia CHIRPS (IRI, Universidad de Columbia), pluviómetro del IDEAM, estación diaria de Tuluá y El Niño (NOAA).

gee/clima_gee.py obtiene la misma lluvia CHIRPS desde Google Earth Engine para quien tenga cuenta."""
import os, io, time, urllib.request, numpy as np, pandas as pd
from concurrent.futures import ThreadPoolExecutor
CRUDO = os.environ.get("CANA_CRUDO", "E:/cana_insumos/crudo"); BD = f"{CRUDO}/prod/Base de datos/DB"
baja = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=45).read().decode()
B = "https://iridl.ldeo.columbia.edu/SOURCES/.UCSB/.CHIRPS/.v2p0/.monthly/.global/.precipitation/"
idx = pd.period_range("2006-01", "2019-12", freq="M"); os.makedirs("datos/chirps", exist_ok=True)
def celda(x, y):      # una celda de 0,05 grados; se guarda para no repetir la descarga
    f = f"datos/chirps/{x}_{y}.txt"
    for k in range(6):
        if os.path.exists(f): break
        try:
            v = baja(B + f"X/{x}/VALUE/Y/{y}/VALUE/T/(Jan%202006)/(Dec%202019)/RANGE/data.tsv"); assert len(v.split()) == len(idx); open(f, "w").write(v)
        except Exception as e: print(x, y, e); time.sleep(3 * (k + 1))
    return [float(z) for z in open(f).read().split()]
XY = [(x, y) for x in (-76.275, -76.225) for y in (4.025, 4.075, 4.125)] + [(-76.175, 4.025)]   # seis celdas sobre los lotes y la de la estación
with ThreadPoolExecutor(2) as ex: M = np.array(list(ex.map(lambda q: celda(*q), XY)))
c = pd.DataFrame({"chirps_zona": M[:6].mean(0), "chirps_estacion": M[XY.index((-76.175, 4.025))]}, index=idx)
def ideam(f, i): p = pd.read_csv(f"{BD}/{f}.csv").set_index("ID").loc[i].drop(["X", "Y"]); p.index = pd.PeriodIndex(p.index, freq="M"); return p.astype(float)
c["lluvia_ideam"] = ideam("pcp_col", 26105230).reindex(idx); c["temp_ideam"] = ideam("tmed_col", 26105230).reindex(idx)
t = pd.read_excel(f"{BD}/Est Tuluá JR.xlsx", engine="calamine"); t["m"] = pd.to_datetime(t.Date).dt.to_period("M"); g = t.groupby("m")[["Tmin", "Tmed", "Tmax", "RadGlo"]].mean(); g.columns = ["tmin", "tmed", "tmax", "rad"]; c = c.join(g)
o = pd.read_csv(io.StringIO(baja("https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt")), sep=r"\s+"); o["mes"] = o.groupby("YR").cumcount() + 1; o.index = pd.PeriodIndex([f"{a}-{m:02d}" for a, m in zip(o.YR, o.mes)], freq="M"); c["oni"] = o.ANOM.reindex(idx)
c = c.mask(c <= -900)      # -999 es «sin dato» en el IDEAM
c.index.name = "periodo"; c.to_csv("datos/clima_mensual.csv"); print(c.describe().round(2).to_string()); print(c.isna().sum().to_dict()); print(c[["chirps_zona", "chirps_estacion", "lluvia_ideam"]].corr().round(2))
