---
title: "Link: Gauss-Bonnet and Poincaré-Hopf"
---

G3 meets the Euler characteristic through curvature and vector fields, on smooth surfaces in $\mathbb{R}^3$. This section matches its three uses with the degree and the cellular Euler characteristic of this chapter. The rest of the volume does not depend on it.

## Curvature and cells {#sec:cell-link-gauss-bonnet link=G3}

G3 defines $\chi(\mathcal{T}) = V - E + F$ for a smooth triangulation $\mathcal{T}$ of a compact surface $S$ (@def:ggb-euler-characteristic). @thm:ggb-gauss-bonnet gives $\iint_S K \, dA = 2 \pi \chi(\mathcal{T})$, and @thm:ggb-chi-invariant concludes that $\chi(\mathcal{T})$ does not depend on the triangulation. The vertices, the open edges and the open triangles of $\mathcal{T}$ are the cells of a CW structure on $S$, as the Link section of Chapter 5 shows. So $\chi(\mathcal{T})$ is $\chi(S)$ in the sense of @def:cell-euler.

@thm:cell-euler-invariance now gives what G3 left open. The number $\chi(S)$ is the alternating sum of the Betti numbers of $S$, so it is the same for homeomorphic surfaces, and even for surfaces of the same homotopy type. A surface with $\chi(S) = 2 - 2 g$ has $\iint_S K \, dA = 2 \pi (2 - 2 g)$, whatever its smooth shape. Chapter 5 reached the same conclusion through the abelianized fundamental group. The present argument works in every dimension, where no curvature integral of this simple form is available.

## Index sums and the hairy ball {#sec:cell-link-poincare-hopf link=G3}

G3 defines the index of an isolated zero $\mathbf{p}$ of a vector field $\mathbf{w}$ as a winding number (@def:ggb-index). In a positive chart, the field gives a map $\mathbf{w}/|\mathbf{w}|$ from a small circle round $\mathbf{p}$ to the unit circle. Its winding number is the degree of this map in the sense of @def:cell-degree, by the remark on $n = 1$ in @sec:cell-degree. The Poincaré-Hopf theorem of G3 (@thm:ggb-poincare-hopf) says that the indices add up to $\chi(S)$.

The field of @fig:cell-hairy-ball has one zero, at the north pole, and its direction turns twice round it. So its index is $2 = \chi(S^2)$, as @thm:ggb-poincare-hopf requires. G3 deduces the hairy ball theorem (@thm:ggb-hairy-ball) for smooth fields on surfaces with $\chi(S) \neq 0$. @prop:cell-hairy-ball needs neither smoothness nor isolated zeros, but it covers only the spheres. For $S^2$ the two meet: a field with isolated zeros on $S^2$ has the index sum $2$, so it has a zero.

Hopf proved the theorem in every dimension [@hopf1927]. Let $M$ be a compact smooth manifold of dimension $n$. The index of a zero is the degree of $\mathbf{w}/|\mathbf{w}|$ on a small sphere $S^{n-1}$ round it, and the indices of a field add up to $\chi(M)$. @exr:cell-hopf1927 checks the case of the dipole field on $S^n$, with one zero of index $1 + (-1)^n = \chi(S^n)$.

## Rotation index and the Gauss map {#sec:cell-link-rotation link=G3}

The rotation index of a closed regular plane curve $\boldsymbol{\gamma}$ on $[a, b]$ (@def:gpc-rotation-index) is the change of an angle function of $\boldsymbol{\gamma}'$, divided by $2 \pi$. By @prop:gpc-winding-tangent it is the winding number of $\boldsymbol{\gamma}'$ round $\mathbf{0}$. Identify $[a, b]$ with its ends glued to the circle. Then the rotation index is the degree of the map $\boldsymbol{\gamma}' / |\boldsymbol{\gamma}'| \colon S^1 \to S^1$, by @def:cell-degree and the remark on $n = 1$. The theorem of turning tangents (@thm:gpc-hopf) says that this degree is $\pm 1$ for a simple curve. A figure eight has the degree $0$, and it is a closed curve whose tangent map is homotopic to a constant.

One dimension up, the tangent map becomes the Gauss map $\mathbf{N} \colon S \to S^2$ of a compact oriented surface $S$ in $\mathbb{R}^3$. Hopf showed that its degree is $\chi(S)/2$ [@hopf1926]. Here the degree is taken with the generators of $H_2$ given by the orientations, as in part 2 of @def:cell-degree. At a point where $K \neq 0$ the map $\mathbf{N}$ is a local diffeomorphism, and its local degree is the sign of $K$. Away from a set of measure zero, the points of $S^2$ have finite preimages, and @lem:cell-local-sum counts them with these signs. Integrating the count over $S^2$ gives
$$ \iint_S K \, dA = 4 \pi \deg \mathbf{N} , $$
and @thm:ggb-gauss-bonnet turns this into $\deg \mathbf{N} = \chi(S)/2 = 1 - g$. The round sphere has $\deg \mathbf{N} = 1$, and a torus of revolution has $\deg \mathbf{N} = 0$: its outer half covers $S^2$ once with $K > 0$ and its inner half once with $K < 0$. The measure zero step is Sard's theorem, which this volume does not prove [@milnor1965].
