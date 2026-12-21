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

## Averages in a Hilbert space

In a Hilbert space $H$ the convex combinations of part 2 can be plain averages of a subsequence. This is the Hilbert space case of the theorem of Banach and Saks. Let $x_n \rightharpoonup x$ in $H$. We find indices $n_1 < n_2 < \cdots$ with
$$ \Big\lVert \frac1m \sum_{k=1}^m x_{n_k} - x \Big\rVert \to 0 \quad (m \to \infty) . $$ {#eq:wtop-banach-saks}

Replace $x_n$ by $x_n - x$. Then $x_n \rightharpoonup 0$, and by @prop:wtop-bounded there is an $M$ with $\lVert x_n \rVert \le M$ for all $n$. Let $n_1 = 1$. When $n_1 < \dots < n_k$ are chosen, the $k$ numbers $\langle x_{n_i}, x_n \rangle$ with $i \le k$ tend to $0$ as $n \to \infty$. So there is an $n_{k+1} > n_k$ with $|\langle x_{n_i}, x_{n_{k+1}} \rangle| \le 1/k$ for each $i \le k$.

Now expand the square of the norm of the sum. Each of the $m$ diagonal terms is at most $M^2$. For each $k \ge 2$ the $k - 1$ terms $\langle x_{n_i}, x_{n_k} \rangle$ with $i < k$ are each at most $1/(k - 1)$ in absolute value. So
$$ \Big\lVert \sum_{k=1}^m x_{n_k} \Big\rVert^2 \le m M^2 + 2 \sum_{k=2}^m (k - 1) \cdot \frac{1}{k - 1} \le m (M^2 + 2) . $$
Divide by $m^2$. The norm of the average is at most $\sqrt{(M^2 + 2)/m}$, and it tends to $0$. This proves @eq:wtop-banach-saks.

The subsequence is necessary. In $\ell^2$ let $x_n = e_j$ for $2^{j - 1} \le n < 2^j$, so that $e_j$ appears $2^{j - 1}$ times. For each $y \in \ell^2$, $\langle x_n, y \rangle = y_j \to 0$, so $x_n \rightharpoonup 0$. The sum of the first $N = 2^J - 1$ terms is $\sum_{j=1}^{J} 2^{j - 1} e_j$. Its norm is at least $2^{J - 1} > N/2$. So the averages of the whole sequence have norms above $\frac12$ along these $N$, and they do not tend to $0$.

The proof uses the inner product, and the averages of a subsequence need not converge in a general Banach space. Mazur's lemma holds in each normed space, but it asks for convex combinations with weights that depend on the sequence.

An example shows how the convex sets control weak limits. Let $r_n(t)$ be the sign of $\sin(2\pi n t)$ on $[0, 1]$, so that $r_n$ takes the values $\pm 1$ on intervals of the length $1/(2n)$. Over each interval $[j/n, (j + 1)/n]$ the integral of $r_n$ is $0$. So for $0 \le a < b \le 1$,
$$ \Big| \int_a^b r_n(t) \, dt \Big| \le \frac1n . $$
Let $g \in L^2[0, 1]$ and $\varepsilon > 0$. Choose a step function $s$ with $\lVert g - s \rVert_2 < \varepsilon$. Then $\langle r_n, s \rangle \to 0$ by the bound, and $|\langle r_n, g - s \rangle| \le \varepsilon$, since $\lVert r_n \rVert_2 = 1$. So $r_n \rightharpoonup 0$ in $L^2[0, 1]$.

The functions $1 + r_n$ take only the values $0$ and $2$, and they tend weakly to the constant $1$. The set of the functions with values in $\{0, 2\}$ is closed in norm and not convex, and it is not weakly closed. The weak limit lies in the closed convex set $\{ f : 0 \le f \le 2 \text{ a.e.} \}$, as part 1 says it must.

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
