---
title: Parallel curvature
---

The symmetry at $p$ keeps the curvature tensor $R$ and its derivative $\nabla R$. But $\nabla R$ takes four vectors to one vector, and $-1$ on all five gives a sign. So $\nabla R = 0$. This section shows that $\nabla R = 0$ is also enough, near each point, and on all of $M$ if $M$ is complete and simply connected.

::: definition def:rsym-locally-symmetric (Locally symmetric space)
A Riemannian manifold $M$ is a **locally symmetric space** if each $p \in M$ has a normal ball on which $\exp_p(v) \mapsto \exp_p(-v)$ is an isometry.
:::

::: theorem thm:rsym-parallel-curvature (Symmetry and parallel curvature)
For a Riemannian manifold $M$ the following statements are equivalent.

1. $M$ is locally symmetric.
2. $\nabla R = 0$.
3. If $X, Y, Z$ are parallel fields along a geodesic, then $R(X, Y)Z$ is parallel.

If they hold, then $\exp_p(v) \mapsto \exp_p(-v)$ is an isometry of each normal ball around $p$.
:::

The last step from $\nabla R = 0$ to an isometry is a case of the method of @thm:jac-cartan. We need it for two manifolds. Say that a linear isometry $I \colon T_xM \to T_{\bar{x}}\bar{M}$ *keeps the curvature* if $I(R(u, v)w) = \bar{R}(Iu, Iv)Iw$ for all $u, v, w$.

::: lemma lem:rsym-local-map (Extension to a normal ball)
Let $M$ and $\bar{M}$ have $\nabla R = 0$ and $\nabla \bar{R} = 0$, and let $I \colon T_qM \to T_{\bar{q}}\bar{M}$ be a linear isometry that keeps the curvature. Let $B = \exp_q(B_\rho(0))$ be a normal ball, and let $\exp_{\bar{q}}$ be defined on $B_\rho(0)$. Then
$$ \varphi = \exp_{\bar{q}} \circ I \circ (\exp_q|_{B_\rho(0)})^{-1} \colon B \to \bar{M} $$ {#eq:rsym-local-map}
is a local isometry, and $d\varphi_x$ keeps the curvature for each $x \in B$.
:::

::: proof
Let $v \in B_\rho(0) \subset T_qM$, $\gamma(t) = \exp_q(tv)$ and $\bar{\gamma}(t) = \exp_{\bar{q}}(tIv)$ for $0 \le t \le 1$. Let $P_t$ and $\bar{P}_t$ be the parallel transports along them from the time $0$ to $t$, and $I_t = \bar{P}_t \, I \, P_t^{-1}$. Since $\nabla R = 0$ and $\nabla \bar{R} = 0$, the parallel transports keep the curvature. So $I_t$ is a linear isometry that keeps the curvature, and $I_t \gamma'(t) = \bar{\gamma}'(t)$.

Let $J$ be a Jacobi field along $\gamma$ with $J(0) = 0$. Put $\bar{J}(t) = I_t J(t)$. The map $I_t$ takes parallel fields to parallel fields, so $\bar{J}'' = I_t J'' = -I_t(R(J, \gamma')\gamma') = -\bar{R}(\bar{J}, \bar{\gamma}')\bar{\gamma}'$. So $\bar{J}$ is a Jacobi field with $\bar{J}(0) = 0$ and $\bar{J}'(0) = I J'(0)$. By @prop:jac-dexp $J(1) = d(\exp_q)_v J'(0)$ and $\bar{J}(1) = d(\exp_{\bar{q}})_{Iv} I J'(0)$. Hence $d\varphi(J(1)) = \bar{J}(1) = I_1 J(1)$. The vectors $J(1)$ fill the tangent space at $x = \gamma(1)$, because $\exp_q$ is a diffeomorphism near $v$. So $d\varphi_x = I_1$.
:::

::: proof (Proof of @thm:rsym-parallel-curvature)
*1 gives 2.* Let $s$ be the isometry near $p$ with $ds_p = -1$. It keeps $\nabla R$, so at $p$
$$ -(\nabla_u R)(v, w)z = (\nabla_{-u} R)(-v, -w)(-z) = (\nabla_u R)(v, w)z . $$
So $\nabla R = 0$ at $p$.

*2 and 3 are equivalent.* For parallel $X, Y, Z$ along $\gamma$ the derivative of $R(X, Y)Z$ is $(\nabla_{\gamma'} R)(X, Y)Z$. All tuples of vectors at a point occur in this way.

*2 gives 1.* Take $\bar{M} = M$, $\bar{q} = q = p$ and $I = -1$. This $I$ keeps the curvature, since $R(-u, -v)(-w) = -R(u, v)w$. By @lem:rsym-local-map the map $\exp_p(v) \mapsto \exp_p(-v)$ is a local isometry of each normal ball $B$, and it is a bijection of $B$.
:::

::: example ex:rsym-constant (Constant curvature)
If $K$ is a constant $k$, then $R(X, Y)Z = k(\langle Y, Z \rangle X - \langle X, Z \rangle Y)$ by @eq:rcur-constant. For parallel $X, Y, Z$ this is parallel. So each manifold with constant curvature is locally symmetric, for example a surface of genus $2$ with $K = -1$. On a surface $\nabla R = 0$ gives $dK = 0$ by the same formula. So a connected surface is locally symmetric exactly if $K$ is constant.
:::

## From local to global

Section 5.7 extends a map along one geodesic. On a complete simply connected manifold we can extend it along all curves, and the end does not depend on the curve.

::: theorem thm:rsym-global (Global isometries)
Let $M$ and $\bar{M}$ be complete connected locally symmetric spaces, and let $M$ be simply connected. Let $L \colon T_pM \to T_{\bar{p}}\bar{M}$ be a linear isometry that keeps the curvature. Then there is exactly one local isometry $\Phi \colon M \to \bar{M}$ with $\Phi(p) = \bar{p}$ and $d\Phi_p = L$. It is a covering. If $\bar{M}$ is simply connected too, $\Phi$ is an isometry.

In particular each complete simply connected locally symmetric space is a symmetric space.
:::

*Plan:* the possible values of $d\Phi_x$, for all $x$, form a covering space of $M$. A simply connected space has a section through each point of its coverings.

::: proof
Let $E$ be the set of all triples $(x, \bar{x}, I)$ with $x \in M$, $\bar{x} \in \bar{M}$ and a linear isometry $I \colon T_xM \to T_{\bar{x}}\bar{M}$ that keeps the curvature. Let $\pi(x, \bar{x}, I) = x$.

*$E$ is a covering of $M$.* By @lem:rgeo-uniformly-normal each point of $M$ has a neighbourhood $W$ and an $\varepsilon > 0$ such that for each $q \in W$ the set $\exp_q(B_\varepsilon(0))$ is a normal ball that contains $W$. We may take $W$ connected. Let $e = (q, \bar{q}, I) \in E$ with $q \in W$. By @lem:rsym-local-map there is a local isometry $\varphi_e \colon W \to \bar{M}$ with $\varphi_e(q) = \bar{q}$ and $d(\varphi_e)_q = I$. It gives the section
$$ \sigma_e \colon W \to E, \qquad \sigma_e(y) = (y, \varphi_e(y), d(\varphi_e)_y) . $$
If $\sigma_e$ and $\sigma_{e'}$ agree at one point of $W$, then $\varphi_e = \varphi_{e'}$ by @thm:rgeo-isometry-rigidity. So the sets $\sigma_e(W)$ are equal or disjoint, and together they are $\pi^{-1}(W)$. Give $E$ the topology in which all these $\sigma_e$ are homeomorphisms onto open sets. By the same rigidity the topologies for different $W$ agree. Then $\pi$ is a covering.

*The section.* Since $M$ is simply connected, @cor:covr-simply-connected-lift lifts $\mathrm{id} \colon M \to M$ to a continuous $\sigma \colon M \to E$ with $\sigma(p) = (p, \bar{p}, L)$. Near each point $\sigma$ is one of the sections $\sigma_e$. So the second entry of $\sigma$ is a local isometry $\Phi$ with $d\Phi_p = L$. It is unique by @thm:rgeo-isometry-rigidity, and it is a covering by @thm:hori-covering. A covering of a simply connected space by a connected space is a homeomorphism.

For the last statement take $\bar{M} = M$, $\bar{p} = p$ and $L = -1$.
:::

The theorem has three uses here. The universal cover of a complete locally symmetric space is a symmetric space. A complete simply connected space with constant curvature is $\mathbb{R}^n$, $S^n$ or $\mathbb{H}^n$ up to scale. And in a simply connected symmetric space the isometries that fix $p$ are the linear isometries of $T_pM$ that keep $R_p$.

::: example ex:rsym-lens (A space that is only locally symmetric)
Let $p \ge 3$, $\omega = e^{2\pi i/p}$, and let $L(p, 1)$ be the quotient of $S^3 \subset \mathbb{C}^2$ by $x \mapsto \omega x$. It has $K = 1$, so it is locally symmetric. The group $\mathrm{U}(2)$ commutes with $\omega$ and is transitive on $S^3$, so $L(p, 1)$ is homogeneous.

It is not symmetric. Suppose that it has a symmetry at the class of $x \in S^3$. This map lifts to an isometry $S$ of $S^3$ with $S(x) = x$ and derivative $-1$ at $x$, so $S(y) = 2\langle x, y \rangle x - y$. Since $S$ is a lift, it takes each orbit of $\omega$ to an orbit. We have $S(\omega x) = 2\cos(\frac{2\pi}{p})x - \omega x = \bar{\omega}x$. By continuity there is one $k$ with $S(\omega y) = \omega^k S(y)$ for all $y \in S^3$, and $y = x$ gives $\omega^k = \bar{\omega}$. Now let $y$ be orthogonal to $x$ and to $ix$. Then $S(y) = -y$ and $S(\omega y) = -\omega y = \omega S(y)$. So $\omega = \bar{\omega}$, a contradiction.
:::

::: check chk:rsym-local
1. Does the same argument with $-1$ show that $R = 0$?
2. Which hypothesis of @thm:rsym-global fails for $M = L(5, 1)$ and $L = -1$?
3. Is a compact surface of genus $2$ with $K = -1$ a symmetric space?
:::
