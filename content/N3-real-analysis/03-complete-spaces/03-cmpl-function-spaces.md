---
title: Spaces of functions are complete
---

The proof for $\mathbb{R}^m$ found the limit one coordinate at a time and then used the maximum of finitely many indices $N_k$. For a function on an infinite set, or a sequence with infinitely many terms, there are infinitely many coordinates, and a maximum of infinitely many indices need not exist. The argument below avoids it. It fixes $N$ first, from the Cauchy property, and lets the other index tend to infinity in an inequality.

::: theorem thm:cmpl-bounded-functions (The space of bounded functions is complete)
For each set $X$, the space $B(X)$ of the bounded functions $X \to \mathbb{R}$ with the uniform distance $d_\infty$ is complete.
:::

::: proof
Let $(f_n)$ be a Cauchy sequence of $B(X)$. For each $x \in X$ we have $|f_n(x) - f_m(x)| \le d_\infty(f_n, f_m)$, so $(f_n(x))$ is a Cauchy sequence of real numbers. By the Cauchy criterion it has a limit, which we call $f(x)$. This defines a function $f \colon X \to \mathbb{R}$, and we show that it lies in $B(X)$ and that $f_n \to f$.

Let $\varepsilon > 0$, and choose $N$ with $d_\infty(f_n, f_m) < \varepsilon$ for $m, n \ge N$. Fix $n \ge N$ and $x \in X$. For each $m \ge N$,
$$ |f_n(x) - f_m(x)| < \varepsilon . $$
Let $m \to \infty$. The left side tends to $|f_n(x) - f(x)|$, so $|f_n(x) - f(x)| \le \varepsilon$. This holds for each $x$ with the same $N$. Taking $n = N$ gives $|f(x)| \le |f_N(x)| + \varepsilon$, so $f$ is bounded and lies in $B(X)$. Taking the supremum over $x$ gives $d_\infty(f_n, f) \le \varepsilon$ for each $n \ge N$. So $f_n \to f$ in $B(X)$.
:::

::: lean thm:cmpl-bounded-functions
:::

The limit $f$ in the proof is the pointwise limit of the $f_n$, and the convergence is uniform, as in the Cauchy criterion for uniform convergence of N1 (@prop:uniform-cauchy). @fig:cmpl-uniform-limit shows the band of half width $\varepsilon$ about $f_N$ that holds all later terms and the limit.

::: figure fig:cmpl-uniform-limit {fig=n3-cmpl-uniform-limit width=0.8}
The partial sums $f_n(x) = \sum_{k=1}^n \sin(kx)/k^2$ on $[0, 2\pi]$ form a Cauchy sequence for the uniform distance. The band of half width $\varepsilon = \tfrac13$ about $f_3$ is shaded. The later sums $f_6$ and $f_{40}$ stay inside it, and so does the limit, since $\sum_{k > 3} 1/k^2 < \tfrac13$.
:::

Two spaces of Chapter 1 are special cases. The space $\ell^\infty$ of the bounded sequences is $B(\mathbb{N})$, so it is complete. The space $C[a, b]$ of the continuous functions with the uniform distance is a subset of $B([a, b])$, since a continuous function on $[a, b]$ is bounded.

::: corollary cor:cmpl-continuous-functions (The space $C[a, b]$ is complete)
The space $C[a, b]$ with the uniform distance $d_\infty$ is complete.
:::

::: proof
A limit in $B([a, b])$ of continuous functions is a uniform limit, so it is continuous by @thm:uniform-limit-continuous. So $C[a, b]$ is a closed set of $B([a, b])$ by @thm:mtop-closed-sequential, and it is complete by @thm:cmpl-closed-subspace.
:::

::: lean cor:cmpl-continuous-functions
:::

The same idea of fixing $N$ and letting the other index tend to infinity works for the sum of squares in $\ell^2$, one partial sum at a time.

::: proposition prop:cmpl-l2-complete (The space $\ell^2$ is complete)
The space $\ell^2$ of the square summable sequences with the metric $d_2$ is complete.
:::

::: proof
Let $(x^{(n)})$ be a Cauchy sequence of $\ell^2$, and write $x^{(n)}_k$ for the $k$-th term of $x^{(n)}$. Since $|x^{(n)}_k - x^{(m)}_k| \le d_2(x^{(n)}, x^{(m)})$, each sequence $(x^{(n)}_k)_n$ is a Cauchy sequence of real numbers, with a limit $y_k$. Let $y = (y_k)$.

Let $\varepsilon > 0$, and choose $N$ with $d_2(x^{(n)}, x^{(m)}) < \varepsilon$ for $m, n \ge N$. Fix $n \ge N$ and a number $K$. For $m \ge N$,
$$ \sum_{k=1}^K \big( x^{(n)}_k - x^{(m)}_k \big)^2 \le d_2\big(x^{(n)}, x^{(m)}\big)^2 < \varepsilon^2 . $$
Let $m \to \infty$ in this finite sum: $\sum_{k=1}^K (x^{(n)}_k - y_k)^2 \le \varepsilon^2$. The bound holds for each $K$, so the series $\sum_k (x^{(n)}_k - y_k)^2$ converges with a sum at most $\varepsilon^2$. So the sequence $x^{(n)} - y$ lies in $\ell^2$. Since $(a - b)^2 \le 2a^2 + 2b^2$ for real $a$ and $b$, the difference of two sequences of $\ell^2$ lies in $\ell^2$. So $y = x^{(n)} - (x^{(n)} - y)$ lies in $\ell^2$. Finally $d_2(x^{(n)}, y) \le \varepsilon$ for each $n \ge N$, so $x^{(n)} \to y$.
:::

::: lean prop:cmpl-l2-complete
:::

The same proof with sums of absolute values shows that $\ell^1$ is complete (@exr:cmpl-l1-complete).

## An incomplete space of functions

The space $C[0, 1]$ carries a second metric from Chapter 1, the $L^1$ distance $d_1(f, g) = \int_0^1 |f - g|$ of @prop:ms-l1-distance. With it the space is not complete. The reason is that a jump can be approached in area by continuous functions.

::: proposition prop:cmpl-l1-incomplete (The $L^1$ distance is not complete)
The space $C[0, 1]$ with the $L^1$ distance $d_1$ is not complete.
:::

::: proof
For $n \ge 2$ let $f_n$ be the ramp that is $0$ on $[0, \tfrac12]$, rises linearly from $0$ to $1$ on $[\tfrac12, \tfrac12 + \tfrac1n]$ and is $1$ on $[\tfrac12 + \tfrac1n, 1]$, as in @fig:cmpl-tent-l1. For $m > n$ the graphs of $f_n$ and $f_m$ differ only above $[\tfrac12, \tfrac12 + \tfrac1n]$, and the region between them is a triangle of height $1$ and base $\tfrac1n - \tfrac1m$. So
$$ d_1(f_n, f_m) = \tfrac12 \big( \tfrac1n - \tfrac1m \big) < \tfrac{1}{2n} , $$
and $(f_n)$ is a Cauchy sequence.

Suppose that $f_n \to f$ for some continuous $f$. We use this fact twice: if $g \ge 0$ is continuous on an interval $[c, e]$ and $\int_c^e g = 0$, then $g = 0$ there. Indeed, if $g(t) > 0$ at some point, then $g > g(t)/2$ on a small interval about $t$, and the integral is positive. Each $f_n$ is $0$ on $[0, \tfrac12]$, so $\int_0^{1/2} |f| \le d_1(f_n, f) \to 0$, and $f = 0$ on $[0, \tfrac12]$. For each $\delta > 0$ and each $n > 1/\delta$, the function $f_n$ is $1$ on $[\tfrac12 + \delta, 1]$. So $\int_{1/2 + \delta}^1 |1 - f| \le d_1(f_n, f) \to 0$, and $f = 1$ on $[\tfrac12 + \delta, 1]$. This holds for each $\delta > 0$, so $f = 1$ on $(\tfrac12, 1]$. Then $f(\tfrac12) = 0$ while $f(x) = 1$ for $x > \tfrac12$, and $f$ is not continuous at $\tfrac12$. This contradiction shows that $(f_n)$ has no limit in $C[0, 1]$.
:::

::: figure fig:cmpl-tent-l1 {fig=n3-cmpl-tent-l1 width=0.5}
The ramps $f_2$, $f_4$ and $f_{16}$ of @prop:cmpl-l1-incomplete. They are $0$ up to $x = \tfrac12$ and then rise to $1$, faster and faster. The area between two of them is a thin triangle, so they form a Cauchy sequence for the $L^1$ distance. In area they close in on the dashed step, which is not continuous.
:::

The same ramps are not a Cauchy sequence for the uniform distance, since $d_\infty(f_n, f_{2n}) = \tfrac12$ for each $n$. So the two metrics on $C[0, 1]$ differ in their Cauchy sequences, as the arctan metric and the usual metric on $\mathbb{R}$ do. The step function lies outside $C[0, 1]$, and so do many other limits of Cauchy sequences for $d_1$. Chapter 13 builds a space of integrable functions in which these sequences have limits, a first form of the space $L^1$.

::: check chk:cmpl-function-spaces
1. Let $x^{(n)} = (1, \tfrac12, \dots, \tfrac1n, 0, 0, \dots)$. Is $(x^{(n)})$ a Cauchy sequence of $\ell^2$? Find its limit.
2. Let $f_n(x) = x^n$ on $[0, 1]$. Compute $d_1(f_n, 0)$ and $d_\infty(f_n, 0)$. Is $(f_n)$ a Cauchy sequence for $d_1$? For $d_\infty$?
3. Let $X$ be a set with one point. What is the space $B(X)$?
:::
