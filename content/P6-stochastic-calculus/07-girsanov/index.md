---
title: "Girsanov's theorem"
---

A Brownian motion with the drift $-\frac12$ reaches the level $1$ with probability $e^{-1} = 0.3679$, and a Brownian motion without drift reaches it with probability $1$ (@fig:girs-drift). The two processes run on the same paths. What changes is the weight that each path gets: on the time interval $[0, t]$, the law of $B_s - s/2$ has the density $e^{-B_t/2 - t/8}$ with respect to the law of $B$. This chapter studies such changes of measure on a filtration.

::: figure fig:girs-drift {fig=p6-girs-drift width=0.95}
(a) Twenty paths of $B_t - t/2$ on $[0, 20]$ and the level $1$. Seven of them reach it (in colour), and the drift carries the others down. (b) The probability that $B_s - s/2$ reaches $1$ by the time $t$, which grows to $e^{-1} = 0.3679$ (dashed), and the same probability without drift (dotted), which grows to $1$.
:::

Section 7.2 describes a measure $\mathbb{Q}$ with a density on $\mathcal{F}_T$ by the martingale $Z_t = \mathbb{E}[d\mathbb{Q}/d\mathbb{P} \mid \mathcal{F}_t]$. When this martingale is continuous and positive, it is a stochastic exponential $\mathcal{E}(L)$. Girsanov's theorem (Section 7.3) says what happens to a local martingale $M$ under $\mathbb{Q}$: it becomes a local martingale after the drift $\langle M, L \rangle$ is taken away. For Brownian motion, $B - \int \theta \, ds$ is a Brownian motion under the measure with density $\mathcal{E}(\int \theta \, dB)$. This needs a mean $\mathbb{E} \, \mathcal{E}(L)_T = 1$, and Novikov's criterion of Section 7.4 gives it.

The theorem has four applications here. The laws of $B$ and of $B + h$ on $C[0, 1]$ are equivalent for the functions $h$ of the Cameron-Martin space, and this computes $\mathbb{E} \exp(-\frac12 \int_0^1 B_s^2 \, ds) = (\cosh 1)^{-1/2}$ (Section 7.5). The equation $dX = b(X) \, dt + dB$ has a weak solution for every bounded Borel drift $b$ (Section 7.6). The first passage time of a Brownian motion with drift has the inverse Gaussian law (Section 7.7). The density of a drift is the likelihood of statistics, and it gives the estimator $X_T/T$ of the drift (Section 7.8).

## Goals

After this chapter you can:

- write the density process of a change of measure and compute conditional means under the new measure;
- state and prove Girsanov's theorem, and find the new drift of a semimartingale under a change of measure;
- check Novikov's criterion, and recognize a stochastic exponential that is a strict local martingale;
- compute the density of $B + h$ for $h$ in the Cameron-Martin space, and compute Gaussian functionals by a change of measure;
- build weak solutions of $dX = b(X) \, dt + dB$ for bounded Borel $b$, and prove that they are unique in law;
- derive the law of a first passage time with drift, and simulate it with the weights of Girsanov.

## Prerequisites

From Chapter 1: local martingales and their reduction (@def:qvs-local-martingale, @lem:qvs-reduce, @prop:qvs-supermartingale), local martingales of finite variation (@thm:qvs-fv-constant), the bracket and the covariation (@thm:qvs-bracket, @prop:qvs-covariation-properties, @thm:qvs-semimartingale-bracket, @prop:qvs-h2-bracket) and strict local martingales (@def:qvs-strict). From Chapter 2: the integral and its rules (@eq:itoi-characterization, @prop:itoi-stopping, @def:itoi-semimartingale-integral, @prop:itoi-riemann, @thm:itoi-dominated) and Wiener integrals (@prop:itoi-wiener-gaussian). From Chapter 3: Itô's formula and the product rule (@thm:itof-ito, @thm:itof-product), the stochastic exponential (@thm:itof-exponential, @prop:itof-exp-bm, @exr:itof-exp-bounded) and the inverse distance (@prop:itof-inverse-strict). From Chapter 4: Lévy's characterization (@thm:bdg-levy). From Chapter 5: the Ornstein-Uhlenbeck equation (@prop:ssde-ou). From Chapter 6: weak solutions, uniqueness in law and the martingale problem (@def:wsol-weak-solution, @def:wsol-uniqueness-in-law, @def:wsol-martingale-problem, @thm:wsol-equivalence, @eq:wsol-generator, @eq:wsol-mf, @lem:wsol-law, @thm:wsol-existence, @thm:wsol-yamada-watanabe) and Tanaka's equation (@prop:wsol-tanaka). From N6: the π-λ theorem (@thm:salg-pi-lambda), Vitali's theorem (@thm:mct-vitali), Fubini's theorem (@thm:fub-fubini), $L^p$ spaces (@thm:lsp-holder, @prop:lsp-jensen, @thm:lsp-dense, @prop:lsp-riesz-subsequence) and the Radon-Nikodym theorem (@thm:radn-radon-nikodym). From P3: conditional expectation (@thm:cexp-properties), uniformly integrable martingales (@thm:mconv-ui, @prop:mconv-cexp-ui, @prop:mconv-radon-nikodym) and the change of probability (@def:pexp-change-measure). From P4: càdlàg versions (@thm:ctm-cadlag), optional stopping (@thm:ctm-optional-stopping), Kolmogorov's extension theorem (@thm:kext-extension), the reflection principle (@cor:ctm-maximum, @eq:ctm-bridge), the Brownian bridge (@def:gpr-bridge), the exit of Brownian motion with drift (@prop:ctm-wald, @eq:ctm-sup-drift) and passage times (@prop:ctm-first-passage). The link section uses maximum likelihood from P2 (@def:mle-likelihood, @def:mle-mle, @def:mle-fisher-information, @thm:mle-cramer-rao, @def:mle-kl).

The filtration $(\mathcal{F}_t)$ satisfies the usual conditions (@def:ctm-usual-conditions), and $\mathcal{F}_\infty = \sigma(\bigcup_t \mathcal{F}_t)$. Local martingales are continuous. Two measures are equivalent on a σ-algebra, $\mathbb{Q} \sim \mathbb{P}$, if each is absolutely continuous with respect to the other. $\mathbb{E}$ is the mean under $\mathbb{P}$, and $\mathbb{E}_{\mathbb{Q}}$ the mean under $\mathbb{Q}$. The letter $\theta$ is a drift that Girsanov's theorem removes, and $\operatorname{sgn}(x) = 1$ for $x > 0$ and $\operatorname{sgn}(x) = -1$ for $x \le 0$, as in Chapter 4.
