---
title: Notes
---

## History

Reduction is older than Lie groups. It began with quadratic forms: a basis $v_1, \dots, v_n$ of a lattice gives the form $\sum_{i,j} \langle v_i, v_j \rangle x_ix_j$, and a good basis gives small coefficients. Lagrange and Gauss treated two variables, and Hermite treated $n$ variables around 1850 [@hermite1851]. Minkowski made lattices of points and convex bodies the subject of a book, the geometry of numbers [@minkowski1896]. The books [@cassels1997] and volume T2 of this handbook continue there.

In 1945 Siegel proved the mean value theorem [@siegel1945b], and a year later Mahler published the paper with his criterion [@mahler1946]. Macbeath and Rogers returned to the mean value theorem in 1958 [@macbeathrogers1958]. In 1962 Borel and Harish-Chandra proved that the integer points of a semisimple group over $\mathbb{Q}$ are a lattice [@borelharishchandra1962]. They and, in the same year, Mostow and Tamagawa [@mostowtamagawa1962] proved the compactness criterion that Godement had conjectured. In @thm:mahl-siegel and @thm:mahl-mahler we followed the usual modern order: first the reduction of bases, and then the criterion.

## Recent work

The space $X_n$ is now a main tool of number theory, because questions on integers become questions on orbits. Oppenheim conjectured that a nondegenerate indefinite quadratic form in at least three variables takes arbitrarily small nonzero values at integer points, unless it is a multiple of a form with rational coefficients. Margulis proved this by a study of the orbits of $SO(2, 1)$ in $X_3$ [@margulis1989]. @lem:mahl-closed-orbit is the exceptional case: for an integral form the orbit is closed.

Section 12.8 has an analogue for two numbers at the same time. Littlewood's conjecture says that $\inf_q q\,\lVert q\alpha \rVert\,\lVert q\beta \rVert = 0$ for all real $\alpha$ and $\beta$. It is a statement on the orbits of a group of diagonal matrices in $X_3$. Einsiedler, Katok and Lindenstrauss proved that the set of the exceptions $(\alpha, \beta)$ has Hausdorff dimension $0$ [@einsiedlerkatoklindenstrauss2006]. The conjecture itself is open. Badly approximable numbers, in contrast, are not rare: they form a set of full Hausdorff dimension. Dani used a theorem of Schmidt of this kind for matrices to show that the bounded orbits are a large set [@dani1985].

## Other books

The standard book on lattices in Lie groups is [@raghunathan1972], and [@margulis1991] treats semisimple groups. [@einsiedlerward2011] uses the spaces $X_2$ and $\mathrm{Heis}/\Gamma$ in ergodic theory, with a chapter on continued fractions and one on the geodesic flow. The hyperbolic geometry of $\mathcal{F}$ belongs to volume G2, and the flows on $X_n$ to volume X8.

Mathlib has the domain $\mathcal{F}$ as `ModularGroup.fd`, and part 1 of @thm:mahl-modular as `ModularGroup.exists_smul_mem_fd` [@mathlib2026]. It has the covolume of a subgroup as `MeasureTheory.covolume`. It does not have Siegel sets, the criterion of Mahler or the mean value theorem of Siegel.
