# SADIE por año (Perry): ¿hay focos (manchas) y claros? Un valor por lote y año; 199 permutaciones.
source("R/00_config.R"); library(parallel)
s <- salivazo()[!is.na(x_km) & anio >= 2010]; b <- barrenadores()[!is.na(x_km)]
D <- rbind(melt(s[, .(adultos = mean(adultos), salivas = mean(salivas), x = x_km[1], y = y_km[1]), .(lote, anio)], id = c("lote", "anio", "x", "y"), variable.name = "variable"),
           melt(b[, .(diatraea = 100 * sum(n_dia) / sum(entrenudos), blastobasis = 100 * sum(n_bla) / sum(entrenudos), x = x_km[1], y = y_km[1]), .(lote, anio)], id = c("lote", "anio", "x", "y"), variable.name = "variable"))
D[, i := round(100 * value)]; D <- D[!duplicated(D[, .(variable, anio, round(x, 6), round(y, 6))])]     # conteo entero, como pide el método
L <- Filter(nrow, split(D, by = c("variable", "anio"))); L <- L[order(-sapply(L, nrow))]; cl <- makeCluster(NUC); invisible(clusterEvalQ(cl, library(data.table)))
R <- parLapplyLB(cl, L, \(z) { e <- epiphy::sadie(data.frame(x = z$x, y = z$y, i = z$i), nperm = 199, seed = 2026, threads = 1, verbose = FALSE); list(r = data.table(variable = z$variable[1], anio = z$anio[1], lotes = nrow(z), Ia = e$Ia, p = (1 + sum(e$Ea >= e$Da)) / 200), m = data.table(variable = z$variable[1], anio = z$anio[1], e$info_clust)) }, chunk.size = 1); stopCluster(cl)
r <- rbindlist(lapply(R, `[[`, "r"))[order(variable, anio)]; r[, p_fdr := p.adjust(p, "BH")]; escribir(r, "sadie.csv"); print(r, nrows = 99, digits = 3)
m <- rbindlist(lapply(R, `[[`, "m"))[order(variable, anio)]; print(head(m)); fwrite(m, "privado/sadie_lotes.csv")
