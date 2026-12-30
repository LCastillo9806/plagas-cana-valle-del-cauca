# Salivazo y barrenadores de la caña de azúcar en el Valle del Cauca

Análisis de 12 años de monitoreo de *Aeneolamia varia*, *Diatraea* spp. y *Blastobasis graminea* en cerca de 5.800 ha de caña comercial. Mide cuánto aumentaron las plagas, a qué distancia se parecen los lotes y si es posible anticipar cuáles estarán infestados. Código en R y Python.

![Aumento del salivazo](figuras/fig02_aumento.png)

## Qué encontró

1. **El salivazo fue entre 6 y 17 veces más abundante en 2017-2018 que en 2010-2016**, aun descontando que el muestreo se intensificó.
2. **La infestación se parece entre lotes a menos de 1 km.** Desde los 3 km ya no hay semejanza.
3. **El daño por *Diatraea* se cuadruplicó desde 2012.** El de *Blastobasis* aumentó 16 %.
4. **No hay evidencia firme de efectos del clima ni del suelo.** Contar cada visita al lote como dato independiente da 63 % de falsos positivos en el suelo.
5. **Se pueden priorizar lotes con 30 días de anticipación**, con precisión moderada (AUC de 0,73 a 0,76 entre lotes de un mismo mes).

![Predicción](figuras/fig08_prediccion.png)

## Documentos

- Artículo: [Markdown](docs/ARTICULO.md) · [PDF](docs/ARTICULO.pdf)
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
| `gee/` | Descarga opcional desde Google Earth Engine (sin ejecutar) |
| `datos/` | Agregados mensuales y clima |
| `resultados/` | Tablas en CSV |
| `figuras/` | Figuras a 300 ppp |
| `docs/` | Artículo y manual técnico |

## Autores

Sergio Andrés Hernández Duarte y Luis Alberto Castillo Sanabria
