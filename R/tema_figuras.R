# Estilo común de las figuras: paleta, tema y función de guardado.
suppressPackageStartupMessages({ library(ggplot2); library(patchwork); library(ggspatial) })
AZUL <- "#257de0"; NARANJA <- "#f47230"
TINTA <- "#191919"; TINTA_SUAVE <- "#666666"; REJILLA <- "#e8e8e8"
RAMPA <- c("#cce3fd", "#9dc8f7", "#6aabf1", "#2370cd", "#0e3d7e")  # secuencial, un tono

tema_base <- function(base = 11) theme_minimal(base_size = base) + theme(
  text = element_text(colour = TINTA),
  plot.title = element_text(face = "bold", size = rel(1.15), margin = margin(b = 4)),
  plot.subtitle = element_text(size = rel(0.92), colour = TINTA_SUAVE, margin = margin(b = 8)),
  plot.caption = element_text(size = rel(0.75), colour = TINTA_SUAVE, hjust = 0, margin = margin(t = 8)),
  axis.title = element_text(size = rel(0.9), colour = TINTA_SUAVE),
  axis.text = element_text(size = rel(0.85), colour = TINTA_SUAVE),
  panel.grid.minor = element_blank(),
  panel.grid.major = element_line(colour = REJILLA, linewidth = 0.3),
  legend.title = element_text(size = rel(0.85), colour = TINTA_SUAVE),
  strip.text = element_text(face = "bold", size = rel(0.9)),
  plot.title.position = "plot", plot.caption.position = "plot")
tema_mapa <- function(base = 11) tema_base(base) + theme(
  axis.title = element_blank(), axis.text = element_blank(), panel.grid.major = element_blank())
guardar <- function(g, nombre, ancho = 9, alto = 5.4) {
  ggsave(file.path("figuras", nombre), g, width = ancho, height = alto, dpi = 300, bg = "white")
  cat("figura:", nombre, "\n")
}

AQUA <- "#00b894"
num <- function(x, d = 1) sub("^-(0,?0*)$", "\\1", formatC(x, format = "f", digits = d, big.mark = ".", decimal.mark = ","))
RAMPA7 <- colorRampPalette(c("#e6f1fe", RAMPA))(7)
