---
title: Brackets without a form
---

The equation $f' = \{f, H\}$ needs a bracket and a function. It does not need a symplectic form. The space of angular momenta of a rigid body has dimension $3$, so it has no symplectic form. But it has a bracket, and Euler's equations have the form $f' = \{f, H\}$.

::: definition def:hflw-poisson-manifold (Poisson manifold) {lean="none: Mathlib has no Poisson manifolds"}
A **Poisson manifold** is a manifold $P$ with a map $\{\cdot, \cdot\}$ that gives a smooth function $\{f, g\}$ for each two smooth functions on $P$. The map is bilinear over $\mathbb{R}$ and skew, and it satisfies the rule of Leibniz and Jacobi's identity, as in rules 2 and 3 of @prop:hflw-bracket-rules.
:::

By the rule of Leibniz $f \mapsto \{f, H\}$ is a derivation of $C^\infty(P)$. So it is a vector field (@prop:vff-derivation), and we call it the Hamiltonian field $X_H$ of $H$, as before:
$$ X_Hf = \{f, H\} . $$ {#eq:hflw-poisson-field}
Hence $\{f, g\}(x)$ depends only on $df_x$ and $dg_x$. There is a skew bilinear form $\pi_x$ on $T_x^*P$ with $\{f, g\}(x) = \pi_x(df_x, dg_x)$. The family $\pi$ is called the *bivector* of the bracket. The rank of $\pi_x$ is the *rank* of $P$ at $x$. It is the dimension of the space of all $X_H(x)$, and it is even. A function $C$ with $\{C, f\} = 0$ for all $f$ is called a *Casimir function*. It is constant along each Hamiltonian flow.

- A symplectic manifold is a Poisson manifold, and its rank is $\dim M$ at each point.
- Each manifold has the bracket $0$. The rank is $0$, and all functions are Casimir functions.
- On $M \times \mathbb{R}$ with a symplectic $M$, take the bracket of $M$ for each fixed value of the last coordinate $s$. The rank is $\dim M$ and $s$ is a Casimir function.

## Jacobi's identity for linear functions

For a bracket that is given by a formula, the work is in Jacobi's identity. It is an identity for all functions, but it is enough to test it on coordinates.

::: lemma lem:hflw-jacobiator (Jacobi's identity on coordinates) {lean="none: Mathlib has no Poisson manifolds"}
Let $\{\cdot, \cdot\}$ be bilinear and skew, and let it satisfy the rule of Leibniz. Let
$$ J(f, g, k) = \{f, \{g, k\}\} + \{g, \{k, f\}\} + \{k, \{f, g\}\} . $$ {#eq:hflw-jacobiator}
Then $J(f, g, k)(x)$ depends only on $df_x$, $dg_x$ and $dk_x$. So $J = 0$ if at each point $x$ it is $0$ for functions whose differentials span $T_x^*P$.
:::

::: proof
The function $J$ changes its sign if two arguments are exchanged. So it is enough to show that $J$ is a derivation in $k$. We expand $J(f, g, hk)$ by the rule of Leibniz:
$$ \begin{aligned} \{f, \{g, hk\}\} &= h\{f, \{g, k\}\} + \{f, h\}\{g, k\} + k\{f, \{g, h\}\} + \{f, k\}\{g, h\} , \\ \{g, \{hk, f\}\} &= h\{g, \{k, f\}\} + \{g, h\}\{k, f\} + k\{g, \{h, f\}\} + \{g, k\}\{h, f\} , \\ \{hk, \{f, g\}\} &= h\{k, \{f, g\}\} + k\{h, \{f, g\}\} . \end{aligned} $$
The four products of two brackets cancel in pairs, because $\{f, h\} = -\{h, f\}$ and $\{k, f\} = -\{f, k\}$. So $J(f, g, hk) = hJ(f, g, k) + kJ(f, g, h)$. A derivation is a vector field, so its value at $x$ depends only on the differential at $x$. Thus $J(\cdot, \cdot, \cdot)(x)$ is a trilinear form on $T_x^*P$, and it is $0$ if it is $0$ on a spanning set.
:::

Let $\mathfrak{g}$ be a [[lie-algebra|Lie algebra]] of finite dimension with the dual space $\mathfrak{g}^*$. For a function $f$ on $\mathfrak{g}^*$ the differential $d_\eta f$ at $\eta$ is a linear form on $\mathfrak{g}^*$, so it is an element of $\mathfrak{g}$. An element $\xi \in \mathfrak{g}$ is also a linear function on $\mathfrak{g}^*$, namely $\eta \mapsto \langle \eta, \xi \rangle$.

::: theorem thm:hflw-lie-poisson (The bracket on the dual of a Lie algebra) {lean="none: Mathlib has no Poisson manifolds; the case of the cross product is an exercise"}
The formula
$$ \{f, g\}(\eta) = \bigl\langle \eta, [d_\eta f, d_\eta g] \bigr\rangle $$ {#eq:hflw-lie-poisson}
makes $\mathfrak{g}^*$ a Poisson manifold. It is the only Poisson bracket on $\mathfrak{g}^*$ for which linear functions have the bracket $\{\xi, \zeta\} = [\xi, \zeta]$. It is called the **Lie-Poisson bracket**.
:::

::: proof
The bracket of $\mathfrak{g}$ is bilinear and skew, and so is @eq:hflw-lie-poisson. The rule of Leibniz holds because $d_\eta(fg) = f(\eta)\,d_\eta g + g(\eta)\,d_\eta f$. The linear function $\xi$ has the differential $\xi$ at each point. So $\{\xi, \zeta\}(\eta) = \langle \eta, [\xi, \zeta] \rangle$, which is again a linear function. For three linear functions
$$ J(\xi, \zeta, \chi) = [\xi, [\zeta, \chi]] + [\zeta, [\chi, \xi]] + [\chi, [\xi, \zeta]] = 0 $$
by Jacobi's identity in $\mathfrak{g}$. The linear functions have all of $\mathfrak{g}$ as their differentials at each point. So $J = 0$ by @lem:hflw-jacobiator. A bracket is fixed by its bivector, and the bivector is fixed by the brackets of the linear functions. This is the uniqueness.
:::

## Three dimensions

The Lie algebra of the rotation group $SO(3)$ is $\mathbb{R}^3$ with the cross product (@prop:lgp-so3-cross). We use the inner product to identify $\mathbb{R}^3$ with its dual. Then
$$ \{f, g\}(\eta) = \eta \cdot (\nabla f \times \nabla g) , \qquad X_H(\eta) = \nabla H(\eta) \times \eta . $$ {#eq:hflw-so3}
The second formula follows from $\eta \cdot (\nabla f \times \nabla H) = \nabla f \cdot (\nabla H \times \eta)$. The field $X_H$ is orthogonal to $\eta$, so it is tangent to the spheres $|\eta| = r$. This holds for every function $H$, and $|\eta|^2$ is a Casimir function. The rank is $2$ at $\eta \ne 0$ and $0$ at the origin.

On the unit sphere $X_H$ is the field that we know from @ex:hflw-sphere-height, where $H = h$ gives $\mathbf{e}_3 \times u$. On the sphere $|\eta| = r$ the bracket is that of the area form divided by $r$. A bracket on $\mathbb{R}^3$ thus collects the symplectic brackets of all spheres in one formula.

::: example ex:hflw-rigid-body (The free rigid body)
Let a body have the principal moments $I_1, I_2, I_3 > 0$. By @thm:rigb-euler-equations its angular momentum in the body satisfies $\mathbf{M}' = \mathbf{M} \times \boldsymbol{\Omega}$ with $\Omega_j = M_j/I_j$. Let
$$ \eta = -\mathbf{M} , \qquad H(\eta) = \frac12\sum_{j=1}^3 \frac{\eta_j^2}{I_j} . $$ {#eq:hflw-rigid}
Then $H$ is the kinetic energy and $\nabla H(\eta) = -\boldsymbol{\Omega}$. So $\nabla H \times \eta = \boldsymbol{\Omega} \times \mathbf{M} = -\mathbf{M}' = \eta'$. Euler's equations are the equations of $H$ for the Lie-Poisson bracket. The sign in $\eta = -\mathbf{M}$ belongs to the angular momentum that is measured in the body. Without it, one can take the bracket with the opposite sign.

Now let the moments be $1, 2, 3$ and fix a sphere $|\eta| = r > 0$. An equilibrium is a point where $\nabla H$ is a multiple of $\eta$. The factors $\frac1{I_j}$ are different, so there are six equilibria, $\pm r\mathbf{e}_1$, $\pm r\mathbf{e}_2$ and $\pm r\mathbf{e}_3$. On the sphere $H$ has the forms
$$ H = \frac{r^2}{2} - \frac{\eta_2^2}{4} - \frac{\eta_3^2}{3} = \frac{r^2}{4} + \frac{\eta_1^2}{4} - \frac{\eta_3^2}{12} = \frac{r^2}{6} + \frac{\eta_1^2}{3} + \frac{\eta_2^2}{12} . $$ {#eq:hflw-rigid-levels}
So $\pm r\mathbf{e}_1$ are maxima, $\pm r\mathbf{e}_3$ are minima, and $\pm r\mathbf{e}_2$ are saddles. The level $H = \frac{r^2}{4}$ through the saddles consists of the two great circles $\eta_3 = \pm\sqrt3\,\eta_1$. Each other level contains no equilibrium, or it is a pair of maxima or minima. In the first case it is a compact curve without a zero of $X_H$, so its components are closed orbits. @fig:hflw-rigid-body shows the picture. It agrees with @thm:rigb-stability, where the axes $1$ and $3$ are stable and the axis $2$ is not.
:::

::: figure fig:hflw-rigid-body {fig=g16-hflw-rigid-body width=0.62}
Orbits of Euler's equations on a sphere $|\eta| = r$ for the moments $1, 2, 3$. The thick curves are the two great circles through the saddles $\pm r\mathbf{e}_2$. The other curves are closed orbits around $\pm r\mathbf{e}_1$ and $\pm r\mathbf{e}_3$. Dashed parts are on the back of the sphere.
:::

The two integrals $|\eta|^2$ and $H$ have different roles. The first comes from the bracket and is constant for each function. The second is constant because it is the function of the flow.

## Leaves

On $\mathbb{R}^3$ the flows of all functions together move a point through its sphere and not out of it. Something similar holds in general, and we state it without proof. Let $P$ be a Poisson manifold with the rank $2k$ at $x$. Weinstein's splitting theorem [@weinstein1983] says that near $x$ the manifold $P$ is a product of a symplectic manifold and a Poisson manifold whose bracket is $0$ at the point. With the coordinates of Darboux on the first factor, this gives coordinates $q_1, \dots, q_k, p_1, \dots, p_k, y_1, \dots, y_m$ near $x$ with
$$ \{q_i, p_j\} = \delta_{ij} , \quad \{q_i, q_j\} = \{p_i, p_j\} = \{q_i, y_j\} = \{p_i, y_j\} = 0 , \quad \{y_i, y_j\} = \theta_{ij}(y) , $$ {#eq:hflw-splitting}
where $\theta_{ij}$ is $0$ at the point $x$. For a symplectic manifold there are no coordinates $y$, and this is Darboux's theorem. One consequence, which we also state without proof, is that $P$ is a disjoint union of connected symplectic manifolds, its *symplectic leaves*. The leaf of $x$ is the set of the points that we reach from $x$ by a finite number of Hamiltonian flows. The dimension of a leaf is the rank, and it can change from leaf to leaf. In $\mathbb{R}^3$ the leaves are the spheres and the origin. Section 5.4 in Chapter 5 finds the leaves of $\mathfrak{g}^*$ with a full proof: they are the orbits of a group.

::: check chk:hflw-poisson
1. Is $\{f, g\} = x\,(\partial_xf\,\partial_yg - \partial_yf\,\partial_xg)$ a Poisson bracket on $\mathbb{R}^2$? Where is the rank $0$?
2. Two of the moments of a body are equal, $I_1 = I_2 \ne I_3$. Show that $\eta_3$ is constant along each solution.
3. Let $P$ be connected with the rank $\dim P$ at each point. Which functions are Casimir functions?
:::
