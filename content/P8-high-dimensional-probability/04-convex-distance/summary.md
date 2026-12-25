---
title: Summary
---

- The convex distance (@def:tcd-convex-distance) is the distance from $0$ to the convex hull of the patterns of difference, $d_T(x, A) = \min \{ \lvert v \rvert : v \in V(x, A) \}$ (@prop:tcd-hull).
- For independent coordinates and each nonempty compact $A$, $\mathbb{P}(A) \, \mathbb{E} \, e^{d_T(X, A)^2/4} \le 1$ (@thm:tcd-talagrand), with a form for two Borel sets (@cor:tcd-borel).
- A convex $1$-Lipschitz function on $[0, 1]^n$ has $\mathbb{P}(\lvert f(X) - Mf \rvert \ge t) \le 4e^{-t^2/4}$ for each product law (@thm:tcd-convex), and this holds with $t^2/16$ for norms of random matrices (@cor:tcd-matrix-norm).
- If $f(x) \le f(y) + \sum \alpha_i(x) \mathbf{1}_{x_i \ne y_i}$, the window has the order $\sigma$ if $\lvert \alpha(x) \rvert \le \sigma$ (@thm:tcd-weights), and $\sqrt{Mf}$ if $\lvert \alpha(x) \rvert^2 \le f(x)$ (@prop:tcd-self).
- The longest increasing chain of $n$ random points has fluctuations of at most the order $n^{1/4}$ (@cor:tcd-increasing), and the true order is $n^{1/6}$ (@thm:tcd-bdj).
- The shortest tour has $\mathbb{P}(\lvert T(X) - M \rvert \ge t) \le 4e^{-t^2/64}$ (@thm:tcd-tour), while its mean has the order $\sqrt N$ for uniform points (@prop:tcd-tour-mean).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $d_T(x, A)$ | the convex distance from $x$ to $A$ | @sec:tcd-distance |
| $h(x, y)$ | the pattern of difference, with the coordinates $\mathbf{1}_{x_i \ne y_i}$ | @sec:tcd-distance |
| $U(x, A)$ | the set of the patterns $h(x, y)$ with $y \in A$ | @sec:tcd-distance |
| $V(x, A)$ | the convex hull of $U(x, A)$ | @sec:tcd-distance |
| $\alpha(x)$ | the weights that certify the value $f(x)$ | @sec:tcd-certificate |
| $L_n$ | the largest size of an increasing chain of $n$ uniform points | @sec:tcd-certificate |
| $T(x)$ | the length of the shortest tour through the points of $x$ | @sec:tcd-tour |
