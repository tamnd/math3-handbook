---
title: Bubbles
---

Let $u_1, u_2, \dots$ be holomorphic spheres in one class. They all have the same energy. Does a subsequence converge? On a compact manifold the values $u_k(\zeta)$ cannot run away, but the derivatives can. This section looks at a family of conics in which this happens. Then it states the theorem of Gromov, which says that nothing worse can happen.

## A family of conics

For $\varepsilon > 0$ let $C_\varepsilon$ be the conic $xy = \varepsilon z^2$ in $\mathbb{C}P^2$. It is the image of the holomorphic sphere
$$ u_\varepsilon(\zeta) = [\zeta^2 : \varepsilon : \zeta] , \qquad u_\varepsilon(\infty) = [1 : 0 : 0] . $$ {#eq:jhol-conic}
In the affine chart $z = 1$ this is $x = \zeta$, $y = \varepsilon/\zeta$. For $\varepsilon \to 0$ the equation becomes $xy = 0$, a pair of lines that meet in the point $o = [0 : 0 : 1]$. @fig:jhol-conics shows the real points. But a sphere cannot become two spheres in a continuous way. So where does the second line go?

::: figure fig:jhol-conics {fig=g16-jhol-conics width=0.6}
The real points of $xy = \varepsilon$ in the chart $z = 1$, for $\varepsilon = 1$, $0.3$, $0.1$ and $0.01$. The last hyperbola is hardly different from the two axes, except near the origin.
:::

::: proposition prop:jhol-conics (Conics that split) {lean="none: Mathlib has no Fubini-Study form"}
1. The energy of $u_\varepsilon$ is $2\pi$ for each $\varepsilon > 0$.
2. On each compact subset of $S^2 \setminus \{0\}$ the maps $u_\varepsilon$ converge with all derivatives to $u_0(\zeta) = [\zeta : 0 : 1]$, a parametrization of the line $y = 0$.
3. On each compact subset of $\mathbb{C}$ the maps $\eta \mapsto u_\varepsilon(\varepsilon\eta)$ converge with all derivatives to $v(\eta) = [0 : 1 : \eta]$, a parametrization of the line $x = 0$.
4. The energy of $u_\varepsilon$ in the disc $|\zeta|^2 < \tau$ is
$$ \pi \cdot \frac{2\tau^2 + \tau}{\tau^2 + \tau + \varepsilon^2} . $$ {#eq:jhol-conic-energy}
For $\tau = \varepsilon$ it is $\pi$.
:::

::: proof
*Part 1.* The map $[\zeta^2 : \varepsilon : \zeta]$ is the image of $[\zeta^2 : 1 : \zeta]$ under $[x : y : z] \mapsto [x : \varepsilon y : z]$. This map of $\mathbb{C}P^2$ is homotopic to the identity through $[x : \lambda y : z]$ with $\varepsilon \le \lambda \le 1$ (or $1 \le \lambda \le \varepsilon$). So the class of $u_\varepsilon$ is that of the conic of @sec:jhol-spheres, with the energy $2\pi$.

*Part 2.* For $\zeta \ne 0$ we have $u_\varepsilon(\zeta) = [\zeta : \varepsilon/\zeta : 1] = [1 : \varepsilon/\zeta^2 : 1/\zeta]$. The first form shows the convergence on the sets $\delta \le |\zeta| \le \delta^{-1}$, in the chart $z = 1$. The second shows it near $\infty$, in the chart $x = 1$ with the coordinate $1/\zeta$ on $S^2$. In both cases the coordinates are polynomials in $\varepsilon$ with coefficients that are smooth on the compact set.

*Part 3.* We have $u_\varepsilon(\varepsilon\eta) = [\varepsilon^2\eta^2 : \varepsilon : \varepsilon\eta] = [\varepsilon\eta^2 : 1 : \eta]$. In the chart $y = 1$ this is a polynomial in $\varepsilon$.

*Part 4.* Let $F(\zeta) = (\zeta^2, \varepsilon, \zeta)$. The projection of $\mathbb{C}^3 \setminus \{0\}$ to the unit sphere divides by the length. By the computation of @ex:darb-fs-chart, $u_\varepsilon^*\omega_{\mathrm{FS}} = d(F^*\alpha/|F|^2)$ with $\alpha_z(v) = \frac12\langle iz, v\rangle$. On the circle $|\zeta| = \sqrt\tau$ the derivative of $F$ by the angle is $(2i\zeta^2, 0, i\zeta)$. So $F^*\alpha = \frac12(2|\zeta|^4 + |\zeta|^2) \, d\theta = \frac12(2\tau^2 + \tau) \, d\theta$, and $|F|^2 = \tau^2 + \varepsilon^2 + \tau$. The theorem of Stokes gives @eq:jhol-conic-energy. For $\tau = \varepsilon$ the numerator and the denominator are both $2\varepsilon^2 + \varepsilon$.
:::

Half of the energy sits in the disc $|\zeta| < \sqrt\varepsilon$, however small $\varepsilon$ is. In the chart $y = 1$ the map is $\zeta \mapsto (\zeta^2/\varepsilon, \zeta/\varepsilon)$, so its derivative at $0$ has the length $1/\varepsilon$. It blows up there. The limit $u_0$ on $S^2 \setminus \{0\}$ does not see this disc and has only the energy $\pi$. The missing energy $\pi$ belongs to $v$. We see it only through a lens that enlarges the disc by the factor $1/\varepsilon$. This is **bubbling**: energy concentrates at a point of the domain, and a new scale shows another sphere there, the *bubble*. @fig:jhol-bubble shows the two parts.

::: figure fig:jhol-bubble {fig=g16-jhol-bubble width=1.0}
(a) The energy in the disc $|\zeta| < e^x$, divided by $\pi$, for four values of $\varepsilon$. Each curve has a step from $0$ to $1$ near $e^x = \varepsilon$ and a step from $1$ to $2$ near $e^x = 1$. (b) The sphere for small $\varepsilon$ has a thin neck, and in the limit it splits into two spheres that touch in the point $o$.
:::

The formula shows the two limits one after the other. For fixed $\tau$ and $\varepsilon \to 0$ the energy tends to $\pi + \pi\tau/(1 + \tau)$. The first term is the bubble, and the second is the energy of $u_0$ in the disc.

::: example ex:jhol-neck (The neck)
Let $\varepsilon = 10^{-2}$. How much of the area of $C_\varepsilon$ lies in the small ball $|x|^2 + |y|^2 < s^2$ of the chart $z = 1$ around $o$? With $\tau = |\zeta|^2$ the condition is $\tau + \varepsilon^2/\tau < s^2$. For $s^2 > 2\varepsilon$ this is the ring between the two roots $\tau_\pm = \frac12(s^2 \pm \sqrt{s^4 - 4\varepsilon^2})$. At the roots the denominator of @eq:jhol-conic-energy is $\tau(1 + s^2)$, so the area is
$$ \pi \cdot \frac{(2\tau_+ + 1) - (2\tau_- + 1)}{1 + s^2} = \frac{2\pi\sqrt{s^4 - 4\varepsilon^2}}{1 + s^2} . $$ {#eq:jhol-neck}
For $s^2 = 0.1$ it is $0.5597$. The two limit lines have the area $2\pi s^2/(1 + s^2) = 0.5712$ in this ball. So the area does not stay in the neck: the ring $\tau_- < |\zeta|^2 < \tau_+$ is long in the scale $\log|\zeta|$, but for small $s$ it carries little energy.
:::

## The theorem of Gromov

The next theorem says that bubbles are the only way in which compactness fails. We state it for spheres and for structures that may change with $k$.

::: theorem thm:jhol-gromov-compactness (Gromov compactness, stated) {lean="none: Mathlib has no holomorphic curves in almost complex manifolds"}
Let $(M, \omega)$ be a closed symplectic manifold. Let $J_k \to J$ be compatible almost complex structures that converge in the $C^\infty$ topology. Let $u_k \colon S^2 \to M$ be $J_k$-holomorphic spheres with $E(u_k) \le C$ for a constant $C$. Then, for a subsequence, there are finitely many $J$-holomorphic spheres $v_1, \dots, v_m$, Möbius maps $\varphi_k^i$ and finite sets $Z_i \subset S^2$ for $1 \le i \le m$ with these properties.

1. For each $i$ the maps $u_k \circ \varphi_k^i$ converge to $v_i$ with all derivatives, uniformly on compact subsets of $S^2 \setminus Z_i$.
2. No energy is lost: $E(u_k) \to E(v_1) + \dots + E(v_m)$. For large $k$ also $[u_k] = [v_1] + \dots + [v_m]$.
3. If $Z_i$ is not empty, then the energy that concentrates at a point of $Z_i$ is the sum of the energies of some of the $v_j$ with $j \ne i$. At least one of these is not constant.
:::

This is the **Gromov compactness theorem for holomorphic curves**. The energy that concentrates at $\zeta \in Z_i$ is the limit, for $\delta \to 0$, of the limits of the energies of $u_k \circ \varphi_k^i$ in the disc of the radius $\delta$ around $\zeta$, in the chart $1/\zeta$ for $\zeta = \infty$. The theorem is due to Gromov [@gromov1985]. The monograph [@mcduffsalamon2004] treats spheres in detail. We do not prove it. In the example $m = 2$, the maps are $v_1 = u_0$ and $v_2 = v$, and $\varphi^2_\varepsilon(\eta) = \varepsilon\eta$. The sets are $Z_1 = \{0\}$ and $Z_2 = \{\infty\}$, and $\pi$ concentrates at each of the two points.

The Möbius maps are needed even without bubbles. The spheres $[k\zeta : 1]$ in $\mathbb{C}P^1$ all have the same image, and they converge to a constant outside $\zeta = 0$. The choice $\varphi_k(\zeta) = \zeta/k$ repairs this.

::: corollary cor:jhol-no-bubble (No bubble in a class of least area) {lean="none: follows from a stated theorem that Mathlib does not have"}
This follows from @thm:jhol-gromov-compactness. Let $(M, \omega)$, $J_k$ and $J$ be as there. Let $A$ be the class of a sphere with $\omega(A) > 0$, and suppose that no smooth sphere $v$ in $M$ has $0 < \omega([v]) < \omega(A)$. Let $u_k$ be $J_k$-spheres in the class $A$. Then there are Möbius maps $\varphi_k$ such that a subsequence of $u_k \circ \varphi_k$ converges with all derivatives on $S^2$ to a $J$-sphere in the class $A$.
:::

::: proof
The energies are $E(u_k) = \omega(A)$, so the theorem applies. Each $v_i$ that is not constant has the energy $\omega([v_i]) > 0$, hence at least $\omega(A)$. The sum of the energies is $\omega(A)$. So exactly one $v_i$ is not constant, say $v_1$. If $Z_1$ were not empty, a second one would be nonconstant, by part 3. So $Z_1$ is empty, and $u_k \circ \varphi_k^1 \to v_1$ on all of $S^2$. For large $k$ the two maps are close and therefore homotopic, so $[v_1] = A$.
:::

In $\mathbb{C}P^n$ the class of a line has the least positive symplectic area, since $\mathbb{C}P^1$ is the $2$-skeleton of $\mathbb{C}P^n$ and its class generates $H_2(\mathbb{C}P^n)$ (@prop:cell-cpn). So each sphere has the symplectic area $m\pi$ with an integer $m$. Hence lines do not bubble, and conics can.

::: check chk:jhol-bubbling
1. For which $\tau$ is the energy in @eq:jhol-conic-energy equal to $\frac32\pi$ in the limit $\varepsilon \to 0$?
2. Find the limit of $u_\varepsilon(\sqrt\varepsilon\,\eta)$ on compact subsets of $\mathbb{C} \setminus \{0\}$. Which part of the picture does it show?
3. Can three nonconstant spheres appear in the limit of a sequence of conics in $\mathbb{C}P^2$?
:::
