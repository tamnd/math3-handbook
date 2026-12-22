---
title: The Neumann eigenvalues
---

## A free boundary

Let the edge of the membrane move freely, or insulate the walls of a heated room. Then the boundary condition is $\partial_\nu u = 0$. In the weak form it does not appear, as in @def:ewk-neumann: we only take more test functions. Let $U$ be a connected Lipschitz domain. A number $\mu$ is a **Neumann eigenvalue** of $-\Delta$ in $U$ if there is a function $u \ne 0$ in $H^1(U)$ with
$$ \int_U \nabla u \cdot \nabla v \, dx = \mu \int_U u v \, dx \qquad \text{for all } v \in H^1(U) . $$ {#eq:eei-neumann-weak}
The constant functions satisfy this with $\mu = 0$.

::: proposition prop:eei-neumann (Neumann eigenvalues)
Let $U$ be a connected Lipschitz domain.

1. The Neumann eigenvalues form a sequence $0 = \mu_1 < \mu_2 \le \mu_3 \le \cdots$ with $\mu_k \to \infty$, in which each one stands as many times as the finite dimension of its eigenspace. There are eigenfunctions $\psi_k$ for $\mu_k$ that form a complete orthonormal system of $L^2(U)$, and
$$ \mu_k = \min_{\dim E = k} \ \max_{u \in E, \, u \ne 0} \frac{\lVert \nabla u \rVert^2}{\lVert u \rVert^2} , $$ {#eq:eei-neumann-minmax}
where $E$ runs over the subspaces of $H^1(U)$ of dimension $k$.
2. $\mu_k \le \lambda_k$ for all $k$, where $\lambda_k$ are the Dirichlet eigenvalues.
3. For all $u \in H^1(U)$ with the mean $u_U$
$$ \lVert u - u_U \rVert \le \frac{1}{\sqrt{\mu_2}} \, \lVert \nabla u \rVert , $$ {#eq:eei-best-constant}
and no smaller constant is possible.
:::

The proof is @exr:eei-neumann-proof. It repeats @thm:eei-spectrum for the form $\int \nabla u \cdot \nabla v + \int uv$. The domain must be a Lipschitz domain, because we need the compact embedding of $H^1(U)$ in $L^2(U)$, and a domain with many small rooms can lose it.

So the best constant in the Poincaré-Wirtinger inequality (@thm:esm-poincare-wirtinger) for $p = 2$ is $\mu_2^{-1/2}$. For $U = (0, \pi)$ we have $\mu_2 = 1$ with the eigenfunction $\cos x$, as @ex:esm-wirtinger found.

The number $\mu_2$ has a meaning in a heated room. The temperature $v$ satisfies $v_t = \Delta v$ with insulated walls. For the start value $\sum_k c_k \psi_k$ it is
$$ v(x, t) = \sum_k c_k \, e^{-\mu_k t} \, \psi_k(x) . $$
The first term is the mean temperature, which does not change. The norm of the rest is at most $e^{-\mu_2 t}$ times its norm at $t = 0$. In two rooms with a narrow corridor of the width $w$, @ex:esm-dumbbell shows $\mu_2 < 2w$. The heat goes from room to room as slowly as we like.

## Larger rooms can be faster

For Dirichlet eigenvalues a smaller domain has higher tones. Many readers expect the same here.

::: example ex:eei-rectangles (A rectangle in a square)
The rectangle $(0, l) \times (0, h)$ has the eigenfunctions $\cos \frac{j \pi x}{l} \cos \frac{k \pi y}{h}$ with the Neumann eigenvalues
$$ \pi^2 \Big( \frac{j^2}{l^2} + \frac{k^2}{h^2} \Big) , \qquad j, k = 0, 1, 2, \dots $$ {#eq:eei-rectangle}
(@exr:eei-neumann-rectangle). So $\mu_2 = \pi^2 / \max(l, h)^2$: only the longer side counts. The unit square has $\mu_2 = \pi^2 = 9.870$. A rectangle with the sides $1.3$ and $0.1$, turned by $45$ degrees, fits into this square, because $\frac{1.3 + 0.1}{\sqrt2} = 0.990 < 1$. It has $\mu_2 = \frac{\pi^2}{1.69} = 5.840$. The smaller set has the *lower* eigenvalue (@fig:eei-neumann).
:::

::: figure fig:eei-neumann {fig=n11-eei-neumann width=0.95}
(a) The unit square contains a turned rectangle with the sides $1.3$ and $0.1$. The lines are level lines of the second Neumann eigenfunction of the rectangle. (b) The first five eigenvalues of the two sets, with dots for the square and rings for the rectangle. In place $2$ the larger set has the larger value, $9.870$ against $5.840$.
:::

::: pitfall pit:eei-neumann-monotone (Extension by zero)
The proof of domain monotonicity extends a trial function by $0$. A function of $H^1(\tilde U)$ that is not $0$ on the boundary has a jump after this step, and it is no longer in $H^1(U)$. So the proof of part 3 of @cor:eei-monotone fails for @eq:eei-neumann-minmax, and by @ex:eei-rectangles its claim is false.
:::

::: check chk:eei-neumann
1. Why is $\mu_2 > 0$ for a connected domain? What is $\mu_2$ for the union of two disjoint discs?
2. Show that an eigenfunction $\psi_k$ with $k \ge 2$ has the mean $0$.
3. The square $(0, a)^2$ with $a < 1$ lies in the unit square. Compare $\mu_2$. Is this a contradiction to @ex:eei-rectangles?
4. Show part 2 of @prop:eei-neumann from the two min-max formulas.
:::
