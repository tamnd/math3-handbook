---
title: Finite groups of isometries
---

The full symmetry group of a cube has $48$ elements, twice the $24$ rotations, and it contains reflections and the point reflection $-I$. In this section we find all finite subgroups of $O(3)$. Each is built from one or two of the rotation groups of @thm:isp-finite-so3.

A finite group $G$ of isometries of space fixes a point. The centroid of an orbit $\{g(x) : g \in G\}$ is fixed, since each $g$ permutes the orbit and an isometry is affine. Move this point to $0$. Then $G$ is a subgroup of $O(3)$.

::: lemma lem:isp-index-two (The direct part)
Let $G$ be a subgroup of $O(3)$, and let $H = G \cap SO(3)$. Then $H = G$, or $H$ has index $2$ in $G$.
:::

::: proof
The determinant is a homomorphism $G \to \{1, -1\}$ with kernel $H$. Its image has one or two elements, so $[G : H]$ is $1$ or $2$.
:::

::: lean lem:isp-index-two
:::

The point reflection $-I$ commutes with each matrix and has determinant $-1$. It decides the structure of $G$.

::: theorem thm:isp-finite-o3 (Finite subgroups of O(3)) {lean="none: the proof is long and is left to a later pass"}
Let $G$ be a finite subgroup of $O(3)$ and $H = G \cap SO(3)$. Then exactly one of these holds.

1. $G = H$, a finite subgroup of $SO(3)$.
2. $-I$ is in $G$, and $G = H \cup (-H)$, which is isomorphic to $H \times \{\pm 1\}$.
3. $-I$ is not in $G$ and $G \ne H$. Then $K = H \cup (-(G \setminus H))$ is a finite subgroup of $SO(3)$ in which $H$ has index $2$, and $G = H \cup (-(K \setminus H))$.

Conversely, for each finite $H$ in $SO(3)$, and each finite $K$ in $SO(3)$ with a subgroup $H$ of index $2$, the sets in 2 and 3 are groups.
:::

::: proof
Let $G \ne H$. If $-I$ is in $G$, the opposite elements of $G$ are $-h$ for $h$ in $H$, since $-g$ is direct for $g$ opposite. So $G = H \cup (-H)$. The map $(h, \varepsilon) \mapsto \varepsilon h$ from $H \times \{\pm 1\}$ is a homomorphism, since $-I$ commutes with each matrix, and it is a bijection.

If $-I$ is not in $G$, let $\pi(g) = (\det g)\, g$. This map is a homomorphism $G \to SO(3)$, since $\det(gh) = \det g \det h$ and scalars commute with matrices. Its kernel consists of the $g$ with $(\det g) g = I$, that is $g = I$, or $g = -I$, which is not in $G$. So $\pi$ is injective, and its image is $K$. Then $K \cong G$, and $H = \pi(H)$ has index $2$ in $K$. An opposite $g$ in $G$ is $-\pi(g)$ with $\pi(g)$ in $K \setminus H$.

For the converse, $H \cup (-H)$ is closed under products, since $-I$ commutes with each matrix. In case 3, the map $k \mapsto k$ on $H$ and $k \mapsto -k$ on $K \setminus H$ is the homomorphism $k \mapsto \chi(k)\, k$, where $\chi$ is the homomorphism $K \to K/H \cong \{\pm 1\}$. Its image is $H \cup (-(K \setminus H))$, which is therefore a group.
:::

We write $M(K, H)$ for the group of case 3, the **mixed group** of $H$ in $K$. The pairs $(K, H)$ with $H$ of index $2$ come from @thm:isp-finite-so3. The groups $C_{2n}$, $D_n$ and $D_{2n}$ have the subgroups $C_n$, $C_n$ and $D_n$ of index $2$. The octahedral group $\mathcal{O} \cong S_4$ has $\mathcal{T} \cong A_4$. The groups $\mathcal{T}$ and $\mathcal{I}$ have no subgroup of index $2$. A subgroup of index $2$ in $A_4$ would have order $6$, and $A_4$ has none. The group $A_5$ is simple. So the finite subgroups of $O(3)$ fall into these types, up to conjugacy.

| Kind | Types |
|---|---|
| rotations | $C_n$, $D_n$, $\mathcal{T}$, $\mathcal{O}$, $\mathcal{I}$ |
| with $-I$ | $C_n \times \{\pm I\}$, $D_n \times \{\pm I\}$, $\mathcal{T} \times \{\pm I\}$, $\mathcal{O} \times \{\pm I\}$, $\mathcal{I} \times \{\pm I\}$ |
| mixed | $M(C_{2n}, C_n)$, $M(D_n, C_n)$, $M(D_{2n}, D_n)$, $M(\mathcal{O}, \mathcal{T})$ |

That gives $7$ families with a parameter $n$ and $7$ more groups, with some types equal for small $n$. Chemists and crystallographers call these groups point groups. In a crystal only $n = 1, 2, 3, 4, 6$ can occur, as Chapter 4 shows for the plane, and Hermann Weyl explains how these groups arise in crystals [@weyl1952].

::: example ex:isp-full-tetrahedral
Let $\mathcal{T}_d$ be the full symmetry group of the tetrahedron with the vertices $v_1, \ldots, v_4$ of @thm:isp-tetrahedral. The tetrahedron is not mapped to itself by $-I$, since $-v_1 = (-1, -1, -1)$ is not a vertex. The reflection $\sigma$ in the plane $x = y$ fixes $v_1$ and $v_4$ and swaps $v_2$ and $v_3$, so $\mathcal{T}_d \ne \mathcal{T}$ and $\mathcal{T}_d$ is of the mixed kind. In coordinates $\sigma(x, y, z) = (y, x, z)$, so $-\sigma(x, y, z) = (-y, -x, -z)$. This is the half-turn about the line through $(1, -1, 0)$, an element of $\mathcal{O} \setminus \mathcal{T}$. Hence $K = \mathcal{O}$, and $\mathcal{T}_d = M(\mathcal{O}, \mathcal{T})$, with $24$ elements.

The group $\mathcal{T}_d$ acts on the four vertices, faithfully as before. The reflections in the six planes through an edge and the midpoint of the opposite edge give the six transpositions, and these generate $S_4$. So $\mathcal{T}_d \cong S_4$. The abstract group $S_4$ appears twice among the point groups, as $\mathcal{O}$ and as $\mathcal{T}_d$, and the two act on space in different ways. In $\mathcal{O}$ no element of order $2$ fixes a plane, and in $\mathcal{T}_d$ six do.
:::

::: check chk:isp-finite-o3
1. Which type is the group $\{I, -I\}$?
2. The group of a box with three different edges contains $-I$. What are its type and its order?
3. Why is $\mathcal{I} \times \{\pm I\}$ not isomorphic to $S_5$? (Hint: find its centre.)
:::
