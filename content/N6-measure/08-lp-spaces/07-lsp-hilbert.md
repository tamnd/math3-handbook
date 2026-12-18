---
title: $L^2$ and the projection theorem
---

Which constant $c$ is closest to $f(x) = x$ in $L^2[0, 1]$? We have $\lVert x - c \rVert_2^2 = \int_0^1 (x - c)^2 \, dx = \frac13 - c + c^2$, which is least at $c = \frac12$, the mean of $f$. The error $x - \frac12$ has $\int_0^1 (x - \frac12) \cdot 1 \, dx = 0$: it is orthogonal to the constants, as for the foot of a perpendicular in the plane. This section explains the geometry.

## The inner product of $L^2$

For $f, g \in L^2(\mu)$, the bound $|f g| \le \frac12 (f^2 + g^2)$ shows that $f g$ is integrable. Put
$$ \langle f, g \rangle = \int f g \, d\mu . $$
This is an inner product on $L^2(\mu)$ (@def:inner-product): it is symmetric and linear, and $\langle f, f \rangle = \lVert f \rVert_2^2$ is $0$ only for the zero of $L^2$. Its Cauchy-Schwarz inequality $|\langle f, g \rangle| \le \lVert f \rVert_2 \lVert g \rVert_2$ is Hölder's inequality for $p = 2$.

A **Hilbert space** is an inner product space (@def:inner-product-space) that is complete for the distance $\lVert x - y \rVert = \langle x - y, x - y \rangle^{1/2}$. By @thm:lsp-riesz-fischer, $L^2(\mu)$ is a Hilbert space. So are $\ell^2$, from counting measure on $\mathbb{N}$, and $\mathbb{R}^n$ with the dot product.

Expanding $\langle x \pm y, x \pm y \rangle$ gives the parallelogram law
$$ \lVert x + y \rVert^2 + \lVert x - y \rVert^2 = 2 \lVert x \rVert^2 + 2 \lVert y \rVert^2 . $$ {#eq:lsp-parallelogram}
For $p \ne 2$ the norm $\lVert \cdot \rVert_p$ fails it as soon as there are two disjoint sets of finite positive measure. For $f = \mathbf{1}_{[0, 1]}$ and $g = \mathbf{1}_{[1, 2]}$ in $L^1(\mathbb{R})$, the left side is $2^2 + 2^2 = 8$ and the right side is $2 + 2 = 4$. So the norm of $L^1$ comes from no inner product.

## The nearest point

A set $C$ is convex when it contains the segment between any two of its points. @fig:lsp-projection shows a point $x$ and its nearest point in a closed convex set of the plane.

::: figure fig:lsp-projection {fig=n6-lsp-projection width=0.6}
A closed convex set $C$ of the plane, a point $x$ outside it, and the nearest point $y_0$ of $C$ to $x$. For every $y \in C$, the angle at $y_0$ between $x - y_0$ and $y - y_0$ is at least a right angle. The dashed arc is the circle about $x$ through $y_0$, and $C$ lies outside it.
:::

::: theorem thm:lsp-projection (Projection theorem)
Let $H$ be a Hilbert space, $C \subseteq H$ a nonempty closed convex set and $x \in H$.

1. There is exactly one $y_0 \in C$ with $\lVert x - y_0 \rVert = \inf_{y \in C} \lVert x - y \rVert$.
2. It is the one point of $C$ with $\langle x - y_0, y - y_0 \rangle \le 0$ for all $y \in C$.
3. If $C$ is a closed subspace $M$, then $y_0$ is the one point of $M$ with $x - y_0 \in M^{\perp}$, where $M^\perp = \{ z \in H : \langle z, u \rangle = 0 \text{ for all } u \in M \}$.
:::

::: proof
1. Let $d$ be the infimum, and choose $y_n \in C$ with $\lVert x - y_n \rVert^2 < d^2 + \frac1n$. Apply @eq:lsp-parallelogram to $x - y_n$ and $x - y_m$. The midpoint $\frac12 (y_n + y_m)$ lies in $C$, so $\lVert x - \frac12 (y_n + y_m) \rVert \ge d$, and
$$ \lVert y_n - y_m \rVert^2 = 2 \lVert x - y_n \rVert^2 + 2 \lVert x - y_m \rVert^2 - 4 \big\lVert x - \tfrac12 (y_n + y_m) \big\rVert^2 < \tfrac2n + \tfrac2m . $$
So $(y_n)$ is a Cauchy sequence. It converges, since $H$ is complete, to some $y_0 \in C$, since $C$ is closed, and $\lVert x - y_0 \rVert = d$. If $y_0'$ is another nearest point, the same identity with $y_0$ and $y_0'$ in place of $y_n$ and $y_m$ gives $\lVert y_0 - y_0' \rVert^2 \le 0$.
2. Let $y \in C$ and $0 < t \le 1$. The point $y_0 + t (y - y_0)$ lies in $C$, so its distance to $x$ is at least $d$:
$$ \lVert x - y_0 \rVert^2 - 2t \langle x - y_0, y - y_0 \rangle + t^2 \lVert y - y_0 \rVert^2 \ge \lVert x - y_0 \rVert^2 . $$
Divide by $t$ and let $t \to 0$. Conversely, if $z \in C$ has $\langle x - z, y - z \rangle \le 0$ for all $y \in C$, then $\lVert x - y \rVert^2 = \lVert x - z \rVert^2 - 2 \langle x - z, y - z \rangle + \lVert y - z \rVert^2 \ge \lVert x - z \rVert^2$, so $z$ is the nearest point.
3. For $C = M$, the points $y = y_0 \pm u$ with $u \in M$ lie in $M$, and part 2 gives $\langle x - y_0, u \rangle = 0$.
:::

In part 3, $y_0$ is the orthogonal projection of $x$ on $M$, and $x = y_0 + (x - y_0)$ writes $x$ as a vector of $M$ plus a vector of $M^\perp$. In the first example, $M$ is the line of the constants and $y_0 = \frac12$.

## Linear functionals on $L^2$

Fix $g \in L^2$. Then $\Lambda f = \langle f, g \rangle$ is linear in $f$, and $|\Lambda f| \le \lVert g \rVert_2 \lVert f \rVert_2$. For example, $\Lambda f = \int_0^{1/2} f$ on $L^2[0, 1]$ comes from $g = \mathbf{1}_{[0, 1/2]}$. Every bounded linear functional arises in this way.

::: proposition prop:lsp-l2-functional (Riesz representation on $L^2$)
Let $H$ be a Hilbert space, and let $\Lambda : H \to \mathbb{R}$ be linear with $|\Lambda x| \le A \lVert x \rVert$ for all $x$. Then there is exactly one $g \in H$ with $\Lambda x = \langle x, g \rangle$ for all $x \in H$. For $H = L^2(\mu)$ this says $\Lambda f = \int f g \, d\mu$.
:::

::: proof
If $\Lambda = 0$, take $g = 0$. Otherwise the kernel $M = \{\Lambda = 0\}$ is a closed subspace, since $\Lambda$ is continuous, and $M \ne H$. Take $x_1 \notin M$, and let $y_0$ be its projection on $M$ (@thm:lsp-projection). Then $z = x_1 - y_0$ is orthogonal to $M$, and $z \notin M$, so $\Lambda z \ne 0$. For every $x$, the vector $x - \frac{\Lambda x}{\Lambda z} z$ lies in $M$, so it is orthogonal to $z$:
$$ \langle x, z \rangle = \frac{\Lambda x}{\Lambda z} \lVert z \rVert^2 , \qquad \text{that is,} \qquad \Lambda x = \Big\langle x, \frac{\Lambda z}{\lVert z \rVert^2} z \Big\rangle . $$
If $g$ and $g'$ both work, then $\langle x, g - g' \rangle = 0$ for all $x$. Take $x = g - g'$.
:::

This is the **Riesz representation of a functional on $L^2$**. Chapter 9 uses it to build densities of measures.

::: check chk:lsp-hilbert
1. Find the constant closest to $x^2$ in $L^2[0, 1]$, and the distance.
2. Check that @eq:lsp-parallelogram fails for $x = (1, 0)$ and $y = (0, 1)$ with the norm $\lVert \cdot \rVert_\infty$ of $\mathbb{R}^2$.
3. Which $g$ represents $\Lambda f = \int_0^1 x f(x) \, dx$ on $L^2[0, 1]$? Find the best $A$ for this $\Lambda$.
:::
