---
title: From complexes back to posets
---

@sec:ocx-hall made a complex from a poset. This section goes the other way: each complex gives a poset, the poset of its faces. The two steps together subdivide the complex into smaller simplices, and they keep $\tilde{\chi}$.

::: definition def:ocx-face-poset (Face poset) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Let $\Delta$ be a complex. Its **face poset** $\mathcal{F}(\Delta)$ is the set of the nonempty faces of $\Delta$, ordered by inclusion.
:::

The empty face is left out on purpose. With it, each face poset would have a least element, and its order complex would be a cone with $\tilde{\chi} = 0$. For $\Delta = \{\varnothing\}$ the face poset is empty, and its order complex is $\{\varnothing\}$ again. For the simplex $2^{[n]}$ with $n \ge 1$, the face poset is $B_n \setminus \{\varnothing\}$, which has the greatest element $[n]$.

A chain $F_0 \subset F_1 \subset \dots \subset F_k$ of nonempty faces is a face of $\Delta(\mathcal{F}(\Delta))$. Put a point at the centre of each face of a drawing of $\Delta$. Then the chain is a small simplex with the vertices at the centres of $F_0, \dots, F_k$, and it lies inside $F_k$. These small simplices cut each face of $\Delta$ into pieces. The complex $\Delta(\mathcal{F}(\Delta))$ is the *barycentric subdivision* of $\Delta$, and its drawing is homeomorphic to the drawing of $\Delta$ [@wachs2007, Section 1.1]. We need only the count.

::: proposition prop:ocx-subdivision (The subdivision keeps the count) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
For each complex $\Delta$,
$$ \tilde{\chi}\bigl( \Delta(\mathcal{F}(\Delta)) \bigr) = \tilde{\chi}(\Delta) . $$
:::

::: proof
Let $\hat{P}$ be the poset $\mathcal{F}(\Delta)$ with two new elements: the empty face $\varnothing$ below all faces, and a new element $\hat{1}$ above all faces. Then $(\varnothing, \hat{1})$ is $\mathcal{F}(\Delta)$, so @thm:ocx-hall gives
$$ \tilde{\chi}\bigl( \Delta(\mathcal{F}(\Delta)) \bigr) = \mu_{\hat{P}}(\varnothing, \hat{1}) . $$
For a face $G$, the interval $[\varnothing, G]$ of $\hat{P}$ is the Boolean lattice of the subsets of $G$, since every subset of $G$ is a face. So $\mu_{\hat{P}}(\varnothing, G) = (-1)^{\lvert G \rvert}$ by @thm:mob-boolean. By @prop:mob-recursion,
$$ \mu_{\hat{P}}(\varnothing, \hat{1}) = -\sum_{G \in \Delta} \mu_{\hat{P}}(\varnothing, G) = \sum_{G \in \Delta} (-1)^{\lvert G \rvert - 1} = \tilde{\chi}(\Delta) . $$
The sum runs over all faces of $\Delta$, the empty face included.
:::

::: example ex:ocx-tetrahedron (The boundary of a tetrahedron)
Let $\Delta$ be the boundary of a tetrahedron: all subsets of $[4]$ except $[4]$ itself. It has $4$ vertices, $6$ segments and $4$ triangles, so
$$ \tilde{\chi}(\Delta) = -1 + 4 - 6 + 4 = 1 . $$
Its face poset is the proper part $\overline{B_4}$ of the Boolean lattice. So the subdivision $\Delta(\mathcal{F}(\Delta))$ is the complex of @sec:ocx-opening, with $14$ vertices, $36$ segments and $24$ triangles, and it also has $\tilde{\chi} = 1$. @fig:ocx-sphere draws it flat. Each triangle of the boundary is cut into the $6$ small triangles of its chains. By @thm:ocx-hall, $\mu_{B_4}(\varnothing, [4]) = 1$. In the same way $\Delta(\overline{B_n})$ is the subdivision of the boundary of a simplex with $n$ vertices, for each $n \ge 2$.
:::

::: figure fig:ocx-sphere {fig=d13-ocx-sphere width=0.75}
The order complex of $\overline{B_4}$, drawn flat. The large triangle has the corners $1$, $2$, $3$, and the point $4$ is at its centre. The faces $124$, $134$, $234$ of the tetrahedron are each cut into six small triangles, one for each chain $i \subset ij \subset ijk$. The points $ij$ are the midpoints of the segments, and the points $ijk$ are the centres of the faces. The fourth face $123$ is the region outside the large triangle. Its six small triangles are not drawn; their common corner $123$ is a point at infinity.
:::

## Products

The product theorem of D2 Chapter 9 (@thm:mob-product) also has a reading on complexes. Let $P$ and $Q$ be bounded posets with $\hat{0} < \hat{1}$ in each. By @thm:mob-product, the product $P \times Q$ has $\mu_{P \times Q}(\hat{0}, \hat{1}) = \mu_P(\hat{0}, \hat{1}) \, \mu_Q(\hat{0}, \hat{1})$. By @thm:ocx-hall,
$$ \tilde{\chi}\bigl( \Delta(\overline{P \times Q}) \bigr) = \tilde{\chi}\bigl( \Delta(\overline{P}) \bigr) \, \tilde{\chi}\bigl( \Delta(\overline{Q}) \bigr) . $$ {#eq:ocx-product}
The two sides belong to different complexes. Walker proved that the drawing of $\Delta(\overline{P \times Q})$ is homeomorphic to the join of $\Delta(\overline{P})$, $\Delta(\overline{Q})$ and two points [@wachs2007, Section 5.1]. By @prop:ocx-join applied twice, that join has the count $-\bigl( -\tilde{\chi}(\Delta(\overline{P})) \, \tilde{\chi}(\Delta(\overline{Q})) \bigr) \cdot 1$, which is the right side of @eq:ocx-product. So the signs agree.

The smallest case is the product of two chains with two elements. The proper part of $\{0 < 1\} \times \{0 < 1\}$ is the two points $(0, 1)$ and $(1, 0)$, with $\tilde{\chi} = 1 = (-1) \cdot (-1)$. @exr:ocx-chains asks for all products of two chains.

::: check chk:ocx-faces

1. Find the face poset of the hexagon. How many elements and how many covers does it have?
2. Let $\Delta$ be two points. What are $\mathcal{F}(\Delta)$ and its order complex?
3. Draw $\Delta(\overline{P \times Q})$ for the chains $P = \{0 < 1 < 2\}$ and $Q = \{0 < 1\}$, and check @eq:ocx-product.
:::
