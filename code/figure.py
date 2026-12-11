#!/usr/bin/env python3
"""Figure 1 (MIT licence): the 26 solutions of the double-pole system for D=6,
plotted by their coordinate x_1. A lexicographic Groebner basis (SymPy) gives
the eliminant in x_1 (squarefree, degree 25: the 24 nonzero values and 0,
which is shared by two solutions); its roots are found numerically.
Requires sympy, mpmath and matplotlib. Usage: python3 -B figure.py OUT.pdf"""
import sys
from sympy import symbols, expand, Poly, groebner, nroots
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
D = 6; z = symbols("z"); x = symbols("x1:%d" % D)
A = 1 + sum(x[i] * z ** (i + 1) for i in range(D - 1)) + z ** D
P = Poly(1, z); M = []
for j in range(1, D):
    P = Poly(expand(P.as_expr() * A), z); M.append(P.coeff_monomial(z ** (2 * j)))
G = groebner(M, *reversed(x), order="lex")      # last element is univariate in x1
u = [g for g in G.exprs if g.free_symbols <= {x[0]}][0]
roots = [complex(r) for r in nroots(Poly(u, x[0]), n=30, maxsteps=200)]
print("degree of eliminant in x1:", Poly(u, x[0]).degree(), "roots:", len(roots))
fig, ax = plt.subplots(figsize=(4.6, 4.6))
import cmath
for k in range(6):
    w = cmath.exp(2j * cmath.pi * k / 6)
    ax.plot([0, 2.4 * w.real], [0, 2.4 * w.imag], color="0.85", lw=0.6, zorder=0)
ax.scatter([r.real for r in roots if abs(r) > 1e-9], [r.imag for r in roots if abs(r) > 1e-9],
           s=22, color="#126053", zorder=2, label="24 points: four orbits of size 6")
ax.scatter([0], [0], s=60, facecolors="none", edgecolors="#862B51", lw=1.4, zorder=3,
           label="2 points with $x_1=0$: one orbit of size 2")
ax.set_aspect("equal"); ax.set_xlim(-2.4, 2.4); ax.set_ylim(-2.4, 2.4)
ax.set_xlabel(r"Re $x_1$"); ax.set_ylabel(r"Im $x_1$")
ax.legend(loc="lower center", fontsize=7, frameon=False, bbox_to_anchor=(0.5, -0.34))
fig.tight_layout(); fig.savefig(sys.argv[1] if len(sys.argv) > 1 else "figure1.pdf")
