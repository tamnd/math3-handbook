---
title: Summary
---

- A partition $P$ of $[a, b]$ cuts it into pieces. On each piece the infimum $m_k$ and the supremum $M_k$ of a bounded $f$ give the lower sum $L(f, P) = \sum m_k \Delta x_k$ and the upper sum $U(f, P) = \sum M_k \Delta x_k$ (@def:lower-sum, @def:upper-sum).
- A refinement raises the lower sum and lowers the upper sum (@lem:ri-refinement), so each lower sum is at most each upper sum, also for two different partitions (@lem:ri-lower-upper).
- The lower integral $L(f)$ is the supremum of the lower sums, and the upper integral $U(f)$ is the infimum of the upper sums. The function is Riemann integrable when they are equal, and the common value is the integral $\int_a^b f$ (@def:riemann-integrable, @def:riemann-integral).
- Riemann's criterion: $f$ is integrable if and only if for each $\varepsilon > 0$ some partition has $U(f, P) - L(f, P) < \varepsilon$ (@thm:riemann-criterion). With equal pieces, $\int_0^1 x^2 \, dx = \tfrac13$ follows from a gap of $\tfrac1n$.
- Monotone functions (@thm:monotone-integrable) and continuous functions (@thm:continuous-integrable) are integrable. The first proof telescopes, and the second uses uniform continuity.
- The integral is linear, additive over intervals, and preserves order, and $|f|$ is integrable with $|\int f| \le \int |f|$ (@thm:integral-properties). With the orientation convention, $\int_a^b = \int_a^c + \int_c^b$ for any order of $a$, $b$ and $c$.
- A continuous function takes its mean value $\frac{1}{b - a} \int_a^b f$ at some point (@prop:mean-value-integral). A continuous $f \ge 0$ with a positive value has a positive integral.
- Riemann sums $S(f, P, t) = \sum f(t_k) \Delta x_k$ with any tags tend to the integral as the mesh tends to 0 (@thm:riemann-sums-converge). So limits of sums such as $\sum_{k=1}^{n} k^2/n^3$ are integrals.
- Dirichlet's function is bounded and not integrable (@prop:ri-dirichlet). A bounded function is integrable exactly when its discontinuities form a set of measure zero (@rem:ri-lebesgue).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $L(f, P)$ | the lower sum $L(f, P)$ of a bounded function $f$ for a partition $P$; with $f$ only, the lower integral $L(f)$, the supremum of the lower sums | @sec:ri-darboux |
| $U(f, P)$ | the upper sum $U(f, P)$ of a bounded function $f$ for a partition $P$; with $f$ only, the upper integral $U(f)$, the infimum of the upper sums | @sec:ri-darboux |
| $\int_{a}^{b} f$ | the Riemann integral of $f$ from $a$ to $b$, also written $\int_a^b f(x) \, dx$ | @sec:ri-definition |
| $S(f, P, t)$ | the Riemann sum of $f$ for a partition $P$ with tags $t$ | @sec:ri-riemann-sums |
| $\operatorname{mesh}(P)$ | the mesh of a partition, the largest width of its pieces | @sec:ri-riemann-sums |
