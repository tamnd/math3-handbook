---
title: The genus
---

A compact Riemann surface is, first of all, a compact surface. G5 classified the compact surfaces up to homeomorphism. This section finds which of them carry a complex structure, and names the one number that tells them apart.

Let $X$ be a compact Riemann surface. It is connected and Hausdorff, and its charts make it a topological manifold of dimension $2$. So it is a closed surface in the sense of G5. By Radó's theorem on triangulations (@thm:cw-rado) it is homeomorphic to the surface $X_W$ of a family $W$ of triangles, and by @lem:cw-one-polygon to the surface $X_w$ of one word $w$. A second route to a triangulation avoids this theorem. The smooth structure of $X$ from Section 1.2 has a smooth triangulation by @thm:pou-triangulation, and @exr:rsurf-triangulable carries this out. By @thm:cw-classification, $X$ is then homeomorphic to exactly one of $S^2$, the surfaces $M_g$ with $g \ge 1$, and the surfaces $N_h$ with $h \ge 1$.

The surfaces $N_h$ do not occur. By @prop:rsurf-orientable, $X$ has an oriented atlas. On a smooth manifold an oriented atlas gives a homological orientation, as G5, Section 11.7 shows, so $X$ is orientable in the sense of G5, Chapter 11. By @thm:pdual-top-homology, $H_2(X) \cong \mathbb{Z}$. The same theorem gives $H_2(N_h) = 0$, since $N_h$ is not orientable. Homology is a topological invariant, so $X$ is not homeomorphic to any $N_h$. This proves the first half of the next definition.

::: definition def:rsurf-genus (Genus) {lean="none: the definition needs the classification of compact surfaces, which Mathlib does not have"}
Let $X$ be a compact Riemann surface. Then $X$ is homeomorphic to $S^2$ or to exactly one surface $M_g$ with $g \ge 1$. The **genus of a compact Riemann surface** $X$ is $g(X) = 0$ in the first case and $g(X) = g$ in the second.
:::

Recall that $M_g$ is the surface of the word $a_1 b_1 a_1^{-1} b_1^{-1} \cdots a_g b_g a_g^{-1} b_g^{-1}$. Its cell structure has one vertex, $2 g$ edges and one face. So its Euler characteristic is $\chi(M_g) = 1 - 2g + 1$. By @prop:shom-euler applied to the cellular chain complex, this number is also the alternating sum of the ranks of the homology groups. So it is a topological invariant, and for each compact Riemann surface
$$ \chi(X) = \sum_{n=0}^{2} (-1)^n \operatorname{rank} H_n(X) = 2 - 2 g(X) . $$ {#eq:rsurf-euler-genus}
Here $H_0(X) \cong H_2(X) \cong \mathbb{Z}$, so $H_1(X)$ has rank $2g$. Any triangulation of $X$, with $V$ vertices, $E$ edges and $F$ triangles, gives $V - E + F = 2 - 2g$. This is how Chapter 2 computes the genus: it lifts a triangulation of $\mathbb{P}^1$ through a holomorphic map.

The first two running surfaces have their genus now. The sphere $\mathbb{P}^1$ is homeomorphic to $S^2$ by stereographic projection, so $g(\mathbb{P}^1) = 0$. For a lattice $\Lambda = \mathbb{Z} \omega_1 + \mathbb{Z} \omega_2$, the real linear map that sends $1$ to $\omega_1$ and $i$ to $\omega_2$ maps $\mathbb{Z}^2$ onto $\Lambda$. It induces a homeomorphism $\mathbb{R}^2/\mathbb{Z}^2 \to \mathbb{C}/\Lambda$. The unit square with its sides glued by translation is the word $a b a^{-1} b^{-1}$, so $\mathbb{C}/\Lambda \cong M_1$ and $g(\mathbb{C}/\Lambda) = 1$.

For the surface $y^2 = x^5 - 1$ a count by sheets already suggests the answer. Over $\mathbb{P}^1$ it has two sheets, which meet over the five roots of $x^5 - 1$ and over $\infty$, by Section 1.7. Triangulate $\mathbb{P}^1$ with these six points among the vertices, so that $V - E + F = 2$. Lift the triangulation to the surface. Each edge and each face has two lifts, and each vertex has two, except the six branch points, which have one. So $\chi = 2 \cdot 2 - 6 = -2$, and the genus is $2$. Chapter 2 turns this count into the Riemann-Hurwitz formula. It also proves that the Klein quartic has genus $3$ and the Fermat curve of degree $d$ has genus $(d - 1)(d - 2)/2$ (@fig:rsurf-genus).

::: figure fig:rsurf-genus {fig=g6-rsurf-genus width=0.95}
The closed orientable surfaces of genus $0$, $1$, $2$ and $3$, each with a running surface of that genus: the sphere $\mathbb{P}^1$, the torus $\mathbb{C}/\Lambda$, the surface $y^2 = x^5 - 1$ and the Klein quartic. The Fermat quartic also has genus $3$.
:::

The genus is a topological invariant, but it does not fix the complex structure. All tori $\mathbb{C}/\Lambda$ are homeomorphic to $M_1$. Two of them are biholomorphic only when the lattices are similar, $\Lambda' = a \Lambda$ for some $a \ne 0$, and Chapter 7 proves this with the $j$-invariant. So the complex structures on $M_1$ form a family with one complex parameter. Genus $0$ is different: Chapter 6 shows that each compact Riemann surface of genus $0$ is biholomorphic to $\mathbb{P}^1$.

::: check chk:rsurf-genus
1. Find the genus of the compact Riemann surfaces $\mathbb{P}^1$ and $\mathbb{C}/(\mathbb{Z} + \mathbb{Z} i)$, and the rank of $H_1$ of each.
2. Count the vertices, edges and faces of the octahedron, and check that the sphere has genus $0$.
3. The surface $y^2 = h(x)$, with $\deg h = 3$ and distinct roots, has four branch points over $\mathbb{P}^1$. Repeat the count by sheets and find its genus.
:::
