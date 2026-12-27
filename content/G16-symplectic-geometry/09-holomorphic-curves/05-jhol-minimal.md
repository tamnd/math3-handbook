---
title: Least area and monotonicity
---

We now keep the promise of @sec:jhol-opening. The proof has two parts. Stokes says that surfaces in one class have the same integral of $\omega$. An inequality in one tangent space says that this integral is at most the area.

## Wirtinger's inequality

Let $J$ be compatible with $\omega$ on a vector space $V$, and measure lengths by $g_J$. The area of the parallelogram of two vectors is
$$ |v \wedge w| = \sqrt{|v|^2\,|w|^2 - g_J(v, w)^2} . $$ {#eq:jhol-area}

::: lemma lem:jhol-wirtinger (Wirtinger's inequality for two vectors) {lean="none: planned for the Lean file of this chapter"}
For all $v, w \in V$ we have $|\omega(v, w)| \le |v \wedge w|$. Equality holds exactly if $v$ and $w$ are linearly dependent, or if their span is a complex line, that is, a plane $L$ with $JL = L$.
:::

::: proof
For dependent vectors both sides are $0$. Let $v$ and $w$ be independent, and let $w' = w - cv$ be orthogonal to $v$. Then $|v \wedge w| = |v|\,|w'|$ and $\omega(v, w) = \omega(v, w')$. Since $\omega(v, w') = \omega(Jv, Jw') = g_J(Jv, w')$, the inequality of Cauchy and Schwarz gives
$$ |\omega(v, w)| = |g_J(Jv, w')| \le |Jv|\,|w'| = |v|\,|w'| . $$
Equality holds exactly if $w'$ is a multiple of $Jv$. Then the span of $v$ and $w$ is that of $v$ and $Jv$, a complex line. Conversely, if the span is a complex line, it contains $Jv$. This vector is orthogonal to $v$, and so is $w'$. In a plane they are multiples of each other.
:::

If $v$ and $w$ are orthogonal unit vectors, then $\omega(v, w) = \cos\vartheta$, where $\vartheta$ is the angle between $Jv$ and $w$. @fig:jhol-wirtinger shows this. The value is $1$ for a complex line with the orientation $(v, Jv)$, it is $-1$ for the opposite orientation, and it is $0$ if the plane is isotropic.

::: figure fig:jhol-wirtinger {fig=g16-jhol-wirtinger width=0.95}
(a) Unit vectors $w$ orthogonal to $v$, for three angles $\vartheta$ between $Jv$ and $w$. The vector $v$ points out of the page. (b) The value of $\omega$ on the unit square with the sides $v$ and $w$, as a function of $\vartheta$. The dots belong to the vectors in (a).
:::

## Least area

The area of a smooth map $v \colon \Sigma \to M$ of a compact oriented surface is $\operatorname{area}(v) = \int_\Sigma |v_s \wedge v_t| \, ds \, dt$, in positive charts. Parts that are covered several times count several times. If $v$ is $J$-holomorphic, then $|v_s \wedge v_t| = |v_s|^2$, and the area is the energy.

We say that $v \colon \Sigma' \to M$ is a *competitor* of $u \colon \Sigma \to M$ if two conditions hold. There is a diffeomorphism $\varphi \colon \partial\Sigma \to \partial\Sigma'$ that keeps the boundary orientation, with $v \circ \varphi = u$ on $\partial\Sigma$. And $\int_{\Sigma'} v^*\theta = \int_\Sigma u^*\theta$ for each closed 2-form $\theta$ on $M$. For closed surfaces only the second condition remains, and it says $[u] = [v]$. In $\mathbb{R}^{2n}$ the second condition follows from the first: each closed $\theta$ is $d\beta$ (@thm:drc-poincare-lemma), and both integrals are the integral of $\beta$ over the boundary.

::: theorem thm:jhol-minimal (Holomorphic curves have the least area) {lean="none: Mathlib has no symplectic manifolds and no integration of forms on them"}
Let $J$ be compatible with $\omega$, and let $u \colon \Sigma \to M$ be a $J$-holomorphic curve on a compact Riemann surface with or without boundary. Then
$$ \operatorname{area}(u) = \int_\Sigma u^*\omega \le \operatorname{area}(v) $$ {#eq:jhol-least-area}
for each competitor $v \colon \Sigma' \to M$. Equality holds exactly if at each point where $v_s$ and $v_t$ are independent, they span a complex line and $\omega(v_s, v_t) > 0$.
:::

::: proof
The first equality is @prop:jhol-energy, since area and energy of $u$ agree. By the second condition $\int_\Sigma u^*\omega = \int_{\Sigma'} v^*\omega$. By @lem:jhol-wirtinger
$$ \int_{\Sigma'} v^*\omega = \int_{\Sigma'} \omega(v_s, v_t) \, ds \, dt \le \int_{\Sigma'} |v_s \wedge v_t| \, ds \, dt = \operatorname{area}(v) . $$
Both integrands are continuous. So equality holds exactly if they agree at each point. This is the case of equality in the lemma, together with $\omega(v_s, v_t) \ge 0$.
:::

So the surface $w = z^2$ over the unit disc has the least area, $3\pi$, among all compact oriented surfaces in $\mathbb{R}^4$ with its boundary curve. They may have holes and handles, and they may be far away. In a closed Kähler manifold, each closed complex curve has the least area in its class.

## Monotonicity

The next theorem is about small pieces of a curve. Let a curve pass through the center of a ball and have its boundary, if any, outside the ball. The theorem says that a flat disc is the best that it can do.

A map $u \colon \Sigma \to B$ is *proper* if the preimage of each compact set is compact. For the open ball $B = B^{2n}(r)$ this means that $u(\zeta)$ comes close to the boundary of the ball when $\zeta$ leaves all compact subsets of $\Sigma$.

::: theorem thm:jhol-monotonicity (Monotonicity) {lean="none: Mathlib has no integration of forms on surfaces"}
Let $\Sigma$ be a connected Riemann surface without boundary. Let $u \colon \Sigma \to B^{2n}(r)$ be a proper $J_0$-holomorphic map that is not constant, with $0$ in its image. For $0 < s < r$ let $a(s) = \int_{\{|u| < s\}} u^*\omega_0$. Then $a(s)$ is finite, the quotient $a(s)/s^2$ does not fall when $s$ grows, and its limit for $s \to 0$ is at least $\pi$. So
$$ a(s) \ge \pi s^2 \quad \text{for } 0 < s < r , \qquad \int_\Sigma u^*\omega_0 \ge \pi r^2 . $$ {#eq:jhol-monotonicity}
:::

::: proof
The set $\{|u| \le s\}$ is compact, so $a(s)$ is finite. As in the proof of @cor:jhol-constant, $u^*\omega_0 \ge 0$, so $a$ does not fall. The set $\{|u| < s\}$ is open and not empty, and $u$ is not constant on any open set, by the remarks after @lem:jhol-power-series. So $a(s) > 0$.

*The boundary.* Let $\rho = |u|$, a smooth function where $u \ne 0$. Call $s \in (0, r)$ regular if $d\rho \ne 0$ on $\{\rho = s\}$. By the theorem of Sard (@thm:pou-sard) the set of the values that are not regular has measure zero. The set $O$ of regular values is open, since $u$ is proper. For $s \in O$ the set $\{\rho \le s\}$ is a compact surface with the boundary $\{\rho = s\}$. Let $\ell(s)$ be the length of $u$ on this boundary. With $\alpha_z(v) = \frac12\langle iz, v\rangle$ we have $d\alpha = \omega_0$ and $|\alpha_z(v)| \le \frac12|z|\,|v|$. So Stokes gives
$$ a(s) = \int_{\{\rho = s\}} u^*\alpha \le \frac12\,s\,\ell(s) . $$ {#eq:jhol-isoperimetric}

*The growth.* On $\{\rho \in O\}$ we have $du \ne 0$, so the lengths of the vectors $du(v)$ give a Riemannian metric there, and $u^*\omega_0$ is its area form. The function $\rho$ is $u$ followed by the distance from $0$, so $|\nabla\rho| \le 1$. Let $s_1 < s_2$ lie in one interval of $O$. The flow of $\nabla\rho/|\nabla\rho|^2$ raises $\rho$ with the speed $1$. It gives coordinates on $\{s_1 < \rho < s_2\}$, namely $\rho$ and a parameter on the curve $\{\rho = s_1\}$. In them the area element is $|\nabla\rho|^{-1} \, d\rho$ times the length element of the curve $\{\rho = s\}$. So $a$ is smooth on $O$, and
$$ a'(s) = \int_{\{\rho = s\}} \frac{d\ell}{|\nabla\rho|} \ge \ell(s) \ge \frac{2a(s)}{s} . $$ {#eq:jhol-growth}
Hence $(\log a)' \ge 2/s$ on $O$.

*The comparison.* Let $0 < s < t < r$. The set $O \cap (s, t)$ is a union of disjoint open intervals, and its complement in $(s, t)$ has measure zero. The function $\log a$ does not fall, so its increase from $s$ to $t$ is at least the sum of its increases on these intervals. Therefore
$$ \log a(t) - \log a(s) \ge \int_{O \cap (s, t)} \frac{2}{x} \, dx = 2\log\frac ts , $$
and $a(t)/t^2 \ge a(s)/s^2$.

*The limit at zero.* Let $u(p) = 0$, and take a complex chart $\zeta$ with $\zeta(p) = 0$. By @lem:jhol-power-series, applied to each coordinate, $u = \zeta^kh$ with $k \ge 1$ and $h(0) = c \ne 0$ in $\mathbb{C}^n$. So $|u| = |c|\,|\zeta|^k(1 + o(1))$, and $u^*\omega_0 = |u'|^2 \, dA$, where $dA$ is the area element of the chart and $|u'|^2 = k^2|c|^2|\zeta|^{2k - 2}(1 + o(1))$. Let $0 < \delta < 1$. For small $x$ the set $\{|u| < x\}$ contains the disc of the radius $\varrho$ with $|c|\varrho^k = (1 - \delta)x$. The area of $u$ on it is
$$ k^2|c|^2 \cdot \frac{2\pi\varrho^{2k}}{2k}\,(1 + o(1)) = k\pi(1 - \delta)^2x^2\,(1 + o(1)) . $$
So the limit of $a(x)/x^2$ is at least $k\pi(1 - \delta)^2$ for each $\delta$, hence at least $k\pi \ge \pi$. The last inequality of the theorem follows for $s \to r$.
:::

The theorem is false for surfaces that are not holomorphic: a thin tube around a curve through the ball has as little area as we like. It is also false without the center: a complex line close to the boundary of the ball cuts out a small disc. But we can use each point of the curve as a center. Let $u$ be a nonconstant curve in $\mathbb{C}^n$ on a compact connected $\Sigma$ with a boundary, and let a point $u(p)$ have the distance $s > 0$ from $u(\partial\Sigma)$. The theorem for the ball of the radius $s$ around $u(p)$, and the component of its preimage that contains $p$, says that the area of $u$ is at least $\pi s^2$. So a curve with the area $A$ stays within the distance $\sqrt{A/\pi}$ of its boundary.

::: example ex:jhol-quotient (The parabola in balls)
For $u(z) = (z, z^2)$ the condition $|u| < s$ is $|z|^2 + |z|^4 < s^2$, that is, $|z|^2 < \tau$ with $\tau = \frac12(\sqrt{1 + 4s^2} - 1)$. So
$$ a(s) = \int_{|z|^2 < \tau} (1 + 4|z|^2) \, dA = \pi(\tau + 2\tau^2) = \pi(2s^2 - \tau) . $$ {#eq:jhol-parabola-ball}
The quotient $a(s)/s^2$ rises from $\pi$ at $s = 0$ to $2\pi$ for $s \to \infty$. For $s = \frac12$, $1$ and $2$ it is $1.1716\,\pi$, $1.3820\,\pi$ and $1.6096\,\pi$. Near the center the curve looks like the line $w = 0$. From far away it looks like a line that is covered twice, because $w$ is the larger coordinate and each $w \ne 0$ has two roots. @fig:jhol-monotone shows the curve and the quotient.
:::

::: figure fig:jhol-monotone {fig=g16-jhol-monotone width=0.95}
(a) The points of $w = z^2$ with real $z$ and $w$, and the balls of the radii $\frac12$, $1$ and $2$. (b) The quotient $a(s)/(\pi s^2)$ of the complex curve. The dots belong to the three balls. The dashed lines are at the heights $1$ and $2$.
:::

::: check chk:jhol-minimal
1. Compute $\omega_0(v, w)$ and $|v \wedge w|$ for $v = (1, 0)$ and $w = (i, 1)$ in $\mathbb{C}^2$. Is their span a complex line?
2. Let $u$ be the union of $m$ complex lines through $0$ in $\mathbb{C}^n$. What is $a(s)/s^2$?
3. Where does the proof of @thm:jhol-monotonicity use that $u$ is proper?
:::
