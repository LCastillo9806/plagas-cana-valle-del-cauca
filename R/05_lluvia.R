# Lluvia satelital CHIRPS frente al pluviómetro: valores mensuales y anomalías.
source("R/00_config.R"); k <- clima()[!is.na(chirps_estacion) & !is.na(lluvia_ideam)]
a <- copy(k); a[, `:=`(chirps_estacion = chirps_estacion - mean(chirps_estacion), lluvia_ideam = lluvia_ideam - mean(lluvia_ideam)), mes]
m <- function(d, n) { x <- d$chirps_estacion; y <- d$lluvia_ideam; b <- replicate(2000, { i <- sample(length(x), replace = TRUE); cor(x[i], y[i]) }); data.table(serie = n, meses = length(x), r = cor(x, y), inf = quantile(b, .025), sup = quantile(b, .975), sesgo = mean(x - y), mae = mean(abs(x - y)), rmse = sqrt(mean((x - y)^2))) }
R <- rbind(m(k, "valores mensuales"), m(a, "anomalías")); escribir(R, "lluvia_validacion.csv"); print(R, digits = 3); cat("lluvia media anual: pluviómetro", 12 * mean(k$lluvia_ideam), "CHIRPS", 12 * mean(k$chirps_estacion), "\n")
