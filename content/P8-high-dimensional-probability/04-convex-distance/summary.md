---
title: Summary
---

- A general $1$-Lipschitz function on the vertices of the cube can have fluctuations of the order $n^{1/4}$ (@sec:tcd-opening).
- The convex distance $d_T(x, A)$ is the largest price of a walk from $x$ to $A$, if the prices $\alpha_i \ge 0$ have $\sum \alpha_i^2 = 1$ and may depend on $x$ and $A$ (@def:tcd-convex-distance). It is the distance from $0$ to the convex hull of the patterns of difference (@prop:tcd-hull).
- For independent coordinates and each compact $A$, $\mathbb{P}(A) \, \mathbb{E} \, e^{d_T(X, A)^2/4} \le 1$ (@thm:tcd-talagrand). For two Borel sets with the distance $t$ this gives $\mathbb{P}(A) \, \mathbb{P}(B) \le e^{-t^2/4}$ (@cor:tcd-borel).
- A convex $1$-Lipschitz function on $[0, 1]^n$ has $\mathbb{P}(\lvert f(X) - Mf \rvert \ge t) \le 4e^{-t^2/4}$ for each product law (@thm:tcd-convex). For norms of random matrices with entries in $[-1, 1]$ the exponent is $-t^2/16$, in every dimension (@cor:tcd-matrix-norm).
- If $f(x) \le f(y) + \sum \alpha_i(x) \mathbf{1}_{x_i \ne y_i}$ with $\lvert \alpha(x) \rvert \le \sigma$, then each tail is at most $2e^{-t^2/(4\sigma^2)}$ (@thm:tcd-weights). If $\lvert \alpha(x) \rvert^2 \le f(x)$, the window has the order $\sqrt{Mf}$ (@prop:tcd-self).
- The longest increasing chain of $n$ random points has fluctuations of at most the order $n^{1/4}$ (@cor:tcd-increasing). The true order is $n^{1/6}$ (@thm:tcd-bdj).
- The shortest tour through $N$ independent points of the square has $\mathbb{P}(\lvert T(X) - M \rvert \ge t) \le 4e^{-t^2/64}$ (@thm:tcd-tour), while its mean has the order $\sqrt N$ for uniform points (@prop:tcd-tour-mean).
- The method does not find the median.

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
