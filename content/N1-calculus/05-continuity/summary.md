---
title: Summary
---

- $\lim_{x \to a} f(x) = L$ means: for each $\varepsilon > 0$ there is a $\delta > 0$ with $|f(x) - L| < \varepsilon$ for all $x$ in the domain with $0 < |x - a| < \delta$ (@def:function-limit). The value at $a$ plays no role.
- One-sided limits use only $x > a$ or only $x < a$ (@def:one-sided-limit). A limit exists exactly when both one-sided limits exist and are equal (@prop:cont-two-sides). Limits at infinity replace $\delta$ by a bound $M$ (@def:limit-at-infinity).
- Sequential criterion: $\lim_{x \to a} f(x) = L$ exactly when $f(x_n) \to L$ for every sequence $x_n \to a$ with $x_n \ne a$ (@thm:sequential-criterion). Two sequences with different limits of $f(x_n)$ show that no limit exists.
- Limits of sums, products and quotients are the sums, products and quotients of the limits, when these exist and the bottom limit is not 0 (@prop:cont-limit-algebra). The squeeze theorem holds for functions (@prop:cont-squeeze).
- $f$ is continuous at $a$ when $|f(x) - f(a)| < \varepsilon$ for $|x - a| < \delta$ (@def:continuous-at); at a point with other points of the domain nearby, this means $\lim_{x \to a} f(x) = f(a)$. Equivalently, $x_n \to a$ implies $f(x_n) \to f(a)$ (@cor:cont-sequential).
- Sums, products, quotients (@thm:continuity-algebra) and compositions (@thm:composition-continuous) of continuous functions are continuous. Polynomials and rational functions are continuous on their domains (@prop:polynomials-continuous), and so are $|x|$ and $\sqrt x$.
- A continuous function with $f(a) > 0$ is positive on an interval around $a$ (@prop:cont-sign).
- A discontinuity is a jump when both one-sided limits exist and differ (@def:jump-discontinuity), removable when the limit exists but differs from the value, and essential otherwise.
- A monotone function has one-sided limits at each point, so its discontinuities are jumps, and there are at most countably many (@prop:monotone-discontinuities-countable).
- The Dirichlet function is continuous nowhere, Thomae's function exactly at the irrationals (@prop:cont-thomae), and $x \sin(1/x)$, with the value 0 at 0, everywhere.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lim_{x \to a} f(x)$ | the limit of the function $f$ at $a$ | @sec:cont-function-limits |
| $\lim_{x \to a^+} f(x)$ | the limit of $f$ at $a$ from the right; $a^-$ for the limit from the left | @sec:cont-function-limits |
| $\lim_{x \to \infty} f(x)$ | the limit of $f$ as $x$ grows without bound | @sec:cont-function-limits |
