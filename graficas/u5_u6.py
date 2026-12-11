"""Figuras de las unidades 5 y 6.

5.1 Enteros congruentes módulo 5 sobre un reloj (sección 5.1): src/img/unidad5/reloj-modulo-5.svg
5.2 Tabla de multiplicar módulo 12 con las unidades (sección 5.4): src/img/unidad5/unidades-modulo-12.svg
5.3 El teorema chino del resto para 3 y 5 (teorema 5.27): src/img/unidad5/chino-resto-3-5.svg
6.1 Convergentes de √2 y soluciones de Pell (ejemplos 6.16 y 6.19): src/img/unidad6/convergentes-pell.svg
6.2 La curva y² = x³ − 2x sobre ℝ y sobre 𝔽₂₃ (ejemplo 6.22): src/img/unidad6/curva-eliptica.svg
"""

from fractions import Fraction
from math import gcd

import numpy as np
from matplotlib.colors import ListedColormap
from matplotlib.patches import Circle, Rectangle

from estilo import AQUA, AZUL, NARANJA, TEXTO, TEXTO_2, guardar, plt

# --- Figura 5.1 ---------------------------------------------------------------
n = 5
fig, ax = plt.subplots(figsize=(5.4, 5.0))
ax.add_patch(Circle((0, 0), 1, fill=False, edgecolor=TEXTO_2, lw=1.4))
for r in range(n):
    th = np.pi / 2 - 2 * np.pi * r / n
    x, y = np.cos(th), np.sin(th)
    ax.scatter([x], [y], s=520, color=AZUL if r != 2 else NARANJA, zorder=3)
    ax.text(x, y, str(r), ha="center", va="center", fontsize=14, color="white", fontweight="bold", zorder=4)
    otros = [r + n * k for k in (-2, -1, 1, 2)]
    ax.text(1.55 * x, 1.55 * y, ", ".join(str(v).replace("-", "−") for v in otros), ha="center",
            va="center", fontsize=10, color=TEXTO)
ax.text(0, 0, "ℤ₅", ha="center", va="center", fontsize=18, color=TEXTO_2)
ax.set_xlim(-2.1, 2.1)
ax.set_ylim(-1.9, 1.95)
ax.set_aspect("equal")
ax.axis("off")
guardar(fig, 5, "reloj-modulo-5")

# --- Figura 5.2 ---------------------------------------------------------------
n = 12
tabla = np.array([[(i * j) % n for j in range(n)] for i in range(n)])
unidades = [a for a in range(n) if gcd(a, n) == 1]
fig, ax = plt.subplots(figsize=(6.4, 6.0))
for i in range(n):
    for j in range(n):
        v = tabla[i, j]
        if v == 1:
            color = NARANJA
        elif i in unidades and j in unidades:
            color = "#cce3fd"
        else:
            color = "white"
        ax.add_patch(Rectangle((j, n - 1 - i), 1, 1, facecolor=color, edgecolor="#d9d9d9", lw=0.8))
        ax.text(j + 0.5, n - 1 - i + 0.5, str(v), ha="center", va="center", fontsize=9.5,
                color=TEXTO, fontweight="bold" if v == 1 else "normal")
for k in range(n):
    estilo = dict(fontsize=10, color=AZUL if k in unidades else TEXTO_2,
                  fontweight="bold" if k in unidades else "normal")
    ax.text(k + 0.5, n + 0.35, str(k), ha="center", va="center", **estilo)
    ax.text(-0.4, n - 1 - k + 0.5, str(k), ha="center", va="center", **estilo)
ax.text(-0.4, n + 0.35, "×", ha="center", va="center", fontsize=11, color=TEXTO_2)
ax.set_xlim(-0.9, n + 0.1)
ax.set_ylim(-0.1, n + 0.8)
ax.set_aspect("equal")
ax.axis("off")
guardar(fig, 5, "unidades-modulo-12")

# --- Figura 5.3 ---------------------------------------------------------------
fig, ax = plt.subplots(figsize=(6.6, 4.4))
for r3 in range(3):
    for r5 in range(5):
        ax.add_patch(Rectangle((r5, 2 - r3), 1, 1, facecolor="white", edgecolor="#cccccc", lw=1))
pts = []
for k in range(15):
    x, y = k % 5 + 0.5, 2 - (k % 3) + 0.5
    pts.append((x, y))
    ax.text(x, y, str(k), ha="center", va="center", fontsize=13, color=TEXTO,
            fontweight="bold", zorder=4)
for k in range(14):
    (x1, y1), (x2, y2) = pts[k], pts[k + 1]
    if abs(x2 - x1) <= 1 and abs(y2 - y1) <= 1:
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>", color=AZUL, lw=1.1, alpha=0.6,
                                    shrinkA=11, shrinkB=11))
for r5 in range(5):
    ax.text(r5 + 0.5, 3.25, str(r5), ha="center", fontsize=11, color=TEXTO_2)
for r3 in range(3):
    ax.text(-0.3, 2 - r3 + 0.5, str(r3), ha="center", va="center", fontsize=11, color=TEXTO_2)
ax.text(2.5, 3.6, "n mod 5", ha="center", fontsize=10.5, color=TEXTO)
ax.text(-0.75, 1.5, "n mod 3", ha="center", va="center", fontsize=10.5, color=TEXTO, rotation=90)
ax.set_xlim(-1.0, 5.1)
ax.set_ylim(-0.1, 3.9)
ax.set_aspect("equal")
ax.axis("off")
guardar(fig, 5, "chino-resto-3-5")

# --- Figura 6.1 ---------------------------------------------------------------
conv = [Fraction(1)]
h, k, hp, kp = 1, 1, 1, 0
for _ in range(5):
    h, hp = 2 * h + hp, h
    k, kp = 2 * k + kp, k
    conv.append(Fraction(h, k))
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.8, 3.8), gridspec_kw={"width_ratios": [1.2, 1]})
r2 = np.sqrt(2)
a1.axhline(r2, color=NARANJA, lw=1.4)
a1.text(-0.3, r2 + 0.01, "√2", fontsize=11, color=NARANJA, va="bottom", ha="left")
idx = np.arange(len(conv))
vals = [float(c) for c in conv]
a1.plot(idx, vals, color=AZUL, lw=1, alpha=0.6)
a1.scatter(idx, vals, s=40, color=AZUL, zorder=3)
for i, c in enumerate(conv):
    arriba = float(c) > r2
    a1.text(i, float(c) + (0.02 if arriba else -0.02), f"{c.numerator}/{c.denominator}",
            ha="center", va="bottom" if arriba else "top", fontsize=10, color=TEXTO)
a1.set_xticks(idx)
a1.set_xlim(-0.4, 5.4)
a1.set_ylim(0.9, 1.6)
a1.set_xlabel("n")
a1.set_title("Convergentes hₙ/kₙ de √2 = [1; 2, 2, 2, …]", color=TEXTO, fontsize=10.5)
x = np.linspace(1, 100, 400)
a2.plot(x, np.sqrt((x**2 - 1) / 2), color=AZUL, lw=1.6)
sol = [(3, 2), (17, 12), (99, 70)]
for xs, ys in sol:
    a2.scatter([xs], [ys], s=50, color=NARANJA, zorder=3)
    a2.text(xs + 3, ys - 5, f"({xs}, {ys})", fontsize=10, color=TEXTO)
a2.set_xlim(0, 110)
a2.set_ylim(0, 80)
a2.set_xlabel("x")
a2.set_ylabel("y")
a2.set_title("x² − 2y² = 1", color=TEXTO)
fig.subplots_adjust(wspace=0.25)
guardar(fig, 6, "convergentes-pell")

# --- Figura 6.2 ---------------------------------------------------------------
A, B = -2, 0
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.8, 4.2))
xs = np.linspace(-np.sqrt(2), 3.2, 4000)
f = xs**3 + A * xs + B
mask = f >= 0
for signo in (1, -1):
    # rama del óvalo, x en [−√2, 0], y rama infinita, x ≥ √2
    for lo, hi in ((-np.sqrt(2), 0), (np.sqrt(2), 3.2)):
        sel = mask & (xs >= lo) & (xs <= hi)
        a1.plot(xs[sel], signo * np.sqrt(f[sel]), color=AZUL, lw=2)
P = np.array([2.0, 2.0])
lam = (3 * P[0] ** 2 + A) / (2 * P[1])
x3 = lam**2 - 2 * P[0]
y3 = lam * (P[0] - x3) - P[1]
tx = np.linspace(-0.5, 3.0, 50)
a1.plot(tx, P[1] + lam * (tx - P[0]), color=NARANJA, lw=1.4, ls=(0, (5, 3)))
a1.plot([x3, x3], [-y3, y3], color=TEXTO_2, lw=1, ls=":")
a1.scatter([P[0]], [P[1]], s=50, color=TEXTO, zorder=4)
a1.text(P[0] - 0.15, P[1] + 0.25, "P = (2, 2)", fontsize=10, color=TEXTO, ha="right")
a1.scatter([x3], [-y3], s=40, facecolor="white", edgecolor=TEXTO, zorder=4)
a1.text(x3 + 0.2, -y3 - 0.1, "−2P", fontsize=10, color=TEXTO_2)
a1.scatter([x3], [y3], s=50, color=NARANJA, zorder=4)
a1.text(x3 + 0.2, y3 + 0.05, "2P = (9/4, −21/8)", fontsize=10, color=TEXTO)
a1.axhline(0, color=TEXTO_2, lw=0.6)
a1.axvline(0, color=TEXTO_2, lw=0.6)
a1.set_xlim(-2, 4.6)
a1.set_ylim(-4.2, 4.2)
a1.set_title("Sobre ℝ: 2P por la recta tangente en P", color=TEXTO, fontsize=10.5)
p = 23
puntos = [(x, y) for x in range(p) for y in range(p) if (y * y - (x**3 + A * x + B)) % p == 0]
a2.scatter([q[0] for q in puntos], [q[1] for q in puntos], s=26, color=AZUL, zorder=3)
a2.set_xlim(-1, p)
a2.set_ylim(-1, p)
a2.set_aspect("equal")
a2.set_xticks(range(0, p, 5))
a2.set_yticks(range(0, p, 5))
a2.grid(True, color="#eeeeee")
a2.set_title(f"Sobre 𝔽₂₃: {len(puntos)} puntos más 𝒪", color=TEXTO, fontsize=10.5)
fig.subplots_adjust(wspace=0.25)
guardar(fig, 6, "curva-eliptica")
print("2P =", x3, y3, "| puntos en F_23:", len(puntos))
