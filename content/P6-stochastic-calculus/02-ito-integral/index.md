---
title: "The Itô integral"
---

A Brownian path has infinite variation on every interval, so $\int_0^t H_s \, dB_s$ is not a Stieltjes integral path by path. Sums of the form $\sum H(s_k)(B(t_{k+1}) - B(t_k))$ still converge in probability, but the limit depends on where the point $s_k$ lies in $[t_k, t_{k+1}]$. For $H = B$ on one path, the sums with the left end, the midpoint and the right end settle at three different values (@fig:itoi-three-sums). Itô's choice is the left end. With it the integral of a bounded process is a martingale, and its second moment is given by an isometry.

::: figure fig:itoi-three-sums {fig=p6-itoi-three-sums width=0.95}
(a) The path of @ex:itoi-three-sums on $[0, 1]$, with $B_1 = -0.0520$. (b) The left, middle and right sums against the number $n$ of intervals, for the divisors $n$ of $1000$ from $10$ on, with the three limits of @eq:itoi-three-limits as horizontal lines.
:::

This chapter builds the integral in four steps. Section 2.2 integrates step processes against a martingale of $\mathbb{H}^2$. Section 2.3 extends the integral to all of $L^2(M)$ by density, and characterizes $H \cdot M$ by its covariation with every $N \in \mathbb{H}^2$. Section 2.4 proves the rules of calculation, and Section 2.5 passes to locally bounded integrands and to continuous semimartingales by stopping. Section 2.6 studies deterministic integrands, which give Gaussian processes, and Section 2.7 defines the Stratonovich integral, which takes the midpoint.

## Goals

After this chapter you can:

- compute the left, middle and right sums for $\int B \, dB$ and find their limits;
- integrate an elementary process against a martingale of $\mathbb{H}^2$ and prove the isometry;
- construct $H \cdot M$ for $H \in L^2(M)$ and characterize it by its covariations;
- use linearity, associativity, the covariation rule and stopping for stochastic integrals;
- integrate a locally bounded process against a continuous semimartingale, and approximate the integral by left sums;
- recognize a Wiener integral as a Gaussian process, and write the Ornstein-Uhlenbeck process with it;
- convert between the Stratonovich and the Itô integral.

## Prerequisites

From Chapter 1: processes of finite variation and their Stieltjes integrals (@def:qvs-finite-variation, @prop:qvs-stieltjes-pathwise), progressive processes (@def:qvs-progressive), local martingales (@def:qvs-local-martingale). Also from Chapter 1: the bracket and the covariation (@thm:qvs-bracket, @def:qvs-covariation, @prop:qvs-covariation-properties) and the Kunita-Watanabe inequality (@thm:qvs-kunita-watanabe). Further, the space $\mathbb{H}^2$ (@def:qvs-h2, @thm:qvs-h2-complete, @prop:qvs-h2-bracket) and semimartingales (@def:qvs-semimartingale). From P4: Brownian motion and its martingales (@prop:brown-martingales), its quadratic variation (@thm:brown-quadratic-variation) and optional stopping (@thm:ctm-optional-stopping). From N7: the Riesz-Fréchet theorem (@thm:hilb-riesz-frechet).

The filtration $(\mathcal{F}_t)$ satisfies the usual conditions (@def:ctm-usual-conditions), and $B$ is an $(\mathcal{F}_t)$ Brownian motion. $\mathbb{H}^2$ is the space of continuous martingales $M$ with $M_0 = 0$ and $\sup_t \mathbb{E} M_t^2 < \infty$ (@def:qvs-h2), with the norm $\lVert M \rVert = (\mathbb{E} M_\infty^2)^{1/2} = (\mathbb{E} \langle M \rangle_\infty)^{1/2}$. A partition of $[0, t]$ is $0 = t_0 < t_1 < \dots < t_n = t$, with the mesh $\max_k (t_{k+1} - t_k)$. $\tau$ and $\sigma$ are stopping times, and $X^\tau$ is the process $X_{t \wedge \tau}$.
