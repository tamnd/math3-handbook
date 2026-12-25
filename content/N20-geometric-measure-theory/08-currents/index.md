---
title: "Currents"
---

Take $k$ circles of radius $1/k$ and spread them over a square. Their total length is $2\pi$ for every $k$. The total length never becomes smaller, and the circles come near every point of the square. But the integral of a fixed smooth $1$-form over all of them goes to $0$. @fig:curr-opening shows the first stages. A limit of curves as sets keeps too much, and a limit as functionals on forms keeps what a boundary needs.

::: figure fig:curr-opening {fig=n20-curr-opening width=0.95}
The $k$ circles of radius $1/k$ in a square of side $2$, for $k = 2, 4, 8$. The total length is $2\pi$ in each square. The $k$ discs have the total area $\pi/k$.
:::

In this chapter a surface is what it does to forms. Such a functional is a *current*. It has a boundary and an area, and we may add, push, cut and compare such objects. Chapter 9 uses them to find surfaces of least area.

## Goals

After this chapter you can:

- compute the comass of a form and the mass of a current;
- compute boundaries and images of currents, and use the homotopy formula;
- show that a normal current of top dimension is a function of bounded variation;
- say which currents are rectifiable or integral, and cut them into slices;
- estimate a flat norm from both sides, by a filling and by a form.

## Prerequisites

From A2: exterior powers and their inner product (@def:wedge-exterior-power, @prop:wedge-inner, @thm:wedge-gram-volume, @prop:wedge-induced). From G4: forms, pullback and $d$ (@def:dfm-k-form, @def:dfm-pullback, @thm:dfm-pullback-d, @thm:dfm-dd-zero), the boundary orientation (@def:stk-boundary-orientation), Stokes's theorem (@thm:stk-stokes), and partitions of unity (@thm:pou-partition-exists). From N6: Tonelli's theorem (@thm:fub-tonelli), dominated convergence (@thm:mct-dominated), monotone functions (@thm:ldiff-monotone) and mollifiers (@prop:lsp-mollify). From N7: separation of convex sets (@thm:hahn-separation-strict), extension of functionals (@thm:hahn-norming) and distributions (@def:lcvx-distribution).

From Chapter 1: vector measures (@prop:hcov-polar, @thm:hcov-vector-riesz). From Chapter 2: extension of Lipschitz maps (@thm:lipf-kirszbraun) and Rademacher's theorem (@thm:lipf-rademacher). From Chapter 4: tangent planes, pieces, and the area and coarea formulas on rectifiable sets (@cor:rcfb-locality, @lem:rcfb-pieces, @lem:rcfb-tangential, @thm:rcfb-area, @thm:rcfb-coarea). From Chapter 6: functions of bounded variation, their compactness and their coarea formula (@def:fper-bv, @thm:fper-compactness, @thm:fper-coarea).

"Section 8.3" and the like refer to this chapter. Always $U$ is an open subset of $\mathbb{R}^n$, and $e_1, \dots, e_n$ is the standard basis. The measure $\mathcal{H}^m$ has the constant of Chapter 1.
