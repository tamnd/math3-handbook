---
title: Summary
---

- The time that $B$ spends in $(-\varepsilon, \varepsilon)$, divided by $2\varepsilon$, estimates the local time at $0$ (@eq:ltim-band). On one path with seed $2110$ the estimates are $1.0691$, $0.7680$ and $0.7591$ for $\varepsilon = 0.1$, $0.03$, $0.01$, against $0.7582$ from Tanaka's formula (@ex:ltim-one-path).
- For a continuous semimartingale, $\lvert X_t - a \rvert = \lvert X_0 - a \rvert + \int_0^t \operatorname{sgn}(X_s - a) \, dX_s + L^a_t$, with $L^a$ continuous, increasing and growing only on $\{X = a\}$ (@thm:ltim-tanaka, @def:ltim-local-time). For $B$ from $0$, $\mathbb{E} L^0_1 = \sqrt{2/\pi} = 0.7979$ (@eq:ltim-mean).
- The local times can be chosen measurable in the level (@lem:ltim-measurable). For $f$ a difference of convex functions, $f(X_t) = f(X_0) + \int_0^t f'_-(X_s) \, dX_s + \frac12 \int L^a_t \, \mu(da)$ (@thm:ltim-ito-tanaka).
- The occupation times formula $\int_0^t g(X_s) \, d\langle X \rangle_s = \int g(a) L^a_t \, da$ makes $a \mapsto L^a_t$ the density of the time spent at the levels (@thm:ltim-occupation).
- For Brownian motion, $(a, t) \mapsto L^a_t$ has a continuous version, Hölder of every order below $\frac12$ in $a$, and the band estimates converge at all levels and times (@thm:ltim-trotter).
- Skorokhod's reflection lemma gives the one pair $z = y + l \ge 0$ with $l(t) = \max(0, \sup_{s \le t} (-y(s)))$ (@lem:ltim-skorokhod). By it, $(\lvert B \rvert, L^0)$ has the law of $(S - B, S)$, and $\mathbb{P}(L^0_1 > 1) = 0.3173$ (@thm:ltim-levy, @ex:ltim-levy-probability).
- For a solution of Tanaka's equation, $B = \lvert X \rvert - L^0(X)$ is a function of $\lvert X \rvert$, and no solution is adapted to the completed filtration of $B$ (@thm:ltim-no-strong).
- At the hitting time $T_1$, $a \mapsto L^{1-a}_{T_1}$ is a squared Bessel process of dimension $2$, and $L^a_{T_1}$ is exponential with mean $2(1 - a)$ (@thm:ltim-ray-knight). A random walk with seed $96$ gives the mean $0.9945$ at $a = 0.5$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $L^a_t$ | the local time of $X$ at the level $a$ up to the time $t$ | @sec:ltim-tanaka |
| $L^{\varepsilon}_t$ | the time in $(-\varepsilon, \varepsilon)$ up to $t$, divided by $2\varepsilon$ | @sec:ltim-opening |
| $\operatorname{sgn}(x)$ | the sign of $x$, with $\operatorname{sgn}(0) = -1$ | @sec:ltim-tanaka |
| $f'_-$ | the left derivative of $f$ | @sec:ltim-ito-tanaka |
| $\mu$ | the second derivative $f''$ of a convex function $f$, a measure on $\mathbb{R}$ | @sec:ltim-ito-tanaka |
| $p_t(a)$ | the density $(2\pi t)^{-1/2} e^{-a^2/(2t)}$ of $B_t$ | @sec:ltim-tanaka |
| $S_t$ | the running maximum $\max_{s \le t} B_s$ | @sec:ltim-levy |
| $T_1$ | the first time that $B$ reaches $1$ | @sec:ltim-ray-knight |
