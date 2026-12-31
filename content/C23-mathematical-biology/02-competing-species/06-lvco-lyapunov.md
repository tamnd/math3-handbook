---
title: A Lyapunov function
---

In @thm:lvco-two-competitors with $a, b < 1$ the inner equilibrium attracts every positive start. The proof used the plane. For $n$ species we need another tool. The first integral $H$ of @eq:phpl-lv-integral is $d(x - x^* \ln x) + b(y - y^* \ln y)$ with $(x^*, y^*) = (c/d, a/b)$, in the notation of @def:phpl-lotka-volterra. It is constant along the cycles of the predator and its prey. With other weights, a sum of the same form falls along the solutions of many other systems.

## The function

Let $\mathbf{x}^*$ be an inner equilibrium of @eq:lvco-general, and let $w_1, \dots, w_n > 0$ be weights, with $D = \operatorname{diag}(w_1, \dots, w_n)$. Put
$$ V(\mathbf{x}) = \sum_{i=1}^{n} w_i \Big( x_i - x_i^* - x_i^* \ln \frac{x_i}{x_i^*} \Big) , \qquad \mathbf{x} \in \mathbb{R}^n_{>0} . $$ {#eq:lvco-volterra-function}
The function $s \mapsto s - a - a \ln(s/a)$ on $(0, \infty)$ has the derivative $1 - a/s$, so it is convex with its minimum $0$ at $s = a$. It tends to $\infty$ as $s \to 0$ and as $s \to \infty$. So $V \ge 0$ on $\mathbb{R}^n_{>0}$, with $V(\mathbf{x}) = 0$ only at $\mathbf{x}^*$, and for each $k > 0$ the set $\{ \mathbf{x} \in \mathbb{R}^n_{>0} : V(\mathbf{x}) \le k \}$ is bounded and keeps a positive distance from the faces. It is closed in $\mathbb{R}^n$, so it is a compact subset of $\mathbb{R}^n_{>0}$.

Along a solution, $\mathbf{r} = -A\mathbf{x}^*$ gives $(\mathbf{r} + A\mathbf{x})_i = (A(\mathbf{x} - \mathbf{x}^*))_i$, and
$$ \begin{aligned} \dot V &= \sum_i w_i \Big( 1 - \frac{x_i^*}{x_i} \Big) x_i' = \sum_i w_i (x_i - x_i^*) \big( A (\mathbf{x} - \mathbf{x}^*) \big)_i \\ &= \tfrac12 (\mathbf{x} - \mathbf{x}^*)^{\mathsf T} (DA + A^{\mathsf T} D) (\mathbf{x} - \mathbf{x}^*) . \end{aligned} $$ {#eq:lvco-vdot}
The last step uses $\mathbf{u}^{\mathsf T} D A \mathbf{u} = \mathbf{u}^{\mathsf T} A^{\mathsf T} D \mathbf{u}$, since a number is its own transpose.

::: theorem thm:lvco-global-stability (Global stability with weights) {lean="none: Mathlib has the logarithm and quadratic forms, but no Lyapunov theory for differential equations"}
Let $\mathbf{x}^*$ be an inner equilibrium of @eq:lvco-general, and let $D = \operatorname{diag}(w_1, \dots, w_n)$ with all $w_i > 0$.

1. If $DA + A^{\mathsf T} D$ is negative semidefinite, then $\mathbf{x}^*$ is stable, and the solution from each $\mathbf{x}(0) \in \mathbb{R}^n_{>0}$ exists for all $t \ge 0$ and stays in a compact subset of $\mathbb{R}^n_{>0}$. Its distance to the largest invariant subset of $Z = \{ \mathbf{x} \in \mathbb{R}^n_{>0} : (\mathbf{x} - \mathbf{x}^*)^{\mathsf T} (DA + A^{\mathsf T}D)(\mathbf{x} - \mathbf{x}^*) = 0 \}$ tends to $0$.
2. If $DA + A^{\mathsf T} D$ is negative definite, then $\mathbf{x}^*$ is asymptotically stable, and its basin of attraction is all of $\mathbb{R}^n_{>0}$.
:::

::: proof
By @eq:lvco-vdot, $\dot V \le 0$ on $\mathbb{R}^n_{>0}$ in both cases. $V$ is of class $C^1$ on the open set $\mathbb{R}^n_{>0}$, it vanishes at $\mathbf{x}^*$, and it is positive elsewhere. So it is a Lyapunov function at $\mathbf{x}^*$ in the sense of @def:lyap-function, and $\mathbf{x}^*$ is stable by @thm:lyap-stability. Let $\mathbf{x}(0) \in \mathbb{R}^n_{>0}$, and take $k = V(\mathbf{x}(0)) + 1$. The set $\Omega_k = \{ \mathbf{x} \in \mathbb{R}^n_{>0} : V(\mathbf{x}) \le k \}$ is compact, so by @prop:lyap-sublevel it is positively invariant, and the solution exists for all $t \ge 0$ and stays in $\Omega_k$.

1. Apply @thm:lyap-lasalle to $V$ on $U = \mathbb{R}^n_{>0}$ and the compact, positively invariant set $\Omega_k$. The set where $\dot V = 0$ in $\Omega_k$ lies in $Z$, so the distance from $\mathbf{x}(t)$ to the largest invariant subset of $Z$ tends to $0$.
2. If the matrix is negative definite, then $\dot V(\mathbf{x}) < 0$ for $\mathbf{x} \ne \mathbf{x}^*$. By @prop:lyap-sublevel, $\mathbf{x}^*$ is asymptotically stable and $\Omega_k$ lies in its basin. Every point of $\mathbb{R}^n_{>0}$ lies in some $\Omega_k$.
:::

The theorem asks for the weights to exist, and it does not say how to find them. For some systems no weights work, although the inner equilibrium attracts the solutions near it. Take $\mathbf{r} = (1, -1)$ and $A = \begin{pmatrix} 1 & -2 \\ 3 & -2 \end{pmatrix}$, with $\mathbf{x}^* = (1, 1)$. The Jacobian matrix at $\mathbf{x}^*$ is $\operatorname{diag}(\mathbf{x}^*) A = A$, with the eigenvalues $-0.5 \pm 1.9365 i$, so $\mathbf{x}^*$ is asymptotically stable by @cor:lyap-linearization. But the entry $(1, 1)$ of $DA + A^{\mathsf T}D$ is $2 w_1 > 0$ for all weights.

::: example ex:lvco-weights (Two competitors with weights)
Take two competitors @eq:lvco-competition with $a, b < 1$, so that $E = (x^*, y^*)$ is an inner equilibrium. Here
$$ A = \begin{pmatrix} -1 & -a \\ -\rho b & -\rho \end{pmatrix} , \qquad DA + A^{\mathsf T} D = \begin{pmatrix} -2 w_1 & -a w_1 - \rho b w_2 \\ -a w_1 - \rho b w_2 & -2 \rho w_2 \end{pmatrix} . $$
The diagonal is negative, so the matrix is negative definite if and only if its determinant is positive: $4 \rho w_1 w_2 > (a w_1 + \rho b w_2)^2$. Try $w_1 = \rho b$ and $w_2 = a$. Then $a w_1 + \rho b w_2 = 2 \rho a b$, and the condition reads $4 \rho^2 ab > 4 \rho^2 a^2 b^2$, that is, $ab < 1$. This holds since $a, b < 1$. So $E$ attracts every positive start, by an argument that works without the plane. @exr:lvco-best-weights finds all weights that work.

For $a = b = 0.5$ and $\rho = 1$ the weights $(0.5, 0.5)$ give, after division by $0.5$, the weights $(1, 1)$. With $u = x - 2/3$ and $v = y - 2/3$,
$$ \dot V = \tfrac12 \begin{pmatrix} u & v \end{pmatrix} \begin{pmatrix} -2 & -1 \\ -1 & -2 \end{pmatrix} \begin{pmatrix} u \\ v \end{pmatrix} = -(u^2 + uv + v^2) , $$
and $u^2 + uv + v^2 = (u + v/2)^2 + 3v^2/4 > 0$ for $(u, v) \ne (0, 0)$. @fig:lvco-lyapunov shows the level curves of $V$ and the solution of @ex:lvco-velocity, which crosses each level curve inward.
:::

::: figure fig:lvco-lyapunov {fig=c23-lvco-lyapunov width=0.6}
Level curves of $V(x, y) = x - x^* - x^* \ln(x/x^*) + y - y^* - y^* \ln(y/y^*)$ with $x^* = y^* = 2/3$, for two competitors with $a = b = 0.5$ and $\rho = 1$. The curves are closed and stay away from the axes. The solution from $(0.1, 0.9)$ crosses each curve inward and tends to $E$.
:::

## A predator with a prey that has a carrying capacity

::: corollary cor:lvco-predator-capacity (The predator and a logistic prey) {lean="none: depends on the theorem above, which is not in Mathlib"}
Let $K, \sigma, d > 0$, and consider
$$ x' = x \Big( 1 - \frac{x}{K} - y \Big) , \qquad y' = y (\sigma x - d) . $$ {#eq:lvco-predator-logistic}

1. If $K > d/\sigma$, then every solution from the open quadrant tends to $\mathbf{x}^* = \big( d/\sigma, \, 1 - d/(\sigma K) \big)$, and $\mathbf{x}^*$ is asymptotically stable.
2. If $K \le d/\sigma$, then every solution with $x(0) > 0$ and $y(0) \ge 0$ tends to $(K, 0)$.
:::

Here $\sigma$ is the rate at which eaten prey turns into predators, and $d$ is the death rate of the predators. The number $d/\sigma$ is the break-even level of the predator: the prey level at which the predator neither grows nor declines.

::: proof
1. Let $K > d/\sigma$. Then $\mathbf{x}^*$ has both coordinates positive and is an inner equilibrium, with $\mathbf{r} = (1, -d)$ and $A = \begin{pmatrix} -1/K & -1 \\ \sigma & 0 \end{pmatrix}$. Take $D = \operatorname{diag}(\sigma, 1)$. Then
$$ DA + A^{\mathsf T} D = \begin{pmatrix} -2\sigma/K & 0 \\ 0 & 0 \end{pmatrix} , \qquad \dot V = -\frac{\sigma}{K} (x - x_1^*)^2 . $$
The matrix is negative semidefinite. By part 1 of @thm:lvco-global-stability, $\mathbf{x}^*$ is stable, and each solution from $\mathbb{R}^n_{>0}$ tends to the largest invariant subset of $Z = \{ x = x_1^* \}$. On a solution that stays in $Z$ we have $x' = 0$, so $1 - x_1^*/K - y = 0$ and $y = x_2^*$. So the largest invariant subset is $\{ \mathbf{x}^* \}$, and every solution from $\mathbb{R}^n_{>0}$ tends to $\mathbf{x}^*$. A stable equilibrium that attracts all nearby solutions is asymptotically stable.
2. Let $K \le d/\sigma$. On $U = (0, \infty) \times \mathbb{R}$ put
$$ V(x, y) = \sigma \Big( x - K - K \ln \frac{x}{K} \Big) + y . $$
Along a solution,
$$ \dot V = \sigma (x - K) \Big( 1 - \frac{x}{K} - y \Big) + y (\sigma x - d) = -\frac{\sigma}{K} (x - K)^2 + y (\sigma K - d) . $$
For $y \ge 0$ both terms are $\le 0$. Let $x(0) > 0$ and $y(0) \ge 0$, and let $\Omega$ be the set of points of $U$ with $y \ge 0$ and $V \le V(x(0), y(0))$. It is compact, since $V \to \infty$ as $x \to 0$, as $x \to \infty$ and as $y \to \infty$, and it is positively invariant, since the axis $y = 0$ is invariant and $\dot V \le 0$ on $\Omega$. On $\Omega$, $\dot V = 0$ forces $x = K$, and also $y = 0$ when $\sigma K < d$. A solution that stays on the line $x = K$ has $0 = x' = -Ky$, so $y = 0$. In both cases the largest invariant subset is $\{(K, 0)\}$, and @thm:lyap-lasalle gives the claim.
:::

The two cases meet at $K = d/\sigma$. As the carrying capacity of the prey rises through the break-even level of the predator, the equilibrium $(K, 0)$ passes its role to $\mathbf{x}^*$, which enters the open quadrant through $(K, 0)$. For example, with $\sigma = d = 1$ the number $K = 2$ gives $\mathbf{x}^* = (1, 0.5)$, and $K = 1$ gives the limit $(1, 0)$.

::: pitfall pit:lvco-semidefinite (A semidefinite matrix is not enough)
Part 1 of @thm:lvco-global-stability gives stability, not attraction. Take $x' = x(1 - y)$, $y' = y(x - 1)$, with $A = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ and $D = I$. Then $DA + A^{\mathsf T} D = 0$, which is negative semidefinite, and $\dot V = 0$ everywhere. Every orbit other than $(1, 1)$ is a closed curve, a level curve of $V$ (@thm:phpl-lotka-volterra), so no orbit tends to $(1, 1)$. Here $Z = \mathbb{R}^2_{>0}$ is itself invariant, and LaSalle's principle gives no information.
:::

::: check chk:lvco-lyapunov
1. Compute $V$ of @eq:lvco-volterra-function at $(1, 1)$ for $n = 2$, $\mathbf{x}^* = (2/3, 2/3)$ and weights $(1, 1)$, to four digits.
2. For two competitors with $a = 0.5$, $b = 0.8$ and $\rho = 2$, check that the weights $w_1 = \rho b$ and $w_2 = a$ make $DA + A^{\mathsf T}D$ negative definite.
3. In @cor:lvco-predator-capacity with $\sigma = 2$ and $d = 1$, for which $K$ does the predator survive?
:::
