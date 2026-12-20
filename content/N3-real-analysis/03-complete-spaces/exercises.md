---
title: Exercises
---

::: exercise exr:cmpl-cauchy-practice {level=1}
Decide whether each sequence is a Cauchy sequence in the given space, and whether it converges there.

1. $x_n = 1/n$ in $\mathbb{R}$, in $(0, 1]$ and in $\mathbb{R}$ with the discrete metric.
2. $x_n = (1 + 1/n)^n$ in $\mathbb{Q}$ and in $\mathbb{R}$.
3. $x_n = \sum_{k=1}^n 1/k^2$ in $\mathbb{R}$.
4. $x_n = (-1)^n$ in $\mathbb{R}$, and $x_n = 3^n$ in $\mathbb{Q}$ with the 3-adic distance.
:::

::: exercise exr:cmpl-complete-subsets {level=1}
Decide which of these subsets of $\mathbb{R}$ are complete with the usual distance: $[0, \infty)$, $\mathbb{Q} \cap [0, 1]$, $\{ 1/n : n \ge 1 \}$, $\{0\} \cup \{ 1/n : n \ge 1 \}$, $\mathbb{Z}$, $(0, 1)$ and $\{ \sqrt n : n \ge 1 \}$.
:::

::: exercise exr:cmpl-ramps-distance {level=1}
Let $f_n$ be the ramps of @prop:cmpl-l1-incomplete.

1. For $m > n$, compute $d_1(f_n, f_m)$ and $d_\infty(f_n, f_m)$.
2. Show that $(f_n)$ is not a Cauchy sequence for $d_\infty$.
3. Compute $d_1(f_n, h)$ for the step $h$ that is $0$ on $[0, \tfrac12]$ and $1$ on $(\tfrac12, 1]$, with the integral of N1.
:::

::: exercise exr:cmpl-open-interval {level=2}
Let $\varphi(x) = \tan\big(\pi (x - \tfrac12)\big)$ for $0 < x < 1$, and let $d'(x, y) = |\varphi(x) - \varphi(y)|$ on $(0, 1)$.

1. Show that $(0, 1)$ is not complete with the usual metric.
2. Show that $d'$ is a metric on $(0, 1)$, and that $(0, 1)$ is complete for $d'$.
3. Show that $d'$ is equivalent to the usual metric. Use that $\varphi$ and its inverse are continuous.
:::

::: exercise exr:cmpl-l1-complete {level=2}
Prove that $\ell^1$ is complete, following the proof of @prop:cmpl-l2-complete.
:::

::: exercise exr:cmpl-nested-intervals {level=2}
1. Derive from @thm:cmpl-cantor-intersection that closed bounded intervals $[a_n, b_n]$ with $[a_{n+1}, b_{n+1}] \subseteq [a_n, b_n]$ and $b_n - a_n \to 0$ have exactly one common point.
2. Let $F$ be an ordered field with the Archimedean property in which each Cauchy sequence converges. Let $A \subseteq F$ be nonempty and bounded above. Halve an interval $[a, b]$, with $a$ not an upper bound of $A$ and $b$ an upper bound, again and again, and show that $A$ has a supremum in $F$.
:::

::: exercise exr:cmpl-c0-closed {level=2}
Let $c_0$ be the set of the real sequences that tend to $0$, and let $c_{00}$ be the set of the sequences with only finitely many nonzero terms. Both are subsets of $\ell^\infty$.

1. Show that $c_0$ is a closed set of $\ell^\infty$, so that it is complete.
2. Show that $c_{00}$ is not complete, and that its completion is $c_0$.
:::

::: exercise exr:cmpl-cauchy-metric-dependence {level=2}
On $\mathbb{N} = \{1, 2, 3, \dots\}$ let $d(m, n) = |1/m - 1/n|$.

1. Show that $d$ is a metric whose open sets are all subsets of $\mathbb{N}$, the same as for the discrete metric.
2. Show that $(n)$ is a Cauchy sequence for $d$ without a limit, while the discrete metric makes $\mathbb{N}$ complete.
3. Find a completion of $(\mathbb{N}, d)$.
:::

::: exercise exr:cmpl-closed-lean {level=2 lean=true}
In Mathlib, `CompleteSpace X` says that each Cauchy sequence of `X` converges, and `IsComplete s` says the same for a set `s`. Prove in Lean that a closed set `s` of a complete metric space is complete, with `IsClosed.isComplete`, and that the subtype of `s` is a complete space, with `IsClosed.completeSpace_coe`. Then show that `Set.Icc (0 : ℝ) 1` is complete.
:::

::: lean exr:cmpl-closed-lean
:::

::: exercise exr:cmpl-hensel-compute {level=2 compute=true}
1. Write a program for @alg:cmpl-hensel, and compute the first 20 digits in base 5 of both square roots of $-1$ in $\mathbb{Q}_5$.
2. Check that the two digit strings add up, digit by digit with carries, to $0$ modulo $5^{20}$.
3. Compute the first 15 digits in base 7 of the square roots of $2$ in $\mathbb{Q}_7$, starting from $3^2 = 9 \equiv 2 \pmod 7$.
:::

::: exercise exr:cmpl-completion-details {level=3}
Complete the details of the construction of @sec:cmpl-completion.

1. Show that $\sim$ is transitive, and that $\widehat{d}$ satisfies the triangle inequality.
2. Show that $\widehat{d}([x_n], [y_n]) = 0$ only when $(x_n) \sim (y_n)$.
3. Show that $\iota$ is onto exactly when $X$ is complete.
4. Show that the completion of $\widehat{X}$ is $\widehat{X}$ itself, with the identity map.
:::

::: exercise exr:cmpl-nested-converse {level=3}
Let $X$ be a metric space in which each sequence $F_1 \supseteq F_2 \supseteq \cdots$ of nonempty closed sets with $\operatorname{diam} F_n \to 0$ has a common point. Prove that $X$ is complete. Use the closures of the tails $\{ x_m : m \ge n \}$ of a Cauchy sequence.
:::

::: exercise exr:cmpl-squares-qp {level=3}
1. Show that $-1$ has no square root in $\mathbb{Q}_3$. Use that a square root $\xi$ would satisfy $|\xi|_3 = 1$ and that an integer close to $\xi$ would solve $x^2 + 1 \equiv 0 \pmod 3$.
2. Show that $6$ has a square root in $\mathbb{Q}_5$, and compute its first three digits.
3. Show that $x^2 + 1$ has exactly two roots in $\mathbb{Q}_5$.
4. Let $p$ be an odd prime. Show that $1 - p$ has a square root in $\mathbb{Q}_p$, with the method of @prop:cmpl-hensel-five, and deduce that $\mathbb{Q}_p$ is not an ordered field.
:::

::: exercise exr:cmpl-qp-field {level=3}
Let $p$ be a prime, and let $\mathbb{Q}_p$ be the completion of $\mathbb{Q}$ for the $p$-adic distance.

1. Show that the sums and the products of Cauchy sequences are Cauchy sequences, and that the classes of the sums and the products depend only on the classes of the terms.
2. Show that $|\xi|_p = \lim |x_n|_p$ for $\xi = [x_n]$, and that the sequence $|x_n|_p$ is constant from some place on when $\xi \ne 0$.
3. Show that each $\xi \ne 0$ has an inverse, the class of $(1/x_n)$ with the terms $x_n = 0$ left out.
4. Deduce that $\mathbb{Q}_p$ is a field with $|\xi \eta|_p = |\xi|_p |\eta|_p$.
:::

::: exercise exr:cmpl-completion-examples {level=3}
1. Show that the completion of $\mathbb{Z}$ with the 2-adic distance is $\mathbb{Z}_2$, and that each element of $\mathbb{Z}_2$ is the sum of exactly one series $\sum_{k \ge 0} c_k 2^k$ with digits $c_k \in \{0, 1\}$.
2. Find the 2-adic digits of $\tfrac13$, and show that $\tfrac13$ lies in $\mathbb{Z}_2$.
3. Show that the completion of $\mathbb{Q} \cap [0, 1]$ is $[0, 1]$, and the completion of the set of the polynomials on $[0, 1]$ with rational coefficients, with the uniform distance, is $C[0, 1]$.
:::

::: exercise exr:cmpl-kuratowski-embedding {level=4 source=kuratowski1935}
Let $(X, d)$ be a nonempty metric space, and fix a point $a \in X$. For $x \in X$ let $f_x(y) = d(x, y) - d(a, y)$.

1. Show that $f_x$ is a bounded function on $X$, and that $d_\infty(f_x, f_{x'}) = d(x, x')$.
2. Deduce that $x \mapsto f_x$ is an isometric embedding of $X$ into $B(X)$.
3. Show that the closure of the set $\{ f_x : x \in X \}$ in $B(X)$ is a completion of $X$. This gives the completion without classes of sequences.
:::

::: exercise exr:cmpl-hensel-lemma {level=4 source=koblitz1984}
Let $P$ be a polynomial with integer coefficients, $p$ a prime, and $x_1$ an integer with $P(x_1) \equiv 0 \pmod p$ and $P'(x_1) \not\equiv 0 \pmod p$.

1. Show that $P(x + t p^k) \equiv P(x) + t p^k P'(x) \pmod{p^{k+1}}$ for integers $x$ and $t$ and $k \ge 1$.
2. Prove that there are integers $x_k$ with $P(x_k) \equiv 0 \pmod{p^k}$ and $x_{k+1} \equiv x_k \pmod{p^k}$, and that their limit $\xi \in \mathbb{Z}_p$ is a root of $P$.
3. Show that $\xi$ is the only root of $P$ in $\mathbb{Z}_p$ with $\xi \equiv x_1 \pmod p$.
4. Apply this to $P(x) = x^{p-1} - 1$, and conclude that $\mathbb{Z}_p$ contains $p - 1$ roots of unity of order dividing $p - 1$.
:::
