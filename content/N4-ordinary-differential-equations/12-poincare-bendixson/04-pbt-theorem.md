---
title: The Poincaré-Bendixson theorem
---

We can now prove the main theorem. Poincaré found it for analytic fields with finitely many equilibria in 1881, and Bendixson gave the general proof in 1901.

::: theorem thm:pbt-poincare-bendixson (Poincaré-Bendixson theorem)
Let $\mathbf{f} \colon W \to \mathbb{R}^2$ be of class $C^1$ on an open set $W \subseteq \mathbb{R}^2$. Let the solution of $\boldsymbol{\xi}$ lie in a compact set $K \subseteq W$ for all $t \ge 0$, and let $\omega(\boldsymbol{\xi})$ contain no equilibrium. Then $\omega(\boldsymbol{\xi})$ is a periodic orbit.
:::

::: proof
By @thm:pbt-limit-set the set $\Omega = \omega(\boldsymbol{\xi})$ is nonempty, compact, connected and invariant.

*$\Omega$ contains a periodic orbit.* Take $\mathbf{y} \in \Omega$. Its solution lies in $\Omega$ for all $t \in \mathbb{R}$, so $\omega(\mathbf{y})$ is nonempty, and $\omega(\mathbf{y}) \subseteq \Omega$ since $\Omega$ is closed. Take $\mathbf{z} \in \omega(\mathbf{y})$. It is not an equilibrium, so it lies on a transversal $L$. By @lem:pbt-flow-box the solution of $\mathbf{y}$ meets $L$ at arbitrarily late times, at points that tend to $\mathbf{z}$. These points lie in the orbit of $\mathbf{y}$, so in $\Omega$, and $\Omega \cap L$ has at most one point by @prop:pbt-one-crossing. So the solution of $\mathbf{y}$ passes through $\mathbf{z}$ at two different times. It is not constant, so it is periodic (@exr:exu-periodic). Let $\Gamma$ be its orbit, a periodic orbit in $\Omega$.

*$\Omega = \Gamma$.* Suppose not. The set $\Gamma$ is compact, so it is closed in $\Omega$, and since $\Omega$ is connected it is not open in $\Omega$. So there are points $\mathbf{w}_k \in \Omega \setminus \Gamma$ with $\mathbf{w}_k \to \mathbf{w} \in \Gamma$. Take a transversal $L$ through $\mathbf{w}$ and a flow box $\Psi$ at $\mathbf{w}$. For large $k$ the point $\mathbf{w}_k$ lies in the box, so $\varphi_{u}(\mathbf{w}_k) \in L$ for some small $u$. This point lies in $\Omega$, since $\Omega$ is invariant, and it is not $\mathbf{w}$, since the orbit of $\mathbf{w}_k$ is not $\Gamma$ and distinct orbits are disjoint. So $\Omega \cap L$ contains two points, against @prop:pbt-one-crossing.
:::

By @thm:pbt-limit-set, the distance from $\varphi_t(\boldsymbol{\xi})$ to the periodic orbit $\Gamma = \omega(\boldsymbol{\xi})$ tends to $0$. Either $\boldsymbol{\xi} \in \Gamma$, or the solution spirals towards $\Gamma$: its crossings with a transversal at a point of $\Gamma$ form a monotone sequence that tends to that point. In the second case no other periodic orbit passes between two consecutive crossings, since it would have to cross the segment between them, and the solution could not pass it. So $\Gamma$ has no other periodic orbit near it on the side of $\boldsymbol{\xi}$. @sec:pbt-poincare-map measures how fast the solutions approach it. @fig:pbt-proof shows the two steps of the proof.

::: figure fig:pbt-proof {fig=n4-pbt-proof panels=2 width=1.0}
The proof of @thm:pbt-poincare-bendixson for the van der Pol system with $\mu = 0.3$. (a) The solution from $(0.1, 0)$ crosses the transversal $L$ on the positive $x$ axis at points that increase to the crossing point of the cycle (accent). (b) The solution from $(4, 0)$ crosses it at points that decrease to the same point. In each panel the limit set meets $L$ once.
:::

## Limit sets with equilibria

When $\omega(\boldsymbol{\xi})$ contains equilibria, it need not be a periodic orbit. @fig:pbt-omega shows two other cases, a point and a cycle of saddles. When there are finitely many equilibria, these are all the cases.

::: corollary cor:pbt-general (Limit sets in the plane)
Let the solution of $\boldsymbol{\xi}$ lie in a compact set $K \subseteq W$ for all $t \ge 0$, and let $K$ contain finitely many equilibria. Then one of the following holds.

1. $\omega(\boldsymbol{\xi})$ is one equilibrium.
2. $\omega(\boldsymbol{\xi})$ is a periodic orbit.
3. $\omega(\boldsymbol{\xi})$ consists of finitely many equilibria together with orbits $\Gamma$ whose $\alpha$-limit set and $\omega$-limit set are each one of these equilibria.
:::

::: proof
Let $\Omega = \omega(\boldsymbol{\xi})$. If $\Omega$ contains no equilibrium, it is a periodic orbit by @thm:pbt-poincare-bendixson. If it contains only equilibria, it is a finite set that is connected, so it is one point. Otherwise $\Omega$ contains equilibria and a point $\mathbf{y}$ that is not one.

We show that $\omega(\mathbf{y})$ is an equilibrium. It is a nonempty, compact and connected subset of $\Omega$. Suppose that it contains a point $\mathbf{z}$ that is not an equilibrium. As in the first step of the last proof, $\mathbf{y}$ lies on a periodic orbit $\Gamma \subseteq \Omega$. The equilibria in $K$ are finitely many and none is on the compact set $\Gamma$, so they have a positive distance from $\Gamma$. In the second step of the last proof the points $\mathbf{w}_k$ near $\Gamma$ are then not equilibria, and their orbits meet a transversal through $\mathbf{w}$, so that step gives $\Omega = \Gamma$. This contradicts the presence of an equilibrium in $\Omega$. So $\omega(\mathbf{y})$ consists of equilibria, and being connected and finite, it is one equilibrium. The same argument for the field $-\mathbf{f}$ shows that $\alpha(\mathbf{y})$ is one equilibrium.
:::

The third case is the cycle of saddles of @eq:pbt-saddle-cycle. It also occurs for a single saddle with a homoclinic orbit, an orbit that leaves the saddle and comes back to it; the solutions inside the loop can wind towards the loop and the saddle.

The theorem is special to the plane. Its proof used the Jordan curve theorem, which has no analogue for curves in $\mathbb{R}^3$: a closed curve does not separate space, and an orbit can pass by a segment it has crossed before. @sec:pbt-next shows what happens instead.

::: check chk:pbt-theorem
1. Which hypothesis of @thm:pbt-poincare-bendixson fails for the solution from $(\pi/2, 1.2)$ in @fig:pbt-omega (c)?
2. A bounded solution of a planar system with no equilibria at all: what can its $\omega$-limit set be?
3. Why does @thm:pbt-poincare-bendixson not apply to the solution from $(1, 0)$ of $x' = 1$, $y' = 0$?
:::
