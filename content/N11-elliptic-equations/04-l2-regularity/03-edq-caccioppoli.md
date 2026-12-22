---
title: Caccioppoli's inequality
---

## The energy is bounded by the size

The function $\frac1k \sin(k x_1)$ has a size of at most $\frac1k$, and its gradient has the size $1$. In general no bound of $u$ gives a bound of $\nabla u$. For solutions of an elliptic equation there is one, if we accept a smaller ball.

::: proposition prop:edq-caccioppoli (Caccioppoli's inequality)
Let $A$ satisfy @eq:ewk-elliptic on the ball $B_R = B_R(x_0)$, let $f \in L^2(B_R)$, and let $u \in H^1(B_R)$ be a weak solution of $-\operatorname{div}(A \nabla u) = f$ in $B_R$. Then for $0 < \rho < R$ and each constant $m \in \mathbb{R}$
$$ \int_{B_\rho} |\nabla u|^2 \, dx \le \frac{C}{(R - \rho)^2} \int_{B_R} |u - m|^2 \, dx + (R - \rho)^2 \int_{B_R} f^2 \, dx , \qquad C = \frac{16 a_1^2 + 1}{a_0^2} . $$ {#eq:edq-caccioppoli}
If $f = 0$, the first integral on the right can be taken over $B_R \setminus B_\rho$ only.
:::

::: proof
Let $\zeta \in C_c^\infty(B_R)$ be a *cutoff function*: $\zeta = 1$ on $B_\rho$, $0 \le \zeta \le 1$, and $|\nabla \zeta| \le \frac{2}{R - \rho}$ (@fig:edq-cutoff). Put $w = u - m$ and test the equation with $v = \zeta^2 w \in H_0^1(B_R)$. Since $\nabla v = \zeta^2 \nabla u + 2 \zeta w \nabla \zeta$,
$$ \int \zeta^2 A \nabla u \cdot \nabla u \, dx = -2 \int \zeta w \, A \nabla u \cdot \nabla \zeta \, dx + \int f \zeta^2 w \, dx . $$ {#eq:edq-tested}
The left side is at least $a_0 \int \zeta^2 |\nabla u|^2 \, dx$. In the first term on the right we use $2st \le \frac{a_0}{2} s^2 + \frac{2}{a_0} t^2$ with $s = \zeta |\nabla u|$ and $t = a_1 |w| \, |\nabla \zeta|$. The part with $s^2$ goes to the left side. We multiply by $\frac{2}{a_0}$ and get
$$ \int \zeta^2 |\nabla u|^2 \, dx \le \frac{4 a_1^2}{a_0^2} \int w^2 |\nabla \zeta|^2 \, dx + \frac{2}{a_0} \int |f| \, \zeta^2 |w| \, dx . $$
The gradient of $\zeta$ is $0$ outside $B_R \setminus B_\rho$, and $|\nabla \zeta|^2 \le \frac{4}{(R - \rho)^2}$. For the last term use $\frac{2}{a_0} |f| |w| \le (R - \rho)^2 f^2 + \frac{w^2}{a_0^2 (R - \rho)^2}$.
:::

This is **Caccioppoli's inequality**. It is the reverse of Poincaré's inequality: there the gradient bounds the function, here the function bounds the gradient. It needs no smoothness of $A$, and Chapter 9 builds the theorem of De Giorgi on it.

::: figure fig:edq-cutoff {fig=n11-edq-cutoff width=0.95}
The cutoff function between two balls. (a) $\zeta = 1$ in $B_\rho$, $\zeta = 0$ outside $B_R$, and the shaded ring is the only place where $\nabla \zeta \ne 0$. (b) A section through the center. A smooth function falls from $1$ to $0$ in the width $R - \rho$, and its slope is at most $\frac{2}{R - \rho}$.
:::

::: example ex:edq-harmonic-waves (Fast waves must grow)
For $k > 0$ the function $u = e^{k x_2} \sin(k x_1)$ is harmonic in $\mathbb{R}^2$. It oscillates as fast as we like. The inequality for $B_r$ and $B_{2r}$ gives
$$ \int_{B_r} |\nabla u|^2 \, dx \le \frac{17}{r^2} \int_{B_{2r}} u^2 \, dx , $$
and here $|\nabla u|^2 = k^2 e^{2k x_2}$. For large $k$ the left side contains the factor $k^2$ that the right side does not have. There is no contradiction, because $u$ grows by the factor $e^{kr}$ between the top of the small ball and the top of the large one. A harmonic function cannot oscillate fast and stay of the same size.
:::

::: example ex:edq-compactness (Limits of solutions)
Let $u_j$ be weak solutions of $-\operatorname{div}(A \nabla u_j) = 0$ in $U$ with $\lVert u_j \rVert \le 1$, and let $\bar B_{2r} \subset U$. By @eq:edq-caccioppoli the $u_j$ are bounded in $H^1(B_r)$. So by @thm:esm-rellich-kondrachov and @thm:wtop-reflexive-ball a subsequence converges in $L^2(B_r)$, and weakly in $H^1(B_r)$. The limit is again a weak solution in $B_r$. For harmonic functions this is the compactness that N9 gets from the mean value property.
:::

::: pitfall pit:edq-same-ball (The same ball on both sides)
The factor $(R - \rho)^{-2}$ is necessary. On the unit disc the harmonic functions $u_k = r^k \cos k\theta$ satisfy $\int u_k^2 \, dx = \frac{\pi}{2k + 2}$ and $\int |\nabla u_k|^2 \, dx = \pi k$. The quotient $2k(k + 1)$ is not bounded. Close to the boundary the size of $u$ does not control the energy, unless $u$ satisfies a boundary condition.
:::

::: check chk:edq-caccioppoli
1. Why is $v = \zeta^2 (u - m)$ an allowed test function, and why is $v = u - m$ not allowed?
2. Which constant $m$ makes the right side of @eq:edq-caccioppoli smallest?
3. Check the integral of $|\nabla u_k|^2$ in the pitfall by integration by parts.
:::
