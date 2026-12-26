---
title: "Lévy's characterization and the Burkholder-Davis-Gundy inequalities"
---

The process $Y_t = \int_0^t \operatorname{sgn}(B_s) \, dB_s$ is a continuous martingale, and its bracket is $\int_0^t \operatorname{sgn}(B_s)^2 \, ds = t$, the bracket of a Brownian motion. Its path looks different from the path of $B$ (@fig:bdg-sgn-integral): it moves with $B$ while $B > 0$ and against $B$ while $B \le 0$. Yet this chapter proves that $Y$ is a Brownian motion. The reason is a theorem of Lévy: among continuous local martingales, only the bracket decides whether the process is a Brownian motion.

::: figure fig:bdg-sgn-integral {fig=p6-bdg-sgn-integral width=0.95}
(a) The path $B$ of @ex:itoi-three-sums on $[0, 1]$, with $2000$ steps. (b) The left sums of $\int_0^t \operatorname{sgn}(B_s) \, dB_s$ along the same path (solid) and the path $\lvert B_t \rvert$ (dashed). The solid path follows $B$ where $B > 0$ and mirrors it where $B \le 0$, and it ends at $-0.3581$.
:::

Lévy's theorem has two strong consequences. Every continuous local martingale is a Brownian motion that runs with a random clock, the bracket $\langle M \rangle$ (Section 4.3). For a planar Brownian motion $Z$ and an analytic function $f$, the process $f(Z)$ is again a planar Brownian motion with a new clock (Section 4.4). This gives the law of the point where $Z$ leaves a half plane, and it shows that $Z$ winds around $0$ without end.

The clock also controls the size of a martingale. The inequalities of Burkholder, Davis and Gundy say that the maximum $\sup_{t \le \tau} \lvert M_t \rvert$ and the square root $\langle M \rangle_\tau^{1/2}$ have comparable moments of every order $p > 0$ (Section 4.5). Section 4.6 uses them to decide when a stochastic integral is a uniformly integrable martingale, and it computes $\mathbb{E} \sup_{s \le 1} \lvert B_s \rvert = \sqrt{\pi/2}$ from the exit time of an interval.

## Goals

After this chapter you can:

- prove that a continuous local martingale with the bracket of a Brownian motion is one, in $\mathbb{R}$ and in $\mathbb{R}^d$;
- write a continuous local martingale as a time-changed Brownian motion, and read its behaviour at large times from its bracket;
- find the clock of $f(Z)$ for a planar Brownian motion $Z$ and an analytic $f$, and compute exit laws with it;
- state and prove the inequalities of Burkholder, Davis and Gundy for every $p > 0$, by Itô's formula for $p \ge 2$ and by a good-$\lambda$ inequality for all $p$;
- decide with the bracket whether a local martingale is a uniformly integrable martingale;
- compute $\mathbb{E} \sup_{s \le 1} B_s$ and $\mathbb{E} \sup_{s \le 1} \lvert B_s \rvert$, and check them by simulation.

## Prerequisites

From Chapter 1: local martingales and the supermartingale property (@def:qvs-local-martingale, @prop:qvs-supermartingale), the reduction by stopping (@lem:qvs-reduce), and the bracket and the covariation (@thm:qvs-bracket, @def:qvs-covariation). Also from Chapter 1: a bracket that does not grow (@cor:qvs-bracket-zero) and the space $\mathbb{H}^2$ (@def:qvs-h2, @prop:qvs-h2-bracket). From Chapter 2: the bracket of a stochastic integral (@prop:itoi-stopping) and @ex:itoi-sign. From Chapter 3: Itô's formula with time (@thm:itof-ito, @cor:itof-time), harmonic functions (@prop:itof-harmonic) and the equation of the Bessel process (@eq:itof-bessel). From P3: characteristic functions (@thm:chf-uniqueness). From P4: Brownian motion in $\mathbb{R}^d$ (@def:bmc-brownian-rd), optional stopping (@thm:ctm-optional-stopping), Doob's inequalities (@prop:ctm-doob), the reflection principle (@thm:ctm-reflection) and recurrence (@prop:ctm-recurrence).

The filtration $(\mathcal{F}_t)$ satisfies the usual conditions (@def:ctm-usual-conditions). A Brownian motion $B$ in $\mathbb{R}^d$ is an $(\mathcal{F}_t)$ Brownian motion if it is adapted and $B_t - B_s$ is independent of $\mathcal{F}_s$ for $s < t$. Local martingales are continuous. For a process $X$ and a stopping time $\tau$, $X^*_\tau = \sup_{t \le \tau} \lvert X_t \rvert$, and $\langle M \rangle_\infty = \lim_{t \to \infty} \langle M \rangle_t \in [0, \infty]$.
