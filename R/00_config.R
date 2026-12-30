# Parámetros comunes.
suppressPackageStartupMessages({ library(mgcv); library(data.table) })
SEMILLA <- 2026; set.seed(SEMILLA); NUC <- min(8, parallel::detectCores() - 2)
escribir <- function(x, f) fwrite(x, file.path("resultados", f))
salivazo <- function() { d <- fread("privado/salivazo.csv"); d[, `:=`(fecha = as.Date(fecha), lote = factor(lote), variedad = relevel(factor(variedad), "CC 85-92"))]; d[, `:=`(anio = year(fecha), mes = month(fecha))]; d[, `:=`(t = anio + (mes - .5) / 12, ym = sprintf("%d-%02d", anio, mes))]; d[] }
barrenadores <- function() { b <- fread("privado/barrenadores.csv"); b[, `:=`(fecha = as.Date(fecha), lote = factor(lote), variedad = relevel(factor(variedad), "CC 85-92"))]; b[, `:=`(anio = year(fecha), mes = month(fecha))]; b[] }
clima <- function() { k <- fread("datos/clima_mensual.csv"); k[, `:=`(anio = as.integer(substr(periodo, 1, 4)), mes = as.integer(substr(periodo, 6, 7)))]; k[] }
# Edad, corte y variedad de cada lote en cualquier fecha: el inicio del ciclo se deduce de la edad anotada en las evaluaciones
ciclos <- function(d) { z <- d[!is.na(edad) & !is.na(corte), .(lote = as.character(lote), ini = as.numeric(fecha) - edad * 30.4, corte, variedad = as.character(variedad))][order(lote, ini)]; z[, k := cumsum(c(TRUE, diff(ini) > 45)), lote]; z[, .(ini = median(ini), corte = pmin(median(corte), 15), variedad = variedad[1]), .(lote, k)][, k := NULL][] }
en_ciclo <- function(N, C) { C <- copy(C)[, `:=`(dia = ini, k = .I)]; setkey(C, lote, dia); z <- C[N, on = c("lote", "dia"), roll = TRUE]; z[, edad := (dia - ini) / 30.4]; z[!is.na(ini) & edad >= 1 & edad <= 11] }
# Relación entre un índice satelital y la plaga. De ambos se descuentan edad, corte, variedad, fecha y posición, y se correlacionan los residuos.
# El azar se mide asignando la serie completa de cada lote a otro. p_familia corrige por todas las pruebas del grupo (estadístico máximo).
# d: evaluaciones con periodo u0; M: índices por lote y periodo u, con edad, corte y variedad; W: columna = nombre del índice; H: rezagos en periodos
prueba <- function(d, M, W, H, sel, grupo, B = 999) { M <- copy(M)[, uf := factor(u)]; ad <- \(f, z) paste0("s(edad, k = 10) + s(corte, k = 5) + ", f, " + s(x_km, y_km, k = 30)", if (uniqueN(z$variedad) > 1) " + variedad + s(edad, by = variedad, k = 6)")
  D <- droplevels(d[variedad %in% sel]); for (e in c("adultos", "salivas")) D[, paste0("y_", e) := residuals(bam(as.formula(paste(e, "~", ad("ymf", D))), tw(), D, discrete = TRUE, nthreads = NUC), type = "deviance")]
  Z <- droplevels(M[variedad %in% sel & lote %in% D$lote][, variedad := factor(variedad)]); for (w in names(W)) Z[, paste0("z_", w) := residuals(bam(as.formula(paste0(w, " ~ ", ad("uf", Z))), data = Z, discrete = TRUE, nthreads = NUC))]
  lo <- sort(unique(D$lote)); qs <- min(Z$u):max(Z$u); zc <- paste0("z_", names(W)); A <- lapply(zc, \(w) { m <- matrix(NA_real_, length(lo), length(qs)); m[cbind(match(Z$lote, lo), Z$u - qs[1] + 1L)] <- Z[[w]]; m }); names(A) <- W
  il <- match(D$lote, lo); G <- CJ(lag = H, indice = names(A), estado = c("adultos", "salivas"), sorted = FALSE); Y <- as.matrix(D[, .(y_adultos, y_salivas)])
  est <- function(M) do.call(rbind, lapply(H, \(L) { k <- D$u0 + L - qs[1] + 1L; ok <- k >= 1 & k <= length(qs); do.call(rbind, lapply(names(A), \(w) { x <- rep(NA_real_, nrow(D)); x[ok] <- A[[w]][cbind(M[il[ok]], k[ok])]; u <- !is.na(x); cbind(r = as.vector(cor(x[u], Y[u, ])), n = sum(u)) })) }))
  o <- est(seq_along(lo)); G[, `:=`(r = o[, 1], n = o[, 2])]; set.seed(SEMILLA); P <- replicate(B, est(sample(length(lo)))); R <- P[, 1, ]; G[, `:=`(n_azar = rowMeans(P[, 2, ]), p = (1 + rowSums(abs(R) >= abs(r))) / (B + 1), inf_azar = apply(R, 1, quantile, .025), sup_azar = apply(R, 1, quantile, .975))]
  s <- apply(R, 1, sd); mx <- apply(abs(R / s), 2, max); G[, p_familia := sapply(abs(r / s), \(t) (1 + sum(mx >= t)) / (B + 1))]; G[, `:=`(grupo = grupo, lotes = length(lo))]; G[] }
