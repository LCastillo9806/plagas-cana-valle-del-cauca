"""Limpia los registros de campo y deja tablas de trabajo sin nombres de haciendas ni coordenadas geográficas.

Entrada (no publicada): carpeta indicada en la variable de entorno CANA_CRUDO.
Salida: privado/*.csv (nivel de evaluación) y datos/*.csv (agregados mensuales, publicables)."""
import os, numpy as np, pandas as pd
CRUDO = os.environ.get("CANA_CRUDO", "E:/cana_insumos/crudo"); rng = np.random.default_rng(2026)
num = lambda s: pd.to_numeric(s, errors="coerce")
paso = []
# ---------- Salivazo ----------
h = pd.read_excel(f"{CRUDO}/Datos/Salivazo/BASE DE DATOS POR MESES PARA ANALISIS.xlsx", sheet_name=[str(a) for a in range(2009, 2020)], engine="calamine")
d = pd.concat(h.values(), ignore_index=True); paso.append(("salivazo", "registros originales", len(d)))
d = d.drop_duplicates(); paso.append(("salivazo", "sin filas repetidas", len(d)))
ren = {"SUERTE": "suerte", "FECHA EVALUACIÓN": "fecha", "SBRA - CTE": "siembra", "AREA HAS": "ha", "PROX. CORTE": "corte", "EDAD EVALUACIÓN": "edad", "VARIEDAD": "variedad", "Poblacion de tallos/m": "tallos",
       "# de salivas": "salivas", "# de adultos": "adultos", "Longitud": "lon", "Latitud": "lat", "PH": "ph", "%MO": "mo", "P (ppm)": "p", "K (meq /100)": "k", "Cu(ppm)": "cu", "Fe (ppm)": "fe", "Mn (ppm)_1": "mn", "Zn (ppm)": "zn",
       "Ca meq /100": "ca", "Mg meq /100": "mg", "Na meq /100": "na", "C.I.C": "cic"}
d = d.rename(columns=ren)[list(ren.values())]; d["suerte"] = d.suerte.astype(str).str.strip().str.upper()
d["fecha"] = pd.to_datetime(d.fecha, errors="coerce"); d["siembra"] = pd.to_datetime(d.siembra, errors="coerce")
for c in d.columns.difference(["suerte", "fecha", "siembra", "variedad"]): d[c] = num(d[c])
suelo = ["ph", "mo", "p", "k", "cu", "fe", "mn", "zn", "ca", "mg", "na", "cic"]
# la edad se recalcula desde la fecha de siembra o corte; se acepta entre 0 y 24 meses
e = (d.fecha - d.siembra).dt.days / 30; d["edad"] = d.edad.where(d.edad.between(0, 24), e); d.loc[~d.edad.between(0, 24), "edad"] = np.nan
d.loc[~d.ha.between(.1, 40), "ha"] = np.nan; d.loc[~d.tallos.between(3, 50), "tallos"] = np.nan
# Puntos muestreados: tallos, salivas y adultos son promedios de n puntos; n es el menor denominador común de los tres
K = np.arange(1, 81)
def entero(v): x = v[:, None] * K; return np.abs(x - np.round(x)) < 2e-6 * K
T = d.tallos.fillna(.5).to_numpy(); A = entero(T); J = A & entero(d.salivas.to_numpy()) & entero(d.adultos.to_numpy())
nt = np.where(A.any(1), A.argmax(1) + 1, 0); nj = np.where(J.any(1), J.argmax(1) + 1, 0)
d["puntos"] = np.where((nt >= 2) & (nj >= 2) & d.tallos.notna(), nj, np.nan)      # solo si los tallos (no la plaga) revelan el esfuerzo
# dos evaluaciones del mismo lote y día se promedian
g = d.groupby(["suerte", "fecha"], sort=False); agg = {c: "mean" for c in ["ha", "corte", "edad", "tallos", "salivas", "adultos", "lon", "lat"] + suelo}
d = g.agg({**agg, "variedad": "first", "puntos": lambda x: x.sum(min_count=len(x))}).reset_index(); paso.append(("salivazo", "un registro por lote y día", len(d)))
v = d.variedad.astype(str).str.upper().str.replace(r"[^A-Z0-9]", "", regex=True)
d["variedad"] = np.select([v.str.startswith("CC85"), v.str.startswith("CC011940"), v.str.startswith("MEZ"), v.str.startswith("V71")], ["CC 85-92", "CC 01-1940", "Mezcla", "V 71-51"], "Otra")
suelo_l = d.groupby("suerte")[suelo].median(); d = d.drop(columns=suelo).merge(suelo_l, on="suerte")
# ---------- Barrenadores ----------
b = pd.read_excel(f"{CRUDO}/Datos/Diatraea/DB_diatraea.xlsx", sheet_name="Base original cenicaña 07 - 13", header=3, engine="calamine").iloc[:, :24]
b.columns = ["suerte", "ing", "hda", "variedad", "ha", "fecha", "edad", "corte", "e1", "e2", "tallos_eval", "tallos_inf", "saccharalis", "indigenella", "tabernella", "p_inf", "entrenudos", "n_dia", "n_bla", "i_dia", "i_bla", "ten", "tipo", "prog"]
b = b[b.suerte.notna()]; paso.append(("barrenadores", "registros originales", len(b))); b = b.drop_duplicates(); b["suerte"] = b.suerte.astype(str).str.strip().str.upper(); b["fecha"] = pd.to_datetime(b.fecha, errors="coerce")
for c in ["ha", "edad", "corte", "tallos_eval", "tallos_inf", "saccharalis", "indigenella", "tabernella", "entrenudos", "n_dia", "n_bla", "i_dia", "i_bla"]: b[c] = num(b[c])
paso.append(("barrenadores", "sin filas repetidas", len(b)))
b = b[b.fecha.dt.year.between(2007, 2014) & b.entrenudos.between(900, 6000) & (b.n_dia % 1 == 0) & (b.n_bla % 1 == 0)]; paso.append(("barrenadores", "con fecha y conteos válidos, 2007-2014", len(b)))
v = b.variedad.astype(str).str.upper().str.replace(r"[^A-Z0-9]", "", regex=True); b["variedad"] = np.select([v.str.startswith("CC85"), v.str.startswith("MEZ"), v.str.startswith("V71"), v.str.startswith("CC84")], ["CC 85-92", "Mezcla", "V 71-51", "CC 84-75"], "Otra")
b = b.drop(columns=["ing", "hda", "e1", "e2", "p_inf", "ten", "tipo", "prog"])
# ---------- Códigos anónimos y coordenadas relativas ----------
pos = d.groupby("suerte")[["lon", "lat"]].median(); x0, y0 = pos.lon.mean(), pos.lat.mean()
pos["x_km"] = (pos.lon - x0) * 111.32 * np.cos(np.radians(y0)); pos["y_km"] = (pos.lat - y0) * 110.57
lot = sorted(set(d.suerte) | set(b.suerte)); cod = dict(zip(lot, [f"L{i:04d}" for i in rng.permutation(len(lot)) + 1]))
for t in (d, b): t["x_km"] = t.suerte.map(pos.x_km); t["y_km"] = t.suerte.map(pos.y_km); t["lote"] = t.suerte.map(cod)
pos.assign(lote=pos.index.map(cod)).to_csv("privado/posiciones.csv", index=False)      # para cruzar con imágenes, no se publica
pd.DataFrame({"suerte": lot, "lote": [cod[s] for s in lot]}).to_csv("privado/clave_lotes.csv", index=False)
d.drop(columns=["suerte", "lon", "lat"]).sort_values(["lote", "fecha"]).to_csv("privado/salivazo.csv", index=False); b.drop(columns="suerte").sort_values(["lote", "fecha"]).to_csv("privado/barrenadores.csv", index=False)
# ---------- Agregados publicables ----------
d["anio"], d["mes"] = d.fecha.dt.year, d.fecha.dt.month; b["anio"], b["mes"] = b.fecha.dt.year, b.fecha.dt.month
d.groupby(["anio", "mes"]).agg(evaluaciones=("lote", "size"), lotes=("lote", "nunique"), con_salivas=("salivas", lambda x: (x > 0).sum()), con_adultos=("adultos", lambda x: (x > 0).sum()), salivas_m=("salivas", "mean"), adultos_m=("adultos", "mean"), puntos_mediana=("puntos", "median"), ha_mediana=("ha", "median")).reset_index().to_csv("datos/salivazo_mensual.csv", index=False)
b.groupby(["anio", "mes"]).agg(evaluaciones=("lote", "size"), entrenudos=("entrenudos", "sum"), diatraea=("n_dia", "sum"), blastobasis=("n_bla", "sum")).reset_index().to_csv("datos/barrenadores_mensual.csv", index=False)
pd.DataFrame(paso, columns=["base", "paso", "registros"]).to_csv("resultados/depuracion.csv", index=False)
print(pd.DataFrame(paso).to_string()); print(d[["ha", "corte", "edad", "tallos", "salivas", "adultos", "puntos", "x_km", "y_km"]].describe().round(2).to_string()); print("puntos conocidos:", d.puntos.notna().mean().round(3), d.groupby("anio").puntos.agg(["count", "median"]).T.to_string())
print("lotes salivazo", d.lote.nunique(), "barrenadores", b.lote.nunique(), "en común", len(set(d.lote) & set(b.lote)), "ha", d.groupby("lote").ha.median().sum().round()); print(d.nlargest(6, "salivas")[["fecha", "salivas", "adultos", "tallos", "puntos"]])
