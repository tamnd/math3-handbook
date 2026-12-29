---
title: Uniqueness
---

## Minkowski's uniqueness theorem

The measure $S_K$ does not change when $K$ moves by a translation. For bodies with interior points, nothing else keeps it.

::: theorem thm:mnkp-uniqueness (Uniqueness up to translation) {lean="none: Mathlib has no mixed volumes and no surface area measure"}
Let $n \ge 2$, and let $K$ and $L$ be convex bodies in $\mathbb{R}^n$ with interior points. If $S_K = S_L$, then $L = K + x$ for some $x \in \mathbb{R}^n$.
:::

::: proof
By @eq:mnkp-defining for $K$, then $S_K = S_L$, then part 1 of @prop:mnkp-area-measure for $L$,
$$ V(K[n-1], L) = \frac1n \int h_L \, dS_K = \frac1n \int h_L \, dS_L = \operatorname{vol}(L) . $$
Minkowski's first inequality (@thm:mixv-first) gives
$$ \operatorname{vol}(L)^n = V(K[n-1], L)^n \ge \operatorname{vol}(K)^{n-1} \operatorname{vol}(L) . $$
Both volumes are positive, so $\operatorname{vol}(L) \ge \operatorname{vol}(K)$. The same argument with $K$ and $L$ exchanged gives $\operatorname{vol}(K) \ge \operatorname{vol}(L)$. So the two volumes are equal, and equality holds in @eq:mixv-first. By the case of equality in @thm:mixv-first, $L = \lambda K + x$ with $\lambda > 0$. Then $\operatorname{vol}(L) = \lambda^n \operatorname{vol}(K)$, so $\lambda = 1$.
:::

The proof uses the measure only through the integrals of support functions. It does not need the measure itself to have a density or atoms. This is typical of the subject: mixed volumes and their inequalities do the work, and the measure is the bookkeeping.

## Examples and limits of the theorem

::: example ex:mnkp-box (A box from three pairs of areas)
Let $a, b, c > 0$ and
$$ \mu = a(\delta_{e_1} + \delta_{-e_1}) + b(\delta_{e_2} + \delta_{-e_2}) + c(\delta_{e_3} + \delta_{-e_3}) $$
on $S^2$. The box $Q = [0, x] \times [0, y] \times [0, z]$ has the facets $yz$, $zx$ and $xy$ at the normals $\pm e_1$, $\pm e_2$ and $\pm e_3$. So $S_Q = \mu$ when $yz = a$, $zx = b$ and $xy = c$. The product of the three equations gives $(xyz)^2 = abc$, so $xyz = \sqrt{abc}$, and
$$ x = \sqrt{\frac{bc}{a}}, \qquad y = \sqrt{\frac{ca}{b}}, \qquad z = \sqrt{\frac{ab}{c}} . $$
By @thm:mnkp-uniqueness, every convex body with interior points and the measure $\mu$ is a translate of this box. For $a = 2$, $b = 3$ and $c = 6$ the box has the sides $3$, $2$ and $1$ and the volume $\sqrt{abc} = 6$.
:::

The theorem needs interior points. By part 6 of @prop:mnkp-area-measure, all bodies of dimension $n - 1$ in parallel hyperplanes with the same $(n-1)$-volume have the same measure. In $\mathbb{R}^3$, a disc of radius $1$ and a square of side $\sqrt\pi$, both in the plane $x_3 = 0$, have the measure $\pi(\delta_{e_3} + \delta_{-e_3})$. Bodies of dimension $n - 2$ or less all have the measure $0$. The theorem also needs $n \ge 2$; we do not define $S_K$ on the line.

In the plane, the theorem says again what Section 11.1 found for polygons: the edges as vectors fix a convex polygon up to a translation. A polygon has the vectors $|e| J^{-1} u$ as its edges, where $u$ is the outer normal of the edge $e$ and $J$ is the quarter turn of Section 11.1.

## Symmetry

The theorem turns symmetries of the measure into symmetries of the body. For a body $K$ with interior points, let $c(K) = \operatorname{vol}(K)^{-1} \int_K x \, dx$ be its centroid. A change of variables (@thm:cvar-linear) gives $c(gK + x) = g c(K) + x$ for each orthogonal map $g$ and each $x \in \mathbb{R}^n$.

::: corollary cor:mnkp-symmetry (Symmetric measures give symmetric bodies) {lean="none: Mathlib has no surface area measure"}
Let $n \ge 2$, let $K$ be a convex body in $\mathbb{R}^n$ with interior points and with $c(K) = 0$, and let $g$ be an orthogonal map.

1. If $g_* S_K = S_K$, then $gK = K$.
2. $S_{-K}(A) = S_K(-A)$ for each Borel set $A$. So $K = -K$ if and only if $S_K$ is even, that is, $S_K(-A) = S_K(A)$ for all Borel sets $A$.
:::

::: proof
By part 4 of @prop:mnkp-area-measure, $S_{gK} = g_* S_K = S_K$. By @thm:mnkp-uniqueness, $gK = K + x$ for some $x$. Then $g c(K) = c(gK) = c(K) + x$, and $c(K) = 0$ gives $x = 0$. For part 2 apply part 4 of @prop:mnkp-area-measure with $g = -I$: $S_{-K}(A) = S_K(-A)$. If $S_K$ is even, part 1 with $g = -I$ gives $-K = K$. If $K = -K$, then $S_K(-A) = S_{-K}(A) = S_K(A)$.
:::

::: example ex:mnkp-symmetric-measure (A measure with the symmetries of the cube)
Let $\mu$ be a measure on $S^2$ that satisfies the two conditions of Section 11.2 and is invariant under the $48$ orthogonal maps that permute the coordinates and change their signs. Section 11.5 shows that $\mu = S_K$ for a body $K$. Move $K$ so that $c(K) = 0$. By @cor:mnkp-symmetry, $K$ is invariant under the same $48$ maps. Its support function satisfies $h_K(\pm u_{\pi(1)}, \pm u_{\pi(2)}, \pm u_{\pi(3)}) = h_K(u)$ for every permutation $\pi$ and every choice of signs. @ex:mnkp-blaschke-cube uses this to compute a body from its measure.
:::

::: check chk:mnkp-uniqueness

1. Find the box with $S_Q = \delta_{e_1} + \delta_{-e_1} + 4(\delta_{e_2} + \delta_{-e_2}) + 4(\delta_{e_3} + \delta_{-e_3})$.
2. Where does the proof of @thm:mnkp-uniqueness use the interior points of $K$ and $L$?
3. A convex body $K$ in the plane has an even measure $S_K$. Show that $K$ has a centre of symmetry.
:::
