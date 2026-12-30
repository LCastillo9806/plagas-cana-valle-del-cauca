"""¿Se puede anticipar qué lotes tendrán salivazo? Solo se usa información con 30 días o más de antigüedad
y se prueba siempre en un año posterior a los de entrenamiento."""
import sys, numpy as np, pandas as pd
from joblib import Parallel, delayed
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, brier_score_loss, roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from rasgos import *
simple = ["ult_adultos", "ult_salivas", "zona_adultos", "zona_salivas", "sen", "cos"]
SAT = "--satelite" in sys.argv                    # añade NDVI y NDMI del lote, relativos a la zona, del último mes completo con 30 días o más
if SAT:
    im = lambda p: p.str[:4].astype("int64")*12 + p.str[5:7].astype("int64"); q = pd.read_csv("privado/ndvi_lotes.csv"); q["i"] = im(q.ym); q = q.sort_values("i"); u = (d.fecha - pd.Timedelta(days=H)); d["i"] = (u.dt.year*12 + u.dt.month - 1).astype("int64"); d["fila"] = np.arange(len(d))
    m = pd.merge_asof(d[["fila", "lote", "i"]].sort_values("i"), q[["lote", "i", "rn", "rm"]].assign(im=q.i), on="i", by="lote", tolerance=4).sort_values("fila"); XS = X.copy(); XS["ndvi"], XS["ndmi"], XS["meses_img"] = m.rn.to_numpy(), m.rm.to_numpy(), (m.i - m.im).to_numpy(); print("evaluaciones con imagen (%):", 100*m.rn.notna().mean())
def modelos():
    L = lambda: make_pipeline(SimpleImputer(strategy="median", keep_empty_features=True), StandardScaler(), LogisticRegression(max_iter=2000))
    return {"Logística simple": (L(), simple), "Logística completa": (L(), list(X)),
            "Bosque aleatorio": (make_pipeline(SimpleImputer(strategy="median", keep_empty_features=True), RandomForestClassifier(500, min_samples_leaf=10, n_jobs=3, random_state=SEM)), list(X)),
            "Árboles potenciados": (HistGradientBoostingClassifier(max_iter=200, learning_rate=.05, max_leaf_nodes=15, min_samples_leaf=40, l2_regularization=1, random_state=SEM), list(X))}
base_modelos = modelos
def modelos():
    M = {k: (e, X[c]) for k, (e, c) in base_modelos().items()}
    return {**{k: v for k, v in M.items() if k in ("Logística completa", "Bosque aleatorio")}, **{k + " + satélite": (base_modelos()[k][0], XS) for k in ("Logística completa", "Bosque aleatorio")}} if SAT else M
ref_ok = X.ult_adultos.notna() & X.zona_adultos.notna(); g = pd.factorize(per)[0]
def evalua(ob, y, ref):
    fil, pred, dif = [], [], []
    zona = np.array([y[(dia <= t - H) & (dia > t - H - 60)].mean() if ((dia <= t - H) & (dia > t - H - 60)).any() else np.nan for t in dia])
    P = {}
    for an in range(2013, 2020):
        te = np.flatnonzero((d.anio == an) & ref_ok); tr = np.flatnonzero((dia <= dia[te].min() - H) & ref_ok)
        for m, (e, c) in modelos().items(): P.setdefault(m, np.full(len(d), np.nan))[te] = e.fit(c.iloc[tr], y[tr]).predict_proba(c.iloc[te])[:, 1]
    P["Última evaluación del lote"] = np.where(X.ult_adultos.notna(), X[ref], np.nan); P["Nivel reciente de la zona"] = zona
    P["Vecinos a menos de 1 km"] = X["vec_adultos" if ref == "ult_adultos" else "vec_salivas"].to_numpy()
    base = np.flatnonzero((d.anio >= 2013) & ref_ok & ~np.isnan(zona) & X.vec_adultos.notna())
    rng = np.random.default_rng(SEM); lb = lot[base]; gr = {l: base[lb == l] for l in np.unique(lb)}; ks = np.array(list(gr))
    B = [np.concatenate([gr[l] for l in rng.choice(ks, len(ks))]) for _ in range(200)]
    for m, p in P.items():
        prob = m not in ("Última evaluación del lote", "Vecinos a menos de 1 km"); b = [dentro(y[i], p[i], g[i]) for i in B]
        fil.append(dict(objetivo=ob, modelo=m, n=len(base), prevalencia=100*y[base].mean(), auc=roc_auc_score(y[base], p[base]), auc_mes=dentro(y[base], p[base], g[base]), inf=np.quantile(b, .025), sup=np.quantile(b, .975),
                        ap=average_precision_score(y[base], p[base]), brier=brier_score_loss(y[base], p[base]) if prob else np.nan))
        if prob:
            for an in range(2013, 2020):
                i = base[d.anio.to_numpy()[base] == an]; pred.append(dict(objetivo=ob, modelo=m, anio=an, n=len(i), observado=100*y[i].mean(), predicho=100*p[i].mean(), auc_mes=dentro(y[i], p[i], g[i])))
    if SAT:
        for m in ("Logística completa", "Bosque aleatorio"):
            q = [dentro(y[i], P[m + " + satélite"][i], g[i]) - dentro(y[i], P[m][i], g[i]) for i in B]; dif.append(dict(objetivo=ob, modelo=m, sin_satelite=dentro(y[base], P[m][base], g[base]), con_satelite=dentro(y[base], P[m + " + satélite"][base], g[base]), inf=np.quantile(q, .025), sup=np.quantile(q, .975)))
    return fil, pred, dif
R = Parallel(n_jobs=2)(delayed(evalua)(*q) for q in (("Adultos ≥ 0,2 por tallo", (A >= UMB).astype(int), "ult_adultos"), ("Salivas presentes", (S > 0).astype(int), "ult_salivas")))
fil, pred = R[0][0] + R[1][0], R[0][1] + R[1][1]
if SAT: z = pd.DataFrame(R[0][2] + R[1][2]); z["diferencia"] = z.con_satelite - z.sin_satelite; z.to_csv("resultados/prediccion_satelite.csv", index=False); print(z.round(4).to_string()); sys.exit()
r = pd.DataFrame(fil); r.to_csv("resultados/prediccion.csv", index=False); a = pd.DataFrame(pred); a.to_csv("resultados/prediccion_anual.csv", index=False)
pd.set_option("display.width", 250); print(r.round(3).to_string()); print(a[a.modelo.isin(["Logística simple", "Árboles potenciados"])].round(2).to_string())
