---
title: Complex tori and the Weierstrass function
---

The curve $y^2 + y = x^3 - x$ has the rational point $(0, 0)$, and its multiples never return to $O$. Over $\mathbb{C}$ the same curve is a parallelogram with opposite sides glued, and adding points is adding complex numbers. The point $(0, 0)$ sits at $z \approx 0.9296 + 1.2257i$, and $2(0, 0) = (1, 0)$ sits at $2z$, reduced by a period (@fig:ctor-opening).

::: figure fig:ctor-opening {fig=t4-ctor-opening width=0.95}
Left: the period parallelogram of $y^2 + y = x^3 - x$, with sides $\omega_1 \approx 2.9935$ and $\omega_2 \approx 2.4514i$. The bottom edge and the middle line $\operatorname{Im} z = \omega_2/2$ are drawn thick. Right: the real points of the curve, the branch and the oval. The map $z \mapsto (\wp(z), \wp'(z))$, followed by a change of coordinates, takes the bottom edge onto the branch and the middle line onto the oval. It takes the marked point $z_P$ to $P = (0, 0)$ and $2z_P$ to $2P = (1, 0)$.
:::

N5, Chapter 13, built the analysis. A lattice $\Lambda$ gives the Weierstrass function $\wp$, and $z \mapsto (\wp(z), \wp'(z))$ maps the torus $\mathbb{C}/\Lambda$ onto a cubic curve. This chapter turns that picture into a tool for the arithmetic of the earlier chapters.

The first result goes the other way. Every elliptic curve over $\mathbb{C}$, in any Weierstrass form, comes from a lattice, and the two j-invariants agree. Isomorphic curves come from lattices that differ by a complex factor. The torus then shows at a glance that $E[n] \cong (\mathbb{Z}/n\mathbb{Z})^2$ over $\mathbb{C}$. For a curve over $\mathbb{Q}$ the Galois group acts on this group by $2 \times 2$ matrices.

The periods of a curve are integrals of its invariant differential, and the real period is an elliptic integral that the AGM computes fast. For the curve above it is $5.98691729\ldots$, a number that the conjecture of Birch and Swinnerton-Dyer needs. The real points form one or two circles, as the sign of $\Delta$ decides. Holomorphic maps between tori are multiplications $z \mapsto \alpha z$, and an $\alpha$ that is not an integer points to complex multiplication. A last section links the torus to the genus of G3.

## Goals

After this chapter you can:

- put any Weierstrass equation over $\mathbb{C}$ in the form $Y^2 = 4X^3 - g_2X - g_3$, find its lattice, and prove that the two j-invariants agree;
- decide when two curves over $\mathbb{C}$ are isomorphic by comparing their lattices up to homothety;
- describe $E[n]$ over $\mathbb{C}$, read the division polynomials on the torus, and compute the Galois action on $E[2]$ for a curve over $\mathbb{Q}$;
- compute the periods and the real period of a curve over $\mathbb{R}$ with the AGM, to any precision;
- describe $E(\mathbb{R})$ through the lattice, and find a point of the torus over a real point by the elliptic logarithm;
- find all holomorphic maps between two tori, and say when a torus has maps other than multiplication by $n$.

## Prerequisites

From N5, Chapter 13, you need all of it: [[period-lattice|lattices]] (@def:ell-lattice), the [[weierstrass-p-function|Weierstrass function]] (@def:ell-wp) with its differential equation (@eq:ell-differential-equation), the curve of a [[complex-torus|complex torus]] (@prop:ell-torus-curve), the [[j-invariant|j-invariant]] of a lattice (@def:ell-j-invariant), the uniformization theorem (@thm:ell-uniformization) and the [[arithmetic-geometric-mean|arithmetic-geometric mean]] (@def:ell-agm, @thm:ell-agm-period). From Chapter 2 you need Weierstrass equations (@def:glaw-weierstrass), their invariants (@def:glaw-discriminant, @def:glaw-j-invariant), admissible changes (@def:glaw-change) and the group law (@def:glaw-group). From Chapter 3 you need [[torsion-point|torsion points]] (@def:tors-torsion-point) and [[division-polynomial|division polynomials]] (@def:tors-division-polynomial). From A5 you need the [[galois-group|Galois group]] of an extension (@def:ftgt-galois-group). From N2, Chapter 14, you need the [[torus|torus]] as a surface (@eq:surf-torus).
