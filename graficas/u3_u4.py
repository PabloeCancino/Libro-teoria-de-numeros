"""Figuras de las unidades 3 y 4.

3.1 Triángulo de Pascal coloreado módulo p (sección 3.2): src/img/unidad3/pascal-modulo-p.svg
3.2 Collares de 5 cuentas en 2 colores (teorema 3.17): src/img/unidad3/collares-fermat.svg
4.1 La función φ de Euler para n ≤ 100 (sección 4.2): src/img/unidad4/phi-euler.svg
"""

from math import comb, gcd

import numpy as np
from matplotlib.patches import Circle, RegularPolygon

from estilo import AZUL, NARANJA, TEXTO, TEXTO_2, guardar, plt

# --- Figura 3.1 ---------------------------------------------------------------
# Para 5 y 7 el triángulo se corta antes de la fila p² (el ejercicio 10 de la unidad 3 pregunta por ella).
casos = [(2, 32), (5, 24), (7, 36)]
fig, ejes = plt.subplots(1, 3, figsize=(10.6, 3.9))
for ax, (p, filas) in zip(ejes, casos):
    for nfila in range(filas):
        for k in range(nfila + 1):
            divisible = comb(nfila, k) % p == 0
            ax.add_patch(RegularPolygon((k - nfila / 2, -nfila * 0.866), numVertices=6, radius=0.56,
                                        orientation=0, facecolor="#f0f0f0" if divisible else AZUL,
                                        edgecolor="none"))
        if nfila == p:
            ax.text(-nfila / 2 - 1.2, -nfila * 0.866, f"n = {p}", ha="right", va="center",
                    fontsize=9, color=NARANJA)
    ax.set_xlim(-filas / 2 - 4.5, filas / 2 + 1)
    ax.set_ylim(-filas * 0.866 - 1, 1.5)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(f"p = {p}, filas 0 a {filas - 1}", color=TEXTO, fontsize=10.5)
guardar(fig, 3, "pascal-modulo-p")

# --- Figura 3.2 ---------------------------------------------------------------
p, a = 5, 2
secuencias = [tuple((m >> (p - 1 - i)) & 1 for i in range(p)) for m in range(a**p)]
vistas, orbitas = set(), []
for s in secuencias:
    if s in vistas:
        continue
    orb = []
    t = s
    for _ in range(p):
        if t not in orb:
            orb.append(t)
        t = t[1:] + t[:1]
    vistas.update(orb)
    orbitas.append(orb)
constantes = [o for o in orbitas if len(o) == 1]
no_const = [o for o in orbitas if len(o) == p]

def collar(ax, cx, cy, s, r=0.32):
    ang = np.pi / 2 - 2 * np.pi * np.arange(p) / p
    ax.add_patch(Circle((cx, cy), r, fill=False, edgecolor=TEXTO_2, lw=0.8))
    for c, th in zip(s, ang):
        ax.add_patch(Circle((cx + r * np.cos(th), cy + r * np.sin(th)), 0.09,
                            facecolor=NARANJA if c else AZUL, edgecolor="white", lw=0.6))

fig, ax = plt.subplots(figsize=(8.4, 5.6))
for fila, orb in enumerate(no_const):
    y = -fila
    for j, s in enumerate(orb):
        collar(ax, j * 0.95, y, s)
    ax.text(5 * 0.95 - 0.2, y, f"órbita {fila + 1}", va="center", fontsize=9.5, color=TEXTO_2)
yc = -len(no_const) - 0.3
for j, orb in enumerate(constantes):
    collar(ax, j * 0.95, yc, orb[0])
ax.text(2 * 0.95 - 0.2, yc, "constantes: forman órbitas de un solo elemento", va="center",
        fontsize=9.5, color=TEXTO_2)
ax.set_xlim(-0.6, 7.6)
ax.set_ylim(yc - 0.6, 0.6)
ax.set_aspect("equal")
ax.axis("off")
ax.set_title(f"{a}⁵ = {a**p} secuencias: {len(constantes)} constantes y "
             f"{len(no_const)} órbitas de {p}, así que 5 divide a 2⁵ − 2 = 30", color=TEXTO, fontsize=10.5)
guardar(fig, 3, "collares-fermat")

# --- Figura 4.1 ---------------------------------------------------------------
n = np.arange(1, 101)
phi = np.array([sum(1 for k in range(1, m + 1) if gcd(k, m) == 1) for m in n])
primo = np.array([m > 1 and all(m % d for d in range(2, int(m**0.5) + 1)) for m in n])
fig, ax = plt.subplots(figsize=(7.4, 4.2))
ax.plot([1, 100], [0, 99], color=TEXTO_2, lw=1, ls=(0, (5, 3)))
ax.text(74, 66, "φ(p) = p − 1", rotation=33, fontsize=9.5, color=TEXTO_2)
ax.scatter(n[~primo], phi[~primo], s=16, color=AZUL, label="n compuesto (o n = 1)")
ax.scatter(n[primo], phi[primo], s=22, color=NARANJA, label="n primo")
for m in (60, 90):
    ax.annotate(f"φ({m}) = {phi[m - 1]}", xy=(m, phi[m - 1]), xytext=(m - 6, phi[m - 1] - 12),
                fontsize=9, color=TEXTO, arrowprops=dict(arrowstyle="-", color=TEXTO_2, lw=0.7))
ax.set_xlabel("n")
ax.set_ylabel("φ(n)")
ax.set_xlim(0, 102)
ax.set_ylim(0, 102)
ax.legend(fontsize=9.5, loc="upper left")
guardar(fig, 4, "phi-euler")
