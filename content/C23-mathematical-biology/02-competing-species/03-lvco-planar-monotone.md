---
title: Planar systems with one sign of influence
---

In @thm:lvco-two-competitors every solution tends to an equilibrium, and none turns around another one. The reason is a sign. When the first species grows, the second one grows less, and the converse also holds. Does this sign by itself forbid cycles in the plane?

## Competitive and cooperative systems

::: definition def:lvco-competitive-system (Competitive and cooperative systems) {lean="none: a definition, with no statement to check"}
Let $W \subseteq \mathbb{R}^2$ be open, and let $\mathbf{F} = (f, g) \colon W \to \mathbb{R}^2$ be of class $C^1$. The system $x' = f(x, y)$, $y' = g(x, y)$ is a **competitive system** if
$$ \frac{\partial f}{\partial y} \le 0 \quad \text{and} \quad \frac{\partial g}{\partial x} \le 0 \qquad \text{at every point of } W , $$
and a **cooperative system** if both derivatives are $\ge 0$ at every point of $W$.
:::

Two competitors @eq:lvco-competition form a competitive system on the open quadrant. Two species that help each other, as a plant and its pollinator, give a cooperative system. A predator and its prey give neither, since the prey helps the predator and the predator harms the prey.

::: theorem thm:lvco-planar-monotone (Solutions are monotone in the end) {lean="none: Mathlib has the solutions of differential equations, but no comparison theorem for linear systems with signs"}
Let the system of @def:lvco-competitive-system be competitive or cooperative, and let $(x(t), y(t))$ be a solution in $W$ that exists for all $t \ge 0$. Then there is a $T \ge 0$ such that $x$ is monotone on $[T, \infty)$ and $y$ is monotone on $[T, \infty)$.
:::

The proof follows the velocity $\mathbf{v}(t) = (x'(t), y'(t))$. The signs of its two coordinates say in which directions $x$ and $y$ move. Call $Q_1, Q_2, Q_3, Q_4$ the four closed quadrants of the plane of $\mathbf{v}$, numbered counterclockwise from $Q_1 = \{ v_1 \ge 0, v_2 \ge 0 \}$.

::: proof
Step 1. The velocity solves a linear system. The solution is of class $C^2$, since $\mathbf{F}$ is of class $C^1$, and by the chain rule $\mathbf{v}' = J(t) \mathbf{v}$, where $J(t) = D\mathbf{F}(x(t), y(t))$ is continuous in $t$.

Step 2. In the cooperative case, $Q_1$ and $Q_3$ trap the velocity. Let $J_{12}, J_{21} \ge 0$, let $t_0 \ge 0$ with $\mathbf{v}(t_0) \in Q_1$, and fix $t_1 > t_0$. For $\varepsilon > 0$ let $\mathbf{u}$ solve
$$ \mathbf{u}' = J(t) \mathbf{u} + \varepsilon (1, 1) , \qquad \mathbf{u}(t_0) = \mathbf{v}(t_0) + \varepsilon (1, 1) . $$
Both coordinates of $\mathbf{u}$ are positive on $[t_0, t_1]$. Otherwise let $s$ be the first time at which one of them, say $u_1$, is $0$. Then $u_1 > 0$ on $[t_0, s)$, so $u_1'(s) \le 0$. But $u_2(s) \ge 0$, so $u_1'(s) = J_{12}(s) u_2(s) + \varepsilon \ge \varepsilon > 0$, which is false. The same argument works for $u_2$. Now $\mathbf{w} = \mathbf{u} - \mathbf{v}$ solves $\mathbf{w}' = J \mathbf{w} + \varepsilon(1, 1)$ with $\lvert \mathbf{w}(t_0) \rvert = \sqrt2 \varepsilon$. Let $L$ bound the norm of $J$ on $[t_0, t_1]$. By Grönwall's inequality, $\lvert \mathbf{w}(t) \rvert \le \sqrt2 \varepsilon (1 + t_1 - t_0) e^{L(t_1 - t_0)}$ there. Let $\varepsilon \to 0$: then $\mathbf{v}(t) \in Q_1$ for $t \in [t_0, t_1]$, and $t_1$ was arbitrary. For $Q_3$, apply this to $-\mathbf{v}$, which solves the same linear system.

Step 3. In the competitive case, $Q_2$ and $Q_4$ trap the velocity. Let $J_{12}, J_{21} \le 0$. Then $\tilde{\mathbf{v}} = (v_1, -v_2)$ solves $\tilde{\mathbf{v}}' = \tilde J \tilde{\mathbf{v}}$ with $\tilde J = \begin{pmatrix} J_{11} & -J_{12} \\ -J_{21} & J_{22} \end{pmatrix}$, whose off-diagonal entries are $\ge 0$. The map $(v_1, v_2) \mapsto (v_1, -v_2)$ exchanges $Q_1$ with $Q_4$ and $Q_2$ with $Q_3$, so Step 2 for $\tilde{\mathbf{v}}$ is the claim.

Step 4. The end. Take the cooperative case. If $\mathbf{v}(t_0) \in Q_1 \cup Q_3$ for some $t_0$, then by Step 2 the velocity stays in that quadrant, and both coordinates are monotone on $[t_0, \infty)$. Otherwise $v_1 v_2 < 0$ for all $t \ge 0$. The velocity is continuous and never meets an axis, so it stays in the open $Q_2$ or in the open $Q_4$, and again $x$ and $y$ are monotone. The competitive case is the same with $Q_2 \cup Q_4$ in place of $Q_1 \cup Q_3$.
:::

In a competitive system the velocity can pass from $Q_1$ or $Q_3$ into $Q_2$ or $Q_4$, but never back. So, in all, one of $x'$ and $y'$ changes its sign at most once, and the other one never does (@fig:lvco-velocity).

::: corollary cor:lvco-planar-convergence (Convergence and no cycles) {lean="none: depends on the theorem above, which is not in Mathlib"}
Let the system of @def:lvco-competitive-system be competitive or cooperative.

1. Let a solution exist for all $t \ge 0$, and let it be bounded. Then it has a limit $\mathbf{p}$ as $t \to \infty$. If $\mathbf{F}$ extends to a function that is continuous on $W \cup \{\mathbf{p}\}$, then $\mathbf{F}(\mathbf{p}) = \mathbf{0}$.
2. The system has no periodic orbit in $W$ other than an equilibrium.
:::

::: proof
1. By @thm:lvco-planar-monotone each coordinate is monotone and bounded on some $[T, \infty)$, so it has a limit. Let $\mathbf{F}(\mathbf{p}) = (c_1, c_2)$ for the continuous extension, and suppose that $c_1 > 0$. For $t \ge T'$ large we have $x'(t) = f(x(t), y(t)) \ge c_1/2$, so $x(t) \ge x(T') + c_1 (t - T')/2 \to \infty$, which is false. The cases $c_1 < 0$ and $c_2 \ne 0$ are the same.
2. Let $(x, y)$ be a solution with a period $\tau > 0$. By @thm:lvco-planar-monotone, $x$ is monotone on some $[T, \infty)$. A monotone function with a period is constant, so $x$ is constant, and so is $y$. Then the orbit is one point, an equilibrium.
:::

::: example ex:lvco-velocity (One turn of the velocity)
Take two competitors with $a = b = 0.5$ and $\rho = 1$, and the start $(0.1, 0.9)$. At the start $x' = 0.1 \cdot (1 - 0.1 - 0.45) = 0.045$ and $y' = 0.9 \cdot (1 - 0.9 - 0.05) = 0.045$, so the velocity lies in $Q_1$ and both species grow. The limit is $E = (2/3, 2/3)$, which is below $0.9$, so $y'$ must turn negative. By the remark after the proof it turns only once. The program finds the turn at $t = 1.088$, where $(x, y) = (0.1571, 0.9214)$ and $x' = 0.0601$. At $t = 10$ the state is $(0.6233, 0.7055)$. After the turn $x$ increases and $y$ decreases for all time, and the velocity stays in $Q_4$.
:::

::: figure fig:lvco-velocity {fig=c23-lvco-velocity width=0.7}
The velocity $(x', y')$ of the solution of @ex:lvco-velocity, in the plane of the velocity. It starts in $Q_1$ at $(0.045, 0.045)$, crosses the axis $v_2 = 0$ once into $Q_4$, and tends to $\mathbf{0}$ without leaving $Q_4$. In a competitive system $Q_2$ and $Q_4$ trap the velocity.
:::

::: pitfall pit:lvco-mixed-signs (A predator and its prey)
The theorem needs one sign for both off-diagonal derivatives. The Lotka-Volterra system $x' = x(1 - y)$, $y' = y(x - 1)$ of @def:phpl-lotka-volterra has $\partial x'/\partial y = -x < 0$ and $\partial y'/\partial x = y > 0$ in the open quadrant. Its orbits are closed curves around $(1, 1)$ (@thm:phpl-lotka-volterra), so no coordinate of a nonconstant solution is monotone in the end. The field is of class $C^1$ on an open set, so only the sign hypothesis fails.
:::

## Three dimensions

The proof used the plane twice: a velocity with two coordinates has four quadrants, and two of them trap it. In $\mathbb{R}^3$ a competitive system is defined in the same way, with all six off-diagonal derivatives $\le 0$, but the conclusion fails. The three competitors of @sec:lvco-may-leonard form a competitive system, and for $\alpha + \beta = 2$ they have closed orbits.

Hirsch studied competitive and cooperative systems in $n$ dimensions. The abstract of his paper reports that in dimension 2 every trajectory is eventually monotone [@hirsch1982]. It also reports that in dimension 3 a compact limit set without an equilibrium is a closed orbit or a cylinder of closed orbits. We state this result of dimension 3 for the orientation of the reader and do not prove it. We have seen only the abstract, so we do not give the exact hypotheses of the paper.

::: check chk:lvco-planar-monotone
1. Is the system $x' = x(2 - x + y)$, $y' = y(1 - y + x/2)$ competitive, cooperative or neither on the open quadrant?
2. A solution of a cooperative system has $x'(0) = 1$ and $y'(0) = 2$. Can $x$ decrease at a later time?
3. Explain why part 2 of @cor:lvco-planar-convergence also follows from part 1 together with the fact that a periodic solution is bounded.
:::
