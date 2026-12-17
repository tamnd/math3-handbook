---
title: Hyperbolic periodic orbits
---

@sec:orb-flows-maps turned a periodic orbit of a flow into a fixed point of its Poincaré map. This section defines when such an orbit is hyperbolic, relates the definition to the Floquet multipliers of N4, and applies the Hartman-Grobman theorem to the Poincaré map.

## Periodic points of maps

Let $p$ be a periodic point of a map $f$ with prime period $k$. @sec:hgr-hyperbolic noted that the derivatives $Df^k(p_j)$ at the points $p_j = f^j(p)$ of the cycle are products of the same factors $Df(p_i)$ in cyclic orders. The products $XY$ and $YX$ of two square matrices have the same characteristic polynomial, so these derivatives all have the same eigenvalues, and hyperbolicity is a property of the whole cycle. The factors themselves need not be hyperbolic in the same way, as the first question at the end of this section shows.

## Periodic orbits of flows

Let $\Gamma$ be a periodic orbit of period $T > 0$ of $\mathbf{x}' = \mathbf{f}(\mathbf{x})$, through $\mathbf{p}$, with $\mathbf{f}$ of class $C^1$. By @thm:dep-differentiable, $Y(t) = D\varphi_t(\mathbf{p})$ solves the variational equation
$$ Y' = D\mathbf{f}(\varphi_t(\mathbf{p})) \, Y , \qquad Y(0) = I , $$
a linear system with coefficients of period $T$. Its monodromy matrix (@def:lvar-monodromy) is $D\varphi_T(\mathbf{p})$. The Floquet multipliers of $\Gamma$ are the eigenvalues of this matrix.

::: proposition prop:hgr-cycle-multipliers (Multipliers of a periodic orbit)
In this setting, let $P$ be a Poincaré map on a section $\Sigma$ through $\mathbf{p}$, as in @thm:orb-poincare-map. Then $D\varphi_T(\mathbf{p}) \, \mathbf{f}(\mathbf{p}) = \mathbf{f}(\mathbf{p})$, and
$$ \det \big( \mu I - D\varphi_T(\mathbf{p}) \big) = (\mu - 1) \det \big( \mu I - DP(\mathbf{p}) \big) . $$ {#eq:hgr-cycle-char}
So the Floquet multipliers of $\Gamma$ are $1$ together with the eigenvalues of $DP(\mathbf{p})$.
:::

::: proof
Differentiate $\varphi_T(\varphi_t(\mathbf{p})) = \varphi_t(\mathbf{p})$ in $t$ at $t = 0$; the chain rule gives $D\varphi_T(\mathbf{p}) \mathbf{f}(\mathbf{p}) = \mathbf{f}(\mathbf{p})$. Let $W$ be the hyperplane $\{ \mathbf{w} : \mathbf{n} \cdot \mathbf{w} = 0 \}$ parallel to $\Sigma$, so that $\mathbb{R}^n = \mathbb{R} \mathbf{f}(\mathbf{p}) \oplus W$. For $\mathbf{w} \in W$, differentiating $P(\mathbf{x}) = \varphi_{\tau(\mathbf{x})}(\mathbf{x})$ at $\mathbf{p}$ gives
$$ DP(\mathbf{p}) \mathbf{w} = D\varphi_T(\mathbf{p}) \mathbf{w} + \big( D\tau(\mathbf{p}) \mathbf{w} \big) \, \mathbf{f}(\mathbf{p}) . $$
So $D\varphi_T(\mathbf{p}) \mathbf{w} = DP(\mathbf{p}) \mathbf{w} - (D\tau(\mathbf{p}) \mathbf{w}) \mathbf{f}(\mathbf{p})$, where $DP(\mathbf{p}) \mathbf{w} \in W$. In a basis made of $\mathbf{f}(\mathbf{p})$ and a basis of $W$, the matrix of $D\varphi_T(\mathbf{p})$ is block upper triangular, with the diagonal blocks $1$ and $DP(\mathbf{p})$. Its characteristic polynomial is the product of those of the two blocks.
:::

::: definition def:hgr-hyperbolic-cycle (Hyperbolic periodic orbit)
A periodic orbit $\Gamma$ of a $C^1$ flow is a **hyperbolic periodic orbit** if none of its Floquet multipliers other than the trivial one lies on the unit circle. Equivalently, a point $\mathbf{p}$ of $\Gamma$ is a hyperbolic fixed point of a Poincaré map at $\mathbf{p}$.
:::

The trivial multiplier $1$ belongs to the direction along the orbit: a point displaced along $\Gamma$ stays displaced by the same amount. It can never be removed, which is why the definition ignores it. By @eq:hgr-cycle-char the condition does not depend on the section, since the left side does not. It does not depend on the point $\mathbf{p}$ of $\Gamma$ either, since $D\varphi_T$ at two points of $\Gamma$ are similar matrices.

In the plane there is one nontrivial multiplier, and @eq:hgr-cycle-char with @eq:lvar-det-m gives back @eq:pbt-multiplier: the product of the two multipliers is $\exp \int_0^T \operatorname{div} \mathbf{f}(\gamma(t)) \, dt$, and one of them is $1$. A planar cycle is hyperbolic when this integral is not $0$.

::: example ex:hgr-saddle-cycle (A saddle cycle in space)
In cylindrical coordinates $(r, \theta, z)$ consider
$$ r' = 0.1 \, r (1 - r^2), \qquad \theta' = 1, \qquad z' = 0.1 \, z . $$ {#eq:hgr-saddle-cycle}
The circle $r = 1$, $z = 0$ is a periodic orbit of period $T = 2\pi$. On the section $\theta = 0$ the Poincaré map is $P(r, z) = (R(r), \, e^{0.2\pi} z)$, where $R$ is the time-$2\pi$ map of $r' = 0.1 r (1 - r^2)$. The derivative of $0.1 r(1 - r^2)$ at $r = 1$ is $-0.2$, so $R'(1) = e^{-0.4\pi} = 0.2846$. The multipliers are $1$, $0.2846$ and $e^{0.2\pi} = 1.8745$, and the cycle is hyperbolic of saddle type. The solutions in the plane $z = 0$ tend to the cycle, and those on the cylinder $r = 1$ tend to it as $t \to -\infty$ (@fig:hgr-cycle).
:::

::: figure fig:hgr-cycle {fig=n10-hgr-cycle panels=2 width=1.0}
The saddle cycle of @eq:hgr-saddle-cycle. (a) In space: the cycle (accent), two solutions in the plane $z = 0$ that spiral onto it, and two solutions on the cylinder $r = 1$ that leave it. (b) The Poincaré map on the section $\theta = 0$, in the coordinates $(r, z)$, with orbits of $P$ near its saddle at $(1, 0)$. The multipliers are $0.2846$ and $1.8745$.
:::

Applied to a Poincaré map, @thm:hgr-hartman-grobman describes the solutions near a hyperbolic periodic orbit. The map $P$ is conjugate near $\mathbf{p}$ to $DP(\mathbf{p})$, so the crossings of nearby solutions follow the pattern of a linear map. When all nontrivial multipliers lie inside the unit circle, every nearby solution tends to $\Gamma$. When some lie inside and some outside, as in @ex:hgr-saddle-cycle, the solutions that tend to $\Gamma$ form a set of lower dimension.

::: check chk:hgr-periodic-orbits
1. A map of the plane has a $2$-cycle $\{p_0, p_1\}$ with $Df(p_0) = \operatorname{diag}(2, \frac14)$ and $Df(p_1) = \operatorname{diag}(\frac13, 3)$. Is the cycle hyperbolic?
2. Change @eq:hgr-saddle-cycle to $z' = -0.1 z$. What are the multipliers, and what kind of cycle is it?
3. Why does a periodic orbit of a flow always have the multiplier $1$, while a periodic point of a map need not?
:::
