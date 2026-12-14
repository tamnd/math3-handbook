---
title: Summary
---

- Intermediate value theorem: a continuous function on $[a, b]$ takes each value between $f(a)$ and $f(b)$ (@thm:intermediate-value). The image of an interval is an interval (@cor:int-image-interval).
- Bisection keeps a change of sign and halves the interval at each step (@alg:bisection). After $n$ steps the interval has length $(b - a)/2^n$, and its midpoint is within half of this length of a root.
- Each polynomial of odd degree has a real root (@prop:odd-degree-root).
- Each continuous map of $[a, b]$ into $[a, b]$ has a fixed point, a point with $f(p) = p$ (@prop:fixed-point-interval).
- A continuous $f$ on $[0, 1]$ with $f(0) = f(1)$ has a horizontal chord of length $\tfrac12$ (@prop:int-half-chord), and of length $1/n$ for each $n$.
- A continuous function on $[a, b]$ is bounded (@lem:int-bounded) and has a maximum and a minimum (@thm:extreme-value). Its image is $[m, M]$ (@cor:int-image-closed). The theorem fails on open or unbounded intervals and for discontinuous functions.
- $f$ is uniformly continuous on $D$ when one $\delta$ works for all points of $D$ at once (@def:uniformly-continuous). Two sequences with $x_n - y_n \to 0$ and $|f(x_n) - f(y_n)| \ge \varepsilon$ show that it fails (@prop:int-not-uniform).
- Heine-Cantor: a continuous function on $[a, b]$ is uniformly continuous (@thm:heine-cantor).
- A continuous injective function on an interval is strictly monotone (@prop:int-injective-monotone), and the inverse of a continuous strictly monotone function on an interval is continuous (@thm:continuous-inverse). So $\sqrt[n]{x}$ is continuous.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $f^{-1}$ | the inverse of an injective function $f$ | @sec:int-inverse |
| $\sqrt[n]{x}$ | the $n$-th root of $x \ge 0$, the inverse of $x^n$ | @sec:int-inverse |
