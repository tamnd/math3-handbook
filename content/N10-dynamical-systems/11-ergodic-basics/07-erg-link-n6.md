---
title: Measures and the ergodic theorems
---

## Measures and the ergodic theorems {#sec:erg-measures link=N6}

The Riesz representation theorem of N6, Chapter 12, turns each positive linear functional $J$ on $C(X)$ with $J(1) = 1$ into a Borel probability measure $\mu$ with $J(\varphi) = \int \varphi \, d\mu$. The functional is an invariant integral exactly when $\mu(f^{-1} B) = \mu(B)$ for every Borel set $B$, and $f$ then preserves $\mu$. The invariant integrals of this chapter become Lebesgue measure for the rotations and the doubling map, the measure with density $\rho$ of @eq:erg-logistic-density for $L$, and point masses on the cycles. A preserved measure $\mu$ is ergodic when every Borel set $B$ with $f^{-1} B = B$ has $\mu(B) = 0$ or $1$. The only invariant measure of a uniquely ergodic map is ergodic.

Birkhoff's pointwise ergodic theorem lets $\varphi$ be any integrable function. If $f$ preserves $\mu$, then $A_n \varphi(x)$ converges for $\mu$-almost every $x$ to an invariant function $\varphi^*$ with $\int \varphi^* \, d\mu = \int \varphi \, d\mu$. If $\mu$ is ergodic, then $\varphi^* = \int \varphi \, d\mu$ almost everywhere. Von Neumann's mean ergodic theorem says that for $\varphi \in L^2(\mu)$ the averages converge in the norm of $L^2(\mu)$, to the orthogonal projection of $\varphi$ onto the invariant functions. The measures of $L$ and of the doubling map with the densities $\rho$ and $1$ are ergodic, and the densities are positive. So almost every start in the sense of length gives the averages $\int \varphi \rho \, dx$ of @sec:erg-averages for $L$, and $\int_0^1 \varphi \, dx$ for the doubling map. With $\varphi$ the indicator of a binary interval, this is Borel's theorem that almost every number is normal in base $2$.

Recurrence has a measure form too. Poincaré's recurrence theorem says that if $f$ preserves $\mu$ and $\mu(B) > 0$, then almost every point of $B$ returns to $B$ infinitely often. For ergodic $\mu$, Kac's lemma gives the mean return time to $B$, over the points of $B$, as $1/\mu(B)$. The Markov chain form of @sec:erg-recurrence is the case of the shift with a Markov measure.

The Gauss map $G(x) = 1/x - \lfloor 1/x \rfloor$ of $(0, 1)$ reads continued fractions, the subject of T1 and of @sec:rotn-link-t1. If $x = [0; a_1, a_2, \ldots]$, then $a_1 = \lfloor 1/x \rfloor$ and $G(x) = [0; a_2, a_3, \ldots]$. The map is not continuous at the points $1/k$, so the earlier sections do not apply. It preserves the measure with the density $1/((1 + x) \log 2)$, found by Gauss. The preimages of $[a, b]$ are the intervals $[1/(k + b), 1/(k + a)]$, and their masses add up to $\log_2 \frac{1 + b}{1 + a}$. This measure is ergodic. Birkhoff's theorem then gives the frequency $\log_2\bigl(1 + 1/(k(k + 2))\bigr)$ of the digit $k$ for almost every $x$, which is $\log_2 \frac43 = 0.4150$ for $k = 1$. @fig:erg-gauss checks the density and this frequency on an orbit of $\pi - 3$.

::: figure fig:erg-gauss {fig=n10-erg-gauss panels=2 width=1.0}
(a)~The Gauss map $G(x) = 1/x - \lfloor 1/x \rfloor$, with its branches on $(\frac1{k+1}, \frac1k]$ for $k \le 12$. (b)~The histogram of $10^6$ points of a floating point orbit of $\pi - 3$, in $40$ bins and scaled to area $1$, under the density $1/((1 + x) \log 2)$. Each bar is within $3$ per cent of the density, and the digit $1$ has a frequency within $0.003$ of $0.4150$.
:::

The proofs of these theorems, the entropy of a measure and mixing are in P3 and N16.
