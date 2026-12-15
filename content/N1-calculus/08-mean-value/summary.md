---
title: Summary
---

- $f$ has a local maximum at $c$ when $f(x) \le f(c)$ for all $x$ near $c$ (@def:local-maximum). If $f$ is differentiable at an interior local extremum $c$, then $f'(c) = 0$ (@thm:fermat-extremum). The largest value of a continuous function on $[a, b]$ is at an end point or at a critical point.
- Rolle's theorem: if $f$ is continuous on $[a, b]$, differentiable on $(a, b)$ and $f(a) = f(b)$, then $f'(c) = 0$ for some $c \in (a, b)$ (@thm:rolle).
- The mean value theorem: under the same hypotheses without $f(a) = f(b)$, $f(b) - f(a) = f'(c)(b - a)$ for some $c \in (a, b)$ (@thm:mean-value). Cauchy's form is $\big(f(b) - f(a)\big) g'(c) = \big(g(b) - g(a)\big) f'(c)$ (@thm:cauchy-mean-value).
- On an interval: $f' = 0$ gives a constant (@prop:zero-derivative-constant); $f' \ge 0$ gives an increasing function and $f' > 0$ a strictly increasing one (@prop:derivative-sign-monotone); $|f'| \le M$ gives $|f(x) - f(y)| \le M|x - y|$ (@prop:mvt-lipschitz).
- A derivative takes all values between two of its values (@prop:darboux), so it has no jumps (@cor:mvt-no-jump).
- L'Hôpital's rule: if $f(x) \to 0$ and $g(x) \to 0$ and $f'(x)/g'(x) \to L$, then $f(x)/g(x) \to L$ (@thm:lhopital). The hypotheses must be checked before each use.
- $f$ is convex when its graph lies below each chord (@def:convex-function). A differentiable $f$ is convex if and only if $f'$ increases, and a twice differentiable $f$ if and only if $f'' \ge 0$ (@prop:convex-second-derivative). Jensen's inequality bounds $f$ of a mean by the mean of the values (@prop:jensen-finite).
- To sketch a graph, find the domain, the zeros, the signs of $f'$ and $f''$, the extrema, the inflection points (@def:mvt-inflection-point) and the behaviour at the ends.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $f'$ | the derivative of $f$; its sign tells where $f$ rises and falls | @sec:mvt-consequences |
| $f''$ | the second derivative of $f$; its sign tells where $f$ is convex and concave | @sec:mvt-convex |
