---
title: Convex sets and Mazur's lemma
---

A weakly closed set is closed in norm, since the weak topology is coarser. The converse fails: by @prop:wtop-sphere-dense the unit sphere of an infinite-dimensional space is closed in norm and not weakly closed. For convex sets the two notions agree, and this is the main link between the weak topology and the norm.

::: definition def:wtop-closed-convex-hull (Closed convex hull)
Let $A$ be a subset of a normed space $X$. The convex hull $\operatorname{conv} A$ is the set of the convex combinations $\sum_{i=1}^n t_i a_i$ with $a_i \in A$, $t_i \ge 0$ and $\sum_i t_i = 1$. The **closed convex hull** $\overline{\operatorname{conv}}\, A$ is the closure of $\operatorname{conv} A$ in norm.
:::

The closure of a convex set is convex: if $y_k \to y$ and $z_k \to z$ with $y_k, z_k$ in the set, then $(1 - t) y_k + t z_k \to (1 - t) y + t z$. So $\overline{\operatorname{conv}}\, A$ is a closed convex set that contains $A$. Each closed convex set that contains $A$ contains $\operatorname{conv} A$ and its closure. So $\overline{\operatorname{conv}}\, A$ is the smallest closed convex set that contains $A$.

::: theorem thm:wtop-mazur (Mazur's theorem)
Let $X$ be a normed space.

1. A convex set $A \subseteq X$ is weakly closed exactly when it is closed in norm.
2. If $x_n \rightharpoonup x$ in $X$, then $x \in \overline{\operatorname{conv}} \{ x_n, x_{n+1}, \ldots \}$ for each $n$. So there are convex combinations $y_n$ of $x_n, x_{n+1}, \ldots$ with finitely many nonzero coefficients, and $\lVert y_n - x \rVert \to 0$.
:::

::: proof
For part 1, let $A$ be convex and closed in norm, and let $x_0 \notin A$. By @cor:hahn-closed-convex there is an $f \in X^*$ with $c = \sup_A f < f(x_0)$. The set $\{ x : f(x) > c \}$ is weakly open, contains $x_0$ and misses $A$. So the complement of $A$ is weakly open. The converse holds for each set. @exr:wtop-mazur asks you to deduce part 2 from part 1.
:::

Part 2 is **Mazur's lemma**. A weak limit is a limit in norm of averages of the sequence. For $e_n \rightharpoonup 0$ in $\ell^2$, the averages $y_n = \frac1n (e_1 + \dots + e_n)$ have $\lVert y_n \rVert = 1/\sqrt{n} \to 0$. @fig:wtop-mazur shows them. In $c_0$ the averages of $e_1, \dots, e_n$ have the norm $1/n$.

::: figure fig:wtop-mazur {fig=n7-wtop-mazur width=0.95}
Left: the unit vectors $e_1$, $e_2$, $e_3$ of $\mathbb{R}^3$, the triangle of their convex combinations, and its centre $\frac13 (e_1 + e_2 + e_3)$, the nearest point to $0$. Right: for $n = 1, \dots, 30$, the norm $1$ of $e_n$ in $\ell^2$ and the norm $1/\sqrt{n}$ of the average of $e_1, \dots, e_n$.
:::

Part 1 has a consequence for subspaces. A closed subspace is convex, so it is weakly closed. The norm closure of any subspace is therefore its weak closure.

## Lower semicontinuity

::: corollary cor:wtop-lower-semicontinuous (Weak lower semicontinuity)
Let $A$ be a closed convex subset of a normed space $X$, and let $\varphi \colon A \to \mathbb{R}$ be convex and continuous.

1. For each $c \in \mathbb{R}$, the set $\{ x \in A : \varphi(x) \le c \}$ is weakly closed.
2. If $x_n \in A$ and $x_n \rightharpoonup x$, then $x \in A$ and $\varphi(x) \le \liminf_n \varphi(x_n)$.

In particular, if $x_n \rightharpoonup x$, then $\lVert x \rVert \le \liminf_n \lVert x_n \rVert$.
:::

::: proof
The set in part 1 is convex, since $\varphi$ is convex, and it is closed in norm, since $\varphi$ is continuous and $A$ is closed. So it is weakly closed by @thm:wtop-mazur. For part 2, $A$ is weakly closed, so $x \in A$. Let $L = \liminf_n \varphi(x_n)$ and suppose $\varphi(x) > L$. Choose $c$ with $L < c < \varphi(x)$. Infinitely many $x_n$ lie in the weakly closed set $\{ \varphi \le c \}$, and these $x_n$ form a subsequence that tends weakly to $x$. So $\varphi(x) \le c$, which is false. The norm is convex and continuous on $A = X$.
:::

The inequality can be strict: $e_n \rightharpoonup 0$ in $\ell^2$, and $\lVert 0 \rVert = 0 < 1$. A weak limit can lose norm, and it cannot gain any. In a Hilbert space the loss decides convergence in norm. If $x_n \rightharpoonup x$ and $\lVert x_n \rVert \to \lVert x \rVert$, then
$$ \lVert x_n - x \rVert^2 = \lVert x_n \rVert^2 - 2 \langle x_n, x \rangle + \lVert x \rVert^2 \to \lVert x \rVert^2 - 2 \lVert x \rVert^2 + \lVert x \rVert^2 = 0 . $$ {#eq:wtop-hilbert-norms}
@exr:wtop-norms shows that this fails in $c_0$.

::: check chk:wtop-mazur
1. Is the closed half-space $\{ x \in \ell^2 : x_1 + x_2 \le 1 \}$ weakly closed? Is the unit sphere of $\ell^2$ weakly closed?
2. Is $0$ in $\overline{\operatorname{conv}} \{ e_n : n \ge 1 \}$ in $\ell^2$? Is it in $\operatorname{conv} \{ e_n : n \ge 1 \}$?
3. Let $x_n = e_1 + e_n$ in $\ell^2$. Find the weak limit $x$, $\lim_n \lVert x_n \rVert$ and $\lVert x \rVert$.
:::
