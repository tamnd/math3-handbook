---
title: Sequential compactness
---

The proofs in N1 that use $[a, b]$ do not use covers. They take a sequence in $[a, b]$ and pick a convergent subsequence. This section turns that step into a definition.

A subsequence of a sequence $(x_n)$ in $X$ is a sequence $(x_{n_k})$ with $n_1 < n_2 < n_3 < \cdots$, as in N1 (@def:subsequence). If $x_n \to x$, then each subsequence converges to $x$ as well.

::: definition def:cpt-sequentially-compact (Sequentially compact set)
A subset $K$ of a metric space $X$ is **sequentially compact** when each sequence of points of $K$ has a subsequence that converges to a point of $K$.
:::

::: lean def:cpt-sequentially-compact
:::

The limit must lie in $K$. The interval $(0, 1]$ is not sequentially compact: the sequence $1/n$ converges to $0$ in $\mathbb{R}$, so each of its subsequences does too, and $0$ is not in $(0, 1]$. As with compactness, the definition uses only the distances between points of $K$. So $K$ is sequentially compact in $X$ exactly when the metric space $K$ is sequentially compact.

## The closed bounded sets of $\mathbb{R}^m$

::: proposition prop:cpt-rm-sequential (Bolzano and Weierstrass in $\mathbb{R}^m$)
Each closed bounded subset $K$ of $\mathbb{R}^m$, with any of the metrics $d_1$, $d_2$ and $d_\infty$, is sequentially compact.
:::

::: proof
The three metrics have the same convergent sequences and the same bounded sets, so we use $d_\infty$. Let $(x_n)$ be a sequence in $K$, with coordinates $x_n = (x_{n,1}, \dots, x_{n,m})$. Since $K$ is bounded, there is an $R$ with $|x_{n,j}| \le R$ for all $n$ and $j$.

By @thm:bolzano-weierstrass, the first coordinates $(x_{n,1})$ have a convergent subsequence. Pass to it. Its second coordinates are again bounded, so they have a convergent subsequence, and we pass to that one. A subsequence of a convergent sequence still converges, so the first coordinates still converge. After $m$ steps we have a subsequence $(x_{n_k})$ in which each coordinate converges, say to $y_j$. Then $d_\infty(x_{n_k}, y) \to 0$ with $y = (y_1, \dots, y_m)$, since a maximum of $m$ quantities that tend to $0$ tends to $0$. Since $K$ is closed, $y \in K$ by @thm:mtop-closed-sequential.
:::

::: lean prop:cpt-rm-sequential
:::

For $m = 1$ and $K = [a, b]$ this is the theorem of N1 together with the fact that limits keep the inequalities $a \le x_n \le b$. The converse holds in each metric space, as the next proposition shows.

::: proposition prop:cpt-sequential-closed-bounded (Sequentially compact sets are closed and bounded)
Each sequentially compact set $K$ of a metric space $X$ is closed and bounded.
:::

::: proof
Let $x_n \in K$ with $x_n \to x$ in $X$. A subsequence converges to a point of $K$, and it also converges to $x$, so $x \in K$ since limits are unique. By @thm:mtop-closed-sequential, $K$ is closed.

Suppose that $K$ is not bounded, and fix $a \in X$. For each $n$ choose $x_n \in K$ with $d(x_n, a) > n$. If a subsequence converged to $y$, then $d(x_{n_k}, a) \le d(x_{n_k}, y) + d(y, a)$ would stay bounded. But $d(x_{n_k}, a) > n_k \ge k$. So no subsequence converges, a contradiction.
:::

::: lean prop:cpt-sequential-closed-bounded
:::

## Two tools

The proofs in this chapter use two facts about subsequences again and again. The first describes the limits of subsequences through balls.

::: lemma lem:cpt-cluster (Limits of subsequences)
Let $(x_n)$ be a sequence in $X$ and let $x \in X$. Some subsequence of $(x_n)$ converges to $x$ exactly when each ball $B(x, r)$ contains $x_n$ for infinitely many indices $n$.
:::

::: proof
If $x_{n_k} \to x$, then each ball $B(x, r)$ contains $x_{n_k}$ for all large $k$, and these are infinitely many indices. Conversely, choose $n_1$ with $x_{n_1} \in B(x, 1)$. Given $n_k$, the ball $B(x, 1/(k + 1))$ contains $x_n$ for infinitely many $n$, so for some $n_{k+1} > n_k$. Then $d(x_{n_k}, x) < 1/k$, so $x_{n_k} \to x$.
:::

::: lean lem:cpt-cluster
:::

The second tool links sequential compactness with completeness.

::: proposition prop:cpt-sequential-complete (Sequentially compact spaces are complete)
Each sequentially compact metric space is complete. In particular, each sequentially compact set of a metric space is complete with the subspace metric.
:::

::: proof
Let $(x_n)$ be a Cauchy sequence of the sequentially compact space $K$. A subsequence converges to a point $x \in K$. By part 3 of @prop:cmpl-cauchy-bounded, the whole sequence converges to $x$.
:::

::: lean prop:cpt-sequential-complete
:::

## Bounded sequences without convergent subsequences

In $\ell^1$, $\ell^2$ and $\ell^\infty$, let $e^{(n)}$ be the sequence with $1$ at place $n$ and $0$ elsewhere. For $m \ne n$ the distances are $d_1(e^{(m)}, e^{(n)}) = 2$, $d_2(e^{(m)}, e^{(n)}) = \sqrt 2$ and $d_\infty(e^{(m)}, e^{(n)}) = 1$. In each of the three spaces the sequence is bounded, since it lies in the closed unit ball about $0$.

No subsequence of $(e^{(n)})$ converges. A convergent subsequence would be a Cauchy sequence by @prop:cmpl-cauchy-bounded, and its terms would come within distance $\tfrac12$ of each other, which they do not. So the closed unit balls of $\ell^1$, $\ell^2$ and $\ell^\infty$ are closed, bounded, and not sequentially compact. The proof of @prop:cpt-rm-sequential breaks down because it passes to a subsequence once for each coordinate. With infinitely many coordinates the process never ends. @sec:cpt-products shows that the diagonal argument can still finish it when the coordinates are bounded more tightly.

In $C[0, 1]$ with the uniform distance there is a similar sequence. Let $f_n$ be the tent function that is $0$ outside the interval $[2^{-n-1}, 2^{-n}]$, rises linearly to $1$ at its midpoint and falls back to $0$. The intervals do not overlap, so $d_\infty(f_m, f_n) = 1$ for $m \ne n$, and no subsequence of $(f_n)$ converges. So the closed unit ball of $C[0, 1]$ is not sequentially compact either.

::: check chk:cpt-sequential
1. Show that $\mathbb{Z}$ is not sequentially compact. Which sequences in $\mathbb{Z}$ have a convergent subsequence?
2. Let $x_n = (\cos n, \sin n)$ in the plane. Why does $(x_n)$ have a convergent subsequence, and why does its limit lie on the unit circle?
3. Show that a sequence in $\ell^2$ whose terms have pairwise distances at least $\delta > 0$ has no convergent subsequence.
:::
