---
title: The theorem of Killing and Hopf
---

Fix $n \ge 2$ and $k \in \mathbb{R}$. The **model space** $M_k^n$ is the sphere of radius $1/\sqrt{k}$ in $\mathbb{R}^{n+1}$ for $k > 0$, the space $\mathbb{R}^n$ for $k = 0$, and $\mathbb{H}^n$ with its metric multiplied by $1/|k|$ for $k < 0$. It is complete and simply connected, and it has the constant curvature $k$. Let $D_k = \pi/\sqrt{k}$ for $k > 0$ and $D_k = \infty$ for $k \le 0$. For each $p$ the map $\exp_p$ is a diffeomorphism from the ball of radius $D_k$ in $T_pM_k^n$ onto $M_k^n$, or onto $M_k^n$ without the point $-p$ for $k > 0$.

::: definition def:scc-space-form (Space form)
A **space form** is a complete connected Riemannian manifold of dimension $n \ge 2$ with constant sectional curvature.
:::

In dimension $1$ there is no curvature. A complete connected manifold of dimension $1$ is a line or a circle, and $\mathbb{R}$ covers it by a local isometry.

If a group $\Gamma$ of isometries of $M_k^n$ acts by a covering space action, then $M_k^n/\Gamma$ is a space form (@prop:rmet-covering-metric, @thm:hori-covering). The **Killing-Hopf theorem** says that there are no others.

::: theorem thm:scc-killing-hopf (Killing, Hopf)
Let $M$ be a space form of dimension $n$ and curvature $k$.

1. There is a local isometry $F \colon M_k^n \to M$. It is the universal cover of $M$. Its deck group $\Gamma \cong \pi_1(M)$ consists of isometries, and $M$ is isometric to $M_k^n/\Gamma$.
2. Let $\Gamma$ and $\Gamma'$ be groups of isometries of $M_k^n$ with covering space actions. Then $M_k^n/\Gamma$ and $M_k^n/\Gamma'$ are isometric if and only if $\psi \Gamma \psi^{-1} = \Gamma'$ for some isometry $\psi$ of $M_k^n$.
:::

*Plan for 1:* give a ball in $T_pM$ the metric that $\exp_p$ pulls back. This ball is a copy of the model. For $k > 0$ it misses one point, and a second centre fills the hole.

::: proof
*Part 1. A local isometry from one centre.* Let $p \in M$, and let $B \subseteq T_pM$ be the open ball of radius $D_k$ around $0$. By @prop:jac-constant a Jacobi field along a geodesic from $p$ that vanishes at $0$ and is orthogonal to the geodesic is $\mathrm{sn}_k(t)E(t)$. It has no zero for $0 < t < D_k$. So $\exp_p$ is a local diffeomorphism on $B$ (@thm:jac-conjugate-critical), and $h = \exp_p^* g$ is a metric on $B$ with constant curvature $k$. The rays $t \mapsto tv$ are geodesics of $h$, because $\exp_p \colon (B, h) \to M$ is a local isometry. So the exponential map of $h$ at $0$ is the identity of $B$.

Let $\bar{p} \in M_k^n$ and let $L \colon T_pM \to T_{\bar{p}}M_k^n$ be a linear isometry. For each $\rho < D_k$ the exponential maps of $(B, h)$ at $0$ and of $M_k^n$ at $\bar{p}$ are diffeomorphisms on the balls of radius $\rho$. By @thm:jac-local-isometry there is exactly one isometry between these balls that takes $0$ to $\bar{p}$ with the derivative $L$. By the uniqueness these isometries fit together for all $\rho < D_k$. The result is an isometry $\varphi$ from $(B, h)$ onto $M_k^n$ for $k \le 0$, and onto $M_k^n \setminus \{-\bar{p}\}$ for $k > 0$. Then $F = \exp_p \circ \varphi^{-1}$ is a local isometry into $M$, with $F(\bar{p}) = p$ and $dF_{\bar{p}} = L^{-1}$.

*The missing point.* Let $k > 0$, and choose $\bar{q} \in M_k^n$ with $\bar{q} \ne \pm\bar{p}$. The construction with the centre $\bar{q}$ gives a local isometry $F' \colon M_k^n \setminus \{-\bar{q}\} \to M$ with $F'(\bar{q}) = F(\bar{q})$ and $dF'_{\bar{q}} = dF_{\bar{q}}$. A sphere of dimension $n \ge 2$ without two points is connected. So $F = F'$ on $M_k^n \setminus \{-\bar{p}, -\bar{q}\}$ by @thm:rgeo-isometry-rigidity. Together they define a local isometry on the whole sphere, which we call $F$ again.

*The quotient.* Since $M_k^n$ is complete and $M$ is connected, $F$ is a covering map onto $M$ (@thm:hori-covering). $M_k^n$ is simply connected, so this is the universal cover, and its deck group $\Gamma$ is isomorphic to $\pi_1(M)$ and transitive on each fibre (@thm:covr-deck-group). By @prop:rmet-covering-metric the elements of $\Gamma$ are isometries. The sheets over an evenly covered connected open set are permuted without a fixed sheet, so $\Gamma$ has a covering space action. The map $M_k^n/\Gamma \to M$ is bijective and a local isometry, so it is an isometry.

*Part 2.* Let $q$ and $q'$ be the two quotient maps. If $\psi\Gamma\psi^{-1} = \Gamma'$, then $\psi$ takes orbits of $\Gamma$ to orbits of $\Gamma'$. So it induces a bijective local isometry of the quotients. Conversely let $f \colon M_k^n/\Gamma \to M_k^n/\Gamma'$ be an isometry. By @cor:covr-simply-connected-lift the map $f \circ q$ lifts to a map $\psi \colon M_k^n \to M_k^n$ with $q' \circ \psi = f \circ q$. It is a local isometry, so by @thm:hori-covering it is a covering, and it is bijective because $M_k^n$ is simply connected. For $\gamma \in \Gamma$
$$ q' \circ \psi\gamma\psi^{-1} = f \circ q \circ \gamma\psi^{-1} = f \circ q \circ \psi^{-1} = q' . $$
So $\psi\gamma\psi^{-1}$ is a deck transformation of $q'$, that is, an element of $\Gamma'$. In the same way $\psi^{-1}\Gamma'\psi \subseteq \Gamma$.
:::

So the geometry of a space form is in its group. For $k > 0$ the manifold $M$ is compact and $\Gamma$ is finite. For $k \le 0$ the model has $K \le 0$, so by @cor:chad-torsion-free each element of $\Gamma$ except $1$ has infinite order.

::: pitfall pit:scc-conjugate (An isomorphism of groups is not enough)
Two space forms with the same $k$, the same dimension and isomorphic groups need not be isometric. The groups must be conjugate in the group of *all* isometries of $M_k^n$. The tori of the square and of the hexagonal lattice both have the group $\mathbb{Z}^2$. Section 10.5 shows lens spaces with this property.
:::

::: check chk:scc-killing-hopf
1. Where does the proof use that $M$ is complete? Give a manifold with $K = 0$ that is not a quotient of $\mathbb{R}^2$.
2. Why does the proof for $k > 0$ need a second centre?
3. Which space forms of curvature $k > 0$ are simply connected?
:::
