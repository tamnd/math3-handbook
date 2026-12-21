---
title: The alternative
---

The last section reduced a linear boundary value problem to a $2 \times 2$ linear system. A square linear system has exactly one solution for each right side when its homogeneous system has only the zero solution. Otherwise it has no solution for some right sides and many for the others. This section transfers that statement to the boundary value problem.

## The theorem

Let $L y = y'' + p y' + q y$ with $p$, $q$ continuous on $[a, b]$, and let $B_1$, $B_2$ be the two linear forms of @def:bvp-problem. We consider the problem
$$ L y = g , \qquad B_1 y = \gamma_1 , \qquad B_2 y = \gamma_2 , $$ {#eq:bvp-full}
and the homogeneous problem $L y = 0$, $B_1 y = B_2 y = 0$.

::: theorem thm:bvp-alternative (The alternative for boundary value problems)
Exactly one of the following two cases holds.

1. The homogeneous problem has only the solution $y = 0$. Then for each continuous $g$ and all numbers $\gamma_1$, $\gamma_2$ the problem @eq:bvp-full has exactly one solution.
2. The homogeneous problem has a solution $z \ne 0$. Then there are data $g$, $\gamma_1$, $\gamma_2$ for which @eq:bvp-full has no solution, and when @eq:bvp-full has a solution $y$, it has infinitely many: $y + c z$ for each number $c$.
:::

::: proof
Let $y_1$, $y_2$ be the solutions of $L y = 0$ with $y_1(a) = 1$, $y_1'(a) = 0$ and $y_2(a) = 0$, $y_2'(a) = 1$, and let $y_p$ be the solution of $L y = g$ with $y_p(a) = y_p'(a) = 0$. They exist on all of $[a, b]$ by @thm:lvar-global, and every solution of $L y = g$ is $y = y_p + c_1 y_1 + c_2 y_2$ for exactly one pair $(c_1, c_2)$, namely $c_1 = y(a)$ and $c_2 = y'(a)$. The forms $B_j$ are linear, so $y$ solves @eq:bvp-full exactly when
$$ M \begin{pmatrix} c_1 \\ c_2 \end{pmatrix} = \begin{pmatrix} \gamma_1 - B_1 y_p \\ \gamma_2 - B_2 y_p \end{pmatrix} , \qquad M = \begin{pmatrix} B_1 y_1 & B_1 y_2 \\ B_2 y_1 & B_2 y_2 \end{pmatrix} . $$ {#eq:bvp-matrix}
With $g = 0$ we have $y_p = 0$, so the solutions of the homogeneous problem are the functions $c_1 y_1 + c_2 y_2$ with $M c = 0$, and the map $c \mapsto c_1 y_1 + c_2 y_2$ is one to one.

If the homogeneous problem has only the zero solution, then $M c = 0$ only for $c = 0$, so $\det M \ne 0$, and @eq:bvp-matrix has exactly one solution $c$ for each right side. This is the first case.

If the homogeneous problem has a solution $z \ne 0$, then $\det M = 0$, and the range of $M$ is a subspace of $\mathbb{R}^2$ of dimension at most $1$. Take $g = 0$ and a vector $(\gamma_1, \gamma_2)$ outside this range. Then $y_p = 0$, and @eq:bvp-matrix has no solution. If $y$ solves @eq:bvp-full, then $L(y + c z) = g$ and $B_j(y + c z) = B_j y = \gamma_j$ for each $c$, and these functions are different for different $c$. The two cases exclude each other, since in the first the solution of the homogeneous problem is unique.
:::

::: lean thm:bvp-alternative
:::

The two cases are the **Fredholm alternative for boundary value problems**. The name comes from integral equations, where Fredholm proved the same statement for $f - \lambda K f = g$ with an integral operator $K$, as in N3, Chapter 10. The next section shows that a boundary value problem in the first case is equivalent to such an integral equation.

The theorem reduces the question of existence to a question about the homogeneous problem. For @ex:bvp-three-cases with $b = \pi$, the homogeneous problem has the solution $\sin t$, which explains the second and third cases there. The size of the space of homogeneous solutions depends on the conditions.

::: proposition prop:bvp-kernel-dimension (Separated conditions give a kernel of dimension at most one)
If the conditions are separated, the solutions of the homogeneous problem form a vector space of dimension $0$ or $1$.
:::

::: proof
Let $y$ and $z$ solve the homogeneous problem. The vectors $(y(a), y'(a))$ and $(z(a), z'(a))$ both lie on the line $\alpha_0 x_0 + \alpha_1 x_1 = 0$ of $\mathbb{R}^2$, so they are linearly dependent: there are numbers $c, d$, not both $0$, with $c (y(a), y'(a)) + d (z(a), z'(a)) = 0$. Then $c y + d z$ solves $L w = 0$ with $w(a) = w'(a) = 0$, and by uniqueness (@thm:exu-picard-lindelof) $c y + d z = 0$.
:::

For conditions that are not separated the space can have dimension $2$. On $[0, 2\pi]$ the equation $y'' + y = 0$ with the periodic conditions $y(0) = y(2\pi)$, $y'(0) = y'(2\pi)$ has all its solutions $c_1 \cos t + c_2 \sin t$ as solutions of the homogeneous problem, and $M = 0$.

## The condition on the data

In the second case the theorem says that some data have no solution, but not which. For the Dirichlet problem of an equation without the term $y'$ the answer is one integral.

::: proposition prop:bvp-solvability (The solvability condition)
Let $q$ and $g$ be continuous on $[a, b]$, and let $z \ne 0$ solve $z'' + q z = 0$ with $z(a) = z(b) = 0$. Then the problem $y'' + q y = g$, $y(a) = y(b) = 0$ has a solution if and only if
$$ \int_a^b g(t) \, z(t) \, dt = 0 . $$ {#eq:bvp-solvability}
:::

::: proof
For any functions $y$, $z$ of class $C^2$, the derivative of $y' z - y z'$ is $y'' z - y z''$. If $y$ is a solution, then
$$ \int_a^b g z \, dt = \int_a^b \big( (y'' + q y) z - y (z'' + q z) \big) \, dt = \big[ y' z - y z' \big]_a^b = 0 , $$
since $y$ and $z$ vanish at both ends. This proves that the condition is necessary.

For the converse, let $y_p$ solve $y'' + q y = g$ with $y_p(a) = y_p'(a) = 0$. Since $z(a) = 0$ and $z \ne 0$, uniqueness gives $z'(a) \ne 0$ and $z'(b) \ne 0$. Let $w$ solve the equation $w'' + q w = 0$ with $w(a) = 1$, $w'(a) = 0$. Its Wronskian with $z$ at $a$ is $z(a) w'(a) - z'(a) w(a) = -z'(a) \ne 0$, so $z$, $w$ is a fundamental system, and the solutions of $y'' + q y = g$ are $y_p + c z + d w$. The condition $y(a) = 0$ gives $d = 0$, and then $y(b) = y_p(b) + c z(b) = y_p(b)$. So a solution exists exactly when $y_p(b) = 0$. The computation of the first part, applied to $y_p$, gives
$$ \int_a^b g z \, dt = \big[ y_p' z - y_p z' \big]_a^b = -y_p(b) \, z'(b) , $$
and since $z'(b) \ne 0$, $y_p(b) = 0$ holds exactly when @eq:bvp-solvability holds.
:::

::: lean prop:bvp-solvability
:::

::: example ex:bvp-alternative (Resonance on a string)
Let $y'' + y = g$ on $[0, \pi]$ with $y(0) = y(\pi) = 0$. The homogeneous problem has the solution $z = \sin t$.

For $g = \cos t$ the integral $\int_0^\pi \cos t \sin t \, dt$ is $0$, so there are solutions. One is $y = \frac{t}{2} \sin t$: its derivatives are $y' = \frac12 \sin t + \frac{t}{2} \cos t$ and $y'' = \cos t - \frac{t}{2} \sin t$, so $y'' + y = \cos t$, and $y$ vanishes at $0$ and $\pi$. All solutions are $\frac{t}{2} \sin t + c \sin t$.

For $g = 1$ the integral $\int_0^\pi \sin t \, dt = 2$ is not $0$, so there is no solution. The solutions of the equation with $y(0) = 0$ are $1 - \cos t + c \sin t$, and they all end at $y(\pi) = 2$.
:::

@fig:bvp-alternative shows the two cases. The constant force pushes the string to one side at every point, and the end condition at $\pi$ cannot be met. In the language of Chapter 2, the force $\cos t$ has the natural frequency of the string, as in the resonance of @prop:lsys-resonance. But on $[0, \pi]$ it is orthogonal to $\sin t$, and the growing factor $t$ in $\frac{t}{2} \sin t$ does not show at the ends.

::: figure fig:bvp-alternative {fig=n4-bvp-alternative width=1.0}
The problem $y'' + y = g$ on $[0, \pi]$ with $y(0) = y(\pi) = 0$. (a) For $g = \cos t$ there are infinitely many solutions $\frac{t}{2} \sin t + c \sin t$, drawn for several $c$. (b) For $g = 1$ every solution of the equation with $y(0) = 0$ is $1 - \cos t + c \sin t$, and all of them end at $y(\pi) = 2$, so no solution reaches the hollow point $(\pi, 0)$.
:::

::: check chk:bvp-alternative
1. For which $\omega > 0$ is the problem $y'' + \omega^2 y = g$, $y(0) = y(\pi) = 0$ in the second case of @thm:bvp-alternative?
2. Does $y'' + y = t$ on $[0, \pi]$ with $y(0) = y(\pi) = 0$ have a solution?
3. Find all solutions of the homogeneous problem $y'' = 0$, $y'(0) = y'(1) = 0$. Show that $y'' = g$ with these conditions has a solution only if $\int_0^1 g \, dt = 0$.
:::
