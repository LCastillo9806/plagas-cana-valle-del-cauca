"""¿Se puede anticipar qué lotes tendrán salivazo? Solo se usa información con 30 días o más de antigüedad
y se prueba siempre en un año posterior a los de entrenamiento."""
import numpy as np, pandas as pd
from joblib import Parallel, delayed
from scipy.stats import rankdata
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, brier_score_loss, roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
SEM, H, UMB = 2026, 30, 0.2                      # horizonte en días y umbral de adultos por tallo
d = pd.read_csv("privado/salivazo.csv", parse_dates=["fecha"]).dropna(subset=["x_km"]).sort_values(["fecha", "lote"]).reset_index(drop=True)
d["anio"], d["mes"] = d.fecha.dt.year, d.fecha.dt.month
dia = (d.fecha - pd.Timestamp("2009-01-01")).dt.days.to_numpy(); xy = d[["x_km", "y_km"]].to_numpy(); lot = pd.factorize(d.lote)[0]
A, S = d.adultos.to_numpy(), d.salivas.to_numpy(); la, ls = np.log1p(A), (S > 0).astype(float)
F = np.full((len(d), 10), np.nan)
for i in range(len(d)):
    n = np.searchsorted(dia, dia[i] - H, side="right")          # todo lo observado hace 30 días o más
    if n == 0: continue
    mio = np.flatnonzero(lot[:n] == lot[i]); a = np.searchsorted(dia, dia[i] - H - 60)
    rec = np.arange(a, n); rec = rec[lot[rec] != lot[i]]
    if len(mio): F[i, :5] = la[mio[-1]], ls[mio[-1]], dia[i] - dia[mio[-1]], la[mio].mean(), ls[mio].mean()
    if len(rec):
        F[i, 5:7] = la[rec].mean(), ls[rec].mean()
        v = rec[np.hypot(*(xy[rec] - xy[i]).T) < 1]
        if len(v): F[i, 7:10] = la[v].mean(), ls[v].mean(), len(v)
N = ["ult_adultos", "ult_salivas", "dias_desde", "hist_adultos", "hist_salivas", "zona_adultos", "zona_salivas", "vec_adultos", "vec_salivas", "vec_n"]
X = pd.DataFrame(F, columns=N); X["edad"], X["corte"] = d.edad, d.corte; X["sen"], X["cos"] = np.sin(2*np.pi*d.mes/12), np.cos(2*np.pi*d.mes/12)
for v in d.variedad.unique(): X["var_" + v] = (d.variedad == v).astype(float)
k = pd.read_csv("datos/clima_mensual.csv").set_index("periodo"); per = d.fecha.dt.to_period("M")
k["lluvia3"], k["tmed3"] = k.lluvia_ideam.rolling(3, min_periods=2).mean(), k.tmed.rolling(3, min_periods=2).mean()
for v in ("lluvia3", "tmed3", "oni"): X[v] = k[v].reindex((per - 2).astype(str)).to_numpy()
simple = ["ult_adultos", "ult_salivas", "zona_adultos", "zona_salivas", "sen", "cos"]
def modelos():
    L = lambda: make_pipeline(SimpleImputer(strategy="median", keep_empty_features=True), StandardScaler(), LogisticRegression(max_iter=2000))
    return {"Logística simple": (L(), simple), "Logística completa": (L(), list(X)),
            "Bosque aleatorio": (make_pipeline(SimpleImputer(strategy="median", keep_empty_features=True), RandomForestClassifier(500, min_samples_leaf=10, n_jobs=3, random_state=SEM)), list(X)),
            "Árboles potenciados": (HistGradientBoostingClassifier(max_iter=200, learning_rate=.05, max_leaf_nodes=15, min_samples_leaf=40, l2_regularization=1, random_state=SEM), list(X))}
def dentro(y, p, g):                                # AUC dentro de cada mes: ¿ordena bien los lotes en un mismo mes?
    o = np.argsort(g, kind="stable"); y, p, g = y[o], p[o], g[o]; num = den = 0.0
    for a, b in zip(*(lambda c: (np.r_[0, c], np.r_[c, len(g)]))(np.flatnonzero(g[1:] != g[:-1]) + 1)):
        yy = y[a:b]; n1 = int(yy.sum()); n0 = len(yy) - n1
        if n1 and n0: num += rankdata(p[a:b])[yy == 1].sum() - n1 * (n1 + 1) / 2; den += n1 * n0
    return num / den
ref_ok = X.ult_adultos.notna() & X.zona_adultos.notna(); g = pd.factorize(per)[0]
def evalua(ob, y, ref):
    fil, pred = [], []
    zona = np.array([y[(dia <= t - H) & (dia > t - H - 60)].mean() if ((dia <= t - H) & (dia > t - H - 60)).any() else np.nan for t in dia])
    P = {}
    for an in range(2013, 2020):
        te = np.flatnonzero((d.anio == an) & ref_ok); tr = np.flatnonzero((dia <= dia[te].min() - H) & ref_ok)
        for m, (e, c) in modelos().items(): P.setdefault(m, np.full(len(d), np.nan))[te] = e.fit(X[c].iloc[tr], y[tr]).predict_proba(X[c].iloc[te])[:, 1]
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
    return fil, pred
R = Parallel(n_jobs=2)(delayed(evalua)(*q) for q in (("Adultos ≥ 0,2 por tallo", (A >= UMB).astype(int), "ult_adultos"), ("Salivas presentes", (S > 0).astype(int), "ult_salivas")))
fil, pred = R[0][0] + R[1][0], R[0][1] + R[1][1]
r = pd.DataFrame(fil); r.to_csv("resultados/prediccion.csv", index=False); a = pd.DataFrame(pred); a.to_csv("resultados/prediccion_anual.csv", index=False)
pd.set_option("display.width", 250); print(r.round(3).to_string()); print(a[a.modelo.isin(["Logística simple", "Árboles potenciados"])].round(2).to_string())
