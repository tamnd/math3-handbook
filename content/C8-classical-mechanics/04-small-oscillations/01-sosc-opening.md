---
title: Near an equilibrium
---

At its lowest point a pendulum can rest, and a small push gives a small motion. At the highest point it can also rest, but the smallest push makes it fall. This section says which equilibria are of the first kind.

## Where a system can rest

Let $(Q, L)$ be a natural mechanical system with $L = T - U$. The matrix $(g_{ij}(q))$ of the kinetic energy is positive definite, so by @prop:lagm-second-order-field the motions are the integral curves of a smooth vector field $Z$ on $TQ$. A point $p \in Q$ is an equilibrium of the system if the constant curve $\gamma(t) = p$ is a motion. The state of the system is then the point $(p, 0)$ of $TQ$, with the position $p$ and the velocity $0$.

::: proposition prop:sosc-equilibria (Equilibria of a natural system) {lean="none: math3-lean proves this for a configuration space that is an open set of a vector space, not yet for every manifold"}
The point $p \in Q$ is an equilibrium of $L = T - U$ exactly when $p$ is a critical point of $U$, that is $dU(p) = 0$. The zeros of the field $Z$ are the points $(p, 0)$ with $dU(p) = 0$.
:::

You prove this in @exr:sosc-equilibria. The double pendulum of @ex:lagm-double-pendulum has $U = -2\cos\theta_1 - \cos\theta_2$. The critical points have $\sin\theta_1 = \sin\theta_2 = 0$. So there are four equilibria on the torus, with each rod down or up.

## A minimum is stable

Stability is a property of the state, so it speaks about the position and the velocity. The equilibrium $p$ is stable if $(p, 0)$ is a stable equilibrium of $Z$ (@def:lyap-stable) in a natural chart. That is, a start near $p$ with a small velocity gives a motion that stays near $p$ with small velocities, for all $t \ge 0$. Every chart gives the same answer, since a change of charts is continuous in both directions.

::: theorem thm:sosc-lagrange-dirichlet (Lagrange and Dirichlet) {lean="none: math3-lean proves this for a configuration space that is an open set of a vector space, not yet for every manifold"}
If the potential energy $U$ of a natural mechanical system has a strict local minimum at $p$, then $p$ is a stable equilibrium.
:::

This is the **Lagrange-Dirichlet theorem**. The idea is that the energy is a [[lyapunov-function|Lyapunov function]] (@def:lyap-function). Take
$$ V(q, v) = E(q, v) - U(p) = T(q, v) + \bigl( U(q) - U(p) \bigr) $$ {#eq:sosc-lyapunov}
for $q$ near $p$. Both terms are positive or zero. They are both zero only at $(p, 0)$, since the minimum is strict. The energy is constant along each motion, so $\dot{V} = 0$. You write the proof in @exr:sosc-lagrange-dirichlet. @fig:sosc-well shows the reason in one degree of freedom: a motion with a small energy is caught in the well.

::: figure fig:sosc-well {fig=c8-sosc-well width=0.95}
The system $q'' = -U'(q)$ with $U = \frac12q^2 - \frac13q^3$. (a) The potential has a strict minimum at $0$ and a maximum at $1$ with the height $\frac16$. (b) The level curves of $E = \frac12v^2 + U$ for $E = 0.02$, $0.07$ and $0.13$ contain closed curves around $(0, 0)$ (full lines). The level $\frac16$ (dashed) passes through $(1, 0)$. Every motion with $E > \frac16$ escapes.
:::

The Hessian of $U$ gives a quick test. If the matrix of the second derivatives of $U$ at the critical point $p$ is positive definite, then $U$ has a strict local minimum there (@thm:second-derivative-test-rn), and $p$ is stable. For the double pendulum with both rods down this matrix is the diagonal matrix with the entries $2$ and $1$. So this equilibrium is stable.

## A maximum is unstable

::: proposition prop:sosc-maximum-unstable (Instability at a maximum) {lean="none: math3-lean proves this for a configuration space that is an open set of a vector space, not yet for every manifold"}
Let $p$ be a critical point of $U$ whose matrix of second derivatives in a chart is negative definite. Then $p$ is an unstable equilibrium.
:::

::: proof
Take a chart with $q(p) = 0$, and let $U_0$ be the matrix of the second derivatives of $U$ at $0$. We use Chetaev's theorem (@thm:lyap-chetaev) with the function
$$ V(q, v) = \sum_i q^i p_i , \qquad p_i = \frac{\partial L}{\partial v^i} = \sum_j g_{ij}(q)v^j . $$
Along a motion $p_i' = \partial L/\partial q^i$, so
$$ \dot{V} = \sum_i v^i p_i + \sum_i q^i\frac{\partial L}{\partial q^i} = 2T(q, v) + \tfrac12\sum_{i,j,k} q^i\frac{\partial g_{jk}}{\partial q^i}v^j v^k - \sum_i q^i\frac{\partial U}{\partial q^i} . $$
Near $0$ there are constants $c, C > 0$ with $2T \ge c\lVert v\rVert^2$, and the second term is at least $-C\lVert q\rVert\lVert v\rVert^2$. The third term is $-q \cdot U_0q$ plus an error that is $o(\lVert q\rVert^2)$. Since $-U_0$ is positive definite, it is at least $c'\lVert q\rVert^2$ near $0$ for some $c' > 0$. So there is a ball $B_r$ about $(0, 0)$, with its closure in the domain of the chart, such that $\dot{V} > 0$ on $B_r$ except at the center.

Let $G$ be the set of the points of $B_r$ with $V > 0$. It is open. For small $s > 0$ and any $x \ne 0$ the point $(sx, sx)$ lies in $G$, since $V(sx, sx) = s^2\sum g_{ij}(sx)x^i x^j > 0$. So each ball about $(0, 0)$ meets $G$. On $G$ both $V$ and $\dot{V}$ are positive, and at the boundary points of $G$ in $B_r$ we have $V = 0$ by continuity. So $(0, 0)$ is unstable.
:::

The double pendulum with both rods up is unstable by this proposition. At its other two equilibria the Hessian has one positive and one negative entry, and neither result applies. Section 4.3 comes back to them.

::: pitfall pit:sosc-converse (What the theorem does not say)
The minimum must be strict. For $Q = \mathbb{R}$, $L = \frac12v^2$ and $U = 0$, every point is a local minimum. But the motions are $q = a + bt$, and with $b \ne 0$ they leave every bounded neighborhood. So no point is stable.

The converse is false. Let $U(q) = e^{-1/q^2}\cos(1/q)$ for $q \ne 0$ and $U(0) = 0$. This function is smooth, and it takes negative values as near to $0$ as you like, so $0$ is not a local minimum. Still $0$ is stable. At the points $\pm a$ with $a = 1/(2\pi k)$, $k \ge 1$, the potential has the value $h = e^{-1/a^2}$, and $\lvert U\rvert \le h$ between them. A motion that starts between them with an energy less than $h$ never reaches $\pm a$, and $\frac12v^2 = E - U(q) < 2h$. As $k$ grows, both $a$ and $h$ tend to $0$.
:::

::: check chk:sosc-opening
1. Find the equilibria of $L = \frac12v^2 - \frac14(q^2 - 1)^2$ on $\mathbb{R}$, and decide the stability of each.
2. A ball rests on a horizontal table. Its potential energy has a minimum there. Is this equilibrium stable in the sense of @def:lyap-stable?
3. In the proof of @prop:sosc-maximum-unstable, compute $V$ and $\dot{V}$ for the pendulum $L = \frac12v^2 - \cos q$ at its highest point $q = 0$.
:::
