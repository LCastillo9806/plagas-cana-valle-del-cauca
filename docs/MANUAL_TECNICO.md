# Manual técnico

## Requisitos

R 4.1 o posterior y Python 3.10 o posterior.

```r
install.packages(c("mgcv", "data.table", "glmmTMB", "spatstat.geom", "spatstat.explore",
                   "spdep", "sf", "ggplot2", "patchwork", "ggspatial", "epiphy", "terra"))
```

```
pip install pandas numpy scipy scikit-learn python-calamine matplotlib pillow earthengine-api
```

## Ejecución

```
python ejecutar_todo.py
```

Tarda unos veinte minutos. Usa hasta ocho procesos en paralelo. Si `Rscript` no está en el PATH, indique su ruta en la variable de entorno `RSCRIPT`.

**El análisis completo necesita los datos originales del ingenio, que no se publican.** La variable `CANA_CRUDO` indica la carpeta donde están. Con lo que hay en el repositorio se pueden repetir `R/05_lluvia.R` y las figuras 1 a 4, 6 a 9 y 16:

```
Rscript R/08_figuras.R 1 2 3 4 6 7 8 9 16
```

Los números son los de los archivos de `figuras/`. También se repiten los mapas de kernel y el mapa dinámico:

```
Rscript R/10_mapas.R kernel
python python/05_animacion.py
```

## Datos incluidos

| Archivo | Contenido |
|---|---|
| `datos/salivazo_mensual.csv` | Evaluaciones, lotes, positivos y promedios por mes, 2009-2019 |
| `datos/barrenadores_mensual.csv` | Entrenudos evaluados y dañados por mes, 2007-2014 |
| `datos/clima_mensual.csv` | CHIRPS, IDEAM, estación de Tuluá y ONI, 2006-2019 |
| `datos/clima_gee.csv` | CHIRPS, ERA5-Land y NDVI promedio de la zona, 2006-2019 |
| `datos/limites/valle.geojson` | Municipios del Valle del Cauca (GADM 4.1, uso no comercial) |

`python/01_preparar.py` cambia el nombre de cada lote por un código al azar y las coordenadas por distancias en kilómetros al centro de la zona. La tabla de equivalencias queda en `privado/`, que no se sube.

## Pasos

| Script | Qué hace | Resultados |
|---|---|---|
| `python/01_preparar.py` | Depura, deduce el esfuerzo y anonimiza | `depuracion.csv` |
| `python/02_clima.py` | Descarga y une las series de clima | `datos/clima_mensual.csv` |
| `R/01_temporal.R` | Tendencia, edad, corte y variedad | `salivazo_*.csv` |
| `R/02_clima.R` | 84 asociaciones con el clima, con rezagos | `salivazo_clima.csv` |
| `R/03_espacial.R` | Ripley, Moran, correlograma y persistencia | `ripley.csv`, `moran_anual.csv`, `correlograma.csv`, `persistencia.csv` |
| `R/04_barrenadores.R` | Daño por *Diatraea* y *Blastobasis* | `barrenadores_*.csv` |
| `R/05_lluvia.R` | CHIRPS frente al pluviómetro | `lluvia_validacion.csv` |
| `R/06_espacio_tiempo.R` | Prueba de Knox | `knox.csv`, `knox_ingenuo.csv` |
| `R/07_suelo.R` | Efectos del suelo y falsos positivos | `suelo_*.csv` |
| `python/03_prediccion.py` | Predicción a 30 días | `prediccion.csv`, `prediccion_anual.csv` |
| `R/08_figuras.R` | Figuras 1 a 9 y 16 | `figuras/` |
| `R/09_sadie.R` | SADIE para cuatro variables y todos los años | `sadie.csv` |
| `python/04_kernel.py` | Densidad kernel por año y por mes | `kernel_*.csv`, `kernel_mensual.json` |
| `R/10_mapas.R` | Mapas de kernel y SADIE | `figuras/fig10` a `fig15` |
| `python/05_animacion.py` | Mapa dinámico | `figuras/mapa_dinamico.gif`, `docs/index.html` |
| `gee/clima_gee.py` | CHIRPS, ERA5-Land y NDVI de la zona, desde Earth Engine | `datos/clima_gee.csv` |
| `gee/ndvi_gee.py` | Mapas mensuales de NDVI y NDMI de Landsat | `privado/landsat/` |
| `R/11_satelite.R` | Relación de los índices y la humedad del suelo con la plaga | `ndvi_edad.csv`, `satelite_*.csv`, `humedad_suelo.csv` |
| `python/03_prediccion.py --satelite` | Predicción con y sin índices satelitales | `prediccion_satelite.csv` |

## Google Earth Engine

Hace falta una cuenta y un proyecto registrado (gratis para uso académico):

```
earthengine authenticate
python gee/clima_gee.py ID_DEL_PROYECTO
python gee/ndvi_gee.py ID_DEL_PROYECTO
Rscript R/11_satelite.R
python python/03_prediccion.py --satelite
Rscript R/08_figuras.R 16
```

`ndvi_gee.py` descarga mapas de la zona completa, unos 320 MB en dos minutos. El cruce con los lotes se hace en el equipo, sin enviar su ubicación a Google.

La lluvia CHIRPS de los modelos de clima viene del servidor del IRI (Universidad de Columbia). La de Earth Engine se usó como control y coincide (r = 0,995).

## Decisiones

- **Tweedie.** Las densidades son promedios con muchos ceros, no conteos enteros. Un modelo de Poisson no corresponde.
- **Lote como efecto aleatorio.** Cada lote tiene una mediana de 16 evaluaciones y un solo análisis de suelo.
- **Esfuerzo deducido.** Un promedio de 13,4286 tallos solo es posible con 7 puntos o un múltiplo. El número se acepta únicamente si los tallos lo revelan, para que no dependa de la plaga.
- **Referencia del Knox.** La presencia se reparte dentro de cada mes. Así se respeta qué lotes se visitaron y cuándo.
- **Kernel dividido por los lotes.** Un kernel de la plaga sin dividir repite el mapa de los lotes. El mapa mensual suma un kernel en el tiempo, de 2 meses.
- **SADIE con enteros.** El método pide conteos: las densidades y porcentajes se multiplicaron por 100 y se redondearon.
- **Permutación de las series satelitales.** El NDVI de un lote cambia despacio, y un efecto aleatorio de lote no evita los falsos positivos. Por eso se intercambian series completas entre lotes.
- **AUC dentro del mes.** El AUC global premia saber que 2018 fue peor que 2013. Dentro del mes solo cuenta ordenar bien los lotes.
- **Mes en el modelo de clima.** El clima es igual para toda la zona, así que cada mes aporta un dato, no cientos.

## Comprobaciones

- Los títulos de las figuras 2 a 4, 6 a 9 y 16 se comprueban con `stopifnot` antes de dibujar.
- El análisis se ejecutó dos veces y las tablas coincidieron.
- Las referencias con DOI se verificaron en Crossref.
- El valor -999 del IDEAM (julio de 2013) se trata como dato faltante.

## Cambios respecto al trabajo original

| Original (2022) | Ahora |
|---|---|
| «Adultos» y «larvas» de *Diatraea* | Son dos especies: *Diatraea* spp. y *Blastobasis graminea*, según la hoja de campo |
| Radio de dispersión de 7,8 km con la K de Ripley | La curva es la de los lotes; la semejanza real se concentra en el primer kilómetro |
| Knox sin controlar el muestreo | Permutación dentro de cada mes |
| Efectos del suelo con cada evaluación como dato | Lote como unidad y tasa de falsos positivos medida |
| SADIE y kernel sin corregir comparaciones ni ubicación de los lotes | SADIE con p corregida y kernel relativo a los lotes evaluados |
| Relación visual con el clima | 84 pruebas con rezagos y corrección |
| Un archivo de lluvia CHIRPS con coordenadas de Nepal | Lluvia descargada para la zona y comparada con el pluviómetro |
| Sin prueba de predicción | Validación en años posteriores frente a reglas simples |
