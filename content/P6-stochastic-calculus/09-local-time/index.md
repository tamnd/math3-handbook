---
title: "Local time and Tanaka's formula"
---

How much time does a Brownian path spend at the level $0$? The set $\{s \le 1 : B_s = 0\}$ has Lebesgue measure $0$, so in plain time the answer is $0$. On the right scale it is not: the time spent in the band $(-\varepsilon, \varepsilon)$ up to $t$, divided by $2\varepsilon$, has a limit $L^0_t$ as $\varepsilon \to 0$, the local time at $0$. The same holds at every level $a$, and the local times form a field $(a, t) \mapsto L^a_t$ that is continuous in both variables. @fig:ltim-surface draws it for one path.

::: figure fig:ltim-surface {fig=p6-ltim-surface width=0.75}
The local times of one Brownian path on $[0, 1]$, the path of @ex:ltim-one-path, as the profiles $a \mapsto L^a_t$ at $t = 0.25$ (solid), $0.5$ (dashed), $0.75$ (dotted) and $1$ (dash dot). Each profile is continuous in $a$, and a later profile lies above an earlier one. Two profiles agree at the levels that the path does not visit between their times. The area under the profile at $t = 1$ is $0.9970$, close to $1$.
:::

The function $\lvert x \rvert$ has a corner at $0$, and Itô's formula does not apply to it. Tanaka's formula (Section 9.2) repairs this: $\lvert X_t - a \rvert$ is $\lvert X_0 - a \rvert + \int_0^t \operatorname{sgn}(X_s - a) \, dX_s$ plus an increasing process $L^a$ that grows only when $X = a$. This is the local time of a continuous semimartingale $X$ at $a$. Section 9.3 extends the formula to differences of convex functions, and Section 9.4 shows that $a \mapsto L^a_t$ is a density of the time that $X$ spends near each level. For Brownian motion the local times have a version continuous in $(a, t)$ (Section 9.5).

Three applications follow. Lévy's theorem (Section 9.6) says that $(\lvert B \rvert, L^0)$ has the law of $(S - B, S)$, where $S$ is the running maximum of $B$, through Skorokhod's reflection lemma. Tanaka's formula writes the Brownian motion of Tanaka's equation $dX = \operatorname{sgn}(X) \, dB$ as a function of $\lvert X \rvert$, so no solution is adapted to the completed filtration of $B$ (Section 9.7). The theorems of Ray and Knight (Section 9.8) describe the local times at the time $T_1$ when $B$ first reaches $1$ as a squared Bessel process in the level.

## Goals

After this chapter you can:

- define the local time of a continuous semimartingale by Tanaka's formula, and compute its mean for Brownian motion;
- apply the formula of Itô and Tanaka to differences of convex functions;
- use the occupation times formula to turn time integrals into integrals over the levels;
- prove that the local times of Brownian motion are continuous in the level, and estimate them by the time spent in a band;
- solve Skorokhod's reflection problem, and prove Lévy's theorem on $(\lvert B \rvert, L^0)$;
- explain why Tanaka's equation has no solution adapted to the completed filtration of its Brownian motion;
- state the first theorem of Ray and Knight and check its means with a random walk.

## Prerequisites

From Chapter 1: continuous semimartingales and their brackets (@def:qvs-semimartingale, @thm:qvs-semimartingale-bracket, @cor:qvs-bracket-zero). From Chapter 2: the integral and its rules (@thm:itoi-integral, @cor:itoi-isometry, @prop:itoi-stopping, @eq:itoi-associativity, @def:itoi-semimartingale-integral, @thm:itoi-dominated). From Chapter 3: Itô's formula (@thm:itof-ito) and squared Bessel processes (@def:itof-bessel, @eq:itof-squared-bessel). From Chapter 4: Lévy's characterization and the sign integral (@thm:bdg-levy, @ex:bdg-sgn-bm), and the inequalities of Burkholder, Davis and Gundy (@thm:bdg-bdg). From Chapter 6: Tanaka's equation (@prop:wsol-tanaka). From N6: the π-λ theorem (@thm:salg-pi-lambda), monotone and dominated convergence (@thm:mct-monotone, @thm:mct-dominated) and Fubini's theorem (@thm:fub-fubini). From P4: the theorem of Kolmogorov and Chentsov (@thm:bmc-kolmogorov-chentsov), the usual conditions (@def:ctm-usual-conditions), optional stopping (@thm:ctm-optional-stopping), the reflection principle (@thm:ctm-reflection, @cor:ctm-maximum) and passage times (@prop:ctm-first-passage).

The filtration $(\mathcal{F}_t)$ satisfies the usual conditions, and $B$ is an $(\mathcal{F}_t)$ Brownian motion from $0$ unless another start is named. A continuous semimartingale is written $X = X_0 + M + A$, with the bracket $\langle X \rangle = \langle M \rangle$, and $\lvert A \rvert_t$ is the total variation of $A$ on $[0, t]$. As in Chapter 4, $\operatorname{sgn}(x) = 1$ for $x > 0$ and $\operatorname{sgn}(x) = -1$ for $x \le 0$. We write $\varphi$ and $\Phi$ for the standard normal density and distribution function, and $p_t(a) = (2 \pi t)^{-1/2} e^{-a^2/(2t)}$ for the density of $B_t$.
