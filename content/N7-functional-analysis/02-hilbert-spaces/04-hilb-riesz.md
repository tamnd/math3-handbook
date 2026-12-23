---
title: The Riesz-Fréchet theorem
---

Start in the plane. The linear function $f(x) = 3 x_1 + 4 x_2$ is the inner product $\langle y, x \rangle$ with $y = (3, 4)$. By Cauchy-Schwarz, $|f(x)| \le 5 \lVert x \rVert$, and $x = y / 5$ gives $f(x) = 5$. So the norm of $f$ as a bounded linear map (@sec:nsp-operators) is $\lVert y \rVert = 5$. The left panel of @fig:hilb-riesz-vector shows the kernel of $f$, a line orthogonal to $y$, and the level lines $f = 5$ and $f = 10$. Each linear functional on $\mathbb{K}^n$ has such a vector $y$. This section shows that each bounded linear functional on a Hilbert space has one too.

::: figure fig:hilb-riesz-vector {fig=n7-hilb-riesz-vector width=0.95}
Left: the functional $f(x) = 3 x_1 + 4 x_2$ on $\mathbb{R}^2$, with its vector $y = (3, 4)$, its kernel and its level lines $f = 5$ and $f = 10$, all orthogonal to $y$. Right: the vectors $G_a$ of the point evaluations $f \mapsto f(a)$ on $H_0^1$ for $a = \frac14, \frac12, \frac34$. Each $G_a$ is a tent with its top $a (1 - a)$ at $x = a$.
:::

## The theorem

A linear functional on a normed space $X$ over $\mathbb{K}$ is a linear map $f : X \to \mathbb{K}$ (@def:dual-functional). It is bounded if $|f(x)| \le A \lVert x \rVert$ for some $A$ and all $x$. The least such $A$ is its norm $\lVert f \rVert$. For each $y \in H$ the functional $x \mapsto \langle y, x \rangle$ is linear, since the inner product is linear in the second slot. It is bounded, with norm at most $\lVert y \rVert$, by Cauchy-Schwarz.

::: theorem thm:hilb-riesz-frechet (Riesz-Fréchet theorem)
Let $H$ be a Hilbert space over $\mathbb{K}$, and let $f : H \to \mathbb{K}$ be a bounded linear functional. Then there is exactly one $y \in H$ with
$$ f(x) = \langle y, x \rangle \qquad \text{for all } x \in H , $$
and $\lVert f \rVert = \lVert y \rVert$.
:::

::: proof
For $\mathbb{K} = \mathbb{R}$ the existence and the uniqueness are @prop:lsp-l2-functional. Its proof needs one change for $\mathbb{K} = \mathbb{C}$. If $f = 0$, take $y = 0$. Otherwise the kernel $M$ of $f$ is a closed subspace, since $f$ is continuous, and $M \ne H$. By @thm:hilb-decomposition there is a vector $z \ne 0$ in $M^\perp$. For each $x$, the vector $f(x) z - f(z) x$ lies in $M$, since $f$ maps it to $0$. So it is orthogonal to $z$:
$$ 0 = \langle z, f(x) z - f(z) x \rangle = f(x) \lVert z \rVert^2 - f(z) \langle z, x \rangle . $$
Put $y = \overline{f(z)} \, z / \lVert z \rVert^2$. The inner product is conjugate linear in the first slot, so $\langle y, x \rangle = f(z) \langle z, x \rangle / \lVert z \rVert^2 = f(x)$. If $y$ and $y'$ both represent $f$, then $\langle y - y', x \rangle = 0$ for all $x$, and $x = y - y'$ gives $y = y'$.

For the norm, Cauchy-Schwarz gives $|f(x)| \le \lVert y \rVert \lVert x \rVert$, so $\lVert f \rVert \le \lVert y \rVert$. And $f(y) = \langle y, y \rangle = \lVert y \rVert^2$, so $\lVert f \rVert \ge \lVert y \rVert$ when $y \ne 0$.
:::

::: lean thm:hilb-riesz-frechet
:::

This is the **Riesz-Fréchet theorem**. We call $y$ the vector of $f$. In the plane, the kernel of $3 x_1 + 4 x_2$ is the line spanned by $(4, -3)$, the vector $z = (3, 4)$ is orthogonal to it, and $f(z) = 25 = \lVert z \rVert^2$, so $y = z$.

The vector $y$ in the theorem sits in the first slot, where the inner product is conjugate linear. On $\mathbb{C}^2$, the functional $f(z) = i z_1 + z_2$ has the vector $y = (-i, 1)$, since $\langle y, z \rangle = \overline{-i} \, z_1 + z_2 = i z_1 + z_2$.

::: corollary cor:hilb-dual (The functionals of a Hilbert space)
Let $H$ be a Hilbert space, and let $J$ map $y \in H$ to the functional $J y = \langle y, \cdot \rangle$. Then $J$ is a bijection from $H$ onto the bounded linear functionals on $H$. It is conjugate linear, $J(a y + b y') = \overline a \, J y + \overline b \, J y'$, and $\lVert J y \rVert = \lVert y \rVert$ for all $y$.
:::

::: proof
$J$ is onto and one to one by the theorem, and it keeps norms by the theorem. Conjugate linearity is the conjugate linearity of the inner product in the first slot.
:::

::: lean cor:hilb-dual
:::

Chapter 3 calls this space of functionals the dual of $H$. So the dual of a Hilbert space is a copy of the space, with conjugated scalars when $\mathbb{K} = \mathbb{C}$.

## Extension of functionals

A functional on a closed subspace has an extension to the whole space with the same norm, and only one.

::: proposition prop:hilb-extension (Extension with the same norm)
Let $M$ be a closed subspace of a Hilbert space $H$, and let $g$ be a bounded linear functional on $M$. Then exactly one bounded linear functional $F$ on $H$ has $F = g$ on $M$ and $\lVert F \rVert = \lVert g \rVert$. It is $F = g \circ P_M$.
:::

::: proof
$M$ is closed in a complete space, so it is a Hilbert space. Let $y \in M$ be the vector of $g$ in $M$. Then $F(x) = \langle y, x \rangle$ agrees with $g$ on $M$, and $\lVert F \rVert = \lVert y \rVert = \lVert g \rVert$. Since $y \in M$, we have $\langle y, x \rangle = \langle y, P_M x \rangle$, so $F = g \circ P_M$. Let $F'$ be another extension with the same norm, and $w$ its vector in $H$. Then $\langle w - y, m \rangle = 0$ for all $m \in M$, so $w - y \in M^\perp$. By @thm:hilb-decomposition, $\lVert w \rVert^2 = \lVert y \rVert^2 + \lVert w - y \rVert^2$. Since $\lVert w \rVert = \lVert y \rVert$, we get $w = y$.
:::

::: lean prop:hilb-extension
:::

For example, let $M$ be the line spanned by $(1, 1)$ in $\mathbb{R}^2$, and $g(t, t) = t$. The vector of $g$ in $M$ is $y = (\frac12, \frac12)$, since $\langle y, (t, t) \rangle = t$. So $\lVert g \rVert = \frac{1}{\sqrt 2}$, and the extension is $F(x) = \frac12 (x_1 + x_2)$. The extension $x \mapsto x_1$ also agrees with $g$ on $M$, but its norm is $1$.

## Point values in $H_0^1$

By @prop:hilb-h01, the functional $\delta_a(f) = f(a)$ on $H_0^1$ is bounded, with $\lVert \delta_a \rVert \le \sqrt{a (1 - a)}$. So it has a vector $G_a \in H_0^1$. We find it, and with it the norm of $\delta_a$.

::: example ex:hilb-green (The vector of a point value)
Fix $a \in (0, 1)$ and let $G_a(x) = \min(x, a) - a x$. This tent is $(1 - a) x$ on $[0, a]$ and $a (1 - x)$ on $[a, 1]$, so $G_a \in H_0^1$ and $G_a' = 1 - a$ on $(0, a)$ and $G_a' = -a$ on $(a, 1)$. For $f \in H_0^1$,
$$ \langle G_a, f \rangle = (1 - a) \int_0^a f' - a \int_a^1 f' = (1 - a) f(a) + a f(a) = f(a) . $$
So $G_a$ is the vector of $\delta_a$, and $\lVert \delta_a \rVert = \lVert G_a \rVert$. Since $\lVert G_a \rVert^2 = \langle G_a, G_a \rangle = G_a(a) = a (1 - a)$, the bound of @prop:hilb-h01 is an equality for $f = G_a$. For $a = \frac12$, $\lVert \delta_{1/2} \rVert = \frac12$.
:::

The same idea turns an integral into a vector. Let $\ell(v) = \int_0^1 v$ on $H_0^1$. By @prop:hilb-h01 and Cauchy-Schwarz in $L^2$, $|\ell(v)| \le \lVert v \rVert_{L^2} \le \frac{1}{\sqrt 6} \lVert v \rVert$, so $\ell$ is bounded. Let $u(x) = \frac12 x (1 - x)$. Then $u' = \frac12 - x$, and an integration by parts gives
$$ \langle u, v \rangle = \int_0^1 \Big( \frac12 - x \Big) v'(x) \, dx = \Big[ \Big( \frac12 - x \Big) v(x) \Big]_0^1 + \int_0^1 v = \ell(v) . $$
So $u$ is the vector of $\ell$, and $\lVert \ell \rVert = \lVert u \rVert = \big( \int_0^1 (\frac12 - x)^2 \, dx \big)^{1/2} = \frac{1}{\sqrt{12}} \approx 0.289$. The function $u$ solves $-u'' = 1$ with $u(0) = u(1) = 0$.

This is no accident. Let $f$ be a real function in $L^2[0, 1]$, let $\ell_f(v) = \int_0^1 f v$, and let $u$ be the vector of $\ell_f$. Since $H_0^1$ is a real Hilbert space, its inner product is symmetric, and @ex:hilb-green gives
$$ u(x) = \langle G_x, u \rangle = \langle u, G_x \rangle = \ell_f(G_x) = \int_0^1 \big( \min(x, t) - x t \big) f(t) \, dt . $$
The right side is $K f$, where $K$ is the operator of the string of @sec:bsp-examples, with the kernel $\min(x, t) - x t$. For $f = 1$ it gives $u = \frac12 x (1 - x)$ again. @sec:hilb-lax-milgram uses this idea for the equation $-u'' + u = f$.

## Completeness is needed

The theorem fails in an inner product space that is not complete. On $c_{00}$ with the inner product of $\ell^2$, the functional $f(x) = \sum_k 2^{-k} x_k$ is bounded, since $|f(x)| \le \frac{1}{\sqrt 3} \lVert x \rVert$ by Cauchy-Schwarz. A vector $y$ of $f$ needs $y_k = \overline{f(e_k)} = 2^{-k}$ for all $k$, and this $y$ is not in $c_{00}$.

::: check chk:hilb-riesz
1. Find the vector $y$ and the norm of $f(x) = 2 x_1 - x_2 + 2 x_3$ on $\mathbb{R}^3$.
2. Find the vector of $f(z) = z_1 + (1 + i) z_2$ on $\mathbb{C}^2$, and $\lVert f \rVert$.
3. Find $\lVert \delta_{1/3} \rVert$ on $H_0^1$, and the function $f \in H_0^1$ with $\lVert f \rVert = 1$ and the largest value $f(\frac13)$.
:::
