---
title: "Link: the critical strip"
---

This section compares the formulas of this chapter with the methods that T3 uses for the zeta function in the critical strip.

## The zeta function in the critical strip {#sec:eums-link-zeta link=T3}

The zeros of $\zeta$ with $0 < \operatorname{Re} s < 1$ decide how regular the prime numbers are. T3 has the same Euler-Maclaurin formula as @thm:anzf-zeta-em, and @thm:eums-zeta agrees with it. The bound @eq:anzf-em-bound there is the bound of @prop:eums-zeta-error. T3 uses it in @alg:anzf-sign-changes to find zeros on the line $\operatorname{Re} s = \frac12$. The algorithm computes a real function with the same absolute value as $\zeta(\frac12 + it)$, and each change of its sign proves that there is a zero. The error bound is a part of that proof, because a sign is certain only if the value is larger than the bound.

The first zeros are at $t = 14.134725$, $21.022040$ and $25.010858$. In @fig:eums-zeta they are the points where the curve touches the axis. @exr:eums-zeta-zero computes $\zeta$ near the first one.

How much work is it? By @eq:eums-zeta-quotient the number $N$ must be larger than about $|t|/(2\pi)$, or the corrections do not decrease. So a value of $\zeta(\frac12 + it)$ costs a number of additions that is proportional to $|t|$. This is good for $t = 100$ and bad for $t = 10^{12}$. T3 has a better formula for large $t$. In the Riemann-Siegel formula @eq:anzf-riemann-siegel the main sum has only about $\sqrt{t/(2\pi)}$ terms. For $t = 1000$ the two numbers are 159 and 12.

| Height $t$ | $t/(2\pi)$ | $\sqrt{t/(2\pi)}$ |
| --- | --- | --- |
| $10^2$ | $16$ | $4$ |
| $10^4$ | $1592$ | $40$ |
| $10^{6}$ | $1.6 \cdot 10^{5}$ | $399$ |
| $10^{12}$ | $1.6 \cdot 10^{11}$ | $4 \cdot 10^{5}$ |

T3 needs Stirling's formula too. The real function above contains the argument of $\Gamma(\frac14 + \frac{it}{2})$, and the number of zeros up to the height $T$ comes from the change of this argument. T3 proves the form that it needs in @thm:anzf-stirling, with an error $O(1/|z|)$ in a sector, and @cor:anzf-gamma-size is @cor:eums-vertical. Our @thm:eums-stirling adds an explicit bound for each number of terms.

::: check chk:eums-link-zeta
1. How many terms does the main sum of the Riemann-Siegel formula have near $t = 5000$, and which $N$ is needed at least for the Euler-Maclaurin formula?
2. Why is the bound of @prop:eums-zeta-error important for a proof that a zero exists, and not only for the number of digits?
:::
