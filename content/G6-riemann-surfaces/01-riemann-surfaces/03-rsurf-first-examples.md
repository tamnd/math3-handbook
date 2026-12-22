---
title: First examples
---

This section builds the first Riemann surfaces from objects of N5: open sets of the plane, the sphere, the tori and the graphs of functions. In each case we name an atlas and check that its transition maps are holomorphic.

## Open sets and graphs

Let $X$ be a Riemann surface and $W \subseteq X$ a connected open set. The charts of $X$, restricted to their intersections with $W$, form a holomorphic atlas on $W$. With it, $W$ is a Riemann surface, since the subspace $W$ is Hausdorff with a countable base. In particular each region of $\mathbb{C}$ is a Riemann surface with one chart, the inclusion. Two examples are the unit disc $\mathbb{D} = \{ |z| < 1 \}$ and the upper half-plane $H = \{ \operatorname{Im} z > 0 \}$.

Let $f$ be holomorphic on a region $D \subseteq \mathbb{C}$. Its graph $G = \{ (z, f(z)) : z \in D \} \subseteq \mathbb{C}^2$ has one chart, the projection $(z, w) \mapsto z$, a homeomorphism onto $D$ with the inverse $z \mapsto (z, f(z))$. The surface $X = \{ w^2 = z \}$ of Section 1.1 is of this kind, with the roles of $z$ and $w$ exchanged: it is the graph of $z = w^2$ over the $w$-plane. Section 1.6 shows that a smooth plane curve is such a graph near each of its points.

## The Riemann sphere

N5 made the extended plane $\mathbb{C} \cup \{ \infty \}$ into a compact metric space, the [[riemann-sphere]] (@def:hol-riemann-sphere, @prop:hol-sphere-compact). A neighbourhood of $\infty$ is the outside of a disc together with $\infty$, and $w = 1/z$ carries it to a disc about $0$.

::: example ex:rsurf-sphere (The Riemann sphere)
Let $\mathbb{P}^1 = \mathbb{C} \cup \{ \infty \}$, with the charts
$$ \varphi_0 \colon \mathbb{C} \to \mathbb{C}, \ \varphi_0(z) = z , \qquad \varphi_1 \colon \mathbb{P}^1 \setminus \{ 0 \} \to \mathbb{C}, \ \varphi_1(z) = 1/z , \ \varphi_1(\infty) = 0 . $$ {#eq:rsurf-sphere-charts}
Both are homeomorphisms onto $\mathbb{C}$, and the transition map $\varphi_1 \circ \varphi_0^{-1}(z) = 1/z$ on $\mathbb{C} \setminus \{ 0 \}$ is holomorphic. The space is a compact metric space, so it is Hausdorff with a countable base, and it is connected. So $\mathbb{P}^1$ is a compact Riemann surface.
:::

The sphere also has the smooth structure of G4, given by the two stereographic projections. By @prop:smf-stereographic-transition their transition map is $\mathbf{u} \mapsto \mathbf{u}/\lVert \mathbf{u} \rVert^2$, which reads $z \mapsto 1/\bar{z}$ in complex notation. It is smooth but not holomorphic. The projection $\varphi_N$ from the north pole is the chart $\varphi_0$, by the formula of N5 (@def:hol-stereographic), and the projection from the south pole is $\overline{\varphi_1}$. So the complex charts are $\varphi_N$ and the conjugate of $\varphi_S$, and the smooth structure is the same. @fig:rsurf-sphere-charts shows the two charts.

::: figure fig:rsurf-sphere-charts {fig=g6-rsurf-sphere-charts width=0.9}
The Riemann sphere with its two charts. (a) The chart $z$ covers the sphere minus the north pole $\infty$, and the chart $w$ covers the sphere minus the south pole $0$. (b) The transition $w = 1/z$ maps the circle $|z| = 2$ to the circle $|w| = \frac{1}{2}$, reversing its direction, and fixes the unit circle as a set.
:::

## Tori

Let $\Lambda = \mathbb{Z} \omega_1 + \mathbb{Z} \omega_2$ be a lattice (@def:ell-lattice), and let $\pi \colon \mathbb{C} \to \mathbb{C}/\Lambda$ be the quotient map onto the [[complex-torus]] of @def:ell-torus. Let $2 \varepsilon$ be the length of a shortest nonzero vector of $\Lambda$.

::: example ex:rsurf-torus (Complex tori)
For $a \in \mathbb{C}$, no two points of the disc $D(a, \varepsilon)$ differ by a vector of $\Lambda$, since their distance is less than $2 \varepsilon$. So $\pi$ is injective on $D(a, \varepsilon)$. It is continuous, and it is open: if $D(z, r) \subseteq V$ and $d([w], [z]) < r$, then $w - \omega \in D(z, r)$ for some $\omega \in \Lambda$, so $[w] \in \pi(V)$. So $\pi$ maps $D(a, \varepsilon)$ homeomorphically onto an open set $U_a$, and its inverse $\varphi_a \colon U_a \to D(a, \varepsilon)$ is a complex chart.

Let $z \in \varphi_a(U_a \cap U_b)$. Then $\varphi_b \circ \varphi_a^{-1}(z) = z + \omega(z)$ for the one $\omega(z) \in \Lambda$ with $z + \omega(z) \in D(b, \varepsilon)$. The function $\omega(z) = \varphi_b(\varphi_a^{-1}(z)) - z$ is continuous with values in the discrete set $\Lambda$, so it is locally constant. So each transition map is a translation on each component of its domain, and it is holomorphic. The torus is a compact metric space, the image of a closed parallelogram, and it is connected. So $\mathbb{C}/\Lambda$ is a compact Riemann surface.
:::

The same disc shows that $\pi$ is a covering map (@def:covr-covering). The set $\pi^{-1}(U_a)$ is the union of the discs $D(a + \omega, \varepsilon)$ for $\omega \in \Lambda$. They are disjoint, since their centres are at least $2 \varepsilon$ apart, and $\pi$ maps each of them homeomorphically onto $U_a$. In the charts $\varphi_a$, the map $\pi$ is the identity of $D(a, \varepsilon)$. @fig:rsurf-torus shows the parallelogram and the torus.

::: figure fig:rsurf-torus {fig=g6-rsurf-torus width=0.9}
(a) The lattice of $\omega_1 = 1$ and $\omega_2 = 0.3 + 0.9 i$, with a fundamental parallelogram and a chart disc $D(a, \varepsilon)$ of radius half the shortest lattice vector. (b) The torus, where the sides of the parallelogram are glued in pairs: the two marked once become one circle, and the two marked twice become another.
:::

The same construction with the group $\mathbb{Z}$ of translations $z \mapsto z + n$ gives the cylinder $\mathbb{C}/\mathbb{Z}$, with the charts given by the discs of radius $\frac{1}{2}$.

::: example ex:rsurf-cylinder (The cylinder is the punctured plane)
The map $E([z]) = e^{2 \pi i z}$ is well defined on $\mathbb{C}/\mathbb{Z}$, since $e^{2 \pi i (z + n)} = e^{2 \pi i z}$. It is a bijection onto $\mathbb{C} \setminus \{ 0 \}$, since $e^{2 \pi i z} = e^{2 \pi i w}$ exactly when $z - w \in \mathbb{Z}$, and $\exp$ is onto $\mathbb{C} \setminus \{ 0 \}$. In each chart of the cylinder, $E$ is the function $z \mapsto e^{2 \pi i z}$, which is holomorphic with the derivative $2 \pi i e^{2 \pi i z} \neq 0$. The inverse of $E$ is given locally by $\frac{1}{2 \pi i}$ times a branch of $\log$, which is again holomorphic.
:::

So the cylinder and the punctured plane are the same Riemann surface, in the sense of the biholomorphic maps of Section 1.5. The cylinder is not compact, and neither is the punctured plane.

::: check chk:rsurf-first-examples
1. Write the transition map between the charts $\varphi_1$ of $\mathbb{P}^1$ and the chart $\psi(z) = 1/(z - 1)$ on $\mathbb{P}^1 \setminus \{ 1 \}$, with $\psi(\infty) = 0$.
2. For $\Lambda = \mathbb{Z} + \mathbb{Z} i$, find $\varepsilon$, and the transition map $\varphi_b \circ \varphi_a^{-1}$ for $a = 0$ and $b = 0.9$ near $z = 0.45$ and near $z = -0.45 + 0.2 i$, if it is defined there.
3. Show that $\mathbb{C}/\mathbb{Z}$ is not compact.
:::
