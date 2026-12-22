---
title: When curvature determines the metric
---

Minding's theorem says that two surfaces with the same constant curvature are locally isometric (@thm:ccs-minding). What is the right statement for a curvature that is not constant, and in dimension $n$? The Jacobi fields along the rays from $p$ give the metric near $p$ by @eq:jac-polar. The equation of these fields contains only $R$. So we expect that $R$ determines the metric, if we know $R$ in parallel frames along the rays.

Let $M$ and $\bar{M}$ be Riemannian manifolds of the same dimension with the curvature tensors $R$ and $\bar{R}$. Let $p \in M$ and $\bar{p} \in \bar{M}$, and let $L \colon T_pM \to T_{\bar{p}}\bar{M}$ be a linear isometry. Choose $\rho > 0$ so small that $\exp_p$ and $\exp_{\bar{p}}$ map the balls of radius $\rho$ around $0$ diffeomorphically onto the normal balls $B_\rho(p)$ and $B_\rho(\bar{p})$. Then
$$ \varphi = \exp_{\bar{p}} \circ \, L \circ (\exp_p)^{-1} \colon B_\rho(p) \to B_\rho(\bar{p}) $$ {#eq:jac-cartan-map}
is a diffeomorphism. By @eq:rgeo-exp-isometry it is the only candidate for an isometry with $\varphi(p) = \bar{p}$ and $d\varphi_p = L$.

For $q = \exp_p(v)$ with $|v| < \rho$ let $P_q \colon T_pM \to T_qM$ be the parallel transport along the ray $t \mapsto \exp_p(tv)$, $0 \le t \le 1$. Let $\bar{P}_q \colon T_{\bar{p}}\bar{M} \to T_{\varphi(q)}\bar{M}$ be the transport along the corresponding ray $t \mapsto \exp_{\bar{p}}(tLv)$. Then
$$ I_q = \bar{P}_q \circ L \circ P_q^{-1} \colon T_qM \to T_{\varphi(q)}\bar{M} $$ {#eq:jac-transport-isometry}
is a linear isometry, and $I_p = L$.

::: theorem thm:jac-cartan (Cartan)
Suppose that for all $q \in B_\rho(p)$ and all $X, Y, Z \in T_qM$
$$ I_q \big( R(X, Y) Z \big) = \bar{R}(I_q X, I_q Y) \, I_q Z . $$ {#eq:jac-cartan}
Then $\varphi$ is an isometry from $B_\rho(p)$ to $B_\rho(\bar{p})$, and $d\varphi_q = I_q$ for all $q \in B_\rho(p)$.
:::

::: proof
Let first $q = \exp_p(v)$ with $0 < |v| < \rho$. Put $\gamma(t) = \exp_p(tv)$ and $\bar{\gamma}(t) = \exp_{\bar{p}}(tLv)$ for $0 \le t \le 1$, and $I_t = I_{\gamma(t)}$. By its definition $I_t$ carries parallel fields along $\gamma$ to parallel fields along $\bar{\gamma}$. In particular $I_t \gamma'(t) = \bar{\gamma}'(t)$, since both velocities are parallel and $L \gamma'(0) = Lv = \bar{\gamma}'(0)$.

Let $w \in T_pM$, and let $J$ be the Jacobi field along $\gamma$ with $J(0) = 0$ and $J'(0) = w$. Let $V(t) = I_t J(t)$. In a parallel frame $(E_i)$ along $\gamma$ write $J = J^i E_i$. Then $V = J^i \, I_t E_i$ with parallel fields $I_t E_i$, so $V'' = I_t J''$. With @eq:jac-cartan
$$ V'' = -I_t \big( R(J, \gamma')\gamma' \big) = -\bar{R}(V, \bar{\gamma}')\bar{\gamma}' . $$
So $V$ is a Jacobi field along $\bar{\gamma}$, with $V(0) = 0$ and $V'(0) = Lw$. By @prop:jac-dexp
$$ J(1) = d(\exp_p)_v(w) , \qquad V(1) = d(\exp_{\bar{p}})_{Lv}(Lw) . $$
The chain rule in @eq:jac-cartan-map gives $d\varphi_q(J(1)) = V(1) = I_q(J(1))$. Since $d(\exp_p)_v$ is invertible, each vector of $T_qM$ is $J(1)$ for some $w$. Hence $d\varphi_q = I_q$, and this is a linear isometry.

At $p$ the derivatives of $\exp_p$ and $\exp_{\bar{p}}$ at $0$ are the identities (@prop:rgeo-exp-local), so $d\varphi_p = L = I_p$. So the diffeomorphism $\varphi$ is an isometry at each point.
:::

Conversely, an isometry carries rays to rays, parallel fields to parallel fields and $R$ to $\bar{R}$. So @eq:jac-cartan is also necessary. The proof uses it only for $Y = Z = \gamma'$, that is, for $R_\gamma$ along the rays.

::: theorem thm:jac-local-isometry (Constant curvature)
Let $M$ and $\bar{M}$ have the same dimension and the same constant curvature $k$. Let $p \in M$, $\bar{p} \in \bar{M}$, and let $L \colon T_pM \to T_{\bar{p}}\bar{M}$ be a linear isometry. For each $\rho$ as above there is exactly one isometry $\varphi \colon B_\rho(p) \to B_\rho(\bar{p})$ with $\varphi(p) = \bar{p}$ and $d\varphi_p = L$.
:::

::: proof
By @eq:rcur-constant $R(X, Y)Z = k(\langle Y, Z \rangle X - \langle X, Z \rangle Y)$, and the same formula holds for $\bar{R}$. A linear isometry $I_q$ keeps inner products, so @eq:jac-cartan holds. By @thm:jac-cartan the map @eq:jac-cartan-map is an isometry with $d\varphi_p = L$. It is the only one by @thm:rgeo-isometry-rigidity, since a ball is connected.
:::

So a manifold of constant curvature $1$, $0$ or $-1$ is locally isometric to $S^n$, $\mathbb{R}^n$ or $\mathbb{H}^n$. For $k = 0$ this is @thm:rcur-flat, and for $n = 2$ it is @thm:ccs-minding. With $M = \bar{M}$ it says that near two points $M$ has the same geometry in all directions. A later chapter finds all complete manifolds of this kind.

::: example ex:jac-cartan-product (Which $L$ are allowed?)
Let $M = \bar{M} = S^2 \times \mathbb{R}$ and $p = \bar{p}$. The covariant derivative of $R$ is $0$, since the tensor is a sum of the tensors of the factors, and both have constant curvature. So parallel transport carries $R$ at $p$ to $R$ at $q$, and @eq:jac-cartan holds for all $q$ as soon as it holds at $p$. The vectors $X \in T_pM$ with $R(X, \cdot) = 0$ are the multiples of $\partial_z$. So a linear isometry $L$ with @eq:jac-cartan at $p$ satisfies $L\partial_z = \pm\partial_z$, and each such $L$ is allowed. Each other $L$, for example a rotation that moves $\partial_z$, gives a map $\varphi$ that is not an isometry.
:::

::: pitfall pit:jac-cartan (Equal numbers are not enough)
A diffeomorphism $\varphi \colon M \to \bar{M}$ with $K(\varphi(q)) = \bar{K}$ at corresponding points need not be an isometry. In the plane each diffeomorphism has this property. The theorem speaks about one special map, the map of @eq:jac-cartan-map.
:::

::: check chk:jac-cartan
1. Write @thm:jac-cartan for $n = 2$ as a condition on the functions $K$ and $\bar{K}$.
2. How many parameters does the family of the isometries $\varphi$ in @thm:jac-local-isometry have for fixed $p$ and all $\bar{p}$ near a point?
3. Why must $\exp_p$ be a diffeomorphism on the ball in the proof?
:::
