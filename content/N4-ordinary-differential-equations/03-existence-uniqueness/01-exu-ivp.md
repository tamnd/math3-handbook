---
title: The initial value problem for systems
---

N1 and N3 proved the theorem of Picard and Lindelöf in two forms. N1 proved it for one equation on a short interval (@thm:picard-lindelof), and N3 for a system on a box where the right side is bounded and Lipschitz (@thm:cmap-picard-local). Both forms ask for the data on a box around the initial point. The equations of this book are given on other sets: the pendulum on all of $\mathbb{R}^2$, a population model on a quadrant, an equation with a square root on a half plane. This section fixes the setting for the whole chapter.

## Systems on an open set

Let $U$ be an open set of $\mathbb{R} \times \mathbb{R}^n$, and let $\mathbf{f} \colon U \to \mathbb{R}^n$ be continuous. We study the system
$$ \mathbf{x}' = \mathbf{f}(t, \mathbf{x}) . $$ {#eq:exu-system}
A solution is a differentiable map $\mathbf{x} \colon J \to \mathbb{R}^n$ on an interval $J$ with more than one point, such that $(t, \mathbf{x}(t)) \in U$ and $\mathbf{x}'(t) = \mathbf{f}(t, \mathbf{x}(t))$ for all $t \in J$. At an end point of $J$ that lies in $J$ the derivative is one-sided. The set of the points $(t, \mathbf{x}(t))$ is the graph of the solution, and it lies in $U$. For a point $(t_0, \mathbf{x}_0) \in U$, the initial value problem asks for a solution with $t_0 \in J$ and
$$ \mathbf{x}(t_0) = \mathbf{x}_0 . $$ {#eq:exu-initial}
A solution is continuous, so $t \mapsto \mathbf{f}(t, \mathbf{x}(t))$ is continuous, and so is $\mathbf{x}'$. Every solution is of class $C^1$.

We give $\mathbb{R}^n$ a norm $\lVert \cdot \rVert$. All norms on $\mathbb{R}^n$ are equivalent (@prop:nsp-norms-equivalent), so each statement of the chapter that uses a norm holds for all norms, with other constants. N3 used the max norm, and in the plane the Euclidean norm is often more natural. The integral of a continuous map $\mathbf{v} \colon [a, b] \to \mathbb{R}^n$ is the vector of the integrals of its coordinates, and $\lVert \int_a^b \mathbf{v} \rVert \le \int_a^b \lVert \mathbf{v} \rVert$ for each norm, since the inequality holds for the Riemann sums and passes to the limit.

As in N1 and N3, the system is equivalent to an integral equation. Let $\mathbf{x} \colon J \to \mathbb{R}^n$ be continuous with its graph in $U$, and let $t_0 \in J$. Then $\mathbf{x}$ solves @eq:exu-system and @eq:exu-initial exactly when
$$ \mathbf{x}(t) = \mathbf{x}_0 + \int_{t_0}^{t} \mathbf{f}(s, \mathbf{x}(s)) \, ds \qquad (t \in J) . $$ {#eq:exu-integral}
This is @lem:ode-integral-equation for each coordinate. The integral form is the one we use in proofs: it needs only continuity, and it turns estimates of $\mathbf{f}$ into estimates of $\mathbf{x}$.

An equation of order $n$ is a system of the form @eq:exu-system, as in Chapter 2. For the pendulum $\theta'' = -\sin \theta$, the coordinates $x_1 = \theta$ and $x_2 = \theta'$ give
$$ x_1' = x_2 , \qquad x_2' = -\sin x_1 , $$ {#eq:exu-pendulum}
with $U = \mathbb{R} \times \mathbb{R}^2$. The right side does not depend on $t$. Such systems are autonomous, as in Chapter 1, and @sec:exu-flow studies them.

## Lipschitz conditions

N3 asked for a Lipschitz condition in $\mathbf{x}$ on the whole strip $[a, b] \times \mathbb{R}^n$ (@eq:cmap-lipschitz), or on a box. Few nonlinear systems satisfy the first, and the second depends on the box. The natural condition is local.

::: definition def:exu-locally-lipschitz (Locally Lipschitz)
The map $\mathbf{f} \colon U \to \mathbb{R}^n$ is **locally Lipschitz** in $\mathbf{x}$ if each point of $U$ has a neighbourhood $V \subseteq U$ and a number $L \ge 0$ with
$$ \lVert \mathbf{f}(t, \mathbf{x}) - \mathbf{f}(t, \mathbf{y}) \rVert \le L \, \lVert \mathbf{x} - \mathbf{y} \rVert \qquad \text{for all } (t, \mathbf{x}), (t, \mathbf{y}) \in V . $$
:::

::: lean def:exu-locally-lipschitz
:::

The constant $L$ may change from point to point. The function $f(t, x) = x^2$ on $\mathbb{R}^2$ is locally Lipschitz, since $|x^2 - y^2| = |x + y| \, |x - y| \le 2R |x - y|$ for $|x|, |y| \le R$. It does not satisfy a Lipschitz condition on any strip $[a, b] \times \mathbb{R}$. The function $f(t, x) = |x|^{2/3}$ is not locally Lipschitz: near a point $(t, 0)$ the quotient $|x|^{2/3}/|x| = |x|^{-1/3}$ is unbounded. @sec:exu-peano shows what goes wrong for this function.

The condition holds for all smooth right sides. For a map $\mathbf{f}$ on $U$ we write $D_{\mathbf{x}}\mathbf{f}(t, \mathbf{x})$ for the $n \times n$ matrix of the partial derivatives $\partial f_i/\partial x_j$ at $(t, \mathbf{x})$.

::: proposition prop:exu-c1-lipschitz (Smooth fields are locally Lipschitz)
Let the partial derivatives $\partial f_i / \partial x_j$ exist and be continuous on $U$. Then $\mathbf{f}$ is locally Lipschitz in $\mathbf{x}$.
:::

::: proof
Let $(t_0, \mathbf{x}_0) \in U$. Since $U$ is open, there are $a, r > 0$ such that the set $V = [t_0 - a, t_0 + a] \times \bar B$ lies in $U$, where $\bar B$ is the closed ball of radius $r$ about $\mathbf{x}_0$. The set $V$ is closed and bounded, so it is compact (@thm:cpt-heine-borel). The function $(t, \mathbf{x}) \mapsto \lVert D_{\mathbf{x}}\mathbf{f}(t, \mathbf{x}) \rVert$ is continuous, so it has a maximum $L$ on $V$ (@thm:mcont-extreme-value). Fix $t$ with $|t - t_0| \le a$. The map $\mathbf{x} \mapsto \mathbf{f}(t, \mathbf{x})$ is differentiable on a neighbourhood of the ball $\bar B$, since its partial derivatives are continuous, and the ball is convex. By @cor:chain-convex-lipschitz, applied to the open ball of radius $r$ and then extended to its closure by continuity, $\lVert \mathbf{f}(t, \mathbf{x}) - \mathbf{f}(t, \mathbf{y}) \rVert \le L \lVert \mathbf{x} - \mathbf{y} \rVert$ for $\mathbf{x}, \mathbf{y} \in \bar B$. The interior of $V$ is a neighbourhood of $(t_0, \mathbf{x}_0)$ with this constant.
:::

::: lean prop:exu-c1-lipschitz
:::

The pendulum @eq:exu-pendulum has $D_{\mathbf{x}}\mathbf{f} = \begin{bmatrix} 0 & 1 \\ -\cos x_1 & 0 \end{bmatrix}$, with the operator norm at most $1$ for the Euclidean norm. The bound holds on all of $\mathbb{R}^2$, which is convex, so the pendulum satisfies a Lipschitz condition with $L = 1$ on the whole plane. A linear system $\mathbf{x}' = A(t)\mathbf{x} + \mathbf{b}(t)$ with continuous coefficients has $D_{\mathbf{x}}\mathbf{f} = A(t)$, so it satisfies a Lipschitz condition on each strip $[a, b] \times \mathbb{R}^n$.

A neighbourhood is a local object. The proofs of the next sections need a constant on larger sets: on the box of the local theorem, and on a compact set that a solution may leave.

::: lemma lem:exu-compact-lipschitz (A constant on each compact set)
Let $\mathbf{f}$ be continuous and locally Lipschitz in $\mathbf{x}$ on $U$, and let $K \subseteq U$ be compact. Then there is a number $L$ with $\lVert \mathbf{f}(t, \mathbf{x}) - \mathbf{f}(t, \mathbf{y}) \rVert \le L \lVert \mathbf{x} - \mathbf{y} \rVert$ for all $(t, \mathbf{x}), (t, \mathbf{y}) \in K$.
:::

::: proof
Suppose there is no such $L$. Then for each $k$ there are points $(t_k, \mathbf{x}_k)$ and $(t_k, \mathbf{y}_k)$ of $K$ with
$$ \lVert \mathbf{f}(t_k, \mathbf{x}_k) - \mathbf{f}(t_k, \mathbf{y}_k) \rVert > k \lVert \mathbf{x}_k - \mathbf{y}_k \rVert . $$
The continuous map $\lVert \mathbf{f} \rVert$ has a maximum $M$ on $K$, so the left side is at most $2M$, and $\lVert \mathbf{x}_k - \mathbf{y}_k \rVert < 2M/k$. Since $K$ is compact, a subsequence of $(t_k, \mathbf{x}_k)$ converges to a point $(t^*, \mathbf{x}^*) \in K$ (@thm:cpt-sequential-equivalence). Along this subsequence $(t_k, \mathbf{y}_k)$ converges to the same point. Let $V$ and $L_V$ be a neighbourhood and a constant for $(t^*, \mathbf{x}^*)$ as in @def:exu-locally-lipschitz. For large $k$ in the subsequence both points lie in $V$, and then the left side is at most $L_V \lVert \mathbf{x}_k - \mathbf{y}_k \rVert$. This contradicts the inequality for $k > L_V$.
:::

The two conditions differ only in where the constant lives. Each map that is locally Lipschitz satisfies a Lipschitz condition on each compact set of $U$, and conversely a Lipschitz condition on a neighbourhood of each point is the definition. A map such as $|x|$ is locally Lipschitz but not differentiable at $0$, so @prop:exu-c1-lipschitz gives a sufficient condition, not a necessary one.

::: check chk:exu-ivp
1. Write the equation $y'' = t y - (y')^3$ as a system of the form @eq:exu-system, and compute $D_{\mathbf{x}}\mathbf{f}$.
2. Is $f(t, x) = t\sqrt{|x|}$ locally Lipschitz in $x$ on $\mathbb{R}^2$? Is it on the set $x > 0$?
3. Find a Lipschitz constant for $f(t, x) = \sin(tx)$ on the strip $[-2, 2] \times \mathbb{R}$.
:::
