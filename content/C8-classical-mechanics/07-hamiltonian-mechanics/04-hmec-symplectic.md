---
title: Phase space and its canonical form
---

Hamilton's equations have the same form in every natural chart. Behind this is one geometric object on $T^*Q$, the canonical $2$-form of G4.

## The canonical form

We recall three facts. The [[tautological-one-form|tautological one-form]] $\lambda$ on $T^*Q$ is $\sum p_i\,dq^i$ in each natural chart (@def:dfm-tautological-form). The canonical form is $\omega = -d\lambda$. In each natural chart, by @thm:dfm-symplectic-canonical,
$$ \omega = \sum_{i=1}^n dq^i \wedge dp_i . $$ {#eq:hmec-omega}
It is a [[symplectic-form|symplectic form]] (@def:dfm-symplectic-form): it is closed, and $i_X\omega = 0$ holds only for $X = 0$. So a smooth function $H$ has exactly one [[hamiltonian-vector-field|Hamiltonian vector field]] $X_H$, with $i_{X_H}\omega = dH$ (@def:dfm-hamiltonian-field).

::: definition def:hmec-phase-space (Phase space) {lean="none: math3-lean has this definition for a phase space that is an open set of a vector space, not yet for every symplectic manifold"}
The **phase space** of a system with the configuration space $Q$ is the cotangent bundle $T^*Q$ with the form $\omega = -d\lambda$. More generally, a phase space is a manifold $P$ with a symplectic form $\omega$. A Hamiltonian function on it is a smooth function $H$ on $P$, which may also depend on $t$. Its motions are the solutions of $z' = X_H(z)$, where $X_H$ is taken at each time.
:::

For the pendulum $Q = S^1$, and $T^*S^1$ is a cylinder, as in @fig:hmec-cotangent. The angle goes around, and the momentum is the height. The two ends of @fig:hmec-opening at $q = \pm\pi$ are one line on the cylinder, and the two saddles are one point.

::: figure fig:hmec-cotangent {fig=c8-hmec-cotangent width=0.62}
The phase space $T^*S^1$ of the pendulum with levels of $H = \frac12p^2 - \cos q$. Each vertical line is a cotangent space $T_q^*S^1$. The separatrix $H = 1$ passes twice through the state of rest at the top. The shaded swings inside it have the area $16$, and the rotations go around the cylinder.
:::

::: proposition prop:hmec-coordinates (Hamilton's equations without coordinates) {lean="none: math3-lean proves this for a phase space that is an open set of a vector space, not yet for every symplectic manifold"}
1. In each natural chart of $T^*Q$, the solutions of $z' = X_H(z)$ are the solutions of Hamilton's equations @eq:hmec-hamilton. So these equations have the same form in all natural charts.
2. Let $F \colon P \to P'$ be a diffeomorphism of phase spaces with $F^*\omega' = \omega$, and let $H'$ be a function on $P'$. Then $F$ carries the motions of $H' \circ F$ to the motions of $H'$.
:::

::: proof
1. Let $X$ have the components $a^i$ along $q^i$ and $b_i$ along $p_i$. By @eq:hmec-omega, $i_X\omega = \sum(a^i\,dp_i - b_i\,dq^i)$. This is $dH$ exactly when $a^i = \partial H/\partial p_i$ and $b_i = -\partial H/\partial q^i$. The definition of $X_H$ uses no chart.
2. Let $X$ be the Hamiltonian field of $H' \circ F$, and let $Y = F_*X$ be the field on $P'$ that $F$ carries it to. Then $F^*(i_Y\omega') = i_X(F^*\omega') = i_X\omega = d(H' \circ F) = F^*dH'$. Since $F$ is a diffeomorphism, $i_Y\omega' = dH'$, so $Y = X_{H'}$.
:::

::: pitfall pit:hmec-conventions (Signs, and charts of q)
Some books define $\omega = d\lambda = \sum dp_i \wedge dq^i$, or define $X_H$ by $i_{X_H}\omega = -dH$. With both changes Hamilton's equations stay the same. With only one change every arrow turns around. This book uses $\omega = -d\lambda$ and $i_{X_H}\omega = dH$. Also, a new chart of $Q$ changes $p$ with $q$. If you use polar coordinates for $q$ and keep $p_x$ and $p_y$, then @eq:hmec-hamilton is false.
:::

::: example ex:hmec-polar-chart (Polar coordinates on the plane)
On $T^*\mathbb{R}^2$ without the points over $0$, the covector $p_x\,dx + p_y\,dy$ equals $p_r\,dr + p_\theta\,d\theta$. From $x = r\cos\theta$ and $y = r\sin\theta$ we get $p_r = (xp_x + yp_y)/r$ and $p_\theta = xp_y - yp_x$. Since $\lambda$ is one form on $T^*Q$, $dx \wedge dp_x + dy \wedge dp_y = dr \wedge dp_r + d\theta \wedge dp_\theta$ without any more computation.
:::

## A phase space that is not a cotangent bundle

Let $S^2$ be the unit sphere in $\mathbb{R}^3$ with the outward orientation and its area form
$$ \omega_u(a, b) = \det(u, a, b) , \qquad a, b \in T_uS^2 . $$ {#eq:hmec-sphere-form}
It is closed, since it is a $2$-form on a surface. It is symplectic, since $\omega_u(a, u \times a) = \lvert a\rvert^2$.

::: proposition prop:hmec-sphere (The height on the sphere)
Let $n$ be a unit vector and $H(u) = n \cdot u$. On $S^2$ with the form @eq:hmec-sphere-form, $X_H(u) = n \times u$. Its flow over the time $t$ is the rotation about $n$ by the angle $t$, counterclockwise as seen from the tip of $n$. More generally, if $F$ is a smooth function near $S^2$, the field of its restriction is $X_F(u) = \nabla F(u) \times u$. The form $\omega$ is not $d\alpha$ for any $1$-form $\alpha$ on $S^2$.
:::

::: proof
The vector $\nabla F(u) \times u$ is normal to $u$, so it is in $T_uS^2$. For $b \in T_uS^2$,
$$ \det(u, \nabla F \times u, b) = b \cdot \bigl( u \times (\nabla F \times u) \bigr) = b \cdot \bigl( \nabla F - (u \cdot \nabla F)u \bigr) = b \cdot \nabla F = dF(b) . $$
So $i_{X_F}\omega = dF$. For $F(u) = n \cdot u$ the gradient is $n$. The equation $u' = n \times u$ keeps $n \cdot u$, and it turns the part of $u$ normal to $n$ with angular speed $1$ in the positive sense about $n$. If $\omega = d\alpha$, then $\int_{S^2}\omega = 0$ by @thm:stk-stokes, since $S^2$ has no boundary. But the integral is the area $4\pi$.
:::

::: lean prop:hmec-sphere
:::

On $T^*Q$ the canonical form is $-d\lambda$. So the sphere with its area form is not a cotangent bundle with its canonical form. It is still a phase space: every function on it gives a flow, and the theorems of the next two sections hold for it. For $n = e_3$ the proposition agrees with @eq:dfm-rotation-interior, and @fig:hmec-sphere shows the flow.

::: figure fig:hmec-sphere {fig=c8-hmec-sphere width=0.55}
The flow of the height $H(u) = u_3$ on the unit sphere. The levels of $H$ are the circles of latitude. All points turn with the same angular speed about the axis. The shaded region moves to the darker one, and its area stays the same.
:::

The poles are the states of rest, since the gradient of $H$ along the sphere vanishes only there.

::: check chk:hmec-symplectic
1. Find $X_H$ on $T^*\mathbb{R}$ for $H = qp$, and find its flow. Which curves carry the motions?
2. Show that $F(q, p) = (-p, q)$ keeps $dq \wedge dp$. To which function does it carry the motions of $\frac12(p^2 + \nu^2q^2)$?
3. Find the field of $H(u) = \frac12u_3^2$ on the unit sphere. Which points are at rest?
:::
