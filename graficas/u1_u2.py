"""Figuras de las unidades 1 y 2.

1.1 Algoritmo de la división con a = −37, b = 5 (ejemplo 1.14): src/img/unidad1/algoritmo-division.svg
1.2 Algoritmo de Euclides como teselado (ejemplo 1.26): src/img/unidad1/euclides-cuadrados.svg
1.3 Soluciones de 72x + 28y = 8 y ternas pitagóricas (ejemplos 1.34 y 1.38): src/img/unidad1/diofanticas.svg
1.4 El triángulo de Brahmagupta 13, 14, 15 y las soluciones de x² − 3y² = 1 (ejemplo 1.48, teorema 1.42): src/img/unidad1/brahmagupta.svg
2.2 Criba de Eratóstenes hasta 50 (ejemplo 2.9): src/img/unidad2/criba-50.svg
2.1 El n-ésimo primo frente a n ln n (sección 2.1): src/img/unidad2/primos-n-ln-n.svg
"""

from math import isqrt, log

import numpy as np
from matplotlib.patches import Polygon, Rectangle

from estilo import AMARILLO, AQUA, AZUL, NARANJA, ROSA, TEXTO, TEXTO_2, guardar, plt

# --- Figura 1.1 ---------------------------------------------------------------
a, b = -37, 5
q, r = a // b, a % b  # q = −8, r = 3
fig, ax = plt.subplots(figsize=(8.6, 2.2))
ax.axhline(0, color=TEXTO_2, lw=1, zorder=1)
for k in range(-9, 1):
    ax.plot([b * k, b * k], [-0.12, 0.12], color=TEXTO_2, lw=1)
    ax.text(b * k, -0.32, f"{b * k}".replace("-", "−"), ha="center", va="top", fontsize=9, color=TEXTO_2)
ax.scatter([a], [0], s=60, color=NARANJA, zorder=4)
ax.text(a, 0.22, "a = −37", ha="left", va="bottom", fontsize=10.5, color=TEXTO)
ax.annotate("", xy=(b * q, 0.75), xytext=(0, 0.75),
            arrowprops=dict(arrowstyle="<->", color=AZUL, lw=1.4))
ax.text(b * q / 2, 0.85, f"q·b = (−8)·5 = −40", ha="center", va="bottom", fontsize=10, color=TEXTO)
ax.plot([b * q, a], [0, 0], color=NARANJA, lw=5, solid_capstyle="butt", zorder=3)
ax.text((b * q + a) / 2, -0.75, "r = 3", ha="center", va="top", fontsize=10.5, color=TEXTO,
        fontweight="bold")
ax.set_xlim(-46, 3)
ax.set_ylim(-1.0, 1.2)
ax.axis("off")
guardar(fig, 1, "algoritmo-division")

# --- Figura 1.2 ---------------------------------------------------------------
fig, ax = plt.subplots(figsize=(8.0, 3.7))
colores = [AZUL, NARANJA, AQUA]
x0, y0, ancho, alto = 0, 0, 252, 105
nivel = 0
while ancho and alto:
    lado = min(ancho, alto)
    n = max(ancho, alto) // lado
    for i in range(n):
        if ancho >= alto:
            xx, yy = x0 + i * lado, y0
        else:
            xx, yy = x0, y0 + i * lado
        ax.add_patch(Rectangle((xx, yy), lado, lado, facecolor=colores[nivel % 3], alpha=0.75,
                               edgecolor="white", lw=2))
        ax.text(xx + lado / 2, yy + lado / 2, str(lado), ha="center", va="center",
                fontsize=max(9, min(16, lado / 6)), color=TEXTO, fontweight="bold")
    if ancho >= alto:
        x0 += n * lado
        ancho -= n * lado
    else:
        y0 += n * lado
        alto -= n * lado
    nivel += 1
ax.add_patch(Rectangle((0, 0), 252, 105, fill=False, edgecolor=TEXTO, lw=1.5))
ax.text(126, -8, "252", ha="center", va="top", fontsize=11, color=TEXTO)
ax.text(-6, 52.5, "105", ha="right", va="center", fontsize=11, color=TEXTO)
ax.set_xlim(-30, 260)
ax.set_ylim(-25, 110)
ax.set_aspect("equal")
ax.axis("off")
guardar(fig, 1, "euclides-cuadrados")

# --- Figura 1.3 ---------------------------------------------------------------
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.6, 4.2))
t = np.arange(-3, 3)
xs, ys = 4 + 7 * t, -10 - 18 * t
xx = np.linspace(-20, 25, 50)
a1.plot(xx, (8 - 72 * xx) / 28, color=TEXTO_2, lw=1.2, ls=(0, (5, 3)))
gx, gy = np.meshgrid(np.arange(-20, 26), np.arange(-60, 61, 1))
a1.scatter(xs, ys, s=50, color=NARANJA, edgecolor="white", linewidth=1.2, zorder=3)
for xi, yi, ti in zip(xs, ys, t):
    a1.text(xi + 1.2, yi + 2, f"t = {ti}".replace("-", "−"), fontsize=9, color=TEXTO)
a1.set_xlim(-20, 28)
a1.set_ylim(-60, 60)
a1.axhline(0, color=TEXTO_2, lw=0.6)
a1.axvline(0, color=TEXTO_2, lw=0.6)
a1.set_xlabel("x")
a1.set_ylabel("y")
a1.set_title("72x + 28y = 8: (x, y) = (4 + 7t, −10 − 18t)", color=TEXTO, fontsize=10.5)
ang = np.linspace(0, np.pi, 400)  # semicírculo superior: incluye (−1, 0), de donde salen las secantes
a2.plot(np.cos(ang), np.sin(ang), color=TEXTO_2, lw=1.2)
a2.scatter([-1], [0], s=40, color=TEXTO, zorder=4)
a2.text(-1, -0.08, "(−1, 0)", ha="center", va="top", fontsize=9.5, color=TEXTO)
for (m, nn), desp in zip([(2, 1), (3, 2), (4, 1)], [(0.04, 0.0), (0.04, 0.03), (0.04, -0.02)]):
    tt = nn / m
    px, py = (1 - tt * tt) / (1 + tt * tt), 2 * tt / (1 + tt * tt)
    x, y, z = m * m - nn * nn, 2 * m * nn, m * m + nn * nn
    a2.plot([-1, px], [0, py], color=AZUL, lw=1.2)
    a2.scatter([px], [py], s=45, color=NARANJA, edgecolor="white", zorder=4)
    a2.text(px + desp[0], py + desp[1], f"({x}/{z}, {y}/{z})", fontsize=9.5, color=TEXTO,
            ha="right" if desp[0] < 0 else "left")
a2.text(0.15, -0.11, "pendientes n/m: 1/2, 2/3 y 1/4", ha="center", va="center", fontsize=9.5, color=TEXTO_2)
a2.axhline(0, color=TEXTO_2, lw=0.6)
a2.set_xlim(-1.1, 1.35)
a2.set_ylim(-0.2, 1.1)
a2.set_aspect("equal")
a2.set_title("Ternas (3, 4, 5), (5, 12, 13), (15, 8, 17)\ncomo puntos racionales del círculo", color=TEXTO, fontsize=10.5)
fig.subplots_adjust(wspace=0.28)
guardar(fig, 1, "diofanticas")

# --- Figura 1.4 ---------------------------------------------------------------
x, y = 7, 4  # triángulo 13, 14, 15
pie, h = x - 2, 3 * y
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.8, 4.0), gridspec_kw={"width_ratios": [1.15, 1]})
O, B, C, H = (0, 0), (2 * x, 0), (pie, h), (pie, 0)
a1.add_patch(Polygon([O, H, C], closed=True, facecolor="#cce3fd", edgecolor="none"))
a1.add_patch(Polygon([H, B, C], closed=True, facecolor="#fde0d0", edgecolor="none"))
a1.add_patch(Polygon([O, B, C], closed=True, fill=False, edgecolor=TEXTO, lw=1.8))
a1.plot([pie, pie], [0, h], color=TEXTO_2, lw=1.4, ls=(0, (5, 3)))
a1.add_patch(Rectangle((pie, 0), 0.55, 0.55, fill=False, edgecolor=TEXTO_2, lw=1))
a1.text(pie / 2, -0.75, "x − 2 = 5", ha="center", va="top", fontsize=10.5, color=AZUL)
a1.text(pie + (2 * x - pie) / 2, -0.75, "x + 2 = 9", ha="center", va="top", fontsize=10.5, color=NARANJA)
a1.text(x, -2.3, "2x = 14", ha="center", va="top", fontsize=10.5, color=TEXTO)
a1.text(pie / 2 - 0.5, h / 2 + 0.4, "2x − 1 = 13", ha="right", va="center", fontsize=10.5, color=TEXTO)
a1.text(pie + (2 * x - pie) / 2 + 0.5, h / 2 + 0.4, "2x + 1 = 15", ha="left", va="center", fontsize=10.5,
        color=TEXTO)
a1.text(pie + 0.3, h * 0.42, "3y = 12", ha="left", va="center", fontsize=10.5, color=TEXTO_2)
a1.set_xlim(-4.5, 18.5)
a1.set_ylim(-3.4, 13.2)
a1.set_aspect("equal")
a1.axis("off")
a1.set_title("13, 14, 15 = (5, 12, 13) ∪ (9, 12, 15)", color=TEXTO, fontsize=10.5)
xs = np.linspace(1, 9, 600)
a2.plot(xs, np.sqrt((xs**2 - 1) / 3), color=AZUL, lw=1.8)
a2.plot([0, 9], [0, 9 / np.sqrt(3)], color=TEXTO_2, lw=0.9, ls=":")
a2.text(8.9, 9 / np.sqrt(3) + 0.15, "asíntota y = x/√3", ha="right", va="bottom", fontsize=9.5, color=TEXTO_2)
etiquetas = {(1, 0): (0.3, 0.1, "left", "(1, 0) trivial"), (2, 1): (0.3, -0.15, "left", "(2, 1)"),
             (7, 4): (-0.3, 0.2, "right", "(7, 4)")}
for (xs_, ys_), (dx, dy, ha, txt) in etiquetas.items():
    trivial = ys_ == 0
    a2.scatter([xs_], [ys_], s=55, zorder=3, color="white" if trivial else NARANJA,
               edgecolor=NARANJA, lw=1.4)
    a2.text(xs_ + dx, ys_ + dy, txt, ha=ha, va="center", fontsize=10, color=TEXTO_2 if trivial else TEXTO)
a2.set_xlim(0, 9.2)
a2.set_ylim(-0.4, 5.8)
a2.set_aspect("equal")
a2.set_xlabel("x")
a2.set_ylabel("y")
a2.set_title("x² − 3y² = 1", color=TEXTO)
fig.subplots_adjust(wspace=0.2)
guardar(fig, 1, "brahmagupta")

# --- Figura 2.2 (criba) ---------------------------------------------------------------
fig, ax = plt.subplots(figsize=(8.0, 4.4))
colores_p = {2: AZUL, 3: NARANJA, 5: AQUA, 7: AMARILLO}
for k in range(1, 51):
    fila, col = (k - 1) // 10, (k - 1) % 10
    x, y = col, 4 - fila
    if k == 1:
        color, texto_color = "#eeeeee", TEXTO_2
    else:
        menor = next((p for p in (2, 3, 5, 7) if k % p == 0 and k != p), None)
        color = colores_p[menor] if menor else "white"
        texto_color = TEXTO
    es_primo = k > 1 and all(k % p for p in range(2, isqrt(k) + 1))
    ax.add_patch(Rectangle((x, y), 0.94, 0.94, facecolor=color, alpha=0.8 if color != "white" else 1,
                           edgecolor=TEXTO if es_primo else "#cccccc", lw=2 if es_primo else 0.8))
    ax.text(x + 0.47, y + 0.47, str(k), ha="center", va="center", fontsize=12,
            fontweight="bold" if es_primo else "normal", color=texto_color)
for i, (p, c) in enumerate(colores_p.items()):
    ax.add_patch(Rectangle((i * 2.5, -1.1), 0.4, 0.4, facecolor=c, alpha=0.8))
    ax.text(i * 2.5 + 0.55, -0.9, f"tachado por {p}", va="center", fontsize=9.5, color=TEXTO)
ax.set_xlim(-0.1, 10)
ax.set_ylim(-1.3, 5)
ax.set_aspect("equal")
ax.axis("off")
guardar(fig, 2, "criba-50")

# --- Figura 2.1 ---------------------------------------------------------------
primos = [k for k in range(2, 2000) if all(k % p for p in range(2, isqrt(k) + 1))][:200]
n = np.arange(1, 201)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.6, 3.6))
a1.plot(n, primos, color=AZUL, lw=2, label="pₙ")
a1.plot(n[1:], n[1:] * np.log(n[1:]), color=NARANJA, lw=2, ls=(0, (5, 3)), label="n ln n")
a1.set_xlabel("n")
a1.set_title("El n-ésimo primo", color=TEXTO)
a1.legend(fontsize=9.5)
a2.plot(n[1:], np.array(primos[1:]) / (n[1:] * np.log(n[1:])), color=AZUL, lw=2)
a2.axhline(1, color=TEXTO_2, lw=1, ls=":")
a2.set_ylim(0.9, 2.6)
a2.set_xlabel("n")
a2.set_title("Cociente pₙ / (n ln n)", color=TEXTO)
fig.subplots_adjust(wspace=0.25)
guardar(fig, 2, "primos-n-ln-n")
print("p_200 =", primos[-1], " 200 ln 200 =", round(200 * log(200), 1))
