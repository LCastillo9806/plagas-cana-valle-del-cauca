"""Variables para predecir: solo información con 30 días o más de antigüedad."""
import sys, numpy as np, pandas as pd
from scipy.stats import rankdata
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
def dentro(y, p, g):                                # AUC dentro de cada mes: ¿ordena bien los lotes en un mismo mes?
    o = np.argsort(g, kind="stable"); y, p, g = y[o], p[o], g[o]; num = den = 0.0
    for a, b in zip(*(lambda c: (np.r_[0, c], np.r_[c, len(g)]))(np.flatnonzero(g[1:] != g[:-1]) + 1)):
        yy = y[a:b]; n1 = int(yy.sum()); n0 = len(yy) - n1
        if n1 and n0: num += rankdata(p[a:b])[yy == 1].sum() - n1 * (n1 + 1) / 2; den += n1 * n0
    return num / den
