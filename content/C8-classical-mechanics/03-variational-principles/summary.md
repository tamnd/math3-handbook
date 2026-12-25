---
title: Summary
---

- The first variation of $S(q) = \int L(q, q', t) \, dt$ is $\int (L_q \cdot h + L_v \cdot h') \, dt$ (@thm:varp-first-variation). A curve is stationary when it vanishes for all $h$ that are $0$ at the ends.
- Stationary curves are the solutions of $\frac{d}{dt}L_v = L_q$ (@thm:varp-euler-lagrange). When $L$ does not depend on $t$, $q' \cdot L_v - L$ is constant (@prop:varp-beltrami).
- The cycloid is the graph of fastest descent, with the time $\theta_1\sqrt{r/g}$ (@prop:varp-brachistochrone). The time of a wire is computed by @alg:varp-descent-time.
- The motions of a Lagrangian system are the stationary curves of the action, for fixed ends and times (@thm:varp-hamilton-principle). For the oscillator the action is least when $T < \pi$, and not when $T > \pi$ (@prop:varp-short-minimum). Newton's method finds stationary points of the discrete action (@alg:varp-discrete-action).
- Under a constraint $G(q) = c$ the equation is that of $L - \lambda K$, if $q$ is not stationary for $G$ (@prop:varp-isoperimetric). The semicircle encloses the largest area above a line (@prop:varp-semicircle).
- Free motions are the stationary curves of the length, run through with constant speed (@prop:varp-free-motion). Motions of the energy $E$ are those of the length for $g_E = 2(E - U)g$, where $U < E$ (@thm:varp-jacobi-metric).
- For fixed ends and energy, motions make $\int \sum_i p_i \, dq^i$ stationary (@thm:varp-maupertuis). This integral is the length for $g_E$ (@cor:varp-maupertuis-jacobi). Light of least time obeys the law of refraction (@prop:varp-snell).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $S$ | a functional, the action | @sec:varp-first-variation, @sec:varp-hamilton |
| $h$, $\delta S(q)[h]$ | a variation field and the first variation | @sec:varp-first-variation |
| $I(h)$ | the second variation of the oscillator | @sec:varp-hamilton |
| $S_h$ | the discrete action | @sec:varp-hamilton |
| $\lambda$ | the multiplier of a constraint | @sec:varp-constraints |
| $g_E$, $Q_E$ | the Jacobi metric and its domain | @sec:varp-geodesics |
| $S_0$ | the reduced action | @sec:varp-maupertuis |
