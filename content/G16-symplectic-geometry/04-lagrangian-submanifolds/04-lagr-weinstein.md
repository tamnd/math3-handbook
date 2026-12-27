---
title: Weinstein's neighborhood theorem
---

Darboux's theorem says that all points of symplectic manifolds of one dimension look the same. We now replace the point by a Lagrangian submanifold $L$. The model is $L$ as the zero section of its own cotangent bundle.

::: theorem thm:lagr-weinstein (Weinstein neighborhood theorem) {lean="none: Mathlib has no symplectic manifolds and no tubular neighborhood theorem"}
Let $L$ be a compact Lagrangian submanifold of $(M, \omega)$. Then there are an open neighborhood $V$ of the zero section in $T^*L$, an open neighborhood $U$ of $L$ in $M$, and a diffeomorphism $\Phi \colon V \to U$ with
$$ \Phi^*\omega = -d\lambda , \qquad \Phi(x, 0) = x \quad (x \in L) . $$ {#eq:lagr-weinstein}
:::

This is the **Weinstein neighborhood theorem** [@weinstein1971]. The proof has four steps.

1. Find a complement $N$ of $TL$ in the tangent spaces of $M$ along $L$.
2. Use $\omega$ to identify $N$ with $T^*L$. Then a tubular neighborhood is a map $\Phi_0$ from a part of $T^*L$ to $M$.
3. Check that $\Phi_0^*\omega$ and $-d\lambda$ agree at the points of the zero section.
4. Correct $\Phi_0$ with Moser's method.

::: proof
*Step 1.* Choose a Riemannian metric $g$ on $M$ (@thm:tlie-metric-exists). At each $x \in L$, @prop:slin-polar-structure makes from $g_x$ and $\omega_x$ a complex structure $J_x$ on $T_xM$ that is compatible with $\omega_x$. It depends smoothly on $g_x$. In a frame of $TM$ that is symplectic for $\omega$ (@thm:darb-darboux gives one near each point) we see that $J_x$ is smooth in $x$. Put $N_x = J_x(T_xL)$.

We show that $T_xM = T_xL \oplus N_x$. Let $u \in T_xL$ and $J_xu \in T_xL$. Then $\omega(u, J_xu) = 0$, since $L$ is Lagrangian. But $\omega(u, J_xu) > 0$ for $u \ne 0$, so $u = 0$. The dimensions are $n + n = 2n$. A smooth frame of $TL$ gives the smooth frame $J_xu_1, \dots, J_xu_n$ of $N$. So $N$ is a complement of $TL$ as in @thm:darb-tubular. Since $J_x$ keeps $\omega$, each $N_x$ is a Lagrangian subspace too.

*Step 2.* Consider the linear map $N_x \to T_x^*L$, $v \mapsto \omega(\cdot, v)|_{T_xL}$. If $v$ is in the kernel, then $v \in (T_xL)^\omega = T_xL$, so $v = 0$ by step 1. Both spaces have the dimension $n$, so the map is an isomorphism. Let $j_x \colon T_x^*L \to N_x$ be its inverse:
$$ \omega(u, j_x\alpha) = \alpha(u) \qquad (u \in T_xL ,\; \alpha \in T_x^*L) . $$ {#eq:lagr-identification}
The maps $j_x$ are smooth in $x$. With the map $E$ of @thm:darb-tubular put $\Phi_0(x, \alpha) = E(x, j_x\alpha)$. It is a diffeomorphism from a neighborhood $V_0$ of the zero section in $T^*L$ onto a neighborhood of $L$, and $\Phi_0(x, 0) = x$.

*Step 3.* The tangent space of $T^*L$ at $(x, 0)$ is $T_xL \oplus T_x^*L$, and $d\Phi_0(u, \alpha) = u + j_x\alpha$ there. The form $-d\lambda = \sum dq_i \wedge dp_i$ takes the value $\beta(u) - \alpha(v)$ on $(u, \alpha)$ and $(v, \beta)$. On the other side,
$$ \omega(u + j_x\alpha, v + j_x\beta) = \omega(u, v) + \omega(u, j_x\beta) - \omega(v, j_x\alpha) + \omega(j_x\alpha, j_x\beta) = \beta(u) - \alpha(v) . $$ {#eq:lagr-agree}
The first and the last term are $0$, because $T_xL$ and $N_x$ are Lagrangian. So the two forms agree on all of $T_{(x, 0)}(T^*L)$.

*Step 4.* Apply @thm:darb-neighborhood to the manifold $V_0$, its compact submanifold $L$ and the forms $-d\lambda$ and $\Phi_0^*\omega$. It gives a diffeomorphism $\varphi$ between two neighborhoods of the zero section with $\varphi^*(\Phi_0^*\omega) = -d\lambda$ and $\varphi(x, 0) = (x, 0)$. The map $\Phi = \Phi_0 \circ \varphi$ has the properties of the theorem.
:::

The steps 1 to 3 are linear algebra with a parameter. Moser's method is in step 4, inside @thm:darb-neighborhood. Compactness enters there and in the tubular neighborhood.

The theorem answers the opening question of this chapter. If $L \subset M$ and $L' \subset M'$ are compact Lagrangian submanifolds and $h \colon L \to L'$ is a diffeomorphism, then the lift $\hat h$ is a symplectomorphism $T^*L \to T^*L'$. So some neighborhoods of $L$ and $L'$ are symplectomorphic, by a map that extends $h$. A Lagrangian submanifold has no local invariants, except the manifold that it is. In particular all embedded closed curves on all surfaces with an area form look the same nearby.

::: example ex:lagr-torus-neighborhood (An explicit neighborhood of a product torus)
On $T^*T^n = T^n \times \mathbb{R}^n$ with the coordinates $t_j$ modulo $1$ and $p_j$ let
$$ \Phi(t, p) = z , \qquad z_j = \sqrt{\frac{a_j + p_j}{\pi}}\;e^{-2\pi it_j} , \qquad p_j > -a_j . $$ {#eq:lagr-torus-neighborhood}
In polar coordinates $dq \wedge dp = r\,dr \wedge d\theta = d(\frac12r^2) \wedge d\theta$. Here $\frac12r_j^2 = \frac{a_j + p_j}{2\pi}$ and $\theta_j = -2\pi t_j$. So $\Phi^*\omega_0 = \sum_j -dp_j \wedge dt_j = \sum_j dt_j \wedge dp_j$. The zero section goes to $T(a_1, \dots, a_n)$. The number $|p_j|$ is the area of the ring between the circle $j$ and its image. The map ends at $p_j = -a_j$, where the circle shrinks to a point.
:::

@fig:lagr-neighborhood shows one of the $n$ factors. The theorem says nothing about the size of the neighborhood. For the torus $T(a, a)$ in $\mathbb{C}^2$ the size $a$ is a true invariant, as @sec:lagr-area-class shows.

::: figure fig:lagr-neighborhood {fig=g16-lagr-neighborhood width=0.95}
A neighborhood of a Lagrangian circle, or one factor of a neighborhood of a product torus. (a) The part $|p| \le \frac{a}{2}$ of the cotangent bundle $T^*S^1$ as a rectangle, with $t = 0$ and $t = 1$ glued. The middle line is the zero section. (b) Its image under the map $\Phi$ of the example, a ring around the circle $\pi|z|^2 = a$. All small cells in both pictures have the same area. One cell and its image are shaded.
:::

## The normal bundle

::: corollary cor:lagr-normal (The normal bundle) {lean="none: Mathlib has no symplectic manifolds"}
Let $L$ be a Lagrangian submanifold of $(M, \omega)$, compact or not. The map
$$ T_xM/T_xL \to T_x^*L , \qquad [v] \mapsto \omega(\cdot, v)|_{T_xL} $$
is an isomorphism for each $x \in L$. So the [[normal-bundle|normal bundle]] of $L$ is isomorphic to $T^*L$, and to $TL$.
:::

::: proof
The map is well defined, because $\omega$ is zero on $T_xL$. It is one to one, because $(T_xL)^\omega = T_xL$, and the dimensions are equal. It is smooth in $x$. A Riemannian metric on $L$ gives the isomorphism $T^*L \cong TL$.
:::

This is a strong condition on the embedding. The normal bundle of a general submanifold can be anything, but here the manifold $L$ determines it. In @sec:lagr-self-intersection we get numbers from it.

## Isotropic submanifolds

There is a version for a compact isotropic submanifold $L$ of dimension $k < n$. Then $TL \subset (TL)^\omega$, and the quotients $(T_xL)^\omega/T_xL$ are symplectic vector spaces of dimension $2n - 2k$. They form the *symplectic normal bundle* of $L$, and this is the new datum. We only state the result, which is also due to Weinstein [@cannasdasilva2001, Section 9.2]. Let $L$ and $L'$ be compact isotropic submanifolds of symplectic manifolds of equal dimension. Let $h \colon L \to L'$ be a diffeomorphism that lifts to an isomorphism of the symplectic normal bundles. Then $h$ extends to a symplectomorphism between neighborhoods of $L$ and $L'$. For $k = 0$ this is Darboux's theorem, and for $k = n$ the bundle is zero and we have @thm:lagr-weinstein.

::: check chk:lagr-weinstein
1. In which step does the proof use that $\omega$ is zero on $TL$? Name all places.
2. Why is the sign in @eq:lagr-identification important? What happens in step 3 with $\omega(j_x\alpha, u) = \alpha(u)$?
3. The torus $T(a, b)$ and the torus $T(1, 1)$ have symplectomorphic neighborhoods. Give a symplectomorphism between the neighborhoods with $|p_j| < \min(a, b, 1)$.
4. Can the Möbius band be a neighborhood of a closed curve on a surface with an area form? Which statement of this section excludes it?
:::
