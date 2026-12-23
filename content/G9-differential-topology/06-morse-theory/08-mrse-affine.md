---
title: Affine varieties
---

A complex affine variety of complex dimension $n$ has the real dimension $2n$. Its homology stops at half of this. The reason is one line of linear algebra about the index of the squared distance.

## Submanifolds given by polynomials

Let $V \subseteq \mathbb{C}^N$ be the common zero set of finitely many polynomials $g_1, \dots, g_r$ with complex coefficients. We call $V$ a *nonsingular affine variety of dimension $n$* if each $z \in V$ has the following property. There are $N - n$ of the polynomials whose derivatives at $z$ are linearly independent over $\mathbb{C}$, and near $z$ the set $V$ is the zero set of these polynomials.

By @thm:sie-regular-level-set $V$ is a submanifold of $\mathbb{C}^N = \mathbb{R}^{2N}$ of real dimension $2n$, and it is a closed subset. The derivative of a polynomial at $z$ is a complex linear map. So each tangent space $T_zV$, the common kernel of $N - n$ such maps, is a complex subspace of $\mathbb{C}^N$ of complex dimension $n$. The simplest case is a single polynomial $g$ whose derivative vanishes at no point of $V$. Then $n = N - 1$, and $V$ is a *nonsingular affine hypersurface*.

For $p \in \mathbb{C}^N$ let $L_p(z) = |z - p|^2$. By @cor:mrse-proper $L_p$ is a proper Morse function on $V$ for almost every $p$.

## The index is at most half the dimension

::: proposition prop:mrse-half-index (The index of the squared distance) {lean="none: Mathlib has no Morse functions"}
Let $V$ be a nonsingular affine variety of dimension $n$. Then each nondegenerate critical point of $L_p$ on $V$ has an index $\lambda \leq n$.
:::

::: proof
Let $z_0$ be the critical point. A translation and a unitary map of $\mathbb{C}^N$ keep distances, and they keep complex subspaces. So let $z_0 = \mathbf{0}$ and $T_{z_0}V = \mathbb{C}^n \times \{ \mathbf{0} \}$. By the implicit function theorem $V$ is near $\mathbf{0}$ the graph $\{ (w, g(w)) \}$ of a smooth map $g$ from a neighbourhood of $\mathbf{0}$ in $\mathbb{C}^n$ to $\mathbb{C}^{N-n}$, with $g(\mathbf{0}) = \mathbf{0}$ and $dg_{\mathbf{0}} = 0$.

The tangent spaces of $V$ are complex, so $dg_w$ is complex linear for each $w$. Hence the second derivative $B(v, v') = D^2g_{\mathbf{0}}(v, v')$ is complex linear in $v'$. It is symmetric, so it is complex linear in $v$ too, and
$$ B(iv, iv) = -B(v, v) . $$ {#eq:mrse-minus}
The derivative of $L_p$ at $\mathbf{0}$ in the direction $v \in \mathbb{C}^n$ is $-2\operatorname{Re}\langle v, p \rangle$, and it is $0$. So $p = (\mathbf{0}, p'')$, and on the graph
$$ L_p = |w|^2 + |p''|^2 - 2\operatorname{Re}\langle g(w), p'' \rangle + |g(w)|^2 . $$
The last term vanishes to the fourth order. So the Hessian of $L_p$ on $V$ is
$$ H(v, v) = 2|v|^2 - 2 \operatorname{Re}\langle B(v, v), p'' \rangle , \qquad H(v, v) + H(iv, iv) = 4|v|^2 . $$ {#eq:mrse-half}
Let $E \subseteq \mathbb{C}^n$ be a real subspace on which $H$ is negative definite. If $v \in E$ and $iv \in E$, then the sum in @eq:mrse-half is at most $0$, so $v = \mathbf{0}$. Hence $E \cap iE = \{ \mathbf{0} \}$. So $2\dim_{\mathbb{R}} E \leq 2n$.
:::

So a direction in which $V$ bends towards $p$ so strongly that the distance becomes smaller has a partner, in which $V$ bends away from $p$. For $n = 1$ this is known from surfaces: a complex curve in $\mathbb{C}^2$ is a minimal surface, and its two principal curvatures for each normal vector are opposite. @fig:mrse-affine shows a curve with a minimum and one saddle.

::: figure fig:mrse-affine {fig=g9-mrse-affine width=0.95}
The curve $z_1z_2 = 1$ in $\mathbb{C}^2$ with $z_1 = e^{s + i\theta}$, a cylinder with the coordinates $\theta$ and $s$. (a) Level curves of $L_p$ for $p = (0.8, 0.3)$, with a minimum and a saddle point. The sides $\theta = -\pi$ and $\theta = \pi$ belong together. (b) The values of $L_p$ along the two lines $\theta = 0$ and $\theta = \pi$.
:::

## Finitely many critical points

For $n \geq 1$ the variety $V$ is not compact, so a Morse function on it could have infinitely many critical points. Here this cannot happen, since all equations are polynomials.

::: lemma lem:mrse-finite (Nondegenerate zeros of polynomials) {lean="none: Mathlib has no bound for the number of nondegenerate zeros of a square system of polynomials"}
Let $F \colon \mathbb{R}^m \to \mathbb{R}^m$ be a map whose components are polynomials. Then there are only finitely many points $x$ with $F(x) = \mathbf{0}$ at which $dF_x$ is invertible.
:::

::: proof
*A relation for each coordinate.* Fix $i$, and let $e \geq 1$ be larger than the degrees of $F_1, \dots, F_m$. The monomials of degree at most $d$ in $m + 1$ variables $s_1, \dots, s_m, T$ are $\binom{d+m+1}{m+1}$ in number. If we put $s = F(x)$ and $T = x_i$ in them, we get polynomials in $x_1, \dots, x_m$ of degree at most $de$. These form a space of dimension $\binom{de+m}{m}$. For large $d$ the first number is larger, since it grows like $d^{m+1}$ and the second like $d^m$. So there is a polynomial $P_i(s, T) \neq 0$ with $P_i(F(x), x_i) = 0$ for all $x$. Let $k_i$ be its degree in $T$, and let $a_i(s) \neq 0$ be the coefficient of $T^{k_i}$.

*Count.* For $s \in \mathbb{R}^m$ with $a_i(s) \neq 0$ for all $i$, and for each solution $x$ of $F(x) = s$, the coordinate $x_i$ is one of the at most $k_i$ zeros of $P_i(s, T)$. This holds for every $i$. So there are at most $C = k_1 \cdots k_m$ solutions.

Suppose that $F$ has $C + 1$ zeros with invertible derivative. By the inverse function theorem they have disjoint neighbourhoods that $F$ maps onto neighbourhoods of $\mathbf{0}$. So for each $s$ near $\mathbf{0}$ there are at least $C + 1$ solutions of $F(x) = s$. But there is an $s$ near $\mathbf{0}$ with $a_1(s) \cdots a_m(s) \neq 0$, since a nonzero polynomial does not vanish on an open set. This is a contradiction.
:::

::: proposition prop:mrse-finite (Finitely many critical points) {lean="none: Mathlib has no Morse functions"}
If $L_p$ is a Morse function on the nonsingular affine variety $V$, then it has only finitely many critical points.
:::

::: proof
There are finitely many ways to choose $N - n$ of the polynomials that define $V$. So it is enough to show the claim for the critical points $z$ at which a fixed choice, say $g_1, \dots, g_m$ with $m = N - n$, describes $V$ near $z$. For a polynomial $g$ let $\overline{\nabla g}$ be the vector of the conjugate derivatives $\overline{\partial g/\partial z_k}$. So $dg_z(v) = \langle v, \overline{\nabla g}(z) \rangle$, with the inner product $\langle v, u \rangle = \sum v_k \bar{u}_k$. Consider the equations
$$ z - p - \sum_{j=1}^{m} \mu_j \overline{\nabla g_j}(z) = \mathbf{0} , \qquad g_1(z) = \dots = g_m(z) = 0 $$ {#eq:mrse-lagrange}
for $z \in \mathbb{C}^N$ and $\mu \in \mathbb{C}^m$. The real and imaginary parts are $2N + 2m$ polynomials in $2N + 2m$ real variables.

The point $z \in V$ is critical exactly if $z - p$ is orthogonal to $T_zV$, and this means that $z - p$ is a combination of the vectors $\overline{\nabla g_j}(z)$. So $z$ belongs to exactly one solution $(z, \mu)$ of @eq:mrse-lagrange. We show that the derivative of the system is invertible there. Then @lem:mrse-finite ends the proof.

Let $(v, \nu)$ be in the kernel of the derivative. The last equations give $dg_j(v) = 0$, so $v \in T_zV$. Take the real part of the inner product of a vector $u \in T_zV$ with the first equation. The terms with $\nu_j$ vanish, since $dg_j(u) = 0$, and we get
$$ \operatorname{Re}\Bigl( \langle u, v \rangle - \sum_j \bar{\mu}_j \, D^2g_j(u, v) \Bigr) = 0 \qquad \text{for all } u \in T_zV . $$
The left side is half of the Hessian of $L_p$ on $V$. To see this, let $\gamma$ be a curve in $V$ with $\gamma(0) = z$ and $\gamma'(0) = v$. Then $(L_p \circ \gamma)''(0) = 2|v|^2 + 2\operatorname{Re}\langle \gamma''(0), z - p \rangle$. Here $\langle \gamma''(0), z - p \rangle = \sum_j \bar\mu_j \, dg_j(\gamma''(0))$, and $dg_j(\gamma''(0)) = -D^2g_j(v, v)$, since $g_j \circ \gamma = 0$. The Hessian is nondegenerate, so $v = \mathbf{0}$. Then $\sum \nu_j \overline{\nabla g_j}(z) = \mathbf{0}$, and $\nu = \mathbf{0}$ since the derivatives are independent.
:::

## The theorem

::: theorem thm:mrse-affine-varieties (Andreotti-Frankel theorem) {lean="none: Mathlib has no Morse functions"}
Let $V \subseteq \mathbb{C}^N$ be a nonsingular affine variety of complex dimension $n$. Then $V$ is homotopy equivalent to a finite CW complex of dimension at most $n$. In particular $H_k(V; \mathbb{Z}) = 0$ for $k > n$, and $H_n(V; \mathbb{Z})$ is a free abelian group of finite rank.
:::

This is the **Andreotti-Frankel theorem**.

::: proof
Choose $p$ such that $L_p$ is a proper Morse function on $V$. By @prop:mrse-finite it has finitely many critical points, and by @prop:mrse-half-index their indices are at most $n$. So @thm:mrse-cw gives the complex $K$. Its cellular chain groups vanish above $n$, and $H_n(K)$ is the kernel of $\partial_n$ in a free abelian group of finite rank.
:::

Let $W$ be a nonempty closed complex submanifold of $\mathbb{C}P^N$ that is given by homogeneous polynomials, and let $n$ be its complex dimension. It is orientable, so its homology in the top degree $2n$ is not $0$. But the part of $W$ outside a hyperplane $P$ is an affine variety. The theorem then compares $W$ with $W \cap P$, and this is the hyperplane section theorem of Lefschetz (@exr:mrse-lefschetz).

::: example ex:mrse-cubic (A cubic curve)
Let $V$ be the curve $w^2 = z^3 - z$ in $\mathbb{C}^2$. The derivative of $g = w^2 - z^3 + z$ is $(1 - 3z^2, 2w)$. It vanishes only for $w = 0$ and $z^2 = \frac13$, and these points are not on $V$. So $V$ is a surface in $\mathbb{R}^4$, with $n = 1$.

By @thm:mrse-affine-varieties $V$ is homotopy equivalent to a graph. To see which one, use the coordinate $z$. Over each $z$ there are two points of $V$, except over $0$ and $\pm 1$, where there is one. The plane retracts to the segment $[-1, 1]$, and the points of $V$ can follow the motion. The part of $V$ over the segment has $3$ vertices and $4$ edges: two circles that meet in the point over $0$. So $\chi(V) = -1$, $b_0 = 1$ and $b_1 = 2$.

The number of critical points of $L_p$ depends on $p$. Newton's method for @eq:mrse-lagrange finds one point of index $0$ and two of index $1$ for $p = (0.2 + 0.1i, 0.3 + 0.4i)$. For $p = (0.3 + 0.2i, 0.4 + 0.1i)$ it finds two of index $0$ and three of index $1$. In both cases $c_0 - c_1 = -1$, as @eq:mrse-euler demands. The first function is perfect, and the second is not.
:::

::: pitfall pit:mrse-closed (Open subsets)
The theorem needs a closed subset of $\mathbb{C}^N$ given by polynomials. The open set $\mathbb{C}^2 \setminus \{ \mathbf{0} \}$ is a complex manifold of dimension $2$ with $H_3 \cong \mathbb{Z}$. So it is not isomorphic to a nonsingular affine variety. The squared distance to a point is not proper on it.
:::

::: check chk:mrse-affine
1. The hyperboloid $V = \{ z_1^2 + z_2^2 + z_3^2 = 1 \} \subset \mathbb{C}^3$ is homotopy equivalent to $S^2$. Check this against @thm:mrse-affine-varieties. Which critical points does $|z|^2$ have on $V$?
2. Why is no closed manifold of positive dimension a nonsingular affine variety?
3. Where does the proof of @prop:mrse-half-index use that $dg_w$ is complex linear for all $w$, and not only for $w = \mathbf{0}$?
:::
