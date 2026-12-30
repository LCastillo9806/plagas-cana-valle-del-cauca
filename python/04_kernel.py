"""Superficies de densidad kernel por año y por mes (para el mapa dinámico).

Cada valor es la densidad kernel de la plaga dividida por la densidad kernel de los lotes evaluados. Sin esa división,
el mapa mostraría dónde hay más lotes y no dónde hay más plaga. El ancho de banda se elige por validación cruzada."""
import json, base64, numpy as np, pandas as pd
s = pd.read_csv("privado/salivazo.csv", parse_dates=["fecha"]).dropna(subset=["x_km"]); b = pd.read_csv("privado/barrenadores.csv", parse_dates=["fecha"]).dropna(subset=["x_km"])
s = s[s.fecha >= "2009-10-01"]; b["diatraea"], b["blastobasis"] = 100*b.n_dia/b.entrenudos, 100*b.n_bla/b.entrenudos
V = {"adultos": s, "salivas": s, "diatraea": b, "blastobasis": b}; PASO = .25
gx, gy = np.arange(-6, 9.75, PASO), np.arange(-9.5, 8, PASO); X, Y = np.meshgrid(gx, gy); G = np.c_[X.ravel(), Y.ravel()]
d2 = lambda a, c: ((a[:, None, :] - c[None, :, :])**2).sum(2)
# 1. Ancho de banda: error al predecir cada lote con los demás del mismo año
H = np.array([.3, .4, .5, .6, .8, 1, 1.25, 1.5, 2, 3]); fil = []
for v, t in V.items():
    a = t.assign(anio=t.fecha.dt.year).groupby(["anio", "lote"]).agg(z=(v, "mean"), x=("x_km", "first"), y=("y_km", "first")).reset_index(); e = np.zeros(len(H)); n = 0
    for _, q in a.groupby("anio"):
        if q.z.std() == 0 or len(q) < 40: continue
        D = d2(q[["x", "y"]].to_numpy(), q[["x", "y"]].to_numpy()); np.fill_diagonal(D, np.inf); z = q.z.to_numpy()
        for i, h in enumerate(H):
            w = np.exp(-(D - D.min(1, keepdims=True))/(2*h*h)); e[i] += ((z - w@z/w.sum(1))**2).sum()/z.var()
        n += len(q)
    fil += [dict(variable=v, ancho_km=h, error_relativo=x/n) for h, x in zip(H, e)]
cv = pd.DataFrame(fil); cv.to_csv("resultados/kernel_ancho.csv", index=False); print(cv.pivot(index="ancho_km", columns="variable", values="error_relativo").round(3))
h = float(cv.groupby("ancho_km").error_relativo.mean().idxmin()); print("ancho elegido:", h)
# 2. Un mapa por año (promedio de cada lote)
sal = []
for v, t in V.items():
    a = t.assign(anio=t.fecha.dt.year).groupby(["anio", "lote"]).agg(z=(v, "mean"), x=("x_km", "first"), y=("y_km", "first")).reset_index()
    for an, q in a.groupby("anio"):
        if an == 2009 and v in ("adultos", "salivas"): continue
        D = d2(G, q[["x", "y"]].to_numpy()); w = np.exp(-D/(2*h*h)); ok = D.min(1) <= 1; sal.append(pd.DataFrame(dict(variable=v, anio=an, x=G[ok, 0], y=G[ok, 1], z=(w[ok]@q.z.to_numpy()/w[ok].sum(1)).round(4))))
pd.concat(sal).to_csv("resultados/kernel_anual.csv", index=False)
# 3. Un mapa por mes: kernel en el espacio y en el tiempo (desviación de 2 meses)
meses = pd.period_range("2007-01", "2019-07", freq="M"); HT = 2; TOPE = {"adultos": 2, "salivas": 2, "diatraea": 4, "blastobasis": 4}; out = {}
for v, t in V.items():
    p = t[["x_km", "y_km"]].to_numpy(); z = t[v].to_numpy(); D = d2(G, p); S = np.exp(-D/(2*h*h)); cerca = D <= 1; tm = (t.fecha.dt.year*12 + t.fecha.dt.month - 1 + (t.fecha.dt.day - 1)/30.4).to_numpy(); fr, serie = [], []
    ini, fin = tm.min(), tm.max()
    for m in meses:
        c = m.year*12 + m.month - .5; u = np.exp(-(tm - c)**2/(2*HT**2)); j = np.abs(tm - c) <= 6
        if c < ini - 1 or c > fin + 1 or j.sum() < 10: fr.append(None); serie.append(None); continue
        w = S[:, j]*u[j]; k = w@z[j]/np.maximum(w.sum(1), 1e-300); ok = (cerca[:, j]*u[j]).sum(1) >= .5
        q = np.where(ok, np.clip(np.round(np.sqrt(k/TOPE[v])*250), 0, 250), 255).astype(np.uint8); fr.append(q); serie.append(float(u[j]@z[j]/u[j].sum()))
    out[v] = dict(cuadros=fr, serie=serie, tope=TOPE[v]); lim = np.array([np.mean(f[f < 255] == 250) for f in fr if f is not None]); print(v, "meses", sum(f is not None for f in fr), "celdas en el tope (%)", 100*lim.mean().round(4), "máx. serie", max(x for x in serie if x is not None))
json.dump(dict(nx=len(gx), ny=len(gy), x0=gx[0], y0=gy[0], paso=PASO, ancho=h, meses=[str(m) for m in meses], capas={v: dict(tope=o["tope"], serie=[None if x is None else round(x, 4) for x in o["serie"]], cuadros=[None if f is None else base64.b64encode(f.tobytes()).decode() for f in o["cuadros"]]) for v, o in out.items()}), open("resultados/kernel_mensual.json", "w"))
