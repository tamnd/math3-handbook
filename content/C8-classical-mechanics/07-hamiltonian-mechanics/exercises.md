---
title: Exercises
---

::: exercise exr:hmec-polar {level=1}
A point of mass $m$ moves in the plane with the potential energy $U(r)$. Start with $L$ in polar coordinates. Find $p_r$, $p_\theta$ and $H$, and write Hamilton's equations. Which momentum is constant?
:::

::: exercise exr:hmec-shifted-quadratic {level=1}
Let $a > 0$. Find the Legendre transform of $f(v) = \frac12av^2 + bv$ on $\mathbb{R}$. Transform the result again and compare.
:::

::: exercise exr:hmec-natural {level=1}
Show from the energy function $E = \sum v^i\,\partial L/\partial v^i - L$ that $H = T + U$ for a natural system. Then find $E$ for $L = T_2 + T_1 - U$, where $T_2$ is a quadratic form in $v$ and $T_1$ is linear in $v$.
:::

::: exercise exr:hmec-half-time {level=1}
For the damped pendulum $q' = p$, $p' = -\sin q - 0.2p$, after which time is the area of a region of states half of its first value? Does the answer depend on the region?
:::

::: exercise exr:hmec-involution {level=2}
Let $f \colon \mathbb{R} \to \mathbb{R}$ be of class $C^2$ with $f'' > 0$, and let $f'$ take every real value. Define $g(p) = pv - f(v)$ with $f'(v) = p$. Show by differentiation that $g'(p) = v$ and $g''(p) = 1/f''(v)$. Then show that the same formula, used for $g$, gives $f$.
:::

::: exercise exr:hmec-charge {level=2}
Write Hamilton's equations for @eq:hmec-magnetic, with potentials that may depend on $t$. Show that they give $m\mathbf{x}'' = e(\mathbf{E} + \mathbf{x}' \times \mathbf{B})$.
:::

::: exercise exr:hmec-levels {level=2}
Describe the sets $\{\frac12p^2 - \cos q = E\}$ on the cylinder $T^*S^1$ for all real $E$. How many orbits does each of them contain?
:::

::: exercise exr:hmec-linear {level=2}
Let $S$ be a constant symmetric $2n \times 2n$ matrix. Find $H$ such that Hamilton's equations are $\mathbf{x}' = JS\mathbf{x}$. Show that $\operatorname{tr}(JS) = 0$, and that the flow $e^{tJS}$ has determinant $1$.
:::

::: exercise exr:hmec-linear-term {level=2}
Let $L = \frac12\lvert v\rvert^2 + A(q) \cdot v$ on $\mathbb{R}^n$ with a smooth map $A \colon \mathbb{R}^n \to \mathbb{R}^n$. Find the Legendre map and $H$. Show that $q'' = (DA^{\mathsf T} - DA)q'$ along the motions. What are the motions if $A = \nabla\chi$?
:::

::: exercise exr:hmec-scaling {level=2}
Let $H = \frac12(p^2 + \nu^2q^2)$ with $\nu > 0$. Find $a > 0$ such that $F(q, p) = (aq, p/a)$ carries the motions of $H$ to those of $\frac12\nu(q^2 + p^2)$. Find the area inside the orbit of energy $E$, and compare it with the period.
:::

::: exercise exr:hmec-equations {level=3}
Prove parts 1 and 3 of @thm:hmec-hamilton-equations with differentials. Compute $dH$ in the variables $(t, q, v)$ from $H = \sum p_iv^i - L$, where $p_i$ stands for $\partial L/\partial v^i$. Then compare it with $dH$ in the variables $(t, q, p)$.
:::

::: exercise exr:hmec-recurrence {level=3}
Prove @thm:hmec-poincare-recurrence for the torus $D = \mathbb{R}^d/\mathbb{Z}^d$ of volume $1$, and an injective map $\Phi \colon D \to D$ of class $C^1$ with $\lvert \det D\Phi\rvert = 1$. Then let $\Phi(x) = x + \alpha$ be a translation. Show that for every $x$ there are $k_1 < k_2 < \cdots$ with $\Phi^{k_i}(x) \to x$.
:::

::: exercise exr:hmec-liouville {level=3}
Let $H(t, q, p)$ be smooth on $\mathbb{R} \times G$ with an open set $G \subseteq \mathbb{R}^{2n}$. Let $X(t)$ be the derivative of $\Phi_{t,s}$ at a point $z$. Write the variational equation (@def:dep-variational) with the matrix $S(t)$ of the second derivatives of $H$. Prove that $X^{\mathsf T}JX = J$ and $\det X = 1$, and deduce part 2 of @thm:hmec-liouville for compact Jordan measurable sets.
:::

::: exercise exr:hmec-damped {level=3}
Prove @prop:hmec-damped in a stronger form. Let $X(t) = D\Phi_t(z)$ for the system @eq:hmec-damped. Show that $X^{\mathsf T}JX = e^{-ct}J$, that is, $\Phi_t^*\,\omega = e^{-ct}\omega$. Deduce the factor for the volume.
:::

::: exercise exr:hmec-liouville1838 {level=4 source=liouville1838}
Liouville studied one equation $x^{(n)} = P(t, x, x', \dots, x^{(n-1)})$ of order $n$. Its solution $x(t; a_1, \dots, a_n)$ contains $n$ constants. Let $u(t)$ be the determinant with the entry $\partial x^{(i-1)}/\partial a_k$ in row $i$ and column $k$.

1. Prove that $u' = u\,\partial P/\partial x^{(n-1)}$, where the derivative of $P$ is taken along the solution.
2. Show that $u$ is constant if $P$ does not contain $x^{(n-1)}$, and that $u = 1$ if the constants are the values of $x, x', \dots, x^{(n-1)}$ at a time $t_0$.
3. Let $mq'' = F(t, q)$ on the line. Deduce that the motions keep the area in the plane of $q$ and $p = mq'$.
:::

::: exercise exr:hmec-poincare1890 {level=4 source=poincare1890}
In his memoir on the three-body problem Poincaré calls a set of states exceptional if it has the volume $0$. Take $D$ and $\Phi$ as in @thm:hmec-poincare-recurrence, and let $K \subseteq D$ be a closed cube. Let $A$ be the set of the points $x \in K$ with $\Phi^k(x) \notin K$ for all $k \ge 1$.

1. Show that the sets $A, \Phi(A), \Phi^2(A), \dots$ are pairwise disjoint.
2. Show that each compact Jordan measurable subset of $A$ has the volume $0$.
3. Let $h \ge 1$. Show the same for the set of the points $x \in K$ that satisfy $\Phi^k(x) \notin K$ for all $k \ge h$.
:::

::: exercise exr:hmec-compute {level=2 compute=true}
Carry $2000$ points of the circle about $(0, 1.4)$ with the radius $0.5$ by the flow of $q' = p$, $p' = -\sin q$ to the time $5$. Compute the area of the polygon and check that it agrees with $\pi/4$ to $10^{-4}$. Then add the friction term $-0.2p$ and compare with $e^{-1}\pi/4$.
:::

::: exercise exr:hmec-lean {level=2 lean=true}
In Mathlib the group `Matrix.symplecticGroup` consists of the matrices $A$ with $AJA^{\mathsf T} = J$. Prove in Lean that the determinant of such a real matrix is a unit. For $2 \times 2$ matrices with $A^{\mathsf T}JA = J$, prove that the determinant is $1$.
:::

::: lean exr:hmec-lean
:::
