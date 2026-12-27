---
title: The converse fails
---

Lagrange's theorem says that the order of a subgroup divides the order of the group. Does every divisor of $|G|$ occur as the order of a subgroup? For cyclic groups it does, by @thm:cos-cyclic-subgroups. In this section we find a group of order 12 with no subgroup of order 6. The group is the set of rotations of a regular tetrahedron.

## The rotations of a tetrahedron

Number the vertices of a regular tetrahedron 1, 2, 3, 4. A rotation that maps the tetrahedron onto itself permutes the vertices. The permutation fixes the rotation, since a map of space that keeps distances is fixed by the images of four points not in a plane, as @lem:grp-three-points shows for three points in the plane. There are three kinds of such rotations.

1. The identity $e$.
2. The turns by $120$ and $240$ degrees about the axis through a vertex and the centre of the opposite face. Each fixes that vertex and turns the other three in a cycle. There are four axes and two turns about each, so eight turns, the eight 3-cycles of $S_4$, such as $(1\ 2\ 3)$ and $(1\ 3\ 2)$.
3. The half turns about the axis through the midpoints of two opposite edges. The half turn about the line through the midpoints of the edges $12$ and $34$ swaps $1$ with $2$ and $3$ with $4$. There are three pairs of opposite edges, so three half turns: $(1\ 2)(3\ 4)$, $(1\ 3)(2\ 4)$ and $(1\ 4)(2\ 3)$.

That makes 12 rotations, and there are no others. A rotation $\rho$ of the tetrahedron sends the vertex $1$ to some vertex $v$. Some rotation $\sigma$ in the list sends $v$ back to $1$. Then $\sigma\rho$ fixes the vertex $1$ and the centre, so it is a rotation about the axis through them, which turns the other three vertices among themselves by $0$, $120$ or $240$ degrees. So $\sigma\rho$ is in the list, and so is $\rho = \sigma^{-1}(\sigma\rho)$, since products and inverses of rotations of the tetrahedron are again rotations of it.

We write $A_4$ for this group of 12 permutations. Chapter 6 meets it again as the alternating group, the even permutations of four points. The package `subgroups` builds it as $\langle (1\ 2\ 3), (1\ 2)(3\ 4) \rangle$ and finds the same 12 elements.

## No subgroup of order 6

The orders of the elements of $A_4$ are 1, 3 (eight elements) and 2 (three elements). A subgroup of order 6 would have index 2. Subgroups of index 2 have a special property.

::: lemma lem:cos-index-two-squares (Squares lie in a subgroup of index 2)
If $[G : H] = 2$, then $g^2 \in H$ for every $g$ in $G$.
:::

::: proof
If $g \in H$, then $g^2 \in H$. Let $g \notin H$. The two left cosets are $H$ and $gH$, and $gH$ is the set of elements outside $H$. Suppose $g^2 \notin H$. Then $g^2 \in gH$, so $g^2 = gh$ for some $h$ in $H$, and cancelling $g$ gives $g = h \in H$, a contradiction. So $g^2 \in H$.
:::

::: lean lem:cos-index-two-squares
:::

::: proposition prop:cos-a4-no-six ($A_4$ has no subgroup of order 6)
The group $A_4$ of order 12 has no subgroup of order 6.
:::

::: proof
Let $H$ be a subgroup of order 6. By @thm:cos-lagrange its index is $12/6 = 2$. Let $c$ be one of the eight 3-cycles. Since $c^3 = e$, we have $c = c^4 = (c^2)^2$, a square, so $c \in H$ by @lem:cos-index-two-squares. Then $H$ contains all eight 3-cycles, which is more than its 6 elements. So no such $H$ exists.
:::

@exr:cos-a4-second-proof gives a second proof, by the orders of elements. @alg:cos-all-subgroups lists the subgroups of $A_4$. It has one subgroup of order 1, three of order 2, four of order 3, one of order 4 and $A_4$ itself, but none of order 6. The divisors of 12 that do occur as orders of subgroups include all prime powers 2, 4 and 3 that divide 12. Chapter 5 proves that this always happens: a group whose order is divisible by $p^k$, for a prime $p$, has a subgroup of order $p^k$.

## The tower law

Indices multiply along a chain of subgroups.

::: proposition prop:cos-index-tower (The tower law)
Let $K \le H \le G$, with $[G : H]$ and $[H : K]$ finite. Then $[G : K] = [G : H] \cdot [H : K]$.
:::

::: proof
Let $g_1, \dots, g_m$ represent the left cosets of $H$ in $G$, and $h_1, \dots, h_n$ the left cosets of $K$ in $H$. We show that the $mn$ elements $g_i h_j$ represent the left cosets of $K$ in $G$, each coset once.

Every coset is reached. Let $x \in G$. Then $x \in g_i H$ for some $i$, so $x = g_i h$ with $h \in H$. In turn $h \in h_j K$ for some $j$, so $x \in g_i h_j K$.

No coset is reached twice. Let $g_i h_j K = g_{i'} h_{j'} K$. Then $g_i h_j = g_{i'} h_{j'} k$ for some $k$ in $K$. The right side lies in $g_{i'} H$ and the left side in $g_i H$, since $h_j$ and $h_{j'} k$ lie in $H$. So $g_i H = g_{i'} H$ and $i = i'$. Cancelling $g_i$ gives $h_j = h_{j'} k$, so $h_j K = h_{j'} K$ and $j = j'$.
:::

::: lean prop:cos-index-tower
:::

For finite $G$ the law also follows from Lagrange's theorem: $|G|/|K| = (|G|/|H|)(|H|/|K|)$. The proof above needs no finiteness of $G$. For example $[\mathbb{Z} : 12\mathbb{Z}] = [\mathbb{Z} : 4\mathbb{Z}] \cdot [4\mathbb{Z} : 12\mathbb{Z}] = 4 \cdot 3$.

::: check chk:cos-converse
1. Which of the 12 rotations of the tetrahedron fix the vertex 4? Which permutations of $\{1, 2, 3\}$ are they?
2. Does $D_4$ have a subgroup of each order that divides 8?
3. Find $[\mathbb{Z} : 6\mathbb{Z}]$, $[6\mathbb{Z} : 30\mathbb{Z}]$ and $[\mathbb{Z} : 30\mathbb{Z}]$.
:::
