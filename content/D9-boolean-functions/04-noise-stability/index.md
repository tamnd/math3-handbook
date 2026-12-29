---
title: Noise stability and Arrow's theorem
---

A machine that reads votes makes errors. This chapter asks how often a small error in each input changes the value of a Boolean function. The answer is a sum over the levels of the Fourier weights, and the high levels are the first to lose their information. The same sum gives the probability of a circle in an election with three candidates, and from it Arrow's theorem follows. @fig:nstb-curves draws this sum for four functions and for the limit of the majority.

::: figure fig:nstb-curves {fig=d9-nstb-curves width=0.85}
The noise stability $\operatorname{Stab}_\rho$ as a function of $\rho \in [-1, 1]$ for the dictator $x_1$, the parity $\chi_{[3]}$, $\mathrm{Maj}_3$ and $\mathrm{Maj}_9$, and the limit $\frac{2}{\pi} \arcsin \rho$ (dashed). Each curve is odd, since these functions have weight only at odd levels. The curve of $\mathrm{Maj}_9$ lies close to the limit, except near $\rho = \pm 1$, where the limit is steep.
:::

## Goals

After this chapter you can:

- define $\rho$-correlated pairs and the noise operator $T_\rho$, and compute $T_\rho f$, $\operatorname{Stab}_\rho[f]$ and $\operatorname{NS}_\delta[f]$ from the Fourier coefficients;
- prove that the noise stability of the majority tends to $\frac{2}{\pi} \arcsin \rho$, with the central limit theorem in the plane and the formula of Sheppard;
- compute the probability of a rational result in an election with three candidates by the formula of Kalai, and find the number $0.91226$ of Guilbaud;
- prove Arrow's theorem for three and for many candidates, and bound the weight at level 1 of a rule with few circles;
- prove Peres's theorem: every linear threshold function has $\operatorname{NS}_\delta[f] \le \sqrt{3\delta/2}$;
- decide from the Fourier weights whether a sequence of functions is noise sensitive or noise stable, for parities, tribes and the recursive majority.

## Prerequisites

You need Chapter 1: the expansion of @thm:wcub-expansion, the identities of Plancherel and Parseval (@thm:wcub-parseval), the [[fourier-weight|weights]] $W^k[f]$ (@def:wcub-weight) and the coefficients of the majority (@prop:wcub-majority). You need Chapter 2: the [[influence-of-coordinate|influences]] of increasing functions (@prop:infl-monotone), the bound on the total influence of @thm:infl-majority and the [[tribes-function|tribes]] of @prop:infl-tribes. From probability you need the inequalities of Jensen (@thm:jensen) and of Cauchy and Schwarz (@thm:cauchy-schwarz-expectation). @sec:nstb-majority uses the [[bivariate-normal-distribution|bivariate normal law]] (@def:bivariate-normal, @prop:jd-bivariate-normal), the central limit theorem in several dimensions (@thm:lind-multivariate, @prop:lind-gaussian-linear), [[convergence-in-distribution|convergence in law]] (@def:wconv-weak, @thm:wconv-mapping) and Stirling's formula (@thm:stirling).
