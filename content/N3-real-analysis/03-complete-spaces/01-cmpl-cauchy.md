---
title: Cauchy sequences in a metric space
---

A sequence converges when its terms come close to a point. The definition of a Cauchy sequence asks less: the terms must come close to each other. It makes no mention of a limit, so we can check it inside the space without knowing a candidate point. In this chapter $(X, d)$ is a metric space.

::: definition def:cmpl-cauchy (Cauchy sequence)
A sequence $(x_n)$ in $X$ is a **Cauchy sequence** when for each $\varepsilon > 0$ there is an $N$ such that
$$ d(x_m, x_n) < \varepsilon \quad \text{for all } m, n \ge N . $$
:::

::: lean def:cmpl-cauchy
:::

For the usual distance on $\mathbb{R}$ this is the definition of N1 (@def:cauchy-sequence). In words, the tail of the sequence from $N$ on has a diameter of at most $\varepsilon$. In particular, all terms $x_n$ with $n \ge N$ lie in the ball of radius $\varepsilon$ about $x_N$, as in @fig:cmpl-cauchy-tail.

::: figure fig:cmpl-cauchy-tail {fig=n3-cmpl-cauchy-tail width=0.6}
A Cauchy sequence in the plane. The terms turn about a point and close in on it. From the index $N$ on, all terms lie in the shaded ball of radius $\varepsilon$ about $x_N$, and for a smaller $\varepsilon$ a later $N$ works.
:::

The first facts about Cauchy sequences of real numbers hold in each metric space, with the same proofs.

::: proposition prop:cmpl-cauchy-bounded (Cauchy sequences and limits)
Let $(x_n)$ be a sequence in $X$.

1. If $(x_n)$ converges, then it is a Cauchy sequence.
2. If $(x_n)$ is a Cauchy sequence, then the set of its terms is bounded.
3. If $(x_n)$ is a Cauchy sequence and a subsequence of it converges to $x$, then $x_n \to x$.
:::

::: proof
For part 1, let $x_n \to x$ and $\varepsilon > 0$. There is an $N$ with $d(x_n, x) < \varepsilon/2$ for $n \ge N$. For $m, n \ge N$ the triangle inequality gives $d(x_m, x_n) \le d(x_m, x) + d(x, x_n) < \varepsilon$.

For part 2, take $\varepsilon = 1$ and an $N$ that works for it. Then $d(x_n, x_N) < 1$ for $n \ge N$. Let $r$ be larger than $1$ and larger than each of the finitely many numbers $d(x_n, x_N)$ with $n < N$. All terms lie in $B(x_N, r)$.

For part 3, let $x_{n_k} \to x$ and $\varepsilon > 0$. Choose $N$ with $d(x_m, x_n) < \varepsilon/2$ for $m, n \ge N$, and then $k$ with $n_k \ge N$ and $d(x_{n_k}, x) < \varepsilon/2$. For $n \ge N$ we get $d(x_n, x) \le d(x_n, x_{n_k}) + d(x_{n_k}, x) < \varepsilon$.
:::

::: lean prop:cmpl-cauchy-bounded
:::

The converse of part 1 fails in many spaces, and this failure is the subject of the chapter.

::: example ex:cmpl-cauchy-examples (Cauchy sequences with and without limits)
1. In $\mathbb{Q}$ with the usual distance, let $a_n$ be the decimal approximation of $\sqrt 2$ from below with $n - 1$ digits after the point, as in @fig:cmpl-opening. Then $a_n \le a_m < a_n + 10^{1 - n}$ for $m \ge n$, so $|a_m - a_n| < 10^{1-n}$, and $(a_n)$ is a Cauchy sequence of $\mathbb{Q}$. In $\mathbb{R}$ it converges to $\sqrt 2$. If it had a limit $q$ in $\mathbb{Q}$, then $q$ would also be its limit in $\mathbb{R}$, and by the uniqueness of limits $q = \sqrt 2$. This contradicts @thm:no-rational-square-two. So $(a_n)$ has no limit in $\mathbb{Q}$.
2. In a discrete space, take $\varepsilon = 1$. A Cauchy sequence then has $d(x_m, x_n) < 1$, that is $x_m = x_n$, for $m, n \ge N$. So the Cauchy sequences are the sequences that are constant from some place on, and each of them converges.
3. In $\mathbb{Q}$ with the 2-adic distance, the partial sums $s_n = 2^n - 1$ of @ex:ms-2-adic-series have $|s_m - s_n|_2 = |2^n (2^{m - n} - 1)|_2 = 2^{-n}$ for $m > n$. So $(s_n)$ is a Cauchy sequence, and it converges to $-1$.
4. On $\mathbb{R}$ take the metric $d(x, y) = |\arctan x - \arctan y|$. The sequence $x_n = n$ has $d(x_m, x_n) \le \tfrac{\pi}{2} - \arctan N$ for $m, n \ge N$, so it is a Cauchy sequence for $d$. It has no limit: a limit $x$ would need $\arctan n \to \arctan x$, while $\arctan n \to \tfrac{\pi}{2}$ and $\arctan x < \tfrac{\pi}{2}$.
:::

Part 4 shows that the Cauchy sequences depend on the metric and not only on its open sets. The metric $d$ there is equivalent to the usual metric (@exr:mtop-arctan-metric), so the two metrics have the same convergent sequences, but $x_n = n$ is a Cauchy sequence only for $d$. Comparable metrics behave better. If $c\, d \le d' \le C\, d$ as in @eq:ms-comparable, then $d'(x_m, x_n) < \varepsilon$ follows from $d(x_m, x_n) < \varepsilon / C$. So each Cauchy sequence for $d$ is a Cauchy sequence for $d'$, and the converse holds in the same way. In particular, the metrics $d_1$, $d_2$ and $d_\infty$ on $\mathbb{R}^m$ have the same Cauchy sequences.

A sequence whose steps shrink like a geometric sequence is a Cauchy sequence. This test is often the quickest way to prove the property, and it returns in the 5-adic numbers of @sec:cmpl-reals-padics and in the contractions of Chapter 8.

::: proposition prop:cmpl-geometric-steps (Geometric steps)
Let $C \ge 0$ and $0 \le r < 1$, and let $d(x_n, x_{n+1}) \le C r^n$ for each $n$. Then $(x_n)$ is a Cauchy sequence, and $d(x_n, x_m) \le C r^n / (1 - r)$ for $m > n$.
:::

::: proof
For $m > n$ the triangle inequality, applied $m - n - 1$ times, and the sum of a geometric series give
$$ d(x_n, x_m) \le \sum_{k=n}^{m-1} d(x_k, x_{k+1}) \le C \sum_{k=n}^{m-1} r^k \le \frac{C r^n}{1 - r} . $$
The right side tends to $0$ as $n \to \infty$, so for each $\varepsilon > 0$ some $N$ has $C r^N / (1 - r) < \varepsilon$, and then $d(x_n, x_m) < \varepsilon$ for $m > n \ge N$.
:::

::: lean prop:cmpl-geometric-steps
:::

The test needs a bound on the steps that sums to a finite number. Small steps are not enough: the partial sums $1 + \tfrac12 + \dots + \tfrac1n$ of the harmonic series have steps $\tfrac{1}{n+1} \to 0$, and they are not a Cauchy sequence of $\mathbb{R}$.

::: check chk:cmpl-cauchy
1. Is $x_n = \sqrt n$ a Cauchy sequence of $\mathbb{R}$? Its steps $\sqrt{n+1} - \sqrt n$ tend to $0$.
2. In $\mathbb{Q}$ with the 3-adic distance, is $x_n = 3^n$ a Cauchy sequence? Is $y_n = 3^{-n}$?
3. In $C[0, 1]$ with the uniform distance, show that $f_n(x) = \sum_{k=1}^n x^k / k!$ is a Cauchy sequence with @prop:cmpl-geometric-steps or a direct bound.
:::
