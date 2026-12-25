---
title: Adjoints
---

In A2 the adjoint of a linear map between finite-dimensional inner product spaces comes from the Riesz vector of a functional (@thm:cip-adjoint-exists). The same construction works for a bounded operator between Hilbert spaces, with the Riesz-Fréchet theorem (@thm:hilb-riesz-frechet) in place of the Riesz vector. In this section $H_1$ and $H_2$ are complex Hilbert spaces.

## The Hilbert space adjoint

Let $T \in B(H_1, H_2)$ and $y \in H_2$. The functional $x \mapsto \langle y, T x \rangle$ on $H_1$ is linear, and it is bounded, since $|\langle y, T x \rangle| \le \lVert y \rVert \lVert T \rVert \lVert x \rVert$.

::: definition def:sptr-hilbert-adjoint (Hilbert space adjoint)
Let $T \in B(H_1, H_2)$. For each $y \in H_2$, let $T^* y$ be the unique vector of $H_1$ with
$$ \langle T^* y, x \rangle = \langle y, T x \rangle \quad \text{for all } x \in H_1 , $$ {#eq:sptr-adjoint}
which exists by @thm:hilb-riesz-frechet. The map $T^* \colon H_2 \to H_1$ is the **Hilbert space adjoint** of $T$.
:::

::: lean def:sptr-hilbert-adjoint
:::

The conjugate of @eq:sptr-adjoint gives the same rule with the slots swapped, $\langle x, T^* y \rangle = \langle T x, y \rangle$. By the uniqueness of $T^* y$, an operator that satisfies @eq:sptr-adjoint in place of $T^*$ is equal to $T^*$.

::: theorem thm:sptr-adjoint (Properties of the adjoint)
Let $T, T_1, T_2$ be bounded operators for which the sums and products below are defined, and let $c \in \mathbb{C}$.

1. $T^*$ is linear and bounded, and $\lVert T^* \rVert = \lVert T \rVert$.
2. $(T^*)^* = T$.
3. $(T_1 + T_2)^* = T_1^* + T_2^*$, $(c T)^* = \overline{c} \, T^*$, $(T_1 T_2)^* = T_2^* T_1^*$ and $I^* = I$.
4. $\lVert T^* T \rVert = \lVert T \rVert^2$.
5. If $T \in B(H_1, H_2)$ is a bijection with a bounded inverse, then so is $T^*$, and $(T^*)^{-1} = (T^{-1})^*$.
:::

::: proof
The linearity of $T^*$ and the rules of part 3 follow from the uniqueness in @eq:sptr-adjoint, as in A2 (@eq:cip-adjoint-rules). For example, $\langle y, T_1 T_2 x \rangle = \langle T_1^* y, T_2 x \rangle = \langle T_2^* T_1^* y, x \rangle$, so $T_2^* T_1^*$ satisfies the rule that defines $(T_1 T_2)^*$.

For part 1, take $y \in H_2$. By the Cauchy-Schwarz inequality,
$$ \lVert T^* y \rVert^2 = \langle T^* y, T^* y \rangle = \langle y, T T^* y \rangle \le \lVert y \rVert \lVert T \rVert \lVert T^* y \rVert . $$
So $\lVert T^* y \rVert \le \lVert T \rVert \lVert y \rVert$, and $\lVert T^* \rVert \le \lVert T \rVert$. For part 2, the swapped rule $\langle T x, y \rangle = \langle x, T^* y \rangle$ says that $T$ satisfies the rule that defines $(T^*)^*$. Then part 1 applied to $T^*$ gives $\lVert T \rVert = \lVert T^{**} \rVert \le \lVert T^* \rVert$.

For part 4, $\lVert T^* T \rVert \le \lVert T^* \rVert \lVert T \rVert = \lVert T \rVert^2$. Conversely, for each $x \in H_1$,
$$ \lVert T x \rVert^2 = \langle T x, T x \rangle = \langle T^* T x, x \rangle \le \lVert T^* T \rVert \lVert x \rVert^2 , $$
so $\lVert T \rVert^2 \le \lVert T^* T \rVert$. For part 5, part 3 gives $T^* (T^{-1})^* = (T^{-1} T)^* = I$ and $(T^{-1})^* T^* = (T T^{-1})^* = I$.
:::

::: lean thm:sptr-adjoint
:::

Part 4 links the norm with the product and the adjoint. Section 8.6 uses it to find the spectral radius of a normal operator.

## The adjoints of the four operators

The right shift $S$ on $\ell^2$ has the adjoint $S^*$ of Chapter 3, the left shift. For $x, y \in \ell^2$,
$$ \langle y, S x \rangle = \sum_{k \ge 1} \overline{y_{k+1}} \, x_k = \langle S^* y, x \rangle , \qquad S^* y = (y_2, y_3, \ldots) . $$
The multiplication $M$ satisfies $\langle g, M f \rangle = \int_0^1 \overline{g(x)} \, x f(x) \, dx = \langle M g, f \rangle$, since $x$ is real. So $M^* = M$.

::: example ex:sptr-volterra-adjoint (The adjoint of $V$)
Let $f, g \in L^2[0, 1]$. The function $\overline{g(x)} f(y)$ is integrable on the triangle $y < x$, since $\int_0^1 \!\! \int_0^1 |g(x)| |f(y)| \, dy \, dx = \lVert g \rVert_1 \lVert f \rVert_1 \le \lVert g \rVert \lVert f \rVert$. By Fubini's theorem,
$$ \langle g, V f \rangle = \int_0^1 \overline{g(x)} \int_0^x f(y) \, dy \, dx = \int_0^1 \Big( \overline{\int_y^1 g(x) \, dx} \Big) f(y) \, dy . $$
So $(V^* g)(y) = \int_y^1 g(x) \, dx$, the integral of $g$ from $y$ to $1$. In the same way, the kernel $\min(x, y) - x y$ of $K$ is real and symmetric, and $K^* = K$.
:::

The operator $V^* V$ was promised in Chapter 3. For $f(x) = \cos(\pi x/2)$,
$$ V f(x) = \frac{2}{\pi} \sin \frac{\pi x}{2} , \qquad V^* V f(y) = \frac{2}{\pi} \int_y^1 \sin \frac{\pi x}{2} \, dx = \frac{4}{\pi^2} \cos \frac{\pi y}{2} . $$
So $\cos(\pi x/2)$ is an eigenfunction of $V^* V$ with the eigenvalue $4/\pi^2$. By part 4 of @thm:sptr-adjoint, $\lVert V \rVert^2 = \lVert V^* V \rVert \ge 4/\pi^2$. With @ex:bop-volterra-norm, $\lVert V^* V \rVert = 4/\pi^2$ exactly.

## Kernels and ranges

The adjoint turns questions about the range of $T$ into questions about the kernel of $T^*$, which are often easier.

::: proposition prop:sptr-kernel-range (Kernel and range)
Let $T \in B(H_1, H_2)$. Then
$$ \ker T^* = T(H_1)^\perp , \qquad \overline{T(H_1)} = (\ker T^*)^\perp . $$
The same holds with $T$ and $T^*$ exchanged: $\ker T = T^*(H_2)^\perp$ and $\overline{T^*(H_2)} = (\ker T)^\perp$.
:::

::: proof
A vector $y \in H_2$ is in $\ker T^*$ exactly when $\langle T^* y, x \rangle = 0$ for all $x \in H_1$. By @eq:sptr-adjoint this says $\langle y, T x \rangle = 0$ for all $x$, that is, $y \in T(H_1)^\perp$. Take the orthogonal complement of both sides. By @prop:hilb-perp-perp, $(T(H_1)^\perp)^\perp$ is the closure of $T(H_1)$. The last two formulas follow by applying the first two to $T^*$, since $T^{**} = T$.
:::

::: lean prop:sptr-kernel-range
:::

So $T$ has a dense range exactly when $T^*$ is one to one. For the right shift, $\ker S^*$ consists of the sequences $(x_1, 0, 0, \ldots)$, and indeed the range of $S$ is the closed subspace $\{ x : x_1 = 0 \}$, whose complement is spanned by $e_1$. For $V$, $V^* g = 0$ gives $\int_y^1 g = 0$ for all $y$, so $g = 0$. Thus $V$ has a dense range, as @prop:bop-volterra-range found by approximation.

## The Banach space adjoint

A Banach space has no inner product, but it has a dual. The dual map of A2 (@def:dual-map) gives an adjoint for each bounded operator.

::: definition def:sptr-banach-adjoint (Banach space adjoint)
Let $X$ and $Y$ be Banach spaces, and let $T \in B(X, Y)$. The **Banach space adjoint** of $T$ is the map $T' \colon Y^* \to X^*$ with $T' g = g \circ T$, that is, $(T' g)(x) = g(T x)$.
:::

::: lean def:sptr-banach-adjoint
:::

The functional $g \circ T$ is linear and bounded, with $\lVert g \circ T \rVert \le \lVert g \rVert \lVert T \rVert$. So $T'$ is a bounded operator, and $\lVert T' \rVert \le \lVert T \rVert$. In fact $\lVert T' \rVert = \lVert T \rVert$. Let $x \in X$ with $T x \ne 0$. The norming functionals of Section 4.3, in their complex form (@exr:hahn-complex-real), give a $g \in Y^*$ with $\lVert g \rVert = 1$ and $g(T x) = \lVert T x \rVert$. Then $\lVert T x \rVert = |(T' g)(x)| \le \lVert T' \rVert \lVert x \rVert$.

The rules for $T'$ are those of the dual map: $(T_1 + T_2)' = T_1' + T_2'$, $(T_1 T_2)' = T_2' T_1'$, and $(c T)' = c \, T'$ with no conjugate. On a Hilbert space $H$ the two adjoints differ by the map $J y = \langle y, \cdot \rangle$ of @cor:hilb-dual. For $y \in H$ and $x \in H$,
$$ (T' J y)(x) = \langle y, T x \rangle = \langle T^* y, x \rangle = (J T^* y)(x) , $$
so $T' J = J T^*$.

::: example ex:sptr-shift-ell1 (The right shift on $\ell^1$)
Let $S$ be the right shift on $\ell^1$. By @thm:bop-dual-ell1, each $g \in (\ell^1)^*$ is $g(x) = \sum_k b_k x_k$ for one $b \in \ell^\infty$. Then
$$ (S' g)(x) = g(S x) = \sum_{k \ge 1} b_{k+1} x_k . $$
So $S'$ is the left shift on $\ell^\infty$, $(b_1, b_2, \ldots) \mapsto (b_2, b_3, \ldots)$.
:::

::: check chk:sptr-adjoint
1. Find the adjoints of $i S$ and of $S^2$ on $\ell^2$.
2. Compute $V^* 1$ and $V^* V 1$.
3. Let $T \in B(H_1, H_2)$ be one to one. Must $T^*$ have a dense range?
:::
