# Dinámica espacial y temporal del salivazo (*Aeneolamia varia*) y de los barrenadores del tallo en caña de azúcar, Valle del Cauca, Colombia (2007-2019)

**Luis Alberto Castillo Sanabria · Sergio Andrés Hernández Duarte**

Facultad de Ciencias Agrarias, Universidad Nacional de Colombia

*Manuscrito no sometido a revisión por pares.*

## Resumen

El salivazo *Aeneolamia varia* se detectó en el valle del río Cauca en 2007 y hoy es una de las principales plagas de la caña en Colombia. Se analizaron 12.809 evaluaciones de salivazo en 719 lotes (2009-2019) y 2.166 evaluaciones de barrenadores en 836 lotes (2007-2014), en cerca de 5.800 ha de cuatro municipios. Se usaron modelos aditivos con efectos de lote, estadística espacial con permutaciones que respetan el muestreo y predicción probada en años posteriores. La densidad de salivazo en 2017-2018 fue entre 6 y 17 veces la de 2010-2016, según la medida y la corrección por esfuerzo. Los lotes se parecieron entre sí hasta unos 3 km en adultos, con la mayor semejanza por debajo de 0,5 km. La función K de Ripley no distinguió los lotes con salivas de los demás, de modo que no mide dispersión del insecto en estos datos. El daño por *Diatraea* se cuadruplicó desde 2012 (razón 4,1; IC 95 %: 3,9-4,3), mientras que el de *Blastobasis graminea* aumentó 16 %. Ninguna asociación con el clima ni con el suelo resistió la corrección por comparaciones múltiples, y las imágenes de Landsat y Sentinel-2 no mejoraron la detección de lotes infestados, aunque más adultos se asociaron débilmente con menos agua en la hoja (r = -0,09). Tratar cada evaluación como independiente produjo 63 % de falsos positivos en las variables de suelo. Los modelos predictivos distinguieron los lotes infestados dentro de un mismo mes con un AUC de 0,73 a 0,76. El monitoreo del propio lote y de sus vecinos es la información más útil para decidir dónde revisar primero.

**Palabras clave:** *Aeneolamia varia*, *Diatraea*, *Blastobasis graminea*, caña de azúcar, análisis espacial, seudorreplicación, predicción.

## Abstract

The spittlebug *Aeneolamia varia* was detected in the Cauca River Valley in 2007 and is now a major sugarcane pest in Colombia. We analysed 12,809 spittlebug surveys in 719 fields (2009-2019) and 2,166 stem borer surveys in 836 fields (2007-2014), covering about 5,800 ha in four municipalities. We used additive models with field effects, spatial statistics with permutations that respect the sampling scheme, and forecasts tested on later years. Spittlebug density in 2017-2018 was 6 to 17 times that of 2010-2016, depending on the measure and the effort correction. Fields resembled each other up to about 3 km for adults, most strongly below 0.5 km. Ripley's K did not separate fields with nymphs from the rest, so it does not measure insect dispersal in these data. *Diatraea* damage rose fourfold from 2012 (ratio 4.1; 95% CI: 3.9-4.3), whereas *Blastobasis graminea* damage rose 16%. No association with climate or soil survived multiple-testing correction, and Landsat and Sentinel-2 images did not improve the detection of infested fields, although more adults were weakly associated with lower leaf water content (r = -0.09). Treating surveys as independent gave 63% false positives for soil variables. Forecasts ranked infested fields within the same month with an AUC of 0.73 to 0.76. Previous surveys of the field and its neighbours are the most useful information for deciding where to scout first.

**Keywords:** *Aeneolamia varia*, *Diatraea*, *Blastobasis graminea*, sugarcane, spatial analysis, pseudoreplication, forecasting.

## 1. Introducción

*Aeneolamia varia* (Hemiptera: Cercopidae) se detectó en el valle del Cauca en 2007 (Cuarán et al., 2012). Las ninfas se alimentan de las raíces, cubiertas de espuma, y los adultos succionan las hojas. En lotes de la variedad CC 01-1940 en El Cerrito, Valle del Cauca, la pérdida se estimó en 26,4 toneladas de caña por hectárea, 17 % del rendimiento esperado (Ramírez-Gil et al., 2023). Los barrenadores del género *Diatraea* forman un complejo de especies controlado durante más de cuatro décadas con parasitoides. *D. saccharalis* y *D. indigenella* son las especies principales, y los brotes de especies nuevas han elevado la presión de la plaga (Vargas et al., 2015).

Los ingenios acumulan años de monitoreo por lote que rara vez se analizan en conjunto. Esos datos tienen tres dificultades. El esfuerzo de muestreo cambia con el tiempo. Los lotes se visitan muchas veces, así que las filas no son independientes. Y la posición de los lotes ya está agrupada, con plaga o sin ella. Ignorar esto lleva a confundir el muestreo con la biología.

Trabajos previos describieron la agregación de *A. varia*. En Trinidad, Evans (1972) halló ninfas agregadas y adultos distribuidos al azar dentro del cultivo. En Colombia, Ramírez-Gil et al. (2023) encontraron agregación y alta dependencia espacial en la zona de El Cerrito. Falta conocer la escala de esa dependencia entre lotes a lo largo de una década, y cuánto ayuda a anticipar la infestación.

Este trabajo responde cuatro preguntas: (1) ¿cuánto cambiaron las dos plagas, descontado el muestreo?; (2) ¿a qué distancia se parecen los lotes?; (3) ¿hay evidencia de efectos del clima y del suelo?; (4) ¿se puede anticipar qué lotes estarán infestados?

## 2. Materiales y métodos

### 2.1 Zona y datos

Los lotes pertenecen a un ingenio y están en Andalucía, Tuluá, San Pedro y Buga (figura 1). El monitoreo de salivazo va de octubre de 2009 a julio de 2019. En cada evaluación se registran tallos, salivas y adultos como promedio de varios puntos del lote. Las densidades se expresan por tallo. Las evaluaciones de barrenadores se hicieron en la cosecha, de enero de 2007 a mayo de 2014, y registran entrenudos totales y entrenudos dañados por *Diatraea* y por *Blastobasis*.

![Figura 1](../figuras/fig01_zona.png)

*Figura 1. Municipios del estudio y evaluaciones por año.*

| Base | Registros originales | Sin repetidos | Analizados | Lotes |
|---|---|---|---|---|
| Salivazo, 2009-2019 | 13.059 | 12.922 | 12.809 | 719 |
| Barrenadores, 2007-2014 | 2.182 | 2.172 | 2.166 | 836 |

*Tabla 1. Depuración. Las evaluaciones del mismo lote y día se promediaron.*

El número de puntos muestreados no aparece en la base. Se dedujo de los promedios, como el menor denominador común de tallos, salivas y adultos, y se obtuvo en 69 % de las evaluaciones. La mediana pasó de 5 puntos en 2013 a 18 en 2018.

El suelo procede de un análisis por lote con 12 variables. El clima mensual combina la lluvia satelital CHIRPS (Funk et al., 2015), el pluviómetro del IDEAM en Tuluá, una estación diaria en el mismo municipio y el índice oceánico de El Niño (ONI) de la NOAA.

### 2.2 Tendencia

Se ajustaron modelos aditivos generalizados con distribución Tweedie para adultos y salivas por tallo (Wood, 2011). Incluyen tendencia, mes, edad del cultivo, número de corte, variedad, posición y un efecto aleatorio de lote. El aumento se midió como la razón entre la media ajustada de 2017-2018 y la de 2010-2016, con intervalos por simulación de los coeficientes. Como prueba de sensibilidad se repitió con conteos (binomial negativa) y con presencia, ambos corregidos por el número de puntos.

Los entrenudos dañados se analizaron con un modelo beta-binomial con efectos de año, mes, edad, corte y variedad, y lote aleatorio (Brooks et al., 2017). El mes de cambio se estimó por verosimilitud con 500 remuestreos de lotes.

### 2.3 Análisis espacial

Se calcularon cinco medidas:

- **K de Ripley** (Ripley, 1976; Baddeley y Turner, 2005) de los lotes con salivas, comparada con 199 repartos al azar de la etiqueta «con salivas» entre todos los lotes.
- **I de Moran** anual (Moran, 1950) y un correlograma por distancia, sobre los residuos promedio de cada lote después de descontar fecha, mes, edad, corte y variedad.
- **Prueba de Knox** (Knox y Bartlett, 1964) para pares de evaluaciones positivas cercanas en espacio y tiempo. La referencia fue repartir la presencia entre los lotes evaluados en el mismo mes, 199 veces.
- **SADIE** (Perry, 1995; Perry et al., 1999) por año, con el promedio de cada lote y 199 permutaciones. El índice Ia supera 1 cuando hay agrupación. Los lotes con índice local de 1,5 o más forman manchas; los de -1,5 o menos, claros. Los 36 valores de p se corrigieron en conjunto. A diferencia del correlograma, usa los promedios sin ajustar por mes ni edad.
- **Densidad kernel** gaussiana por año y por mes. La densidad de la plaga se dividió por la de los lotes evaluados, para que el mapa no muestre simplemente dónde hay más lotes. El ancho de banda, 1,25 km, se eligió por validación cruzada.

### 2.4 Clima y suelo

Para el clima se usaron anomalías mensuales de seis variables con rezagos de 0 a 6 meses, un efecto aleatorio por mes calendario de la serie y corrección por comparaciones múltiples (Benjamini y Hochberg, 1995). CHIRPS se comparó con el pluviómetro en 167 meses.

Para el suelo se compararon tres modelos: cada evaluación como dato independiente, con efecto de lote, y con efecto de lote y posición. El análisis usa las 7.189 evaluaciones de 436 lotes con todas las variables. Después se barajaron los suelos entre lotes, lo que elimina cualquier efecto real, y se contó cuántas veces cada modelo declaraba uno (300 repeticiones). Es una forma directa de medir la seudorreplicación (Hurlbert, 1984).

### 2.5 Predicción

Se predijeron dos eventos: adultos en 0,2 por tallo o más, un umbral de manejo usado en Colombia (Universidad de los Andes, s. f.), y presencia de salivas. Los modelos solo recibieron información con 30 días o más de antigüedad: última evaluación e historia del lote, vecinos a menos de 1 km, nivel de la zona, edad, corte, variedad, mes y clima. Se entrenó con el pasado y se probó en cada año de 2013 a 2019 (Roberts et al., 2017). Se compararon regresión logística, bosque aleatorio (Breiman, 2001) y árboles potenciados con tres reglas simples.

El área bajo la curva (AUC) se calculó de dos formas: con todos los meses juntos y entre lotes de un mismo mes. La segunda responde la pregunta práctica de qué lotes visitar primero.

### 2.6 Imágenes satelitales

Se procesaron dos series en Google Earth Engine (Gorelick et al., 2017). La primera son compuestos mensuales de Landsat 5, 7 y 8 a 30 m, de 2009 a 2019. La segunda son compuestos quincenales de Sentinel-2 a 20 m, de 2016 a 2019, en reflectancia al tope de la atmósfera y sin nubes según Cloud Score+. A cada lote se le asignó el promedio en 75 m alrededor de su posición de tres índices: NDVI (verdor), NDRE (borde rojo, solo Sentinel-2) y NDMI (agua en la hoja). Con Sentinel-2 se midió también la variación del NDVI dentro del lote. Todos se expresaron como diferencia con la mediana de la zona en la misma fecha. De ERA5-Land se tomó la humedad superficial del suelo.

De la plaga y de los índices se descontaron edad, corte, variedad, fecha y posición, y se correlacionaron los residuos, con imágenes de hasta tres meses (Landsat) o dos meses (Sentinel-2) antes y después de la evaluación. La edad del cultivo en cada imagen se dedujo de las evaluaciones del lote. Para medir el azar, la serie completa de cada lote se asignó a otro 999 veces. El valor de p se corrigió por todas las pruebas de cada grupo con el estadístico máximo. El análisis de Sentinel-2 se repitió solo con la variedad CC 01-1940.

La utilidad práctica se midió comparando el AUC dentro del mes con y sin satélite, en dos tareas: anticipar con 30 días, y detectar en el momento, a partir de edad, corte, variedad y mes. Las pruebas con Sentinel-2 se hicieron en semestres posteriores al entrenamiento, de 2018 a 2019.

## 3. Resultados

### 3.1 El salivazo aumentó mucho desde 2017

Las evaluaciones con adultos pasaron de 12 % en 2010 a 83 % en 2018, y las que tenían salivas, de 7 % a 48 % (figura 2). El aumento se mantiene en los tres modelos. Es menor cuando se mide como presencia corregida por esfuerzo.

| Medida | Adultos | Salivas |
|---|---|---|
| Densidad por tallo, todas las evaluaciones | 13,2 (12,0-14,4) | 11,7 (8,7-19,0) |
| Conteos con esfuerzo conocido | 10,0 (8,8-11,4) | 16,8 (12,8-21,9) |
| Presencia corregida por esfuerzo | 7,6 (6,6-8,7) | 6,0 (4,9-7,4) |

*Tabla 2. Veces que aumentó el salivazo en 2017-2018 respecto a 2010-2016 (IC 95 %).*

![Figura 2](../figuras/fig02_aumento.png)

*Figura 2. Evaluaciones con salivazo por año y aumento estimado.*

La variedad CC 01-1940 tuvo 1,9 veces más adultos (IC 95 %: 1,6-2,1) y 2,1 veces más salivas (1,8-2,6) que CC 85-92. V 71-51 mostró valores parecidos: 2,1 en ambos casos. Las salivas fueron más abundantes entre el segundo y tercer corte y hacia los 8 o 9 meses de edad. La expansión cubrió casi toda la zona: las celdas de 1 km con adultos en más de la mitad de las evaluaciones pasaron de 4 % en 2010-2012 a 96 % en 2018-2019 (figura 3).

![Figura 3](../figuras/fig05_mapas.png)

*Figura 3. Evaluaciones con adultos por celda de 1 km.*

### 3.2 Los lotes se parecen a corta distancia

La K de Ripley de los lotes con salivas nunca salió de la banda de permutación (figura 4a). La curva refleja dónde están los lotes. El correlograma sí muestra una señal propia de la plaga: la correlación en adultos fue 0,17 por debajo de 0,5 km, 0,07 entre 0,5 y 1 km, y nula desde los 3 km (figura 4b). En salivas fue más débil, 0,08 en la primera clase.

![Figura 4](../figuras/fig03_espacial.png)

*Figura 4. Agrupación de los lotes y semejanza de la infestación según la distancia.*

La I de Moran de los adultos fue significativa en los diez años, con valores de 0,07 a 0,21. La de las salivas fue menor y no se distinguió de cero en 2010, 2011 y 2012.

A menos de 0,5 km y 30 días hubo 1,37 veces más pares positivos de adultos que los esperados, y 1,75 veces más de salivas (figura 5). El exceso bajó a 1,10 y 1,17 entre 0,5 y 1 km. En adultos desapareció más allá de 1 km; en salivas quedó un exceso pequeño, de 4 a 7 %, entre 2 y 4 km. Sin controlar el muestreo, la prueba da 1,23 para las evaluaciones con adultos y 1,27 para todas las evaluaciones, con plaga o sin ella. Esa versión detecta el recorrido de los evaluadores.

![Figura 5](../figuras/fig04_knox.png)

*Figura 5. Prueba de Knox por distancia y tiempo.*

### 3.3 *Diatraea* se cuadruplicó desde 2012

Los entrenudos dañados por *Diatraea* pasaron de 0,56 % en 2011 a 1,67 % en 2012 y 2,65 % en 2014 (figura 6). La razón entre 2012-2014 y 2007-2011 fue 4,1 (IC 95 %: 3,9-4,3). El cambio se ubicó en mayo de 2012 (enero a junio de 2012). *Blastobasis* aumentó apenas 1,16 veces (1,11-1,21).

El daño de las dos especies se asoció dentro de una misma evaluación (rho de Spearman 0,43). Descontados año, mes, edad, corte y variedad, la asociación fue 0,60 (0,56-0,63).

Entre 2013 y 2014 se identificaron 587 larvas de *Diatraea*: 318 *D. saccharalis*, 258 *D. indigenella* y 11 *D. tabernella*.

![Figura 6](../figuras/fig07_barrenadores.png)

*Figura 6. Daño por barrenadores y especies de* Diatraea *identificadas.*

### 3.4 Sin evidencia firme de efectos del clima o del suelo

De 84 asociaciones con el clima, ocho tuvieron p < 0,05 y ninguna resistió la corrección (figura 7). La señal más repetida fue la del ONI: menos adultos cuando el Pacífico estaba más cálido, con razones de 0,75 a 0,78 por desviación estándar entre 0 y 3 meses de rezago. Queda como hipótesis.

![Figura 7](../figuras/fig09_clima.png)

*Figura 7. Asociación entre anomalías climáticas y densidad de salivazo.*

CHIRPS siguió al pluviómetro con una correlación de 0,73 en valores mensuales y 0,63 en anomalías. El error absoluto medio fue 39 mm al mes, con un sesgo de +11 mm.

Al tratar cada evaluación como independiente, siete de doce variables de suelo parecían afectar a los adultos. Con suelos barajados, ese modelo declaró efectos falsos en 63 % de las pruebas (IC 95 %: 57-68 %). Con el lote como unidad el error fue 6 %, cercano al 5 % esperado (figura 8). En ese modelo ninguna variable quedó por debajo de 0,05 tras la corrección. Fósforo, cobre y hierro quedaron muy cerca (p corregida = 0,054) y se alejaron al incluir la posición (0,20 o más).

![Figura 8](../figuras/fig06_suelo.png)

*Figura 8. Falsos positivos y efectos estimados del suelo.*

### 3.5 Predecir los lotes es posible, con límites

Con todos los meses juntos, los modelos parecen muy buenos, con AUC de hasta 0,87. Gran parte se debe a que la plaga subió: el nivel reciente de la zona, igual para todos los lotes, ya alcanza 0,78 a 0,82. Esa regla no sirve para escoger lotes, y dentro de un mismo mes vale 0,49 a 0,52 (figura 9).

| Modelo | Adultos ≥ 0,2: AUC total | Dentro del mes | Salivas: AUC total | Dentro del mes |
|---|---|---|---|---|
| Logística completa | 0,87 | 0,73 (0,71-0,75) | 0,85 | 0,76 (0,73-0,78) |
| Bosque aleatorio | 0,86 | 0,73 (0,71-0,75) | 0,85 | 0,76 (0,74-0,78) |
| Árboles potenciados | 0,85 | 0,71 (0,68-0,73) | 0,83 | 0,74 (0,71-0,75) |
| Logística simple | 0,85 | 0,67 (0,65-0,70) | 0,80 | 0,71 (0,69-0,73) |
| Última evaluación del lote | 0,77 | 0,67 (0,65-0,69) | 0,70 | 0,66 (0,64-0,68) |
| Vecinos a menos de 1 km | 0,84 | 0,64 (0,61-0,67) | 0,77 | 0,61 (0,58-0,64) |
| Nivel reciente de la zona | 0,82 | 0,52 (0,50-0,54) | 0,78 | 0,49 (0,48-0,51) |

*Tabla 3. Capacidad de predicción con 30 días de anticipación, 2013-2019 (n = 8.715).*

![Figura 9](../figuras/fig08_prediccion.png)

*Figura 9. Capacidad de predicción de modelos y reglas simples.*

El brote de 2017 se subestimó. Ese año 55 % de las evaluaciones superó el umbral de adultos; la logística simple anticipó 44 % y los árboles potenciados, 26 %.

### 3.6 Mapas anuales y dinámica mensual

El kernel muestra densidades de adultos bajas hasta 2016 y altas en casi toda la zona desde 2017 (figura 10). Las salivas tuvieron focos aislados en 2010 y 2011 y se extendieron en 2017 (figura 11). *Diatraea* aumentó en toda el área desde 2012 (figura 12). El [mapa dinámico](https://lcastillo9806.github.io/plagas-cana-valle-del-cauca/) permite recorrer la serie mes a mes.

![Figura 10](../figuras/fig10_kernel_adultos.png)

*Figura 10. Densidad kernel de adultos de salivazo.*

![Figura 11](../figuras/fig11_kernel_salivas.png)

*Figura 11. Densidad kernel de salivas.*

![Figura 12](../figuras/fig12_kernel_barrenadores.png)

*Figura 12. Densidad kernel del daño por barrenadores.*

Estos mapas describen tendencias generales de la zona. Con el ancho elegido, los lotes vecinos explican 7 % de la variación entre lotes de un mismo año en adultos y 1 a 3 % en las demás variables.

SADIE detectó agrupación de adultos en los diez años, con Ia de 1,54 a 2,96 (figura 13). En salivas fue significativa solo en 2012, 2014 y 2019 (figura 14). En *Diatraea* lo fue desde 2012, el mismo año de su aumento, y en *Blastobasis* en 2007 y de 2012 a 2014 (figura 15).

![Figura 13](../figuras/fig13_sadie_adultos.png)

*Figura 13. Manchas y claros de adultos según SADIE.*

![Figura 14](../figuras/fig14_sadie_salivas.png)

*Figura 14. Manchas y claros de salivas según SADIE.*

![Figura 15](../figuras/fig15_sadie_barrenadores.png)

*Figura 15. Manchas y claros de los barrenadores según SADIE.*

### 3.7 El satélite muestra una señal débil, sin utilidad para señalar lotes

El NDVI siguió el crecimiento de la caña en las dos series (figura 16a). Las posiciones y las imágenes, por tanto, corresponden. Los valores de Sentinel-2 son menores porque no tienen corrección atmosférica.

![Figura 16](../figuras/fig16_satelite.png)

*Figura 16. NDVI según la edad del cultivo y aporte del satélite a la predicción.*

Con Sentinel-2, los lotes con más adultos tuvieron menos agua en la hoja en la misma quincena (r = -0,09; p corregida = 0,014; figura 17). Fue la única de 72 pruebas que resistió la corrección. Los otros índices apuntaron en la misma dirección, sin alcanzarla. En las salivas ninguna relación fue significativa, y tampoco en el grupo de CC 01-1940, que tiene menos evaluaciones. Con Landsat ninguna de 28 pruebas resistió la corrección.

![Figura 17](../figuras/fig17_sentinel.png)

*Figura 17. Correlación entre la plaga y los índices de Sentinel-2 según el tiempo entre la evaluación y la imagen.*

Una correlación de -0,09 equivale a menos de 1 % de la variación entre evaluaciones. En la práctica no ayudó: al agregar Sentinel-2, el AUC cambió 0,001 al anticipar con 30 días y entre -0,009 y +0,007 al detectar en el momento, con intervalos que incluyen el cero. Landsat tampoco aportó.

La humedad del suelo de ERA5-Land no se asoció con la plaga en ningún rezago. Ese producto casi no varió en la zona ni siguió la lluvia (r = 0,06), así que no es una buena medida de la humedad de los lotes.

## 4. Discusión

**El aumento del salivazo es real y su causa sigue abierta.** El muestreo se intensificó, pero no explica el cambio. Coincide con el incremento reciente que Ramírez-Gil et al. (2023) señalan para el suroccidente del país. La mayor infestación de CC 01-1940 es una asociación observacional: la variedad no se asignó al azar y puede diferir en manejo, suelo o fecha de siembra. Un trabajo previo con estos datos relacionó el pico de 2017 con el fin de El Niño de 2015-2016. La serie contiene un solo episodio de esa magnitud, y con uno solo no se puede separar el efecto del clima de la expansión de una plaga recién llegada. La biología de la especie deja abierta la posibilidad: sus huevos pueden entrar en diapausa y resistir la sequía, y la población crece con rapidez al inicio de las lluvias (Morales, 1993).

**La escala útil de manejo es corta.** La semejanza entre lotes se concentra en el primer kilómetro. El radio de 7,8 km propuesto en aquel trabajo previo como distancia de dispersión provenía de la K de Ripley, que aquí describe la distribución de los lotes. La semejanza a corta distancia tampoco demuestra que el insecto se mueva de un lote a otro. Los lotes contiguos comparten manejo, variedad y suelo. SADIE y Moran coinciden en que la agrupación de adultos es constante y la de salivas, débil e irregular.

**El cambio en *Diatraea* coincide con lo descrito para el valle.** *D. tabernella* se registró por primera vez en la región en esos años (Vargas et al., 2013), y Aya et al. (2019) relacionaron el brote regional de especies nuevas con la resistencia de estas a dos parasitoides. En estos datos, sin embargo, *D. tabernella* fue 2 % de las larvas identificadas, y no hay identificaciones anteriores a 2013. El aumento local no puede atribuirse a un cambio de especies. La asociación entre *Diatraea* y *Blastobasis* es compatible con que una aproveche las galerías de la otra, pero también con tallos o lotes más susceptibles a ambas.

**La unidad de análisis cambia las conclusiones.** Cada lote tiene un solo análisis de suelo y una mediana de 16 evaluaciones. Contarlas como independientes multiplica los datos sin agregar información sobre el suelo. El resultado no descarta que el fósforo, el cobre o el hierro influyan; indica que estos datos no bastan para afirmarlo.

**El satélite no reemplaza el muestreo a esta escala.** La relación con el NDMI tiene sentido biológico, porque los adultos dañan las hojas y las ninfas, las raíces. También puede ser al revés, o deberse a que los lotes con menos agua difieren en manejo o riego. Ramírez-Gil et al. (2023) detectaron el daño con Sentinel-2 en una sola variedad y en otra zona. Aquí se intentó algo distinto y más difícil: ordenar cientos de lotes de distinta edad a partir de promedios por lote y conteos de insectos, no de síntomas. Para acercarse a ese resultado harían falta los límites de los lotes y una medida del daño foliar.

**Para el monitoreo**, la última evaluación del lote ya ordena los lotes casi tan bien como un modelo sencillo. Agregar historia, vecinos, edad y variedad mejora el AUC dentro del mes de 0,67 a 0,73 en adultos y de 0,66 a 0,76 en salivas. Eso alcanza para priorizar visitas y no para reemplazarlas. Los modelos tampoco anticipan la magnitud de un brote sin precedentes.

## 5. Limitaciones

- Los datos son observacionales. No incluyen aplicaciones de insecticidas, control biológico, riego ni producción, por lo que no se puede evaluar el manejo.
- No se sabe con qué criterio se escogieron los lotes evaluados. Si se visitaron más los infestados, el porcentaje de evaluaciones positivas exagera la infestación.
- El número de puntos es una deducción y falta en 31 % de los casos, sobre todo en 2015 y 2016.
- La estacionalidad se separa mal de la tendencia. Los intervalos por mes son amplios y no se interpretan.
- La serie de barrenadores termina en mayo de 2014. Ese año tiene solo 66 evaluaciones.
- La estación climática representa toda la zona. No capta diferencias entre lotes.
- Los índices satelitales de cada lote se tomaron en 75 m alrededor de su punto central, porque no se dispone de los límites. En lotes pequeños puede incluir vecinos.

## 6. Conclusiones

1. El salivazo fue entre 6 y 17 veces más abundante en 2017-2018 que en 2010-2016, y se extendió a casi toda la zona.
2. La infestación se parece entre lotes separados por menos de 1 km. A partir de 3 km no hay semejanza.
3. El daño por *Diatraea* se cuadruplicó desde 2012. El de *Blastobasis graminea* aumentó 16 %, y conviene informarlas por separado.
4. No hay evidencia firme de efectos del clima ni del suelo. Los del suelo dependían de contar varias veces el mismo lote. Las imágenes satelitales muestran una relación débil con los adultos, insuficiente para señalar lotes.
5. La historia del lote y la de sus vecinos permiten priorizar visitas con 30 días de anticipación, con una precisión moderada.

## Datos y código

El código está en este repositorio. Los datos por lote pertenecen al ingenio y no se publican; se incluyen agregados y mapas con posición relativa, sin coordenadas ni nombres.

## Agradecimientos

El trabajo partió del proyecto «Integración interinstitucional para la búsqueda de sistemas agrícolas sostenibles frente al cambio climático», de la Universidad Nacional de Colombia.

## Referencias

- Aya, V., Montoya-Lerma, J., Echeverri-Rubiano, C., Michaud, J. y Vargas, G. (2019). Host resistance to two parasitoids (Diptera: Tachinidae) helps explain a regional outbreak of novel *Diatraea* spp. stem borers (Lepidoptera: Crambidae) in Colombia sugarcane. *Biological Control*, 129, 18-23. https://doi.org/10.1016/j.biocontrol.2018.11.009
- Baddeley, A. y Turner, R. (2005). spatstat: An R package for analyzing spatial point patterns. *Journal of Statistical Software*, 12(6). https://doi.org/10.18637/jss.v012.i06
- Benjamini, Y. y Hochberg, Y. (1995). Controlling the false discovery rate: A practical and powerful approach to multiple testing. *Journal of the Royal Statistical Society B*, 57(1), 289-300. https://doi.org/10.1111/j.2517-6161.1995.tb02031.x
- Breiman, L. (2001). Random forests. *Machine Learning*, 45(1), 5-32. https://doi.org/10.1023/A:1010933404324
- Brooks, M. et al. (2017). glmmTMB balances speed and flexibility among packages for zero-inflated generalized linear mixed modeling. *The R Journal*, 9(2), 378-400. https://doi.org/10.32614/RJ-2017-066
- Cuarán, V., Castro Valderrama, U., Bustillo Pardey, A., Mesa Cobo, N., Ramírez Sánchez, G., Moreno Gil, C. y Gómez Laverde, L. (2012). Method to evaluate spittlebug (Hemiptera: Cercopidae) damage on sugar cane *Saccharum* spp. *Revista Colombiana de Entomología*, 38(2), 171-176. https://doi.org/10.25100/socolen.v38i2.8986
- Evans, D. (1972). The spatial distribution and sampling of *Aeneolamia varia saccharina* and *A. postica jugata* (Homoptera: Cercopidae). *Entomologia Experimentalis et Applicata*, 15(3), 305-318. https://doi.org/10.1111/j.1570-7458.1972.tb00214.x
- Funk, C. et al. (2015). The climate hazards infrared precipitation with stations: a new environmental record for monitoring extremes. *Scientific Data*, 2, 150066. https://doi.org/10.1038/sdata.2015.66
- Gorelick, N. et al. (2017). Google Earth Engine: Planetary-scale geospatial analysis for everyone. *Remote Sensing of Environment*, 202, 18-27. https://doi.org/10.1016/j.rse.2017.06.031
- Hurlbert, S. (1984). Pseudoreplication and the design of ecological field experiments. *Ecological Monographs*, 54(2), 187-211. https://doi.org/10.2307/1942661
- Knox, E. y Bartlett, M. (1964). The detection of space-time interactions. *Applied Statistics*, 13(1), 25-30. https://doi.org/10.2307/2985220
- Morales, J. (1993). Egg diapause and pest management of *Aeneolamia varia* (Homoptera: Cercopidae) in Venezuela. *Environmental Entomology*, 22(5), 1092-1095. https://doi.org/10.1093/ee/22.5.1092
- Moran, P. (1950). Notes on continuous stochastic phenomena. *Biometrika*, 37(1/2), 17-23. https://doi.org/10.2307/2332142
- Perry, J. (1995). Spatial analysis by distance indices. *Journal of Animal Ecology*, 64(3), 303-314. https://doi.org/10.2307/5892
- Perry, J., Winder, L., Holland, J. y Alston, R. (1999). Red-blue plots for detecting clusters in count data. *Ecology Letters*, 2(2), 106-113. https://doi.org/10.1046/j.1461-0248.1999.22057.x
- Ramírez-Gil, J., León-Rueda, W., Castro-Franco, M. y Vargas, G. (2023). Population dynamics and estimation of damage of the spittlebug *Aeneolamia varia* on sugarcane in Colombia by using remote sensing and machine learning tools. *Sugar Tech*, 25(5), 1115-1133. https://doi.org/10.1007/s12355-023-01247-2
- Ripley, B. (1976). The second-order analysis of stationary point processes. *Journal of Applied Probability*, 13(2), 255-266. https://doi.org/10.1017/S0021900200094328
- Roberts, D. et al. (2017). Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. *Ecography*, 40(8), 913-929. https://doi.org/10.1111/ecog.02881
- Universidad de los Andes (s. f.). El salivazo de la caña de azúcar. https://aneia.uniandes.edu.co/el-salivazo-de-la-cana-de-azucar
- Vargas, G., Gómez, L. y Michaud, J. (2015). Sugarcane stem borers of the Colombian Cauca River Valley: Current pest status, biology, and control. *Florida Entomologist*, 98(2), 728-735. https://doi.org/10.1653/024.098.0249
- Vargas, G., Lastra, L. y Solís, M. (2013). First record of *Diatraea tabernella* (Lepidoptera: Crambidae) in the Cauca River Valley of Colombia. *Florida Entomologist*, 96(3), 1198-1201. https://doi.org/10.1653/024.096.0367
- Wood, S. (2011). Fast stable restricted maximum likelihood and marginal likelihood estimation of semiparametric generalized linear models. *Journal of the Royal Statistical Society B*, 73(1), 3-36. https://doi.org/10.1111/j.1467-9868.2010.00749.x
