---
title: Summary
---

- Let $\beta, \gamma > 0$ and $s_0, i_0 > 0$ with $s_0 + i_0 \le 1$. The SIR model @eq:sirm-sir has one solution for all $t \ge 0$, and $s + i - R_0^{-1} \ln s$ is constant along it. The fraction $i$ has a peak if and only if $R_0 s_0 > 1$, at $s = 1/R_0$, with the value @eq:sirm-peak. The limit $s_\infty$ is the only root in $(0, s_0)$ of @eq:sirm-final-relation, and $R_0 s_\infty < 1$ (@thm:sirm-final-size).
- As $i_0 \to 0$ and $s_0 \to 1$, the final size tends to the largest root $z \in [0, 1)$ of $1 - z = e^{-R_0 z}$. This root is positive if and only if $R_0 > 1$ (@prop:sirm-final-equation). The epidemic passes the threshold $1 - 1/R_0$ and ends above it.
- Let $A \ge 0$ be bounded and measurable with $R_0 = \int A < \infty$, let $\Lambda_0 \ge 0$ be continuous, bounded and integrable, and let $s_0 \in (0, 1]$. The age-of-infection model @eq:sirm-kermack has exactly one solution. It is $C^1$, positive and nonincreasing, and its limit satisfies @eq:sirm-kermack-final, which contains $A$ only through $R_0$. If $\int \Lambda_0 > 0$, this is the only root in $(0, s_0)$; if $\int \Lambda_0 = 0$, the solution is constant (@thm:sirm-kermack).
- Let $R_0 > 1$, $g = A/R_0$, and let $\Lambda_0 \ge 0$ be continuous, bounded and not $0$ everywhere. The equation $R_0 \int e^{-r\tau} g = 1$ has one real root $r > 0$. The solution $j$ of the linear equation @eq:sirm-linear, the model near $s = 1$, grows like $e^{rt}$ (@thm:sirm-growth-rate). This is no claim on the nonlinear model for all time.
- For a density $g$ with finite mean $T_g$ and $r > 0$, the number @eq:sirm-wallinga satisfies $1 < R_0 < e^{r T_g}$, and the upper bound is sharp (@cor:sirm-growth-bounds). One growth rate with two laws of $g$ gives two values of $R_0$.
- Let $\beta, \gamma, \mu > 0$ in the endemic model @eq:sirm-endemic. If $R_0 \le 1$, all solutions in $D$ tend to $(1, 0)$. If $R_0 > 1$, all solutions with $I(0) > 0$ tend to the endemic equilibrium @eq:sirm-endemic-point (@thm:sirm-endemic). If $\omega^2 > 0$, the linearized system turns around it with the period $2\pi/\omega$, near $2\pi / \sqrt{\mu(\gamma + \mu)(R_0 - 1)}$ for small $\mu$ (@prop:sirm-period).
- Let $F \ge 0$, let $V$ be invertible with $V^{-1} \ge 0$, and let $A = F - V$ have entries $\ge 0$ off the diagonal, with $A + cI \ge 0$ irreducible. Then $s(A)$ has the sign of $R_0 - 1$, with $R_0 = \rho(F V^{-1})$. The point $0$ attracts all solutions of $x' = A x$ if $R_0 < 1$, is unstable if $R_0 > 1$, and is stable but not attracting if $R_0 = 1$ (@thm:sirm-next-generation). Two splits of one model give the same threshold but different values of $R_0$.
- Let $K \ge 0$ be irreducible. If $\rho(K) \le 1$, then $z = 0$ is the only solution of $z = G(z)$ in $[0, 1]^n$. If $\rho(K) > 1$, there is exactly one more solution $z^*$, it lies in $(0, 1)^n$, and every supersolution $y \ne 0$ has $y \ge z^*$ (@thm:sirm-final-groups). The final sizes of @eq:sirm-groups tend to $z^*$ or $0$ as the first infection $\delta \ne 0$ tends to $0$ (@cor:sirm-final-groups).
- For $R_0 > 1$ and a vaccine of efficacy $e$, the growth stops for all small starts if and only if the coverage $p$ has $p e \ge 1 - 1/R_0$ (@prop:sirm-vaccination).
- Let the susceptibility $X \ge 0$ have $\mathbb{E} X = 1$. Then $R(\Lambda) \le R_0 S(\Lambda)$. The growth stops at an uninfected fraction $S_h \ge 1/R_0$, and the final size is at most the root of $1 - z = e^{-R_0 z}$. Each inequality is strict unless $X$ is constant (@thm:sirm-heterogeneity). For a gamma law with variance $v$, $R = R_0 S^{1 + v}$, and the growth stops at the infected fraction $1 - R_0^{-1/(1 + v)}$ (@cor:sirm-gamma).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $s$ | the susceptible fraction | @sec:sirm-opening |
| $i$ | the infected fraction | @sec:sirm-opening |
| $r$ | the recovered fraction, and later the growth rate at the start | @sec:sirm-opening |
| $\beta$ | the rate of infection | @sec:sirm-opening |
| $\gamma$ | the rate of recovery | @sec:sirm-opening |
| $R_0$ | the basic reproduction number | @sec:sirm-opening |
| $s_0$ | the susceptible fraction at the time $0$ | @sec:sirm-final-size |
| $i_0$ | the infected fraction at the time $0$ | @sec:sirm-final-size |
| $s_\infty$ | the limit of $s$ | @sec:sirm-final-size |
| $z$ | the final size, the fraction infected in the end | @sec:sirm-final-size |
| $i_{\max}$ | the peak of $i$ | @sec:sirm-final-size |
| $A(\tau)$ | the rate of infection at the age $\tau$ of an infection | @sec:sirm-kermack-mckendrick |
| $\Lambda$ | the force of infection, and in Section 4.8 this force added up over the time | @sec:sirm-kermack-mckendrick |
| $\Lambda_0$ | the force of infection from the first infections | @sec:sirm-kermack-mckendrick |
| $g$ | the density of the generation interval | @sec:sirm-growth-rate |
| $T_g$ | the mean generation time | @sec:sirm-growth-rate |
| $j$ | the solution of the linear equation near $s = 1$ | @sec:sirm-growth-rate |
| $\mu$ | the rate of births and of deaths | @sec:sirm-endemic |
| $S^*$ | the susceptible part of the endemic equilibrium | @sec:sirm-endemic |
| $I^*$ | the infected part of the endemic equilibrium | @sec:sirm-endemic |
| $\omega$ | the angular frequency of the swings | @sec:sirm-endemic |
| $F$ | the matrix of the new infections | @sec:sirm-next-generation |
| $V$ | the matrix of the other changes | @sec:sirm-next-generation |
| $K$ | the next-generation matrix $F V^{-1}$ | @sec:sirm-next-generation |
| $s(A)$ | the spectral abscissa, the largest real part of an eigenvalue | @sec:sirm-next-generation |
| $G$ | the map of the final size in groups | @sec:sirm-groups |
| $z^*$ | the positive solution of $z = G(z)$ | @sec:sirm-groups |
| $p$ | the coverage of a vaccine | @sec:sirm-heterogeneity |
| $e$ | the efficacy of a vaccine | @sec:sirm-heterogeneity |
| $X$ | the susceptibility of a person chosen at random | @sec:sirm-heterogeneity |
| $S(\Lambda)$ | the uninfected fraction after the force $\Lambda$ | @sec:sirm-heterogeneity |
| $R(\Lambda)$ | the reproduction number after the force $\Lambda$ | @sec:sirm-heterogeneity |
| $v$ | the variance of $X$ | @sec:sirm-heterogeneity |
