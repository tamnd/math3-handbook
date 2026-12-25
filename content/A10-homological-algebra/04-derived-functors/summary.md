---
title: Summary
---

- The derived functors of a left exact $F$ are $R^iF(A) = H^i(F(I))$ for an injective resolution $A \to I$ (@def:drvf-right). They do not depend on $I$, $R^0F = F$, and they are $0$ on injective objects in positive degrees (@prop:drvf-independent).
- A short exact sequence gives a natural long exact sequence with $\delta\colon R^iF(C) \to R^{i+1}F(A)$ (@thm:drvf-long-exact).
- A delta functor that is effaceable in positive degrees is universal (@thm:drvf-universal). So two theories with a long exact sequence that agree in degree $0$ and are both effaceable are the same.
- A resolution by $F$-acyclic objects computes $R^iF$ (@thm:drvf-acyclic). Acyclic objects in the middle of an exact sequence shift the degree (@prop:drvf-shifting).
- For a tower of modules $R^1\lim$ is the cokernel of $\Delta$, and $R^i\lim = 0$ for $i \geq 2$ (@thm:drvf-lim). It is $0$ under the Mittag-Leffler condition (@prop:drvf-mittag-leffler). For multiplication by $p$ on $\mathbb{Z}$ it is $\mathbb{Z}_p/\mathbb{Z}$.
- The cohomology of a limit of complexes with surjective maps sits between $R^1\lim H^{i-1}$ and $\lim H^i$ (@thm:drvf-milnor).
- $H^i(X, \mathcal{F})$ is the derived functor of the global sections. A class of positive degree is $0$ near each point (@prop:drvf-locally-zero). Flasque sheaves are acyclic (@thm:drvf-flasque).
- Two open sets, or two closed sets, that cover $X$ give a Mayer-Vietoris sequence (@thm:drvf-mayer-vietoris, @prop:drvf-mayer-vietoris-closed).
- For a constant sheaf an interval has no cohomology in positive degrees (@thm:drvf-interval), and the circle has $H^1(S^1, A) \cong A$ (@prop:drvf-circle).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $R^iF$ | the right derived functor of degree $i$ of a left exact functor $F$ | @sec:drvf-derived |
| $L_iF$ | the left derived functor of degree $i$ of a right exact functor $F$ | @sec:drvf-derived |
| $R^1\lim M_n$ | the first derived functor of the limit of a tower of modules | @sec:drvf-lim |
| $\Gamma(X, \mathcal{F})$ | the group of the global sections of a sheaf on a space $X$ | @sec:drvf-sheaf |
| $\mathcal{F}\vert_Y$ | the inverse image of a sheaf on a space $X$ along the inclusion of a subspace $Y$ | @sec:drvf-sheaf |
| $H^i(X, \mathcal{F})$ | the cohomology of a space with values in a sheaf | @sec:drvf-sheaf |
