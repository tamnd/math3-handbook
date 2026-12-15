---
title: Spaces of sequences and of functions
---

A point of $\mathbb{R}^n$ is a list of $n$ numbers. A real sequence $x = (x_1, x_2, x_3, \dots)$ is a list that never ends, and a function on an interval is a list with one entry for each point of the interval. The three distances of @sec:ms-distances have analogues for these longer lists, with sums replaced by series or integrals and maxima by suprema. The only new problem is that a series can diverge and a supremum can be infinite. So each space below contains only the sequences or functions for which the distance is finite.

## Three spaces of sequences

::: definition def:ms-sequence-spaces (The spaces $\ell^1$, $\ell^2$ and $\ell^\infty$)
Let $x = (x_k)$ and $y = (y_k)$ be real sequences, indexed by $k = 1, 2, 3, \dots$

1. $\ell^1$ is the set of the sequences with $\sum_{k=1}^\infty |x_k|$ finite, with the metric $d_1(x, y) = \sum_{k=1}^\infty |x_k - y_k|$.
2. $\ell^2$ is the set of the sequences with $\sum_{k=1}^\infty x_k^2$ finite, with the metric $d_2(x, y) = \big( \sum_{k=1}^\infty (x_k - y_k)^2 \big)^{1/2}$.
3. $\ell^\infty$ is the set of the bounded sequences, with the metric $d_\infty(x, y) = \sup_k |x_k - y_k|$.

These are the **sequence spaces** of this chapter. We write $\lVert x \rVert_1 = d_1(x, 0)$, $\lVert x \rVert_2 = d_2(x, 0)$ and $\lVert x \rVert_\infty = d_\infty(x, 0)$.
:::

Each distance is a finite number. For $\ell^1$, the terms $|x_k - y_k| \le |x_k| + |y_k|$ have a convergent sum, so the comparison test (@thm:comparison-test) gives a finite $d_1(x, y)$. For $\ell^2$, the inequality $(s - t)^2 \le 2s^2 + 2t^2$, which is $(s + t)^2 \ge 0$ in another form, does the same. For $\ell^\infty$, if $|x_k| \le M$ and $|y_k| \le M'$ for all $k$, then $|x_k - y_k| \le M + M'$. The name $\ell^p$ belongs to a family with one space for each $p \ge 1$, which @exr:ms-lp-spaces treats.

::: example ex:ms-sequence-spaces (Members and nonmembers)
1. The sequence $x_k = 1/k$ lies in $\ell^2$, since $\sum 1/k^2$ converges. It does not lie in $\ell^1$, since the harmonic series diverges.
2. The sequence $x_k = 2^{-k}$ lies in all three spaces, with $\lVert x \rVert_1 = 1$, $\lVert x \rVert_2 = (1/3)^{1/2}$ and $\lVert x \rVert_\infty = 1/2$.
3. The constant sequence $x_k = 1$ lies in $\ell^\infty$ and in neither of the others.
4. Let $e^{(n)}$ be the sequence with a 1 at place $n$ and 0 elsewhere. For $m \ne n$, $d_1(e^{(m)}, e^{(n)}) = 2$, $d_2(e^{(m)}, e^{(n)}) = \sqrt{2}$ and $d_\infty(e^{(m)}, e^{(n)}) = 1$. So each of the three spaces contains infinitely many points at a fixed distance from each other. In $\mathbb{R}^n$ this cannot happen inside a bounded set, by the Bolzano-Weierstrass theorem, and Chapter 4 returns to this difference.
:::

The examples suggest the inclusions $\ell^1 \subseteq \ell^2 \subseteq \ell^\infty$, and they hold. A sequence in $\ell^2$ has $x_k^2 \to 0$, so it is bounded. A sequence in $\ell^1$ has $|x_k| \le 1$ for all large $k$, and then $x_k^2 \le |x_k|$, so the comparison test puts it in $\ell^2$.

For $\ell^1$ and $\ell^\infty$ the triangle inequality comes from the line, as in the plane. For $\ell^1$, add the inequalities $|x_k - z_k| \le |x_k - y_k| + |y_k - z_k|$ over $k$. For $\ell^\infty$, the right side is at most $d_\infty(x, y) + d_\infty(y, z)$ for each $k$, so the supremum of the left sides is at most this sum. For $\ell^2$ we need the Cauchy-Schwarz inequality for series.

::: theorem thm:ms-cauchy-schwarz-sequences (Cauchy-Schwarz inequality for sequences)
Let $x$ and $y$ lie in $\ell^2$. Then the series $\sum_{k=1}^\infty x_k y_k$ converges absolutely, and
$$ \Big| \sum_{k=1}^\infty x_k y_k \Big| \le \lVert x \rVert_2 \, \lVert y \rVert_2 . $$
Moreover $d_2$ satisfies the triangle inequality, so $\ell^2$ with $d_2$ is a metric space.
:::

::: proof
For each $n$, @lem:ms-cauchy-schwarz-sums applied to $|x_1|, \dots, |x_n|$ and $|y_1|, \dots, |y_n|$ gives
$$ \sum_{k=1}^n |x_k y_k| \le \Big( \sum_{k=1}^n x_k^2 \Big)^{1/2} \Big( \sum_{k=1}^n y_k^2 \Big)^{1/2} \le \lVert x \rVert_2 \, \lVert y \rVert_2 . $$
The partial sums of $\sum |x_k y_k|$ are increasing and bounded, so the series converges, and its sum is at most $\lVert x \rVert_2 \lVert y \rVert_2$. So $\sum x_k y_k$ converges absolutely (@def:absolute-convergence), and $|\sum x_k y_k| \le \sum |x_k y_k|$ gives the inequality.

For the triangle inequality, take $x$, $y$ and $z$ in $\ell^2$. For each $n$, @prop:ms-euclidean-triangle in $\mathbb{R}^n$ gives
$$ \Big( \sum_{k=1}^n (x_k - z_k)^2 \Big)^{1/2} \le \Big( \sum_{k=1}^n (x_k - y_k)^2 \Big)^{1/2} + \Big( \sum_{k=1}^n (y_k - z_k)^2 \Big)^{1/2} \le d_2(x, y) + d_2(y, z) . $$
Let $n \to \infty$. The left side tends to $d_2(x, z)$, since the square root is continuous, and the bound on the right does not depend on $n$. So $d_2(x, z) \le d_2(x, y) + d_2(y, z)$. Positivity and symmetry are clear from the formula.
:::

The proof has a pattern that recurs in analysis. Prove an inequality for finite sums, note that the bound does not depend on the number of terms, and pass to the limit. Inequalities of the form $\le$ survive limits; strict inequalities need not.

## Bounded functions and the uniform distance

Let $X$ be any set, and let $B(X)$ be the set of the bounded functions $f \colon X \to \mathbb{R}$. N1 defined the uniform norm $\lVert f \rVert_X = \sup_{x \in X} |f(x)|$ of a bounded function (@def:uniform-norm) and used it to measure uniform convergence. Here we write $\lVert f \rVert_\infty$ for it, as for sequences. The uniform distance between two bounded functions is
$$ d_\infty(f, g) = \lVert f - g \rVert_\infty = \sup_{x \in X} |f(x) - g(x)| , $$
the supremum of the vertical gaps between the two graphs (@fig:ms-uniform-distance).

::: figure fig:ms-uniform-distance {fig=n3-ms-uniform-distance width=0.6}
The functions $f(x) = \tfrac32 - (x - 1)^2$ and $g(x) = \tfrac{x}{2}$ on $[0, 2]$. The largest vertical gap between the graphs is at $x = \tfrac34$, where $f - g = \tfrac{17}{16}$. So $d_\infty(f, g) = \tfrac{17}{16}$.
:::

::: theorem thm:ms-uniform-distance (The space of bounded functions)
For each set $X$, the uniform distance $d_\infty$ is a metric on $B(X)$.
:::

::: proof
The difference of two bounded functions is bounded, so $d_\infty(f, g)$ is a finite number, and it is at least 0. If $d_\infty(f, g) = 0$, then $|f(x) - g(x)| \le 0$ for each $x$, so $f = g$. Symmetry holds since $|f(x) - g(x)| = |g(x) - f(x)|$. For the triangle inequality, apply the rule $\lVert u + v \rVert_\infty \le \lVert u \rVert_\infty + \lVert v \rVert_\infty$ of @prop:fs-norm-rules to $u = f - g$ and $v = g - h$, whose sum is $f - h$.
:::

For $X = \{1, 2, 3, \dots\}$ a function on $X$ is a sequence, and $B(X)$ is $\ell^\infty$. For $X = \{1, \dots, n\}$, $B(X)$ is $\mathbb{R}^n$ with $d_\infty$. So $B(X)$ contains the earlier examples with the maximum distance. It is the largest space in this chapter, and @exr:ms-kuratowski shows that each metric space sits inside one of its kind.

In the language of $B(X)$, a sequence of bounded functions $f_n$ converges uniformly to $f$ on $X$ exactly when $d_\infty(f_n, f) \to 0$, by @prop:fs-uniform-norm. So uniform convergence, which N1 treated as a separate notion, is the convergence of a sequence of points in one metric space. Chapter 2 defines convergence in each metric space, and Chapter 7 studies the space of continuous functions with this metric.

## The $L^1$ distance

The uniform distance looks at the largest gap between two graphs. Another distance looks at all gaps together, by their integral. Let $C[a, b]$ be the set of the continuous functions $f \colon [a, b] \to \mathbb{R}$, and put
$$ d_1(f, g) = \int_a^b |f(x) - g(x)| \, dx . $$
This is the area between the two graphs (@fig:ms-l1-distance). The function $|f - g|$ is continuous, so the integral exists (@thm:continuous-integrable).

::: figure fig:ms-l1-distance {fig=n3-ms-l1-distance width=0.6}
The same two functions as in @fig:ms-uniform-distance. The shaded area between the graphs is $d_1(f, g)$. The graphs cross at $x = (3 + \sqrt{17})/4$, so the area has two pieces, and its value is about $1.44$.
:::

::: proposition prop:ms-l1-distance (The $L^1$ distance)
The function $d_1$ is a metric on $C[a, b]$.
:::

::: proof
The integral of a nonnegative function is nonnegative, so $d_1(f, g) \ge 0$, and symmetry is clear. For the triangle inequality, integrate $|f - h| \le |f - g| + |g - h|$ over $[a, b]$ and use the linearity and the monotonicity of the integral (@thm:integral-properties). For positivity, let $f \ne g$. Then $|f - g|$ is continuous, nonnegative, and positive at some point. So its integral is positive by @prop:ri-positive-integral, and $d_1(f, g) > 0$.
:::

The proof of positivity used continuity. On the larger set of the integrable functions, the function that is 1 at the point $a$ and 0 elsewhere differs from the zero function, but the area between them is 0. So $d_1$ is not a metric there, and the repair of this defect leads to the space $L^1$ of Lebesgue, which Chapter 13 meets.

The two metrics on $C[a, b]$ compare in one direction. The gap $|f - g|$ is at most $d_\infty(f, g)$ at each point, so
$$ d_1(f, g) \le (b - a)\, d_\infty(f, g) . $$ {#eq:ms-l1-uniform}
No inequality holds the other way. On $[0, 1]$ the functions $f_n(x) = x^n$ have $d_1(f_n, 0) = 1/(n + 1)$, which tends to 0, while $d_\infty(f_n, 0) = 1$ for all $n$. So the sequence $f_n$ tends to 0 in the metric $d_1$ and not in the metric $d_\infty$. Unlike the three distances on $\mathbb{R}^n$, two natural metrics on one space of functions can disagree about which sequences converge.

::: check chk:ms-function-spaces
1. Let $x_k = 1/k$ and $y_k = 1/(k + 1)$. Compute $d_\infty(x, y)$ in $\ell^\infty$, and the sum $\sum_k |x_k - y_k|$ by telescoping. Why is this sum not a distance of $\ell^1$?
2. Compute $d_\infty(f, g)$ and $d_1(f, g)$ for $f(x) = x$ and $g(x) = x^2$ on $[0, 1]$.
3. Is $x_k = 1/\sqrt{k}$ in $\ell^2$? Is it in $\ell^\infty$?
:::
