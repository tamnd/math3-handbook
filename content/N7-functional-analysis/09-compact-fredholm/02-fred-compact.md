---
title: Compact operators
---

N3 defined a compact operator $T \colon X \to Y$ between normed spaces: the image of the closed unit ball is relatively compact (@def:asc-compact-operator). Equivalently, for each bounded sequence $(x_n)$ in $X$ the sequence $(T x_n)$ has a convergent subsequence. N3 also proved that integral operators with a continuous kernel are compact on $C[a, b]$ (@thm:asc-integral-operator), and that a limit in the operator norm of compact operators into a Banach space is compact (@prop:asc-compact-limit). This section adds the algebra of compact operators and the main examples and non-examples.

## Finite rank

In $\mathbb{R}^3$ each linear map is compact, since closed bounded sets are compact. @fig:fred-ellipsoid shows what a diagonal map does to the unit ball. The diagonal operator $D(x_1, x_2, x_3, \ldots) = (x_1, x_2/2, x_3/3, \ldots)$ on $\ell^2$, which is compact by @ex:asc-compact-operators, acts in the same way on infinitely many axes. Its image of the ball becomes thinner and thinner along the later axes.

::: figure fig:fred-ellipsoid {fig=n7-fred-ellipsoid width=0.95}
Left: the unit ball of $\mathbb{R}^3$. Right: its image under the diagonal map with the entries $1$, $\frac12$ and $\frac14$, an ellipsoid with the semi-axes $1$, $\frac12$ and $\frac14$. A compact operator on an infinite-dimensional space maps the ball to a set with semi-axes, or widths, that tend to $0$.
:::

::: definition def:fred-finite-rank (Finite rank operator)
Let $X$ and $Y$ be normed spaces. A bounded operator $F \in B(X, Y)$ is a **finite rank operator** if its range has finite dimension. This dimension is the rank of $F$.
:::

::: lean def:fred-finite-rank
:::

A finite rank operator is compact (@ex:asc-compact-operators). Let $y_1, \dots, y_m$ be a basis of the range of $F$, and write $F x = \sum_i f_i(x) \, y_i$. The coordinates of a vector in the basis are continuous on the range, since all norms on a space of finite dimension are equivalent. So each $f_i$ is a bounded functional. Conversely, each map $x \mapsto \sum_i f_i(x) \, y_i$ with $f_i \in X^*$ and $y_i \in Y$ is a finite rank operator. The operator $A$ of Section 9.1 is $f \mapsto \langle x, f \rangle \, x$, of rank $1$.

::: proposition prop:fred-ideal (The compact operators form a closed ideal)
Let $X$, $Y$ and $Z$ be Banach spaces.

1. The compact operators from $X$ to $Y$ form a closed subspace of $B(X, Y)$.
2. Let $T \in B(X, Y)$ be compact, and let $R \in B(W, X)$ and $Q \in B(Y, Z)$, where $W$ is a normed space. Then $T R$ and $Q T$ are compact.

In particular the compact operators on $X$ form a closed two-sided ideal of $B(X)$.
:::

::: proof
1. Let $T_1$ and $T_2$ be compact, let $c \in \mathbb{K}$, and let $(x_n)$ be bounded. Take a subsequence along which $T_1 x_n$ converges, and a further one along which $T_2 x_n$ converges. Along it, $(T_1 + c T_2) x_n$ converges. The set is closed by @prop:asc-compact-limit.
2. Let $(w_n)$ be bounded in $W$. Then $(R w_n)$ is bounded in $X$, so $(T R w_n)$ has a convergent subsequence. Let $(x_n)$ be bounded in $X$, and let $T x_{n_k} \to y$. Then $Q T x_{n_k} \to Q y$, since $Q$ is continuous.
:::

::: lean prop:fred-ideal
:::

## Integral operators on L2

::: example ex:fred-l2-kernels (Kernels in $L^2$ give compact operators)
Let $k \in L^2([0, 1]^2)$, and let $T_k$ be its integral operator on $L^2[0, 1]$ (@prop:bop-kernel-bound). By @thm:lsp-dense, applied to $k$ extended by $0$ to $\mathbb{R}^2$, there are step functions $s$ with $\lVert k - s \rVert_2$ as small as we like. A step function is a finite sum $s(x, y) = \sum_i c_i \mathbf{1}_{I_i}(x) \mathbf{1}_{J_i}(y)$ over rectangles $I_i \times J_i$. Its operator $T_s f = \sum_i c_i \big( \int_{J_i} f \big) \mathbf{1}_{I_i}$ has finite rank. By @prop:bop-kernel-bound, $\lVert T_k - T_s \rVert \le \lVert k - s \rVert_2$. So $T_k$ is a limit of finite rank operators, and it is compact by @prop:asc-compact-limit.

The kernels of $V$, $K$ and $A$ are bounded, so they lie in $L^2([0, 1]^2)$. So $V$, $K$ and $A$ are compact on $L^2[0, 1]$. On $C[0, 1]$, the operators $K$ and $A$ are compact by @thm:asc-integral-operator, and $V$ is compact by @exr:asc-volterra-compact.
:::

## Weak convergence

A compact operator improves the convergence of sequences. @fig:fred-weak-norm shows it for $D$ and the unit vectors.

::: figure fig:fred-weak-norm {fig=n7-fred-weak-norm width=0.95}
Left: the unit vectors $e_n$ of $\ell^2$ tend weakly to $0$, and $\lVert e_n \rVert = 1$ for each $n$. Right: their images $D e_n = e_n / n$ under the diagonal operator $D$ with the entries $1/n$. The norms $1/n$ tend to $0$.
:::

::: proposition prop:fred-weak-to-norm (Compact operators map weak limits to limits)
Let $X$ and $Y$ be normed spaces, and let $T \colon X \to Y$ be compact. If $x_n \rightharpoonup x$ in $X$, then $\lVert T x_n - T x \rVert \to 0$.
:::

::: proof
For $g \in Y^*$, the functional $g \circ T$ is bounded on $X$, so $g(T x_n) \to g(T x)$. Thus $T x_n \rightharpoonup T x$. Suppose that $\lVert T x_n - T x \rVert$ does not tend to $0$. Then there are an $\varepsilon > 0$ and a subsequence with $\lVert T x_{n_k} - T x \rVert \ge \varepsilon$ for each $k$. The sequence $(x_n)$ is bounded by @prop:wtop-bounded, so a further subsequence has $T x_{n_{k_j}} \to y$ in norm. A limit in norm is also a weak limit, and weak limits are unique by @cor:hahn-separates-points. So $y = T x$, which contradicts $\lVert T x_{n_k} - T x \rVert \ge \varepsilon$.
:::

::: lean prop:fred-weak-to-norm
:::

The right shift $S$ on $\ell^p$ is not compact, since $S e_n = e_{n+1}$ and $\lVert e_{n+1} - e_{m+1} \rVert_p = 2^{1/p}$ for $n \ne m$, so $(S e_n)$ has no convergent subsequence. The same holds for $p = \infty$ with the distance $1$. The multiplication operator $M$ is not compact either, and @prop:fred-weak-to-norm proves it. The functions $u_n(x) = \sqrt2 \sin(n \pi x)$ form an orthonormal sequence in $L^2[0, 1]$, so $u_n \rightharpoonup 0$ by @prop:wtop-orthonormal. An integration by parts gives
$$ \lVert M u_n \rVert^2 = \int_0^1 x^2 \big( 1 - \cos(2 n \pi x) \big) \, dx = \frac13 - \frac{1}{2 n^2 \pi^2} , $$
which tends to $\frac13$ and not to $0$.

## Limits of finite rank operators

In a Hilbert space each compact operator is a limit of finite rank operators. The proof projects onto the span of a finite net.

::: proposition prop:fred-finite-rank-limit (Finite rank approximation in Hilbert space)
Let $X$ be a normed space, let $H$ be a Hilbert space, and let $T \colon X \to H$ be compact. For each $\varepsilon > 0$ there is a finite rank operator $F$ with $\lVert T - F \rVert \le \varepsilon$.
:::

::: proof
Let $B$ be the closed unit ball of $X$. The set $T(B)$ is relatively compact, so it is totally bounded. Take $x_1, \dots, x_m \in B$ such that each point of $T(B)$ has a distance less than $\varepsilon$ from some $T x_i$. Let $P$ be the orthogonal projection onto the span $E$ of $T x_1, \dots, T x_m$, which is closed since it has finite dimension. Put $F = P T$, of finite rank. For $x \in B$, the point $P T x$ is the point of $E$ nearest to $T x$ (@thm:lsp-projection). Choose $i$ with $\lVert T x - T x_i \rVert < \varepsilon$. Since $T x_i \in E$, $\lVert T x - P T x \rVert \le \lVert T x - T x_i \rVert < \varepsilon$. So $\lVert T - F \rVert \le \varepsilon$.
:::

::: lean prop:fred-finite-rank-limit
:::

The proof needs only projections of norm $1$ onto finite-dimensional subspaces near the compact set $T(B)$. In many Banach spaces, such as $\ell^p$ and $c_0$, the coordinate projections do the same job. This fails in general. Enflo built in 1973 a separable Banach space $Y$ and a compact operator into $Y$ that is not a limit of finite rank operators [@enflo1973]. The space $Y$ is the space of Section 1.6 without the approximation property.

A closed subspace $E$ is invariant under $T$ if $T(E) \subseteq E$. Aronszajn and Smith proved in 1954 that each compact operator on a complex Banach space of infinite dimension has a closed invariant subspace other than $\{0\}$ and the whole space [@aronszajnsmith1954]. The question whether each bounded operator on such a space has one is the invariant subspace problem. Lomonosov proved in 1973 that for a compact operator $T \ne 0$ on such a space, there is one closed subspace of this kind that is invariant under each bounded operator that commutes with $T$ [@lomonosov1973]. We state these two results without proof.

::: check chk:fred-compact
1. Is the operator $x \mapsto (x_1, x_1, 0, 0, \ldots)$ on $\ell^2$ of finite rank? Write it as $\sum_i f_i(x) y_i$.
2. Let $T$ be compact on $X$, and let $Q \in B(X)$ be invertible. Is $Q^{-1} T Q$ compact?
3. Is $S^* S$ compact on $\ell^2$? Is $I - S S^*$?
:::
