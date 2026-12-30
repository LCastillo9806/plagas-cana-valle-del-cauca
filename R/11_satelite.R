# Landsat (30 m) y ERA5-Land: ¿la vegetación del lote o la humedad del suelo se relacionan con el salivazo?
source("R/00_config.R"); suppressPackageStartupMessages({ library(terra); library(parallel) })
pos <- fread("privado/posiciones.csv")[!is.na(lon)]; f <- list.files("privado/landsat", "tif$", full.names = TRUE); v <- buffer(project(vect(pos, c("lon", "lat"), crs = "EPSG:4326"), "EPSG:32618"), 75)
# 1. Valor de cada lote y mes: promedio en 75 m de radio, si al menos la mitad de los píxeles es válida
r0 <- rast(f[1])[[1]]; ce <- as.data.table(cells(r0, v)); setnames(ce, c("ID", "cell")); N <- rbindlist(lapply(f, \(g) { m <- as.matrix(rast(g))[ce$cell, ]; m[m < -10000] <- NA; m <- m / 1e4; data.table(ID = ce$ID, ndvi = m[, 1], ndmi = m[, 2])[, .(ndvi = mean(ndvi, na.rm = TRUE), ndmi = mean(ndmi, na.rm = TRUE), ok = mean(!is.na(ndvi))), ID][ok >= .5, .(lote = pos$lote[ID], ym = sub(".tif", "", basename(g), fixed = TRUE), ndvi, ndmi)] }))
N[, n := .N, ym]; N <- N[n >= 100]; N[, `:=`(rn = ndvi - median(ndvi), rm = ndmi - median(ndmi)), ym]; fwrite(N, "privado/ndvi_lotes.csv"); cat("meses con 100 lotes o más:", uniqueN(N$ym), "de", length(f), " valores:", nrow(N), "\n")
im <- \(s) as.integer(substr(s, 1, 4)) * 12L + as.integer(substr(s, 6, 7)); N[, i := im(ym)]
d <- salivazo()[!is.na(edad) & !is.na(corte)]; d[, `:=`(corte = pmin(corte, 15), ymf = factor(ym), i0 = im(ym), ed0 = edad, edad = pmin(edad, 14))]
# 2. Control: el NDVI debe seguir la edad del cultivo
z <- N[d[, .(lote = as.character(lote), i = i0, ed0)], on = c("lote", "i"), nomatch = 0]; cu <- z[ed0 <= 14, .(n = .N, ndvi = mean(ndvi), inf = mean(ndvi) - 1.96 * sd(ndvi) / sqrt(.N), sup = mean(ndvi) + 1.96 * sd(ndvi) / sqrt(.N)), .(edad = floor(ed0))][order(edad)]; escribir(cu, "ndvi_edad.csv"); print(cu, digits = 3)
# 3. NDVI y NDMI de 3 meses antes a 3 después de la evaluación
N[, dia := as.numeric(as.Date(paste0(ym, "-15")))]; M <- en_ciclo(N, ciclos(salivazo())); e <- copy(d)[!is.na(x_km)][, `:=`(lote = as.character(lote), u0 = i0)]; M <- unique(e[, .(lote, x_km, y_km)], by = "lote")[M, on = "lote", nomatch = 0][, u := i]
S <- prueba(e, M, c(rn = "NDVI", rm = "NDMI"), -3:3, levels(e$variedad), "Todas las variedades"); escribir(S, "landsat_asociacion.csv"); print(S[order(p)], digits = 3)
base <- "s(t, k = 10) + s(mes, bs = 'cc', k = 8) + s(edad, k = 8) + s(corte, k = 5) + variedad + s(ymf, bs = 're') + s(lote, bs = 're')"; cl <- makeCluster(NUC); invisible(clusterEvalQ(cl, { library(mgcv); library(data.table) })); clusterExport(cl, c("d", "base"))
# 4. Humedad del suelo de ERA5-Land, anomalías con rezago de 0 a 6 meses
KK <- fread("datos/clima_gee.csv"); KK[, w := agua_suelo - mean(agua_suelo), substr(periodo, 6, 7)]; KK[, i := im(periodo)]; clusterExport(cl, "KK"); ta <- CJ(estado = c("adultos", "salivas"), lag = 0:6); clusterExport(cl, "ta")
W <- rbindlist(parLapplyLB(cl, seq_len(nrow(ta)), \(j) { q <- ta[j]; D <- copy(d); D[, z := KK$w[match(i0 - q$lag, KK$i)] / sd(KK$w)]; m <- bam(as.formula(paste(q$estado, "~ z +", base)), tw(), D, discrete = TRUE, knots = list(mes = c(.5, 12.5))); s <- summary(m, re.test = FALSE)$p.table["z", ]; data.table(q, razon = exp(s[1]), inf = exp(s[1] - 1.96 * s[2]), sup = exp(s[1] + 1.96 * s[2]), p = s[4]) }, chunk.size = 1)); stopCluster(cl)
W[, p_fdr := p.adjust(p, "BH")]; escribir(W, "humedad_suelo.csv"); print(W, digits = 3)
e <- merge(KK, clima(), by = "periodo"); cat("CHIRPS GEE-IRI r =", cor(e$chirps_mm, e$chirps_zona), " dif. máx. relativa", max(abs(e$chirps_mm - e$chirps_zona) / e$chirps_zona), "\nERA5-estación temp r =", cor(e$temp_c, e$tmed, use = "c"), " sesgo", mean(e$temp_c - e$tmed, na.rm = TRUE), "\nagua del suelo-lluvia r =", cor(e$agua_suelo, e$chirps_mm), "\n")
