---
title: Coisotropic submanifolds
---

The level of a moment map has a kernel in its restricted form. We first study this without a group. Let $C$ be an embedded submanifold of the symplectic manifold $(M, \omega)$ with $\dim M = 2n$, and let $\omega_C$ be the restriction of $\omega$ to $C$. Suppose that $C$ is [[coisotropic-submanifold|coisotropic]]: $(T_xC)^\omega \subseteq T_xC$ for each $x \in C$. Then the kernel of $\omega_C$ at $x$ is
$$ K_x = (T_xC)^\omega , \qquad \dim K_x = 2n - \dim C = \operatorname{codim} C $$ {#eq:redu-kernel-field}
by @prop:slin-complement. So the kernel has the same dimension $r = \operatorname{codim} C$ at each point.

## The leaves

::: proposition prop:redu-coisotropic (The kernel is integrable) {lean="none: Mathlib has no Frobenius theorem"}
Let $C$ be a coisotropic submanifold of codimension $r$. The spaces $K_x$ form a smooth and involutive [[distribution-on-manifold|field of planes]] of rank $r$ on $C$. So through each point of $C$ passes exactly one leaf, a connected immersed submanifold with the tangent spaces $K_x$.
:::

::: proof
Near a point of $C$ take a slice chart of $M$ (@thm:sie-slice-chart). It gives functions $f_1, \dots, f_r$ with independent differentials such that $C$ is the set $f_1 = \dots = f_r = 0$. Let $X_i$ be the Hamiltonian field of $f_i$. For $x \in C$ and $v \in T_xC$ we have $\omega(X_i, v) = df_i(v) = 0$. So $X_i(x) \in K_x$. The $r$ vectors $X_i(x)$ are independent, so they are a basis of $K_x$. They depend smoothly on $x$, and they are tangent to $C$ because $K_x \subseteq T_xC$.

The function $\omega(X_j, X_i) = df_j(X_i)$ is $0$ on $C$. By @prop:hflw-commutator the field $[X_i, X_j]$ satisfies $\omega([X_i, X_j], v) = d(\omega(X_j, X_i))(v) = 0$ for $v \in T_xC$. So $[X_i, X_j]$ lies in $K$ at the points of $C$. Fields that are tangent to $C$ have a bracket that is tangent to $C$, and the bracket can be computed in $C$. So $K$ is involutive. The leaves exist by the global theorem of Frobenius (@thm:frb-global-frobenius), which G4 states without proof.
:::

If $C$ is a regular level of a function $H$, then $r = 1$, and the leaves are the orbits of $X_H$ (@prop:hflw-characteristics). If $C$ is Lagrangian, then $K_x = T_xC$, and the leaves are the components of $C$. For $C = \{ p_1 = \dots = p_r = 0 \}$ in $\mathbb{R}^{2n}$ the leaves are the affine subspaces in the directions $q_1, \dots, q_r$.

## The space of the leaves

::: theorem thm:redu-leaf-space (Reduction of a coisotropic submanifold) {lean="none: Mathlib has no foliations and no symplectic manifolds"}
Let $C$ be a coisotropic submanifold of codimension $r$ in $(M, \omega)$. Let $\rho \colon C \to B$ be a surjective submersion onto a manifold $B$ whose fibers are the leaves of $C$. Then there is exactly one $2$-form $\omega_B$ on $B$ with $\rho^*\omega_B = \omega_C$. It is symplectic, and $\dim B = \dim M - 2r$.
:::

::: proof
The fibers are the leaves, so the kernel of $d\rho_x$ is $K_x$. As $d\rho_x$ is onto, there is at most one form $\omega_B$.

*Existence near a point of $C$.* We use the local form of a submersion (@cor:sie-local-forms). Each point of $C$ has a neighborhood $W$ with coordinates $(u, y)$ in which $\rho$ is $(u, y) \mapsto u$ and $y$ runs through a ball. The fields $\partial_{y_j}$ lie in $K$, so $i_{\partial_{y_j}}\omega_C = 0$. By Cartan's formula (@thm:dfm-cartan)
$$ \mathcal{L}_{\partial_{y_j}}\omega_C = d\,i_{\partial_{y_j}}\omega_C + i_{\partial_{y_j}}d\omega_C = 0 . $$ {#eq:redu-lie-leaf}
So $\omega_C$ contains no $dy_j$, and its coefficients do not depend on $y$. It is the pullback of a form $\beta_W$ on the open set $\rho(W)$.

*The local forms agree.* Let $x$ and $x'$ lie in one fiber, over $b \in B$. The fiber is connected, so a path in the fiber joins $x$ to $x'$. Finitely many sets as above cover the path. We list them, with repetitions, as $W_1, \dots, W_k$ such that $W_i \cap W_{i+1}$ contains a point $y_i$ of the path. At $y_i$ both $\beta_{W_i}$ and $\beta_{W_{i+1}}$ pull back to $\omega_C$, and $d\rho$ is onto. So the two forms have the same value at $b$. Hence all $\beta_W$ with $b \in \rho(W)$ have one value at $b$, and together they are a smooth form $\omega_B$.

*The form is symplectic.* From $\rho^*d\omega_B = d\omega_C = 0$ we get $d\omega_B = 0$. The map $d\rho_x$ identifies $T_bB$ with $T_xC/K_x$, and $\omega_B$ becomes the form of @prop:slin-reduction for $W = T_xC$. So it is nondegenerate, and the dimension is $2n - 2r$.
:::

The proof needs connected fibers. Let $M$ be two copies of the plane with the forms $\omega_0$ and $2\omega_0$, and let $C = M$. Then $r = 0$ and the leaves are the points. The map $\rho$ from $M$ to one plane has two points in each fiber, and no form on the plane pulls back to both. A quotient by a group has no such problem, since the group moves one component of a fiber to the other and keeps $\omega$.

::: example ex:redu-cpn-leaves (Projective space again)
Let $C = S^{2n+1}$ be the unit sphere in $\mathbb{C}^{n+1}$, the level $\pi$ of $H = \pi\lvert z\rvert^2$. The leaves are the orbits of $X_H$, the circles $\{ e^{it}z \}$. They are the fibers of the submersion $S^{2n+1} \to \mathbb{C}P^n$. So @thm:redu-leaf-space gives a symplectic form on $\mathbb{C}P^n$, and it is the form $\omega_{\mathrm{FS}}$ of @prop:darb-fubini-study, for which a line has the area $\pi$. In Chapter 2 we checked by hand that the form is well defined, closed and nondegenerate. Now all three follow from the theorem.
:::

## When there is no space of leaves

The theorem assumes that $B$ and $\rho$ exist. This is a strong condition. In the level $H = 0$ of @ex:hflw-linear-flow each leaf is dense in a torus $T^3$. A fiber of a submersion is closed, so these leaves are not the fibers of any $\rho$. The leaves can also be closed and still cause trouble.

::: example ex:redu-two-origins (A plane with two origins)
Let $M = \mathbb{R}^4 \setminus \{0\}$ and $C = \{ p_2 = 0 \} \subset M$. So $C$ is the space of the points $(q_1, p_1, q_2) \ne 0$, and the leaves are the parts of the lines in the direction $q_2$. Over a point $(q_1, p_1) \ne (0, 0)$ lies one line. Over $(0, 0)$ lie two leaves, the half lines $q_2 > 0$ and $q_2 < 0$. Points $(q_1, p_1, 1)$ and $(q_1, p_1, -1)$ lie in one leaf if $(q_1, p_1) \ne 0$, and they tend to the two half lines as $(q_1, p_1) \to 0$. So the two half lines have no disjoint neighborhoods in the set of the leaves. The set of the leaves is a plane with two origins. It is not Hausdorff.
:::

A compact group that acts freely excludes both accidents. This is why the next section has a group in its hypothesis.

::: check chk:redu-coisotropic
1. Let $C = \{ q_1 = p_1 = 0 \}$ in $\mathbb{R}^4$. Is $C$ coisotropic? What is the kernel of the restricted form?
2. Let $C = \mathbb{R}^{2n-1} \times \{0\}$ be the hypersurface $p_n = 0$. Find $B$, $\rho$ and $\omega_B$.
3. Let $C$ be a compact connected Lagrangian submanifold. What are $B$ and $\omega_B$?
:::
