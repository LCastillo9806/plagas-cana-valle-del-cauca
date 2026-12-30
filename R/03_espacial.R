# ¿A qué distancia se agrupa la plaga? Se separa el patrón de los lotes del patrón del insecto.
source("R/00_config.R"); suppressPackageStartupMessages({ library(spatstat.geom); library(spatstat.explore); library(spdep) })
d <- salivazo()[!is.na(x_km)]; W <- owin(range(d$x_km), range(d$y_km)); r <- seq(0, 6, .05)
# 1. K de Ripley como en el original: puntos = lotes evaluados. Se repite con lotes SIN salivas y con permutación de etiquetas
l <- d[, .(x = x_km[1], y = y_km[1], sal = mean(salivas), pos = any(salivas > 0), n = .N), lote]
Lr <- \(z) { q <- unique(z[, .(x, y)]); k <- Kest(ppp(q$x, q$y, W), r = r, correction = "isotropic"); sqrt(k$iso / pi) - r }
k <- data.table(r = r, todos = Lr(l), con = Lr(l[pos == TRUE]), sin = Lr(l[pos == FALSE])); pe <- replicate(199, { z <- copy(l); z[, pos := sample(pos)]; Lr(z[pos == TRUE]) }); k[, `:=`(inf = apply(pe, 1, quantile, .025, na.rm = TRUE), sup = apply(pe, 1, quantile, .975, na.rm = TRUE))]; escribir(k, "ripley.csv")
cat("lotes con salivas alguna vez:", mean(l$pos), " dentro de la banda de permutación:", mean((k$con >= k$inf & k$con <= k$sup)[-1]), "\n"); print(k[r %in% c(.5, 1, 2, 4)])
# 2. Autocorrelación por año del promedio de cada lote, descontando mes, edad y número de corte
d <- d[!is.na(edad) & !is.na(corte)]; M <- list(adultos = "adultos", salivas = "salivas"); res <- list()
for (e in names(M)) { m <- bam(as.formula(paste(e, "~ s(t, k = 40) + s(mes, bs = 'cc') + s(edad) + s(corte, k = 6) + variedad")), tw(), d, discrete = TRUE, nthreads = NUC); d[, (paste0("r_", e)) := residuals(m, type = "deviance")] }
a <- d[, .(adultos = mean(r_adultos), salivas = mean(r_salivas), x = x_km[1], y = y_km[1], n = .N), .(lote, anio)]
mor <- rbindlist(lapply(2010:2019, \(A) { z <- a[anio == A]; z <- z[!duplicated(paste(x, y))]; nb <- knn2nb(knearneigh(as.matrix(z[, .(x, y)]), 8)); w <- nb2listw(nb); rbindlist(lapply(names(M), \(e) { s <- moran.mc(z[[e]], w, 999); data.table(anio = A, estado = e, lotes = nrow(z), I = unname(s$statistic), p = s$p.value) })) })); mor[, p_fdr := p.adjust(p, "BH")]; escribir(mor, "moran_anual.csv"); print(dcast(mor, anio + lotes ~ estado, value.var = c("I", "p_fdr")), digits = 2)
# 3. Correlograma: similitud entre lotes del mismo año según la distancia; intervalo por remuestreo de lotes
br <- c(0, .5, 1, 1.5, 2, 3, 4, 5, 6, 8); cg <- \(z, e) { v <- as.numeric(scale(z[[e]])); D <- as.matrix(dist(z[, .(x, y)])); u <- upper.tri(D) & D > 0; g <- cut(D[u], br); s <- outer(v, v)[u]; data.table(g = g, s = s)[!is.na(g), .(s = sum(s), n = .N), g] }
cor1 <- \(z, e) rbindlist(lapply(split(z, z$anio), cg, e))[, .(rho = sum(s) / sum(n)), keyby = g]; a <- a[anio %between% c(2010, 2019)]; lo <- split(seq_len(nrow(a)), droplevels(a$lote))
cc <- rbindlist(lapply(names(M), \(e) { o <- cor1(a, e); B <- replicate(200, { i <- unlist(lo[sample(length(lo), replace = TRUE)]); cor1(a[i], e)$rho }); data.table(estado = e, km = (head(br, -1) + br[-1]) / 2, desde = head(br, -1), hasta = br[-1], rho = o$rho, inf = apply(B, 1, quantile, .025), sup = apply(B, 1, quantile, .975)) })); escribir(cc, "correlograma.csv"); print(cc, digits = 2)
# 4. Persistencia: ¿los lotes más infestados repiten al año siguiente?
pe <- merge(a, copy(a)[, anio := anio - 1L], by = c("lote", "anio"))[, .(lotes = .N, adultos = cor(adultos.x, adultos.y, method = "spearman"), salivas = cor(salivas.x, salivas.y, method = "spearman")), keyby = anio]; escribir(pe, "persistencia.csv"); print(pe, digits = 2)
