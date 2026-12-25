---
title: Summary
---

- For an algebraic $\alpha$ of degree $n$ the exponents of Liouville, Thue, Siegel, Dyson and Roth are $n$, $\frac n2 + 1$, $\min_s(\frac n{s+1} + s)$, $\sqrt{2n}$ and $2$ (@prop:dsie-liouville, @thm:dsie-thue, @thm:dsie-dyson).
- The integer solutions of $Ax = 0$ form a lattice of covolume $\sqrt{\det(AA^{\mathsf T})}/D$ (@prop:dsie-kernel-lattice). There are $N - M$ independent solutions with a product of lengths of at most $c(N)$ times this covolume (@thm:dsie-siegel). Bombieri and Vaaler replace $c(N)$ by $1$ (@thm:dsie-bombieri-vaaler).
- The index weights the orders in $x$ and $y$ differently. It is additive for products (@prop:dsie-index-rules).
- Thue's polynomial $P_0(x) - yP_1(x)$ has degree about $\frac n2m$, coefficients at most $c^m$, and a zero of order $m$ of $P(x, \alpha)$ at $\alpha$ (@prop:dsie-thue-polynomial).
- The determinant $P_0P_1' - P_0'P_1$ is not zero, so by Gauss's lemma a derivative of low order of $P$ is not zero at two fractions (@lem:dsie-nonvanishing).
- One large solution excludes much larger ones (@prop:dsie-two-solutions). So the number of solutions has an effective bound, but the proof gives none for their size (@cor:dsie-count, @lem:dsie-gap).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $H(P)$ | the largest absolute value of a coefficient of a polynomial $P$ with integer coefficients | @sec:dsie-opening |
| $c(\alpha)$ | the constant in Liouville's bound for an algebraic number $\alpha$ | @sec:dsie-opening |
| $\lvert x\rvert_2$ | the Euclidean length of a vector $x$ | @sec:dsie-siegel |
| $c(N)$ | the constant in Siegel's lemma with successive minima | @sec:dsie-siegel |
| $V_r$ | the volume of the unit ball in $\mathbb{R}^r$ | @sec:dsie-siegel |
| $d_K$ | the discriminant of the number field $K$ | @sec:dsie-siegel |
| $\partial_{ij}P$ | the divided derivative of order $(i, j)$ of a polynomial $P$ | @sec:dsie-index |
| $i_{(d;\beta)}(P)$ | the index of a polynomial $P$ at the point $\beta$ with the weights $1/d_1$ and $1/d_2$ | @sec:dsie-index |
| $\operatorname{ind}P$ | the index of a polynomial $P$ at a point, for given weights of the variables | @sec:dsie-index |
| $W$ | the determinant $P_0P_1' - P_0'P_1$ | @sec:dsie-wronskian |
| $V_m(t)$ | the volume of the part of $[0, 1]^m$ where the sum of the coordinates is at most $t$ | @sec:dsie-more |
