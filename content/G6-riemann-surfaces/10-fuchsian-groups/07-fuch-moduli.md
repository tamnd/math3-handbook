---
title: Moduli
---

A compact surface of genus $g \geq 1$ is not determined by $g$. This section asks how many surfaces of genus $g$ there are. For $g = 1$ we have a full answer.

## The tori

::: proposition prop:fuch-moduli-tori (The space of tori) {lean="none: the proof lifts a biholomorphic map between tori to an affine map of the plane, and Mathlib has no such lifting"}
The map $\tau \mapsto \mathbb{C}/\Lambda_\tau$ gives a bijection from $H/\operatorname{PSL}(2, \mathbb{Z})$ onto the set of tori up to biholomorphic maps. So $j$ gives a bijection from this set onto $\mathbb{C}$.
:::

::: proof
Each lattice is similar to some $\Lambda_\tau$ with $\tau \in H$, and similar lattices give biholomorphic tori. Conversely, let $f \colon \mathbb{C}/\Lambda \to \mathbb{C}/\Lambda'$ be biholomorphic. Its composition with $\mathbb{C} \to \mathbb{C}/\Lambda$ lifts to a map $\tilde{f} \colon \mathbb{C} \to \mathbb{C}$, and a lift of $f^{-1}$ gives an inverse up to a translation. So $\tilde{f}(z) = az + b$. For $\omega \in \Lambda$ the difference $\tilde{f}(z + \omega) - \tilde{f}(z) = a \omega$ is in $\Lambda'$. So $a \Lambda \subset \Lambda'$, and the same for $f^{-1}$ gives $a \Lambda = \Lambda'$. By @prop:ell-similar-lattices the lattices $\Lambda_\tau$ and $\Lambda_{\tau'}$ are similar exactly when $\tau$ and $\tau'$ are in one orbit. The last claim is @prop:fuch-j-invariant.
:::

So the tori depend on one complex parameter. The square torus and the hexagonal torus are the two elliptic points $i$ and $\rho$. They are the tori with additional automorphisms that fix $0$.

## Genus at least two

Let $\mathcal{M}_g$ be the set of compact Riemann surfaces of genus $g$ up to biholomorphic maps, the **moduli space of Riemann surfaces** of genus $g$. Riemann found that a surface of genus $g \geq 2$ depends on $3g - 3$ complex parameters. This number also comes from Riemann-Roch. A *holomorphic quadratic differential* is locally $f(z) \, dz^2$ with $f$ holomorphic. After division by $\omega^2$, for a holomorphic differential $\omega \neq 0$ with $K = (\omega)$, these are the functions in $L(2K)$.

::: proposition prop:fuch-moduli-count (Quadratic differentials) {lean="none: the proof uses the Riemann-Roch theorem, which Mathlib does not have"}
On a compact Riemann surface of genus $g \geq 2$ the holomorphic quadratic differentials form a vector space of dimension $l(2K) = 3g - 3$.
:::

::: proof
By @prop:rroc-canonical $\deg 2K = 4g - 4$, which is larger than $2g - 2$. So $l(2K) = 4g - 4 + 1 - g = 3g - 3$ by @prop:rroc-large-degree.
:::

For $g = 1$ we have $K = 0$ and $l(2K) = 1$, again the number of parameters. We state the following facts without proof. The quadratic differentials of $X$ describe the small changes of the complex structure of $X$ [@teichmuller1940], and $\mathcal{M}_g$ is a space of complex dimension $3g - 3$. It has singular points at some surfaces with automorphisms, as $H/\operatorname{PSL}(2, \mathbb{Z})$ has special points at $i$ and $\rho$. One removes them by marking. A *marking* of $X$ is a homeomorphism $M_g \to X$ that keeps the orientation, up to homotopy. The **Teichmüller space** $\mathcal{T}_g$ is the set of marked surfaces up to biholomorphic maps that respect the markings. For $g \geq 2$ it is homeomorphic to $\mathbb{R}^{6g - 6}$, and $\mathcal{M}_g$ is its quotient by a discrete group. For $g = 1$ the space $\mathcal{T}_1$ is $H$, and the group is $\operatorname{PSL}(2, \mathbb{Z})$.

The coordinates of Fenchel and Nielsen [@fenchelnielsen2003] make the number $6g - 6$ visible. We state them without proof too. A surface of genus $g$ with its hyperbolic metric can be cut along $3g - 3$ disjoint closed geodesics into $2g - 2$ *pairs of pants*, spheres with three holes (@fig:fuch-pants). Each has three boundary curves, and $\frac{1}{2} \cdot 3 (2g - 2) = 3g - 3$. The three lengths determine a pair of pants, and all lengths are possible. At each curve there is one more number, the twist. Together there are $3g - 3$ lengths and $3g - 3$ twists. The areas agree with @thm:fuch-area. A pair of pants consists of two hexagons with right angles. By @cor:fuch-polygon-area each has the area $4 \pi - 3 \pi = \pi$, so the surface has the area $2 \pi (2g - 2)$.

::: figure fig:fuch-pants {fig=g6-fuch-pants width=0.95}
(a) Three closed geodesics on a surface of genus $2$. (b) They cut it into two pairs of pants. The lengths $\ell_1, \ell_2, \ell_3$ and three twists (arrows) determine the surface with its marking. The twists are real numbers that also count full turns.
:::

::: check chk:fuch-moduli
1. Are $\mathbb{C}/(\mathbb{Z} + 2i \mathbb{Z})$ and $\mathbb{C}/(\mathbb{Z} + \frac{i}{2} \mathbb{Z})$ biholomorphic?
2. How many real parameters do the surfaces of genus $3$ have? How many geodesics cut such a surface into pairs of pants, and how many pairs are there?
:::
