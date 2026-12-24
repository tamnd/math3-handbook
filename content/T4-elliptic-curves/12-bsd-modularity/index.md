---
title: The Birch and Swinnerton-Dyer conjecture and the modularity theorem
---

Around 1960 Birch and Swinnerton-Dyer counted the points of elliptic curves modulo many primes on the EDSAC computer at Cambridge. They formed the product of $N_p/p$ over the good primes up to $X$, where $N_p$ is the number of points over $\mathbb{F}_p$. The product grew faster when the curve had more rational points. Plotted against $\log\log X$, its logarithm followed a line whose slope was the rank (@fig:bsdm-opening).

::: figure fig:bsdm-opening {fig=t4-bsdm-opening width=0.95}
The logarithm of $\prod_{p \le X} N_p/p$, over the primes of good reduction, against $\log\log X$ for 21 bounds $X = 10^{k/4}$ from $10$ to $10^6$. The four curves have conductors 11, 37, 389 and 5077 and ranks 0, 1, 2 and 3. Dashed lines of slopes 0, 1, 2 and 3 are drawn through the last point of each.
:::

The product is formally the value at $s = 1$ of the L-function of the curve. Birch and Swinnerton-Dyer conjectured that the order of the zero of $L(E, s)$ at $s = 1$ is the rank, and they predicted the leading coefficient. The conjecture is not proved in general, and it is one of the Millennium Problems of the Clay Institute.

The L-function makes sense at $s = 1$ because elliptic curves over $\mathbb{Q}$ are modular: their L-functions are those of cusp forms of weight 2. Wiles, Taylor, Breuil, Conrad and Diamond proved this between 1995 and 2001, and its semistable case proved Fermat's last theorem. This chapter states both results, checks them on the curves of conductors 11 and 37, and outlines the proof of Fermat's last theorem.

## Goals

After this chapter you can:

- compute $a_p$ at good and bad primes, small conductors, and the products of Birch and Swinnerton-Dyer;
- write down the Euler product of $L(E, s)$ and prove that it converges for $\operatorname{Re} s > 3/2$;
- compute $L(E, 1)$ and $L'(E, 1)$, and check the strong form on $y^2 + y = x^3 - x$;
- define cusp forms of weight 2 for $\Gamma_0(N)$, and match the form of level 11 with a curve;
- explain how the Frey curve and Ribet's theorem prove Fermat's last theorem;
- say which cases of the conjecture are proved.

## Prerequisites

From Chapter 3 you need [[good-reduction|good reduction]] (@def:tors-good-reduction) and [[minimal-weierstrass-equation|minimal Weierstrass equations]] (@sec:tors-reduction). From Chapter 4 you need the [[rank-of-elliptic-curve|rank]] (@def:mord-rank) and the [[canonical-height|canonical height]] (@def:mord-canonical), with the regulator defined after it. From Chapter 5 you need [[selmer-group|Selmer groups]] and the 2-part of the [[tate-shafarevich-group|Tate-Shafarevich group]] (@def:tdsc-sha). From Chapter 6 you need the [[trace-of-frobenius|trace of Frobenius]] $a_p$ (@def:ecff-trace) and Hasse's bound (@thm:ecff-hasse). From Chapter 8 you need the [[real-period|real period]] (@def:ctor-real-period). Chapter 9 gives the Galois action on the Tate module (@prop:isog-galois-gl2), and its reduction modulo $p$ is the action on $E[p]$.

From N5, Chapter 12 you need the [[euler-product|Euler product]] of $\zeta$ (@thm:gz-euler-product) and [[analytic-continuation|analytic continuation]]. You also need the [[gamma-function|gamma function]] (@thm:gz-gamma-continuation) and the functional equation of $\zeta$ (@thm:gz-functional-equation). From N5, Chapter 13 you need the [[modular-group|modular group]] (@def:ell-modular-group) and its fundamental domain (@prop:ell-fundamental-domain). From T1, Chapter 9 you need [[fermat-last-theorem|Fermat's last theorem]] (@def:dio-flt) and its case $n = 4$ (@prop:dio-flt4).
