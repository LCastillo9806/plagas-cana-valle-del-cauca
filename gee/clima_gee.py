"""Clima y vegetación mensual desde Google Earth Engine (requiere cuenta: `earthengine authenticate`).

Uso: python gee/clima_gee.py ID_DEL_PROYECTO
CHIRPS (lluvia), ERA5-Land (temperatura y humedad del suelo) y MODIS (NDVI), promediados en la zona de estudio."""
import sys, ee, pandas as pd
ee.Initialize(project=sys.argv[1]); ZONA = ee.Geometry.Rectangle([-76.35, 3.95, -76.15, 4.25]); INI, FIN = "2006-01-01", "2020-01-01"
def tabla(col, escala, banda=None):
    f = lambda im: ee.Feature(None, im.reduceRegion(ee.Reducer.mean(), ZONA, escala)).set("periodo", im.date().format("YYYY-MM"))
    return pd.DataFrame([x["properties"] for x in col.map(f).getInfo()["features"]])
meses = ee.List.sequence(0, 167).map(lambda n: ee.Date(INI).advance(n, "month"))
diario = ee.ImageCollection("UCSB-CHG/CHIRPS/DAILY").filterBounds(ZONA)
lluvia = ee.ImageCollection(meses.map(lambda m: diario.filterDate(m, ee.Date(m).advance(1, "month")).sum().rename("chirps_mm").set("system:time_start", ee.Date(m).millis())))
era = ee.ImageCollection("ECMWF/ERA5_LAND/MONTHLY_AGGR").filterDate(INI, FIN).select(["temperature_2m", "volumetric_soil_water_layer_1"], ["temp_k", "agua_suelo"])
ndvi = ee.ImageCollection("MODIS/061/MOD13A3").filterDate(INI, FIN).select("NDVI").map(lambda im: im.multiply(1e-4).copyProperties(im, ["system:time_start"]))
t = tabla(lluvia, 5566).merge(tabla(era, 11132), on="periodo").merge(tabla(ndvi, 1000), on="periodo"); t["temp_c"] = t.pop("temp_k") - 273.15
t.sort_values("periodo").to_csv("datos/clima_gee.csv", index=False); print(t.describe().round(3))
