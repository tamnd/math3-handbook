---
title: Complex tori and the Weierstrass function
---

Over $\mathbb{C}$ the curve $y^2 + y = x^3 - x$ is a parallelogram with opposite sides glued, and adding points is adding complex numbers. The point $(0, 0)$ sits at $z \approx 0.9296 + 1.2257i$, and $2(0, 0) = (1, 0)$ sits at $2z$, reduced by a period (@fig:ctor-opening).

::: figure fig:ctor-opening {fig=t4-ctor-opening width=0.95}
Left: the period rectangle of $y^2 + y = x^3 - x$, with sides $\omega_1 \approx 2.9935$ and $\omega_2 \approx 2.4514i$ (the periods of its lattice, @sec:ctor-periods). The bottom edge and the middle line through $\omega_2/2$ are drawn thick. Right: the real points of the curve, the branch and the oval. The map $z \mapsto (\wp(z), \wp'(z))$, followed by a change of coordinates, takes the bottom edge onto the branch and the middle line onto the oval. It takes the marked point $z_P$ to $P = (0, 0)$ and $2z_P$ to $2P = (1, 0)$.
:::

N5, Chapter 13, built the analysis: a lattice $\Lambda$ gives the Weierstrass function $\wp$, and $z \mapsto (\wp(z), \wp'(z))$ maps the torus $\mathbb{C}/\Lambda$ onto a cubic curve. This chapter goes the other way and turns that picture into a tool for arithmetic.

Every elliptic curve over $\mathbb{C}$ comes from a lattice, unique up to a complex factor. The torus shows at once that $E[n] \cong (\mathbb{Z}/n\mathbb{Z})^2$, on which Galois acts by $2 \times 2$ matrices. The AGM computes the real period, $5.98691729\ldots$ for the curve above, which the conjecture of Birch and Swinnerton-Dyer needs. The real points form one or two circles, maps between tori are multiplications $z \mapsto \alpha z$, and a last section links the torus to the genus of G3.

## Goals

After this chapter you can:

- put a Weierstrass equation in the form $Y^2 = 4X^3 - g_2X - g_3$, and prove that its j-invariant is that of its lattice;
- describe $E[n]$ over $\mathbb{C}$ and compute the Galois action on $E[2]$;
- compute the periods of a real curve with the AGM, and describe $E(\mathbb{R})$ on the torus;
- find all holomorphic maps between two tori.

## Prerequisites

From N5, Chapter 13, you need all of it: [[period-lattice|lattices]] (@def:ell-lattice), the [[weierstrass-p-function|Weierstrass function]] (@def:ell-wp) with its differential equation (@eq:ell-differential-equation) and the curve of a [[complex-torus|complex torus]] (@prop:ell-torus-curve). You also need the [[j-invariant|j-invariant]] of a lattice (@def:ell-j-invariant), the uniformization theorem (@thm:ell-uniformization) and the [[arithmetic-geometric-mean|arithmetic-geometric mean]] (@def:ell-agm, @thm:ell-agm-period). From Chapter 2 you need Weierstrass equations (@def:glaw-weierstrass), their invariants (@def:glaw-discriminant, @def:glaw-j-invariant), admissible changes (@def:glaw-change) and the group law (@def:glaw-group). From Chapter 3 you need [[torsion-point|torsion points]] (@def:tors-torsion-point) and [[division-polynomial|division polynomials]] (@def:tors-division-polynomial). From A5 you need the [[galois-group|Galois group]] of an extension (@def:ftgt-galois-group). From N2, Chapter 14, you need the [[torus|torus]] as a surface (@eq:surf-torus).
