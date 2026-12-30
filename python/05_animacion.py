"""Mapa dinámico: GIF (figuras/mapa_dinamico.gif) y página interactiva (docs/index.html)."""
import json, base64, numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap; from PIL import Image
J = json.load(open("resultados/kernel_mensual.json")); M = J["meses"]; TIN, SUA = "#191919", "#666666"; R = ["#e6f1fe", "#cce3fd", "#9dc8f7", "#6aabf1", "#2370cd", "#0e3d7e"]; cm = LinearSegmentedColormap.from_list("a", R); cm.set_bad("#f6f7f9")
CAP = {"adultos": ("Salivazo: adultos por tallo", 1), "salivas": ("Salivazo: salivas por tallo", 1), "diatraea": ("Diatraea: entrenudos dañados (%)", 0), "blastobasis": ("Blastobasis: entrenudos dañados (%)", 0)}; MES = "ene feb mar abr may jun jul ago sep oct nov dic".split(); co = lambda x: f"{x:g}".replace(".", ",")
plt.rcParams.update({"font.family": "Segoe UI", "text.color": TIN, "axes.edgecolor": "#cccccc", "xtick.color": SUA, "ytick.color": SUA, "font.size": 9})
fig = plt.figure(figsize=(11, 5.6), dpi=90); ext = [J["x0"] - .125, J["x0"] + J["nx"]*.25 - .125, J["y0"] - .125, J["y0"] + J["ny"]*.25 - .125]; obj = {}
fig.text(.02, .945, "Salivazo y barrenadores de la caña, mes a mes", fontsize=14, weight="bold"); rot = fig.text(.98, .945, "", fontsize=16, weight="bold", ha="right", color="#2370cd")
fig.text(.02, .015, "Fuente: monitoreo del ingenio, 2007-2019. Densidad kernel (1,25 km y 2 meses) dividida por la de lotes evaluados. Posición relativa, sin coordenadas.", fontsize=7.5, color=SUA)
for i, (v, (t, _)) in enumerate(CAP.items()):
    c = J["capas"][v]; x0 = .02 + i*.245; a = fig.add_axes([x0, .36, .225, .5]); a.set_title(t, fontsize=9.5, loc="left", weight="bold"); im = a.imshow(np.full((J["ny"], J["nx"]), np.nan), origin="lower", extent=ext, cmap=cm, vmin=0, vmax=1, interpolation="nearest"); a.set_xticks([]); a.set_yticks([]); [q.set_visible(False) for q in a.spines.values()]
    av = a.text(.5, .5, "Sin datos en este mes", transform=a.transAxes, ha="center", color=SUA); k = fig.add_axes([x0, .325, .225, .018]); k.imshow(np.linspace(0, 1, 200)[None], aspect="auto", cmap=cm, extent=[0, 1, 0, 1]); k.set_yticks([]); tk = [0, .1, .5, 1, 2] if c["tope"] == 2 else [0, .5, 1, 2, 4]; k.set_xticks([np.sqrt(z/c["tope"]) for z in tk], [co(z) for z in tk], fontsize=7.5); k.tick_params(length=0); [q.set_visible(False) for q in k.spines.values()]
    s = fig.add_axes([x0 + .012, .1, .21, .15]); y = np.array([np.nan if q is None else q for q in c["serie"]]); s.plot(range(len(M)), y, color="#257de0", lw=1.3); s.set_xlim(0, len(M)); s.set_ylim(0, np.nanmax(y)*1.15); s.set_xticks([12*q for q in range(0, 13, 3)], [str(2007 + q) for q in range(0, 13, 3)], fontsize=7.5); s.tick_params(length=0, labelsize=7.5); s.yaxis.set_major_formatter(lambda z, _: co(round(z, 2))); [s.spines[q].set_visible(False) for q in ("top", "right", "left")]; s.set_title("Promedio de la zona", fontsize=8, color=SUA, loc="left"); obj[v] = im, av, s.axvline(0, color="#f47230", lw=1.4)
Q = []
for m in range(len(M)):
    rot.set_text(f"{MES[int(M[m][5:]) - 1]} {M[m][:4]}")
    for v, (im, av, li) in obj.items():
        f = J["capas"][v]["cuadros"][m]; av.set_visible(f is None); li.set_xdata([m, m]); q = np.full(J["nx"]*J["ny"], np.nan) if f is None else np.frombuffer(base64.b64decode(f), np.uint8).astype(float); im.set_data(np.ma.masked_invalid(np.where(q == 255, np.nan, q/250).reshape(J["ny"], J["nx"])))
    fig.canvas.draw(); Q.append(Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[..., :3].copy()))
pal = Q[130].quantize(96, dither=Image.Dither.NONE); G = [q.quantize(palette=pal, dither=Image.Dither.NONE) for q in Q]; G[0].save("figuras/mapa_dinamico.gif", save_all=True, append_images=G[1:], duration=[160]*(len(G) - 1) + [2500], loop=0, optimize=False); print("cuadros", len(G))
html = open("python/plantilla_mapa.html", encoding="utf-8").read().replace("/*DATOS*/null", json.dumps(J, separators=(",", ":"))); open("docs/index.html", "w", encoding="utf-8").write(html)
