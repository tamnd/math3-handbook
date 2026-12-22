---
title: Curvature of a connection
---

In $\mathbb{R}^n$ the derivatives along two coordinate directions commute. For a connection they need not. The failure is a tensor, and you can see it by carrying a vector around a small loop.

::: figure fig:lcc-loop {fig=g8-lcc-loop width=1.0}
Transport around small squares on the unit sphere. (a) The square with sides $s = t = 0.4$ in the coordinates $\varphi$ and $\theta$ near $\varphi = 60^\circ$. A vector goes along $\partial_\varphi$ first and then along $\partial_\theta$, and comes back turned. (b) The angle divided by $st$, for smaller and smaller squares. It tends to $\sin 60^\circ = 0.866$, the area of the parallelogram of $\partial_\varphi$ and $\partial_\theta$.
:::

::: definition def:lcc-curvature (Curvature)
Let $\nabla$ be a connection on $E$. The **curvature of a connection** is the map that takes vector fields $X$, $Y$ and a section $s$ to
$$ R(X, Y) s = \nabla_X \nabla_Y s - \nabla_Y \nabla_X s - \nabla_{[X, Y]} s . $$ {#eq:lcc-curvature}
:::

The map $R$ is linear over functions in each argument. For $s$, the terms with derivatives of $f$ in $R(X, Y)(fs)$ add up to $\big( X(Yf) - Y(Xf) - [X, Y]f \big) s = 0$, and the mixed terms $(Xf) \nabla_Y s$ and $(Yf) \nabla_X s$ cancel. For $X$, use $[fX, Y] = f[X, Y] - (Yf) X$. The last term gives $+(Yf) \nabla_X s$, and this cancels the same term from $\nabla_Y(f \nabla_X s)$. So $R$ is a tensor, and it is skew in $X$ and $Y$. It is a $2$-form on $M$ with values in $\operatorname{End} E$. At $p$ the map $R(u, v) \colon E_p \to E_p$ depends only on $u, v \in T_pM$.

In a frame there are $2$-forms $\Omega^i_j$ with $R(X, Y) s_j = \Omega^i_j(X, Y) \, s_i$. The product $\omega \wedge \omega$ is the matrix product with $\wedge$ for the entries.

::: theorem thm:lcc-structure (The structure equation)
In a frame with the matrix $\omega$ of connection forms, the matrix $\Omega$ of curvature forms is
$$ \Omega = d\omega + \omega \wedge \omega , \qquad \Omega^i_j = d\omega^i_j + \omega^i_k \wedge \omega^k_j . $$ {#eq:lcc-structure}
In the frame $s'_j = a^i_j s_i$ it is $\Omega' = a^{-1} \, \Omega \, a$.
:::

::: proof
Differentiate $\nabla_Y s_j = \omega^k_j(Y) \, s_k$ along $X$:
$$ \nabla_X \nabla_Y s_j = \Big( X\big( \omega^i_j(Y) \big) + \omega^i_k(X) \, \omega^k_j(Y) \Big) s_i . $$
Exchange $X$ and $Y$, subtract, and subtract $\nabla_{[X, Y]} s_j = \omega^i_j([X, Y]) \, s_i$. The coefficient of $s_i$ is
$$ X\big( \omega^i_j(Y) \big) - Y\big( \omega^i_j(X) \big) - \omega^i_j([X, Y]) + \omega^i_k(X) \, \omega^k_j(Y) - \omega^i_k(Y) \, \omega^k_j(X) . $$
The first three terms are $d\omega^i_j(X, Y)$ by @eq:dfm-invariant-formula, and the last two are $(\omega^i_k \wedge \omega^k_j)(X, Y)$. The last claim holds because $R(X, Y)$ is a linear map of the fibre, and $\Omega(X, Y)$ is its matrix.
:::

The matrix $\omega$ changes with a term $a^{-1} da$, and the matrix $\Omega$ does not. For a line bundle $\omega \wedge \omega = 0$ and $a$ commutes with $\Omega$. So $\Omega = d\omega$ is one $2$-form on all of $M$.

::: example ex:lcc-sphere-curvature (The sphere)
From @eq:lcc-sphere-forms, $\Omega^2_1 = d(\cos\varphi \, d\theta) = -\sin\varphi \, d\varphi \wedge d\theta$, since the other terms have a factor $\omega^1_1$ or $\omega^2_2$, which is $0$. On the orthonormal pair $e_1, e_2$ this is $-1$. So
$$ R(e_1, e_2) e_1 = -e_2 , \qquad R(e_1, e_2) e_2 = e_1 , \qquad \langle R(e_1, e_2) e_2, e_1 \rangle = 1 . $$ {#eq:lcc-sphere-curvature}
The last number is the Gaussian curvature of the unit sphere. Use this line to check signs in any formula of the book.
:::

::: example ex:lcc-tautological-curvature (The tautological line bundle)
From @eq:lcc-tautological-form, with $z = x + iy$ and $d\bar{z} \wedge dz = 2i \, dx \wedge dy$,
$$ \Omega = d\omega = \frac{d\bar{z} \wedge dz}{(1 + |z|^2)^2} = \frac{2i \, dx \wedge dy}{(1 + |z|^2)^2} , \qquad \int_{\mathbb{C}P^1} \Omega = 2i \int_0^\infty \frac{2\pi \rho \, d\rho}{(1 + \rho^2)^2} = 2\pi i . $$ {#eq:lcc-tautological-integral}
The point outside the chart does not matter for the integral. Section 2.6 shows that each connection on this bundle gives the same number.
:::

The figure suggests that $R$ measures transport around small loops. Let $X$ and $Y$ be coordinate fields. The transport around the square with sides $s$ and $t$, first along $X$ and then along $Y$, is $1 - st \, R(X, Y)$ up to terms of the third order in $(s, t)$ (@exr:lcc-small-square). For a line bundle there is an exact statement. If the disc $D$ lies in the domain of a frame, then transport around its boundary is multiplication by $e^{-\int_{\partial D} \omega} = e^{-\int_D \Omega}$, by @eq:lcc-parallel-equation and the theorem of Stokes.

## When parallel frames exist

::: definition def:lcc-flat (Flat connection)
A **flat connection** is a connection with the curvature $0$.
:::

::: theorem thm:lcc-flat (Curvature zero and parallel frames)
A connection $\nabla$ on $E \to M$ is flat if and only if each point of $M$ has a neighbourhood on which $E$ has a parallel frame.
:::

In components, a parallel section $s = y^j s_j$ solves $dy = -\omega y$. This is one equation for each direction in $M$, so there are more equations than unknown functions. The theorem of Frobenius says when such a system has solutions through every initial value. We use it on the total space.

::: proof
If $s_1, \dots, s_r$ is a parallel frame, then $\omega = 0$ and $\Omega = 0$ there.

Let $R = 0$. Take a chart domain $U$ with a frame, so that $E|_U = U \times \mathbb{R}^r$ with the coordinates $y^1, \dots, y^r$ on the fibres. On $U \times \mathbb{R}^r$ consider the $1$-forms
$$ \eta^i = dy^i + \omega^i_j \, y^j . $$ {#eq:lcc-eta}
They are independent, and their common kernel $H$ at each point has dimension $n$ and meets the fibre direction only in $0$. We show that $H$ is involutive. In matrix form $\eta = dy + \omega y$, so
$$ d\eta = d\omega \, y - \omega \wedge dy = d\omega \, y - \omega \wedge (\eta - \omega y) = \Omega \, y - \omega \wedge \eta . $$ {#eq:lcc-d-eta}
Let $V$ and $W$ be vector fields in $H$. By @eq:dfm-invariant-formula, $\eta([V, W]) = -d\eta(V, W)$, because $\eta(V) = \eta(W) = 0$. With $\Omega = 0$ and @eq:lcc-d-eta this is $0$, so $[V, W]$ lies in $H$.

By @thm:frb-frobenius there is an integral manifold of $H$ of dimension $n$ through each point $(p, v)$. Its tangent space at $(p, v)$ meets the fibre direction only in $0$, so its projection to $U$ is a local diffeomorphism at $(p, v)$. Near this point it is the graph of a map $y$ from a neighbourhood of $p$ to $\mathbb{R}^r$ with $y(p) = v$. The forms $\eta$ vanish on the graph, so $dy + \omega y = 0$, and $y$ is a parallel section. Do this for a basis $v_1, \dots, v_r$ of $\mathbb{R}^r$. The $r$ parallel sections are independent at $p$, so they are a frame near $p$.
:::

For complex bundles the same proof works with real coordinates on the fibres.

::: pitfall pit:lcc-local-only
The theorem is local. Take the trivial complex line bundle over the circle with $\nabla = d + ia \, d\theta$, where $a$ is real. A $2$-form on a circle is $0$, so $\nabla$ is flat. But its parallel sections are the multiples of $e^{-ia\theta}$, and such a function closes up around the circle only if $a$ is an integer. The next section studies what is left over.
:::

::: check chk:lcc-curvature
1. Compute the curvature of $\nabla = d + A$ on $\mathbb{R}^2 \times \mathbb{R}^2$, where the only nonzero entry of $A$ is $A^1_2 = x \, dy$.
2. Let $\nabla$ be a metric connection on a real bundle. Show that $\langle R(X, Y) s, u \rangle = -\langle s, R(X, Y) u \rangle$ in an orthonormal frame.
3. A real line bundle has a metric. Show that each metric connection on it is flat.
:::
