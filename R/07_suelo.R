# Suelo: por qué el modelo por filas encuentra «efectos» y qué queda cuando la unidad es el lote.
source("R/00_config.R"); d <- salivazo()[!is.na(edad) & !is.na(corte) & !is.na(x_km)]; d[, `:=`(corte = pmin(corte, 15), edad = pmin(edad, 14), ymf = factor(ym))]
V <- c("ph", "mo", "p", "k", "cu", "fe", "mn", "zn", "ca", "mg", "na", "cic")
nv <- d[, lapply(.SD, uniqueN), lote, .SDcols = V][, sapply(.SD, max), .SDcols = V]; cat("valores distintos de suelo por lote (máximo):\n"); print(nv)
d <- d[complete.cases(d[, ..V])]; S <- d[, lapply(.SD, mean), lote, .SDcols = V]; z <- copy(S); z[, (V) := lapply(.SD, \(v) as.numeric(scale(if (min(v) >= 0 && max(v) / median(v) > 4) log(v + min(v[v > 0])) else v))), .SDcols = V]
cat("evaluaciones", nrow(d), "lotes", nrow(S), "\n"); D <- as.data.frame(d[, .(adultos, salivas, t, mes, edad, corte, variedad, x_km, y_km, lote, ymf)]); Z <- as.matrix(z[, ..V]); ix <- match(D$lote, z$lote)
b0 <- "s(t, k = 30) + s(mes, bs = 'cc', k = 8) + s(edad, k = 8) + s(corte, k = 6) + variedad"
F <- c(filas = "", lote = "+ s(lote, bs = 're')", `lote y espacio` = "+ s(lote, bs = 're') + s(x_km, y_km, k = 60)")
aj <- function(y, extra, v, i) { D$z <- Z[i, v][ix]; m <- mgcv::bam(as.formula(paste(y, "~ z +", b0, extra)), mgcv::tw(), D, discrete = TRUE, knots = list(mes = c(.5, 12.5))); mgcv::summary.gam(m, re.test = FALSE)$p.table["z", c(1, 2, 4)] }
library(parallel); cl <- makeCluster(NUC); clusterExport(cl, c("D", "Z", "ix", "b0", "aj", "F")); invisible(clusterEvalQ(cl, library(mgcv)))
T <- CJ(estado = c("adultos", "salivas"), modelo = names(F), variable = V, sorted = FALSE); clusterExport(cl, "T")
r <- parLapplyLB(cl, seq_len(nrow(T)), \(j) aj(T$estado[j], F[[T$modelo[j]]], T$variable[j], seq_len(nrow(Z))), chunk.size = 1); r <- do.call(rbind, r)
T[, `:=`(razon = exp(r[, 1]), inf = exp(r[, 1] - 1.96 * r[, 2]), sup = exp(r[, 1] + 1.96 * r[, 2]), p = r[, 3])]; T[, p_fdr := p.adjust(p, "BH"), .(estado, modelo)]; escribir(T, "suelo_efectos.csv")
print(T[, .(p05 = sum(p < .05), fdr05 = sum(p_fdr < .05)), .(estado, modelo)]); print(T[modelo != "filas" & p < .05], digits = 3)
# falsos positivos: se barajan los suelos entre lotes (ningún efecto real) y se repite el análisis
set.seed(SEMILLA); P <- data.table(variable = rep(V, 25), modelo = rep(c("filas", "lote"), each = 12 * 25)); I <- replicate(300, sample(nrow(Z))); clusterExport(cl, c("P", "I"))
q <- parLapplyLB(cl, seq_len(nrow(P)), \(j) aj("adultos", F[[P$modelo[j]]], P$variable[j], I[, (j - 1) %% 300 + 1])[3], chunk.size = 5); stopCluster(cl); P[, p := unlist(q)]
fp <- P[, { b <- binom.test(sum(p < .05), .N); .(repeticiones = .N, pct = 100 * mean(p < .05), inf = 100 * b$conf.int[1], sup = 100 * b$conf.int[2]) }, modelo]; escribir(fp, "suelo_falsos_positivos.csv"); print(fp)
