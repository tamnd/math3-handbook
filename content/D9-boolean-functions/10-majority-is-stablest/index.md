---
title: Majority is stablest
---

Which balanced Boolean function without an influential coordinate changes least under noise? This chapter proves that the majority does. Let $f \colon \{-1, 1\}^n \to [0, 1]$ have the mean $\mu$ and every influence at most $\varepsilon \le e^{-e}$, and let $0 \le \rho < 1$. Then
$$ \operatorname{Stab}_\rho[f] \le \Lambda_\rho(\mu, \mu) + \Big( 9 + \frac{3}{1 - \rho} \Big) \frac{\ln \ln(1/\varepsilon)}{\ln(1/\varepsilon)} , $$
where $\Lambda_\rho(\mu, \mu)$ is the stability of a halfspace of measure $\mu$ in Gaussian space. The proof goes to Gaussian space with the invariance principle of Chapter 9, and there it uses Borell's theorem: halfspaces are the most stable sets. The chapter then applies the result to elections, to the maximum cut and to Gaussian isoperimetry. @fig:mjst-table compares three voting rules on $15$ voters with the limit $\frac{2}{\pi} \arcsin \rho$ of the majority.

::: figure fig:mjst-table {fig=d9-mjst-table width=0.6}
The noise stability $\operatorname{Stab}_\rho$ of three balanced rules on $15$ voters: the dictator, the halfspace with $w = 5$ and $\mathrm{Maj}_{15}$. The dashed curve is $\frac{2}{\pi} \arcsin \rho$, the limit for the majority. The dotted line marks $\rho = \frac12$, the value in the table of @sec:mjst-opening. The cycle of $\mathrm{Maj}_3$ in that table stays within $0.026$ of $\mathrm{Maj}_{15}$ and is not drawn.
:::

## Goals

After this chapter you can:

- compute and estimate the quadrant function $\Lambda_\rho$, the Gaussian stability of halfspaces;
- prove Borell's theorem by the noise semigroup, and say where the sign of $\rho$ enters;
- prove that majority is stablest with explicit constants, also for low-degree influences and for $\rho < 0$;
- derive the bound $0.91226$ for rational results, the cut test and its number $0.87857$, and Gaussian isoperimetry;
- tell which results are proved, which are stated, and which rest on a conjecture.

## Prerequisites

From this volume you need:

- Parseval's identity (@thm:wcub-parseval) and [[influence-of-coordinate|influences]] (@def:infl-influence, @prop:infl-fourier);
- [[noise-stability|noise stability]], the [[noise-operator|noise operator]] and Sheppard's formula (@prop:nstb-stability, @lem:nstb-sheppard, @thm:nstb-majority, @thm:nstb-kalai);
- the Gaussian noise operator and Hermite expansion (@prop:gsip-noise, @prop:gsip-eigen) and @prop:gsip-bounded.

From probability you need:

- [[gaussian-random-vector|Gaussian vectors]] and the [[bivariate-normal-distribution|bivariate normal law]] (@prop:lind-gaussian-linear, @prop:jd-bivariate-normal).

From measure theory you need:

- the theorems of Fubini and Tonelli, dominated convergence and differentiation under the integral sign (@thm:fub-fubini, @thm:mct-dominated, @thm:mct-parameter-derivative).
