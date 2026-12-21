---
title: Maximal solutions
---

The local theorem gives a solution on an interval that depends on a box. A larger box, or a box around a later point of the solution, gives a longer interval. This section puts all these pieces together into one solution on the largest possible interval. Throughout, $\mathbf{f} \colon U \to \mathbb{R}^n$ is continuous and locally Lipschitz in $\mathbf{x}$.

## Gluing

::: lemma lem:exu-gluing (Solutions glue)
Let $\mathbf{x}$ and $\mathbf{y}$ be solutions of @eq:exu-system on intervals $J_1$ and $J_2$, and let $\mathbf{x}(\tau) = \mathbf{y}(\tau)$ for one $\tau \in J_1 \cap J_2$. Then the map $\mathbf{z}$ on $J_1 \cup J_2$ with $\mathbf{z} = \mathbf{x}$ on $J_1$ and $\mathbf{z} = \mathbf{y}$ on $J_2$ is well defined, and it is a solution.
:::

::: proof
By @lem:exu-uniqueness, $\mathbf{x} = \mathbf{y}$ on $J_1 \cap J_2$, so $\mathbf{z}$ is well defined. The two intervals meet, so $J_1 \cup J_2$ is an interval. Let $\mathbf{x}_0 = \mathbf{z}(\tau)$ and let $t \in J_1 \cup J_2$. If $t \in J_1$, then the interval between $\tau$ and $t$ lies in $J_1$, where $\mathbf{z} = \mathbf{x}$, and the integral equation for $\mathbf{x}$ gives
$$ \mathbf{z}(t) = \mathbf{x}_0 + \int_\tau^t \mathbf{f}(s, \mathbf{z}(s)) \, ds . $$
If $t \in J_2$, the same holds with $\mathbf{y}$. So $\mathbf{z}$ satisfies the integral equation on $J_1 \cup J_2$. On each interval between $\tau$ and a point $t$ the map $\mathbf{z}$ equals $\mathbf{x}$ or $\mathbf{y}$, so it is continuous there, and so it is continuous on $J_1 \cup J_2$. By @lem:ode-integral-equation, $\mathbf{z}$ is a solution.
:::

@fig:exu-gluing shows the lemma for $y' = y^2 - t$, the running example of Chapter 1. Two solutions on overlapping intervals take the same value at $t = 0$, and together they give a solution on the union of the intervals.

::: figure fig:exu-gluing {fig=n4-exu-gluing width=0.75}
Two solutions of $y' = y^2 - t$ with $y(0) = 0.5$: one on $[-2, 0.5]$ (blue, solid) and one on $[-0.5, 4]$ (orange, dashed). The bars under the axis show the two intervals. On the shaded overlap $[-0.5, 0.5]$ the solutions agree, and together they form one solution on $[-2, 4]$.
:::

## The maximal solution

::: definition def:exu-maximal (Maximal solution)
A solution $\mathbf{x} \colon J \to \mathbb{R}^n$ of @eq:exu-system is a **maximal solution** if there is no solution on an interval $\tilde J \supsetneq J$ that agrees with $\mathbf{x}$ on $J$. Its interval $J$ is then the **maximal interval** of the solution.
:::

::: lean def:exu-maximal
:::

So a maximal solution can not be extended. The next theorem says that each point of $U$ lies on the graph of exactly one maximal solution, and that every other solution through the point is a part of it.

::: theorem thm:exu-maximal (The maximal solution)
Let $\mathbf{f}$ be continuous and locally Lipschitz in $\mathbf{x}$ on the open set $U$, and let $(t_0, \mathbf{x}_0) \in U$. Then:

1. There is exactly one maximal solution $\mathbf{x}$ with $\mathbf{x}(t_0) = \mathbf{x}_0$.
2. Its maximal interval is open: $J = (\omega_-, \omega_+)$ with $-\infty \le \omega_- < t_0 < \omega_+ \le \infty$.
3. Each solution of the problem @eq:exu-system, @eq:exu-initial is the restriction of $\mathbf{x}$ to a subinterval of $J$.
:::

::: proof
Let $J$ be the union of the intervals of all solutions of the problem. By @thm:exu-picard-lindelof there is at least one, so $J$ is an interval that contains $t_0$ and more than one point. For $t \in J$, let $\mathbf{x}(t) = \mathbf{y}(t)$, where $\mathbf{y}$ is any solution of the problem defined at $t$. Two such solutions agree at $t_0$, so they agree at $t$ by @lem:exu-uniqueness, and $\mathbf{x}$ is well defined.

For each $t \in J$, take a solution $\mathbf{y}$ of the problem defined at $t$. Its interval contains $t_0$ and $t$, and on the interval between them $\mathbf{x} = \mathbf{y}$. So $\mathbf{x}$ is continuous on each interval between $t_0$ and a point of $J$, hence on $J$, and it satisfies the integral equation @eq:exu-integral at $t$. By @lem:ode-integral-equation, $\mathbf{x}$ is a solution on $J$. Each solution of the problem has its interval in $J$ and agrees with $\mathbf{x}$ there, which is part 3.

The solution $\mathbf{x}$ is maximal: a solution on a larger interval that agrees with $\mathbf{x}$ would be a solution of the problem, and its interval would lie in $J$. A second maximal solution of the problem is a restriction of $\mathbf{x}$ by part 3, and since it is maximal it is $\mathbf{x}$. This proves part 1.

For part 2, suppose that $J$ contains its right end $\omega_+$. Then $(\omega_+, \mathbf{x}(\omega_+)) \in U$, and @thm:exu-picard-lindelof gives a solution $\mathbf{y}$ on $[\omega_+ - h, \omega_+ + h]$ with $\mathbf{y}(\omega_+) = \mathbf{x}(\omega_+)$. By @lem:exu-gluing, $\mathbf{x}$ and $\mathbf{y}$ glue to a solution of the problem on $J \cup [\omega_+, \omega_+ + h]$, which is larger than $J$. This contradicts the definition of $J$. The left end is the same.
:::

The ends $\omega_-$ and $\omega_+$ depend on the initial point. When we need to show this, we write $J(t_0, \mathbf{x}_0)$ for the maximal interval. The theorem gives a function on all of $U$: through each point passes exactly one maximal solution. The graphs of two maximal solutions are equal or disjoint, since a common point makes them solutions of the same initial value problem. So the graphs of the maximal solutions fill $U$ without crossing, as the solutions in the direction fields of Chapter 1 do.

::: example ex:exu-quadratic-maximal (The maximal solutions of $y' = y^2$)
For $y' = y^2$ on $U = \mathbb{R}^2$ and $y(0) = c$, separation of variables gives $y = c/(1 - ct)$ for $c \ne 0$. For $c > 0$ this is a solution on $(-\infty, 1/c)$, and it tends to $\infty$ as $t \to 1/c$, so it can not be continued past $1/c$. Its maximal interval is $(-\infty, 1/c)$. For $c < 0$ the maximal interval is $(1/c, \infty)$, and for $c = 0$ the solution $y = 0$ lives on $\mathbb{R}$. The formula $c/(1 - ct)$ for $c > 0$ also defines a function on $(1/c, \infty)$. That function is a different maximal solution, through the point $(2/c, -c)$, for example.
:::

The example shows the two ways in which the formula of a solution can mislead. It gives the interval only after we find where the solution stops, and it can join two maximal solutions into one expression, as @pit:foe-general-solution warned.

::: check chk:exu-maximal
1. Find the maximal solution of $y' = -y^2$, $y(0) = 1$, and its maximal interval.
2. Let $\mathbf{x}$ be a maximal solution on $(\omega_-, \omega_+)$ and $t_1 \in (\omega_-, \omega_+)$. Why is $\mathbf{x}$ also the maximal solution through $(t_1, \mathbf{x}(t_1))$?
3. Why can a maximal interval not be of the form $(\omega_-, \omega_+]$?
:::
