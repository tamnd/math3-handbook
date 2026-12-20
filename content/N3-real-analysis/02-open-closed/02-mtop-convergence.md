---
title: Convergent sequences
---

A sequence in $X$ is a list $x_1, x_2, x_3, \dots$ of points of $X$, written $(x_n)$. N1 defined the limit of a sequence of numbers with the distance $|a_n - L|$ (@def:sequence-limit). The same definition works with the distance of $X$.

::: definition def:mtop-limit (Limit of a sequence)
A sequence $(x_n)$ in $X$ converges to $x \in X$ when $d(x_n, x) \to 0$: for each $\varepsilon > 0$ there is an $N$ with $d(x_n, x) < \varepsilon$ for all $n \ge N$. The point $x$ is then the **limit** of the sequence, and we write $x_n \to x$ or $\lim_{n \to \infty} x_n = x$.
:::

::: lean def:mtop-limit
:::

In words, each ball $B(x, \varepsilon)$ contains all the terms $x_n$ from some index on. Since each open set that contains $x$ contains a ball about $x$, an equivalent form is: each open set that contains $x$ contains $x_n$ for all large $n$. This form uses only the open sets and no numbers, and Chapter 5 and G1 build on it.

::: proposition prop:mtop-limit-unique (Limits are unique)
A sequence in a metric space has at most one limit. A convergent sequence is bounded.
:::

::: proof
Let $x_n \to x$ and $x_n \to y$. For each $n$, $d(x, y) \le d(x, x_n) + d(x_n, y)$, and the right side tends to 0. So $d(x, y) \le \varepsilon$ for each $\varepsilon > 0$, which gives $d(x, y) = 0$ and $x = y$. If $x_n \to x$, there is an $N$ with $d(x_n, x) < 1$ for $n \ge N$. The finitely many terms before $x_N$ are at finite distances from $x$, so all terms lie in a ball $B(x, R)$ with $R = 1 + \max_{n < N} d(x_n, x)$.
:::

::: lean prop:mtop-limit-unique
:::

The proof of uniqueness uses positivity: $d(x, y) = 0$ only for $x = y$. A function that obeys the other two rules but has $d(x, y) = 0$ for some $x \ne y$ lets a sequence have two limits.

## Convergence in the examples

::: example ex:mtop-convergence (Convergence in the spaces of Chapter 1)
1. In $\mathbb{R}^m$ with $d_\infty$, a sequence converges exactly when each coordinate converges, since $|x_{n,k} - x_k| \le d_\infty(x_n, x)$ for each coordinate $k$, and $d_\infty(x_n, x)$ is the largest of $m$ such numbers. By @eq:ms-plane-comparison and its form for $\mathbb{R}^m$, the metrics $d_1$ and $d_2$ give the same convergent sequences.
2. In the discrete metric, $x_n \to x$ exactly when $x_n = x$ for all large $n$: the ball $B(x, \tfrac12)$ is $\{x\}$.
3. In $\mathbb{Q}$ with the 2-adic distance, $2^n \to 0$, since $|2^n|_2 = 2^{-n}$. On the line the same sequence has no limit.
4. In $B(X)$ with the uniform distance, $f_n \to f$ is uniform convergence on $X$. The functions $x^n$ converge to $0$ in $B([0, \tfrac12])$, since $d_\infty(x^n, 0) = 2^{-n}$.
:::

In $\ell^\infty$, as in $\mathbb{R}^m$, a convergent sequence converges in each coordinate. Write $x_n = (x_{n,1}, x_{n,2}, \dots)$ for the terms of a sequence in $\ell^\infty$. If $x_n \to x$, then $|x_{n,k} - x_k| \le d_\infty(x_n, x)$ for each $k$, so $x_{n,k} \to x_k$ for each $k$. The converse fails. Let $e^{(n)}$ be the sequence with a 1 at place $n$ and 0 elsewhere, as in @ex:ms-sequence-spaces. Each coordinate of $e^{(n)}$ is 0 for $n$ larger than its place, so the coordinates converge to those of $0$. But $d_\infty(e^{(n)}, 0) = 1$ for all $n$, and $e^{(n)}$ does not converge to $0$. It has no limit at all: a limit would have the coordinates of $0$, so it would be $0$. The same sequence shows the same in $\ell^1$ and $\ell^2$. In infinitely many coordinates, convergence of each coordinate is a weaker condition than convergence in the metric.

## Subsequences

A subsequence of $(x_n)$ is a sequence $(x_{n_k})$ with $n_1 < n_2 < n_3 < \cdots$ (@def:subsequence). As in N1, if $x_n \to x$ then each subsequence converges to $x$, since $n_k \ge k$. A sequence with two subsequences that converge to different points has no limit. In $\mathbb{R}$, the theorem of Bolzano and Weierstrass gives each bounded sequence a convergent subsequence (@thm:bolzano-weierstrass). In a metric space this can fail: $e^{(n)}$ is bounded in $\ell^\infty$, and since $d_\infty(e^{(m)}, e^{(n)}) = 1$ for $m \ne n$, no subsequence of it converges. Chapter 4 studies the spaces in which each sequence has a convergent subsequence.

::: check chk:mtop-convergence
1. In the plane with $d_1$, find the limit of $x_n = (1/n, \, 2 - 1/n^2)$ and an $N$ with $d_1(x_n, (0, 2)) < 0.01$ for $n \ge N$.
2. In $\ell^\infty$, does the sequence $x_n = (1/n, 1/n, 1/n, \dots)$ converge? Does $y_n = (1/n, 1/(2n), 1/(3n), \dots)$?
3. In $\mathbb{Q}$ with the 3-adic distance, find the limit of $1 + 3 + 9 + \dots + 3^{n-1}$.
:::
