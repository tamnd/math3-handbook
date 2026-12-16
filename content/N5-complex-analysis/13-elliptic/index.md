---
title: Elliptic functions
---

The functions $\sin z$ and $e^{z}$ repeat themselves along one direction: $e^{z + 2\pi i} = e^z$. A nonconstant entire function cannot repeat itself along two independent directions, since it would be bounded on a parallelogram and so on all of $\mathbb{C}$. A meromorphic function can. @fig:ell-opening shows the grid of points $m \omega_1 + n \omega_2$ along which such a function repeats, and one cell of the grid that holds all its values.

::: figure fig:ell-opening {fig=n5-ell-opening width=0.6}
A lattice $\Lambda = \mathbb{Z} \omega_1 + \mathbb{Z} \omega_2$ with a fundamental parallelogram $P$ (shaded) and some of its translates by lattice points. An elliptic function takes the same value at $z$ and at each point $z + \omega$, $\omega \in \Lambda$.
:::

Such functions are called elliptic, because they first appeared as the inverse functions of the integrals for the length of an ellipse. The theory joins three subjects: complex analysis, which gives the functions; algebra, which gives the cubic equation $y^2 = 4x^3 - g_2 x - g_3$ that they satisfy; and the arithmetic of lattices, which classifies them. The arc of a pendulum, the length of an ellipse and the group law on a cubic curve all come out of one function, the Weierstrass function $\wp$.

## Goals

After this chapter you can:

- state and use the theorems of Liouville on elliptic functions: no poles means constant, the residues add up to $0$, and the zeros and poles have equal counts;
- define $\wp$ by its lattice sum, find its Laurent series, and derive its differential equation;
- explain why $z \mapsto (\wp(z), \wp'(z))$ maps the torus onto a cubic curve, and add points on the curve;
- compute complete elliptic integrals and the period of a pendulum by the arithmetic-geometric mean;
- describe lattices up to scaling by the modular group and the $j$-invariant.

## Prerequisites

The chapter uses Liouville's theorem (@thm:cif-liouville), Laurent series and poles (@thm:laur-laurent, @def:laur-pole, @def:laur-meromorphic), the residue theorem (@thm:res-residue-theorem) and the argument principle (@thm:argp-argument-principle). Möbius maps of the upper half plane come from Chapter 9 (@def:conf-mobius).
