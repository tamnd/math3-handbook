---
title: Lagrangian systems on TQ
---

In @sec:lagm-equations the manifold $Q$ lay in $\mathbb{R}^d$, and $L$ came from masses and forces. The equations use neither. They need a manifold $Q$ and a function of positions and velocities, that is a function on the [[tangent-bundle|tangent bundle]] $TQ = \{(p, v) : p \in Q, \, v \in T_pQ\}$ of @def:tgt-tangent-bundle [@arnold1989, §19].

## The definition

::: definition def:lagm-lagrangian (Lagrangian)
Let $Q$ be a smooth manifold. A **Lagrangian** on $Q$ is a smooth function $L \colon TQ \to \mathbb{R}$. A Lagrangian that depends on the time is a smooth function $L \colon TQ \times J \to \mathbb{R}$ with an open interval $J$.
:::

::: lean def:lagm-lagrangian
:::

A chart $q = (q^i)$ of $Q$ gives the natural chart $(q, v) = (q^1, \dots, q^n, v^1, \dots, v^n)$ of $TQ$ (@eq:tgt-natural-chart). In it $L$ is a function $L(q, v, t)$ of $2n + 1$ numbers. A smooth curve $\gamma$ in $Q$ has the lift $t \mapsto (\gamma(t), \gamma'(t))$ in $TQ$, with the coordinates $(q(t), q'(t))$.

::: definition def:lagm-lagrangian-system (Lagrangian system)
A **Lagrangian system** is a pair $(Q, L)$ of a manifold $Q$ and a Lagrangian $L$ on $Q$. A motion of the system is a smooth curve in $Q$ that satisfies Lagrange's equations @eq:lagm-lagrange in each chart that it meets.
:::

::: lean def:lagm-lagrangian-system
:::

::: pitfall pit:lagm-partial (Two kinds of derivative)
In $\partial L/\partial q^i$ and $\partial L/\partial v^i$ the letters $q$ and $v$ are independent coordinates of $TQ$. Take the partial derivatives first. Then put $v = q'(t)$, and then take $d/dt$ along the curve. For $L = q^2 v$ the two sides are $\frac{d}{dt}(q^2) = 2qq'$ and $2qq'$, so every curve is a motion.
:::

::: definition def:lagm-natural-system (Natural mechanical system)
Let $g$ be a [[riemannian-metric|Riemannian metric]] on $Q$ (@def:tlie-riemannian-metric) and $U \colon Q \to \mathbb{R}$ smooth. The Lagrangian system with
$$ L(p, v) = T - U = \tfrac12 \langle v, v \rangle_g - U(p) , \qquad L(q, v) = \tfrac12\sum_{i,j} g_{ij}(q)v^i v^j - U(q) , $$ {#eq:lagm-natural}
is a **natural mechanical system** with the kinetic energy $T = \frac12\lvert v\rvert_g^2$ and the potential energy $U$.
:::

::: lean def:lagm-natural-system
:::

A system of points with a holonomic constraint that does not move, and forces with a potential $U(\mathbf{x})$, is of this kind. For $\mathbf{v}, \mathbf{w} \in T_{\mathbf{x}}Q$ take $\langle\mathbf{v}, \mathbf{w}\rangle_g = \mathbf{v} \cdot m\mathbf{w}$. This is positive definite since all masses are positive, and $g_{ij} = \partial\mathbf{X}/\partial q^i \cdot m \, \partial\mathbf{X}/\partial q^j$. So the kinetic energy is a metric on the configuration space, and the masses are part of the geometry. For the spherical pendulum, @eq:lagm-spherical-l gives $m\ell^2$ times the metric of the unit sphere. Lagrange's equations of a natural system are
$$ \sum_j g_{ij}\,(q^j)'' + \sum_{j,k}\Bigl( \frac{\partial g_{ij}}{\partial q^k} - \frac12\frac{\partial g_{jk}}{\partial q^i} \Bigr)(q^j)'(q^k)' = -\frac{\partial U}{\partial q^i} . $$ {#eq:lagm-natural-equations}

## The chart does not matter

The definition of a motion asks for the equations in each chart. The next theorem shows that one chart near each point is enough.

::: theorem thm:lagm-coordinate-free (Lagrange's equations in two charts)
Let $q$ and $\tilde{q} = \tau(q)$ be the coordinates of two charts of $Q$ with the transition map $\tau$, and let $L(q, v, t)$ and $\tilde{L}(\tilde{q}, \tilde{v}, t)$ be the same Lagrangian in the two natural charts. For a smooth curve in the common domain let
$$ \mathcal{E}_i = \frac{d}{dt}\frac{\partial L}{\partial v^i} - \frac{\partial L}{\partial q^i} , \qquad \tilde{\mathcal{E}}_j = \frac{d}{dt}\frac{\partial\tilde{L}}{\partial\tilde{v}^j} - \frac{\partial\tilde{L}}{\partial\tilde{q}^j} $$
along the curve. Then
$$ \mathcal{E}_i = \sum_{j=1}^n \frac{\partial\tilde{q}^j}{\partial q^i} \, \tilde{\mathcal{E}}_j , \qquad i = 1, \dots, n . $$ {#eq:lagm-covector}
So the curve satisfies Lagrange's equations in one chart exactly when it satisfies them in the other.
:::

::: lean thm:lagm-coordinate-free
:::

By the chain rule (@thm:tgt-chain-rule), $L(q, v, t) = \tilde{L}(\tau(q), D\tau(q)v, t)$. The proof differentiates this formula, and you do it in @exr:lagm-coordinate-free. The last sentence follows from @eq:lagm-covector, since the matrix $D\tau$ is invertible. The rule @eq:lagm-covector is the rule @eq:tgt-covector-change of a covector. So along each curve the numbers $\mathcal{E}_i$ are the components of a covector on $Q$, minus the sum of the known forces and the force of inertia.

Newton's equations do not have this property. In polar coordinates $r'' = 0$ is not the equation of a free point. The free Lagrangian $\frac12 m(r'^2 + r^2\theta'^2)$ gives $r'' = r\theta'^2$, with the right extra term.

## The equations as a vector field

Carry out the derivative $d/dt$ in Lagrange's equations of an $L$ that does not depend on $t$:
$$ \sum_{j=1}^n \frac{\partial^2 L}{\partial v^i \partial v^j}(q^j)'' = \frac{\partial L}{\partial q^i} - \sum_{j=1}^n \frac{\partial^2 L}{\partial v^i \partial q^j}(q^j)' . $$ {#eq:lagm-expanded}
We can solve for the accelerations when the matrix $W(q, v) = (\partial^2 L/\partial v^i \partial v^j)$ is invertible.

::: proposition prop:lagm-second-order-field (A vector field on $TQ$) {lean="none: math3-lean proves this for a configuration space that is an open set of a vector space, not yet for every manifold"}
Let $L$ be a Lagrangian on $Q$ that does not depend on $t$, and let $W$ be invertible at every point of $TQ$, in a natural chart at the point. There is exactly one smooth vector field $Z$ on $TQ$ whose integral curves are the lifts of the motions of $(Q, L)$. In a natural chart
$$ Z = \sum_{i=1}^n v^i\frac{\partial}{\partial q^i} + \sum_{i=1}^n a^i(q, v)\frac{\partial}{\partial v^i} , $$ {#eq:lagm-second-order}
where $a = (a^i)$ solves $\sum_j W_{ij}a^j = \partial L/\partial q^i - \sum_j (\partial^2 L/\partial v^i\partial q^j)v^j$. For each $(p, v) \in TQ$ there is exactly one maximal motion with $\gamma(0) = p$ and $\gamma'(0) = v$.
:::

::: proof
In two natural charts $L(q, v) = \tilde{L}(\tau(q), D\tau(q)v)$, so $W = D\tau^{\mathsf T}\,\tilde{W}\,D\tau$, and the hypothesis does not depend on the chart. By Cramer's rule $a(q, v)$ is smooth. So @eq:lagm-second-order defines a smooth field on the domain of each natural chart. Its integral curves satisfy $(q^i)' = v^i$ and $(v^i)' = a^i(q, v)$. The first equations say that the curve is the lift of $q(t)$, and the second ones are @eq:lagm-expanded. So the integral curves in the chart are the lifts of the motions in the chart.

Let two natural charts contain $(p, v)$. Let $\gamma$ be the motion through $(p, v)$ in the first chart. By @thm:lagm-coordinate-free it is a motion in the second chart. So its lift is an integral curve of both fields, and both have the value $\frac{d}{dt}(\gamma, \gamma')$ at $(p, v)$. The fields agree on the common domain, and they form one field $Z$ on $TQ$. It is unique, since its integral curve through each point is given. The last statement is @thm:vff-integral-curves for $Z$.
:::

A field of the form @eq:lagm-second-order is a second-order vector field: its projection to $Q$ at $(p, v)$ is $v$. For a natural system $W = (g_{ij})$ is positive definite, so the proposition holds. The initial position and velocity then fix the motion. For the double pendulum
$$ W = \begin{pmatrix} 2 & \cos\Delta \\ \cos\Delta & 1 \end{pmatrix} , \qquad \det W = 2 - \cos^2\Delta \ge 1 . $$ {#eq:lagm-double-matrix}
For $L = q^2 v$ of @pit:lagm-partial, $W = 0$, and the initial values fix nothing. When $L$ depends on $t$, the same step gives a system with $t$ on the right side, and @thm:exu-picard-lindelof gives the unique motion.

::: check chk:lagm-tq
1. Find the metric $g$ of the kinetic energy of the double pendulum in the coordinates $\theta_1, \theta_2$, with $m\ell^2 = 1$.
2. For $Q = \mathbb{R}$ and $L = \frac14 v^4$, where is $W$ invertible? Find the motions.
3. A point moves freely on the line. Write its Lagrangian in the coordinate $s$ with $x = e^s$, and check the equation for $s$ with $x'' = 0$.
:::
