# Parámetros comunes.
suppressPackageStartupMessages({ library(mgcv); library(data.table) })
SEMILLA <- 2026; set.seed(SEMILLA); NUC <- min(8, parallel::detectCores() - 2)
escribir <- function(x, f) fwrite(x, file.path("resultados", f))
salivazo <- function() { d <- fread("privado/salivazo.csv"); d[, `:=`(fecha = as.Date(fecha), lote = factor(lote), variedad = relevel(factor(variedad), "CC 85-92"))]; d[, `:=`(anio = year(fecha), mes = month(fecha))]; d[, `:=`(t = anio + (mes - .5) / 12, ym = sprintf("%d-%02d", anio, mes))]; d[] }
barrenadores <- function() { b <- fread("privado/barrenadores.csv"); b[, `:=`(fecha = as.Date(fecha), lote = factor(lote), variedad = relevel(factor(variedad), "CC 85-92"))]; b[, `:=`(anio = year(fecha), mes = month(fecha))]; b[] }
clima <- function() { k <- fread("datos/clima_mensual.csv"); k[, `:=`(anio = as.integer(substr(periodo, 1, 4)), mes = as.integer(substr(periodo, 6, 7)))]; k[] }
