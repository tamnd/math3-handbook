---
title: Summary
---

- Mass can escape in the limit in three ways: a bump slides away, a spike gets taller and thinner, a plateau spreads out (@sec:mct-escape). The smallest envelope $\sup_n |f_n|$ of each such sequence has integral $\infty$.
- If $0 \le f_1 \le f_2 \le \cdots$ tend to $f$, then $\int f_n \to \int f$ (@thm:mct-monotone). So a series of functions $g_k \ge 0$ may be integrated term by term (@prop:mct-series), and $\nu(A) = \int_A g \, d\mu$ is a measure with $\int f \, d\nu = \int f g \, d\mu$ (@prop:mct-density-measure).
- For $f_n \ge 0$, $\int \liminf_n f_n \le \liminf_n \int f_n$: mass can be lost in the limit but never created (@thm:mct-fatou).
- If $f_n \to f$ almost everywhere and $|f_n| \le g$ with $g$ integrable, then $\int |f_n - f| \to 0$ and $\int f_n \to \int f$ (@thm:mct-dominated). On a finite measure space a constant bound is enough (@cor:mct-bounded).
- With an integrable envelope, an integral with a parameter is continuous (@thm:mct-parameter-continuity), and an envelope for the derivative lets us differentiate under the integral sign (@thm:mct-parameter-derivative). So $\int_0^\infty e^{-tx} \frac{\sin x}{x} \, dx = \frac{\pi}{2} - \arctan t$ for $t > 0$ (@prop:mct-sinc-laplace), and the gamma function is differentiable.
- A family is uniformly integrable if $\sup_f \int_{\{|f| > M\}} |f| \to 0$ (@def:mct-uniformly-integrable). On a finite measure space, uniform integrability and convergence almost everywhere give $\int |f_n - f| \to 0$ with no envelope (@thm:mct-vitali).
- A series with $\sum_k \int |g_k| < \infty$ may be integrated term by term (@cor:mct-series-signed). This gives $\int_0^1 x^{-x} \, dx = \sum_n n^{-n}$ (@prop:mct-sophomore, @alg:mct-sophomore) and the first lemma of Borel and Cantelli (@prop:mct-borel-cantelli).
- For expectations the three theorems prove the tail formula, Wald's identity for any law of the terms and the tower rule for a discrete condition (@sec:mct-link-p1).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $g \cdot \mu$ | the measure with density $g$ with respect to $\mu$ | @sec:mct-monotone |
| $\tau(M)$ | the tail function $\sup_{f \in \mathcal{F}} \int_{\{\lvert f \rvert > M\}} \lvert f \rvert \, d\mu$ of a family | @sec:mct-uniform-integrability |
| $\varphi_M$ | the cut-off of a number at the levels $\pm M$ | @sec:mct-uniform-integrability |
