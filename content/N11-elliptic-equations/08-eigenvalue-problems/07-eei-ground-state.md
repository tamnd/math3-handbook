---
title: A nonlinear eigenvalue problem
---

## A minimum on another sphere

The first eigenfunction minimizes $\lVert \nabla v \rVert^2$ among the functions with $\lVert v \rVert_{L^2} = 1$. What do we get if we fix the norm of $L^p$ instead? The equation becomes nonlinear, and it describes standing waves in a medium that focuses light. We look for positive solutions of
$$ -\Delta u = |u|^{p-2} u \ \text{ in } U , \qquad u = 0 \ \text{ on } \partial U . $$ {#eq:eei-power}

For $n \ge 3$ let $2^* = \frac{2n}{n-2}$, the Sobolev exponent of @def:esm-sobolev-exponent for $p = 2$. For $n \le 2$ we write $2^* = \infty$. The *energy* of $w \in H_0^1(U)$ is
$$ J(w) = \frac12 \int_U |\nabla w|^2 \, dx - \frac1p \int_U |w|^p \, dx . $$ {#eq:eei-energy}

::: theorem thm:eei-ground-state (A positive solution of least energy)
Let $U$ be bounded and connected with a boundary of class $C^\infty$, and let $2 < p < 2^*$.

1. The number $m = \min \{ \lVert \nabla v \rVert^2 : v \in H_0^1(U), \, \lVert v \rVert_{L^p} = 1 \}$ is positive and attained, for some $v \ge 0$.
2. The function $u = m^{1/(p-2)} v$ is a solution of @eq:eei-power. It is in $C^{2,\gamma}(\bar U)$ for all $\gamma \in (0, 1)$, it is positive in $U$, and $u \in C^\infty(U)$.
3. Each weak solution $w \ne 0$ of @eq:eei-power in $H_0^1(U)$ has $J(w) \ge J(u) = \big( \frac12 - \frac1p \big) m^{p/(p-2)}$.
:::

A solution of least energy among all solutions that are not $0$ is a **ground state solution**.

::: proof
*Part 1.* Let $v_j$ be a sequence with $\lVert v_j \rVert_{L^p} = 1$ and $\lVert \nabla v_j \rVert^2 \to m$, the infimum. It is bounded in $H_0^1(U)$. A subsequence converges weakly in $H_0^1(U)$ to some $v$, and strongly in $L^p(U)$ by @thm:esm-rellich-kondrachov, because $p < 2^*$. So $\lVert v \rVert_{L^p} = 1$ and $\lVert \nabla v \rVert^2 \le m$. Hence $v$ attains the minimum, and $m > 0$ since $v \ne 0$. The function $|v|$ has the same norms by @lem:esb-truncation. So let $v \ge 0$.

*The equation.* Let $\psi \in H_0^1(U)$. The function $s \mapsto \lVert \nabla (v + s\psi) \rVert^2 \, \lVert v + s\psi \rVert_{L^p}^{-2}$ has a minimum at $s = 0$. The derivative of $\int |v + s\psi|^p$ at $0$ is $p \int v^{p-1} \psi$, by dominated convergence. So
$$ \int_U \nabla v \cdot \nabla \psi \, dx = m \int_U v^{p-1} \psi \, dx . $$
Put $u = \alpha v$ with $\alpha = m^{1/(p-2)}$. Then $\alpha m = \alpha^{p-1}$, and $u$ is a weak solution of $-\Delta u = u^{p-1}$.

*The solution is bounded.* Let $n \ge 3$. We know that $u \in L^q(U)$ for $q = 2^*$. Suppose that $u \in L^q(U)$ with $q \ge 2^*$. Then $u^{p-1} \in L^r(U)$ with $r = \frac{q}{p-1} > 1$. By part 2 of @thm:ecz-solvability $u \in W^{2,r}(U)$. If $r > \frac n2$, then $u$ is bounded, by @thm:esm-embedding. If $r < \frac n2$, then $u \in L^{q'}(U)$ with $\frac{1}{q'} = \frac1r - \frac2n$. For $x = \frac1q$ this is the step
$$ x \mapsto (p - 1) x - \frac2n , \qquad \text{with the fixed point } x_* = \frac{2}{n (p - 2)} . $$ {#eq:eei-ladder}
The distance to $x_*$ grows by the factor $p - 1 > 1$ in each step. The first value $\frac{1}{2^*} = \frac{n-2}{2n}$ is smaller than $x_*$, exactly because $p < 2^*$. So the values go down, and after a finite number of steps $r > \frac n2$. If $r = \frac n2$ happens, lower $q$ a little before this step. For $n \le 2$ we have $u \in L^q(U)$ for all $q < \infty$ at the start, and one step is enough.

*The solution is smooth.* Now $u^{p-1}$ is bounded, so $u \in W^{2,r}(U)$ for all $r < \infty$, and $u \in C^1(\bar U)$. The function $s \mapsto s^{p-1}$ is of class $C^1$ for $s \ge 0$, so $u^{p-1} \in C^{0,\gamma}(\bar U)$ for all $\gamma < 1$. By @thm:esc-solvability there is a solution in $C^{2,\gamma}(\bar U)$ with this right side. It is also a weak solution, and there is only one. So $u \in C^{2,\gamma}(\bar U)$. We have $-\Delta u \ge 0$, $u \ge 0$ and $u \ne 0$. By @cor:emx-positive $u > 0$ in $U$. In a ball $B$ with $\bar B \subset U$ the values of $u$ lie in an interval $[\delta, M]$ with $\delta > 0$. There $s^{p-1}$ agrees with a function in $C^\infty(\mathbb{R})$, and $u \in C^\infty(B)$ by @prop:esc-semilinear.

*Part 3.* Let $w \ne 0$ be a weak solution. The test function $w$ gives $\lVert \nabla w \rVert^2 = \lVert w \rVert_{L^p}^p$, so $J(w) = \big( \frac12 - \frac1p \big) \lVert w \rVert_{L^p}^p$. By the definition of $m$ we have $m \lVert w \rVert_{L^p}^2 \le \lVert w \rVert_{L^p}^p$, hence $\lVert w \rVert_{L^p}^{p-2} \ge m$. For $w = u$ there is equality.
:::

::: example ex:eei-ladder (How many steps)
Let $n = 3$, so $2^* = 6$ and the first $q$ is $6$. For $p = 4$ we get $r = \frac63 = 2 > \frac32$, and $u$ is bounded after one step. For $p = 5.5$ we get $r = \frac{6}{4.5} = \frac43$ and $\frac{1}{q'} = \frac34 - \frac23 = \frac1{12}$. So $q$ goes from $6$ to $12$, and the next $r = \frac{12}{4.5} = 2.67$ is large enough. For $p = 6$ the point $\frac16$ is the fixed point, and the ladder leads nowhere.
:::

::: example ex:eei-cubic (The equation on an interval)
Let $-u'' = u^3$ on $(0, 1)$ with $u(0) = u(1) = 0$ and $u > 0$. Multiply by $u'$: $\frac12 u'^2 + \frac14 u^4 = \frac14 M^4$, where $M$ is the largest value, at $x = \frac12$. So
$$ \frac12 = \int_0^M \frac{\sqrt2 \; du}{\sqrt{M^4 - u^4}} = \frac{\sqrt2}{M} \int_0^1 \frac{ds}{\sqrt{1 - s^4}} , \qquad M = 2 \sqrt2 \cdot 1.311029 = 3.7081 . $$
There is one such $M$, so there is one positive solution. For a linear equation each multiple of a solution is a solution. Here the equation chooses the size.
:::

## The critical exponent

What happens for $p \ge 2^*$? The compact embedding is lost, and so is part 1 of the proof. That could be a weakness of the method. It is not.

::: theorem thm:eei-pohozaev (Pohozaev's identity)
Let $U$ be bounded with a boundary of class $C^\infty$, and let $p > 2$.

1. Let $u$ be a solution of @eq:eei-power of class $C^2$ on $\bar U$. Then
$$ \Big( \frac np - \frac{n-2}{2} \Big) \int_U |u|^p \, dx = \frac12 \int_{\partial U} (\partial_\nu u)^2 \; x \cdot \nu \, dS . $$ {#eq:eei-pohozaev}
2. Let $n \ge 3$, and let $U$ be connected and star-shaped with respect to $0$. For $p > 2^*$ there is no solution $u \ne 0$ of class $C^2$ on $\bar U$. For $p = 2^*$ there is no positive one.
:::

::: proof
*Part 1.* For $F = (x \cdot \nabla u) \nabla u - \frac12 |\nabla u|^2 x + \frac1p |u|^p x$ we compute
$$ \operatorname{div} F = \nabla (x \cdot \nabla u) \cdot \nabla u + (x \cdot \nabla u) \Delta u - \frac n2 |\nabla u|^2 - \frac12 x \cdot \nabla |\nabla u|^2 + \frac np |u|^p + |u|^{p-2} u \, x \cdot \nabla u . $$
The first term is $|\nabla u|^2 + \frac12 x \cdot \nabla |\nabla u|^2$. (All derivatives that appear are continuous, since $u$ is of class $C^2$.) The second and the last term cancel by the equation. So
$$ \operatorname{div} F = - \frac{n-2}{2} |\nabla u|^2 + \frac np |u|^p . $$
On $\partial U$ we have $u = 0$ and $\nabla u = (\partial_\nu u) \nu$, so $F \cdot \nu = \frac12 (\partial_\nu u)^2 \, x \cdot \nu$. Integrate, and use $\int |\nabla u|^2 = \int |u|^p$, which we get from the test function $u$.

*Part 2.* If $x \in \partial U$, then the segment from $0$ to $x$ lies in $\bar U$. So the direction $-x$ does not point strictly out of $U$, which means $x \cdot \nu \ge 0$. The right side of @eq:eei-pohozaev is $\ge 0$. For $p > 2^*$ the factor on the left side is negative, so $\int |u|^p = 0$. For $p = 2^*$ the left side is $0$. If $u > 0$, then $\partial_\nu u < 0$ on $\partial U$ by @cor:emx-positive, so $x \cdot \nu = 0$ on all of $\partial U$. But $\int_{\partial U} x \cdot \nu \, dS = n |U| > 0$.
:::

The equality @eq:eei-pohozaev is the **Pohozaev identity**. The proof is the one of Hadamard's formula: we move the domain by $V(x) = x$, and we compare the changes. The two integrals in $J$ scale with different powers. If we also multiply $u$ by the factor that keeps the first integral, then the second one stays the same only for $p = 2^*$. In that case a solution can shrink to a point without a change of energy, and a minimizing sequence does this. In the unit ball @fig:eei-pohozaev shows what happens for $p$ near $2^*$.

::: figure fig:eei-pohozaev {fig=n11-eei-pohozaev width=0.8}
The largest value $u(0)$ of the positive radial solution of $-\Delta u = u^{p-1}$ in the unit ball of $\mathbb{R}^3$, against $p$. It is $6.897$ for $p = 4$ and $7.22$ for $p = 5.5$. It has a minimum of $5.98$ near $p = 4.75$, and it grows without bound for $p \to 6 = 2^*$ and for $p \to 2$.
:::

Star-shaped is a condition on the shape, and we need it. In the annulus $1 < |x| < 2$ a minimum among the *radial* functions exists for each $p > 2$, because radial functions in an annulus are functions of one variable. On a ball the identity says more (@exr:eei-pohozaev-ball).

::: check chk:eei-ground-state
1. Where does the proof of @thm:eei-ground-state use $p > 2$?
2. Let $u$ solve @eq:eei-power in $U$. Which multiple of $u(x / R)$ solves it in $RU$?
3. In @eq:eei-pohozaev let $n = 1$, $U = (-\frac12, \frac12)$ and $p = 4$. Test the identity with @ex:eei-cubic.
4. Show with the test function $\varphi_1$ that $-\Delta u = \mu u + u^{p-1}$ has no positive solution for $\mu \ge \lambda_1$.
:::
