# Salivazo y barrenadores de la caña de azúcar en el Valle del Cauca

Análisis de 12 años de monitoreo de *Aeneolamia varia*, *Diatraea* spp. y *Blastobasis graminea* en cerca de 5.800 ha de caña comercial. Mide cuánto aumentaron las plagas, a qué distancia se parecen los lotes y si es posible anticipar cuáles estarán infestados. Código en R, Python y Google Earth Engine.

![Mapa dinámico](figuras/mapa_dinamico.gif)

**[Abrir el mapa interactivo](https://lcastillo9806.github.io/plagas-cana-valle-del-cauca/)**: recorre la serie mes a mes, de 2007 a 2019.

## Qué encontró

1. **El salivazo fue entre 6 y 17 veces más abundante en 2017-2018 que en 2010-2016**, aun descontando que el muestreo se intensificó.
2. **La infestación se parece entre lotes a menos de 1 km.** Desde los 3 km ya no hay semejanza.
3. **Los adultos estuvieron agrupados todos los años** según SADIE (Ia de 1,54 a 2,96); las salivas, solo en tres de diez.
4. **El daño por *Diatraea* se cuadruplicó desde 2012.** El de *Blastobasis* aumentó 16 %.
5. **No hay evidencia firme de efectos del clima ni del suelo.** Contar cada visita al lote como dato independiente da 63 % de falsos positivos en el suelo.
6. **El satélite no basta para señalar lotes infestados.** En Sentinel-2, más adultos se asocian con algo menos de agua en la hoja (r = -0,09), pero agregar imágenes no mejora la predicción.
7. **Se pueden priorizar lotes con 30 días de anticipación**, con precisión moderada (AUC de 0,73 a 0,76 entre lotes de un mismo mes).

![Aumento del salivazo](figuras/fig02_aumento.png)

![SADIE de adultos](figuras/fig13_sadie_adultos.png)

![Sentinel-2](figuras/fig17_sentinel.png)

## Documentos

- Artículo: [Markdown](docs/ARTICULO.md) · [PDF](docs/ARTICULO.pdf)
- [Mapa interactivo](https://lcastillo9806.github.io/plagas-cana-valle-del-cauca/)
- Manual técnico: [Markdown](docs/MANUAL_TECNICO.md) · [PDF](docs/MANUAL_TECNICO.pdf)

## Cómo reproducirlo

```
python ejecutar_todo.py
```

Requiere los datos originales por lote, que pertenecen al ingenio y no se publican. Con los archivos incluidos se pueden repetir casi todas las figuras; el manual técnico indica cómo.

## Contenido

| Carpeta | Contenido |
|---|---|
| `R/`, `python/` | Scripts, numerados |
| `gee/` | Descarga de clima, Landsat y Sentinel-2 desde Google Earth Engine |
| `datos/` | Agregados mensuales y clima |
| `resultados/` | Tablas en CSV |
| `figuras/` | Figuras a 300 ppp |
| `docs/` | Artículo y manual técnico |

## Autores

Luis Alberto Castillo Sanabria y Sergio Andrés Hernández Duarte
