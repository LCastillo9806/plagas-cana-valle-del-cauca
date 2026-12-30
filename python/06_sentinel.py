"""¿Sirve Sentinel-2 para (a) anticipar con 30 días y (b) detectar en el momento qué lotes tienen salivazo? Prueba en semestres posteriores, 2018-2019."""
import numpy as np, pandas as pd
from joblib import Parallel, delayed
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from rasgos import *
q = pd.read_csv("privado/s2_lotes.csv"); B = ["ndvi", "ndre", "ndmi", "sd", "r_ndvi", "r_ndre", "r_ndmi", "r_sd"]; q["q"] = q.q.astype("int64"); q["qi"] = q.q; q = q.sort_values("q")
def imagen(dias):          # última quincena completa que terminó al menos `dias` antes de la evaluación (hasta 3 quincenas atrás)
    u = d.fecha - pd.Timedelta(days=dias); t = pd.DataFrame(dict(fila=np.arange(len(d)), lote=d.lote, q=(u.dt.year*24 + (u.dt.month - 1)*2 + (u.dt.day > 15) - 1).astype("int64")))
    m = pd.merge_asof(t.sort_values("q"), q[["q", "lote", "qi"] + B], on="q", by="lote", tolerance=2).sort_values("fila").reset_index(drop=True); m["edad_img"] = m.q - m.qi; return m[B + ["edad_img"]].add_prefix("s2_")
cultivo = ["edad", "corte", "sen", "cos"] + [c for c in X if c.startswith("var_")]
K = {"Anticipar 30 días": (X, imagen(30)), "Detectar en el momento": (X[cultivo], imagen(0))}
per = d.fecha.dt.to_period("M"); g = pd.factorize(per)[0]; f = d.fecha.to_numpy(); ok = X.ult_adultos.notna().to_numpy() & (f >= np.datetime64("2016-07-01"))
def corre(tarea, ob, y):
    x, s = K[tarea]; con = ok & s.s2_ndvi.notna().to_numpy(); P = {n: np.full(len(d), np.nan) for n in ("sin", "con")}
    for a, b in (("2018-01-01", "2018-07-01"), ("2018-07-01", "2019-01-01"), ("2019-01-01", "2019-08-01")):
        te = np.flatnonzero(con & (f >= np.datetime64(a)) & (f < np.datetime64(b))); tr = np.flatnonzero(con & (f < np.datetime64(a) - np.timedelta64(H, "D")))
        for n, z in (("sin", x), ("con", pd.concat([x, s], axis=1))):
            e = make_pipeline(SimpleImputer(strategy="median", keep_empty_features=True), RandomForestClassifier(500, min_samples_leaf=10, n_jobs=3, random_state=SEM)); P[n][te] = e.fit(z.iloc[tr], y[tr]).predict_proba(z.iloc[te])[:, 1]
    i = np.flatnonzero(~np.isnan(P["sin"])); rng = np.random.default_rng(SEM); gr = {l: i[lot[i] == l] for l in np.unique(lot[i])}; ks = np.array(list(gr)); df = []
    for _ in range(500):
        j = np.concatenate([gr[l] for l in rng.choice(ks, len(ks))]); df.append(dentro(y[j], P["con"][j], g[j]) - dentro(y[j], P["sin"][j], g[j]))
    a, b = dentro(y[i], P["sin"][i], g[i]), dentro(y[i], P["con"][i], g[i]); return dict(tarea=tarea, objetivo=ob, entrenamiento_inicial=int((con & (f < np.datetime64("2017-12-02"))).sum()), n=len(i), auc_sin=a, auc_con=b, diferencia=b - a, inf=np.quantile(df, .025), sup=np.quantile(df, .975))
O = (("Adultos ≥ 0,2 por tallo", (A >= UMB).astype(int)), ("Salivas presentes", (S > 0).astype(int)))
r = pd.DataFrame(Parallel(n_jobs=4)(delayed(corre)(t, o, y) for t in K for o, y in O)); r.to_csv("resultados/sentinel_prediccion.csv", index=False); print(r.round(4).to_string())
