---
title: Order 12
---

Four groups of order 12 are familiar. They are the cyclic group $\mathbb{Z}/12$, the product $\mathbb{Z}/2 \times \mathbb{Z}/6$, the symmetries $D_6$ of a regular hexagon, and the rotations of a regular tetrahedron, which Chapter 2 identified with $A_4$ (@sec:cos-converse). A fifth group is less familiar. Chapter 7 built it as a semidirect product $\mathbb{Z}/3 \rtimes \mathbb{Z}/4$ (@ex:sdp-order-12). @fig:cls-profiles-twelve shows that the five profiles are all different.

::: figure fig:cls-profiles-twelve {fig=a3-cls-profiles-twelve width=0.75}
The order profiles of the five groups of order 12. Each row is a group and each column an order $d$; the disc counts the elements of order $d$, with area in proportion to the count. Blue rows are abelian groups. Only $\mathrm{Dic}_3$ has elements of order 4 without being cyclic.
:::

## The dicyclic group

::: definition def:cls-dicyclic (Dicyclic group)
The **dicyclic group** $\mathrm{Dic}_3$ is the semidirect product $\mathbb{Z}/3 \rtimes_\varphi \mathbb{Z}/4$ with $\varphi_1(x) = -x$. In it, $b = (1, 0)$ has order 3, $y = (0, 1)$ has order 4, and $y b y^{-1} = b^{-1}$. Every element is $b^i y^j$ with $0 \leq i < 3$ and $0 \leq j < 4$.
:::

::: lean def:cls-dicyclic
:::

The element $y^2$ acts on $\langle b \rangle$ by $\varphi_2 = \varphi_1^2$, which is the identity. So $y^2$ commutes with $b$ and with $y$, and it lies in the center. It is the only element of order 2: an element $b^i y^j$ with $j$ odd has order 4, and one with $j = 2$ and $i \neq 0$ has order 6. So the profile of $\mathrm{Dic}_3$ is $1{:}1 \ 2{:}1 \ 3{:}2 \ 4{:}6 \ 6{:}2$. The center is $\{e, y^2\}$, and the quotient by it is a group of order 6 that is not abelian, so it is $S_3$.

@fig:cls-dicyclic draws the Cayley graph of $\mathrm{Dic}_3$ for the generators $b$ and $y$. The four cosets of $\langle b \rangle$ are triangles. Right multiplication by $b$ turns the triangles of the cosets $\langle b \rangle$ and $\langle b \rangle y^2$ one way and the other two triangles the other way, since $b^i y b = b^{i - 1} y$.

::: figure fig:cls-dicyclic {fig=a3-cls-dicyclic width=0.6}
The Cayley graph of $\mathrm{Dic}_3$ for the generators $b$ (blue arrows) and $y$ (orange arrows). The four groups of three points are the cosets $\langle b \rangle y^j$. The orange arrows run round in three rings, and four steps along them bring you back, since $y^4 = e$.
:::

The element $a = b y^2$ has order 6, and with $x = y$ it satisfies $x^2 = y^2 = a^3$ and $x a x^{-1} = a^{-1}$. So $\mathrm{Dic}_3$ is a quotient of $\langle a, x \mid a^6, \ x^2 = a^3, \ x a x^{-1} = a^{-1} \rangle$, by von Dyck's theorem. With $a^4$, $x^2 = a^2$ in place of $a^6$, $x^2 = a^3$, the same relations give $Q_8$ (@exr:pres-quaternion). For each $n \geq 2$, the relations $a^{2n}$, $x^2 = a^n$ and $x a x^{-1} = a^{-1}$ define a group of order $4n$, the dicyclic group $\mathrm{Dic}_n$, and $\mathrm{Dic}_2 = Q_8$.

## The classification

We need one fact about $S_4$.

::: lemma lem:cls-s4-twelve (The subgroup of order 12 in S4)
The only subgroup of order 12 in $S_4$ is $A_4$.
:::

::: proof
Let $H \leq S_4$ with $|H| = 12$. It has index 2, so it contains the square of every element of $S_4$ (@lem:cos-index-two-squares). A 3-cycle $c$ has order 3, so $c = c^4 = (c^2)^2$ is a square. The square of $(1\ 2\ 3\ 4)$ is $(1\ 3)(2\ 4)$, and in the same way $(1\ 2)(3\ 4)$ and $(1\ 4)(2\ 3)$ are squares of 4-cycles. So $H$ contains $e$, the eight 3-cycles and the three products of two disjoint transpositions. These are 12 elements, all even, so $H = A_4$.
:::

::: lean lem:cls-s4-twelve
:::

::: theorem thm:cls-order-twelve (Groups of order 12)
Every group of order 12 is isomorphic to exactly one of
$$ \mathbb{Z}/12, \qquad \mathbb{Z}/2 \times \mathbb{Z}/6, \qquad A_4, \qquad D_6, \qquad \mathrm{Dic}_3 . $$
:::

::: proof
The profiles in @fig:cls-profiles-twelve are all different, so no two of the five groups are isomorphic. Let $|G| = 12 = 2^2 \cdot 3$. By @thm:syl-third, the number $n_3$ of Sylow 3-subgroups divides 4 and is 1 modulo 3, so $n_3 = 1$ or $n_3 = 4$.

*Case $n_3 = 1$.* The Sylow 3-subgroup $N$ is normal, and a Sylow 2-subgroup $H$ of order 4 meets it in $\{e\}$, so $H$ is a complement and $G \cong \mathbb{Z}/3 \rtimes_\varphi H$ (@thm:sdp-internal-semidirect). By @prop:cls-p-squared, $H$ is $\mathbb{Z}/4$ or $\mathbb{Z}/2 \times \mathbb{Z}/2$, and $\varphi$ is a homomorphism from $H$ to $\operatorname{Aut}(\mathbb{Z}/3) = \{x \mapsto x, \ x \mapsto -x\}$. @ex:sdp-order-12 goes through the choices. For $H = \mathbb{Z}/4$, the trivial $\varphi$ gives $\mathbb{Z}/12$, and $\varphi_1(x) = -x$ gives $\mathrm{Dic}_3$. For $H = \mathbb{Z}/2 \times \mathbb{Z}/2$, the trivial $\varphi$ gives $\mathbb{Z}/3 \times \mathbb{Z}/2 \times \mathbb{Z}/2 \cong \mathbb{Z}/2 \times \mathbb{Z}/6$, and the three other choices all give $D_6$.

*Case $n_3 = 4$.* Let $P_1, \dots, P_4$ be the Sylow 3-subgroups. $G$ acts on them by conjugation, and this gives a homomorphism $\psi : G \to S_4$. By @thm:syl-second the action has one orbit, so the stabilizer $N_G(P_1)$ of $P_1$ has index 4, and it has order 3. It contains $P_1$, so it equals $P_1$, and in the same way for each $P_i$. The kernel of $\psi$ fixes every $P_i$, so it lies in $P_1 \cap P_2$, which is $\{e\}$, since two different subgroups of order 3 meet only in $e$. So $\psi$ is one-to-one, and $G$ is isomorphic to its image, a subgroup of order 12 in $S_4$. By @lem:cls-s4-twelve the image is $A_4$.
:::

The second case shows more about $A_4$. Its four Sylow 3-subgroups contain eight elements of order 3, and the other four elements form the one Sylow 2-subgroup $\{e, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$. In the tetrahedron of @fig:cls-tetrahedron-a4, the Sylow 3-subgroups are the rotations about the four axes through a vertex and the centre of the opposite face. The elements of order 2 are the half turns about the three axes through the midpoints of opposite edges.

::: figure fig:cls-tetrahedron-a4 {fig=a3-cls-tetrahedron-a4 width=0.9}
$A_4$ as the rotations of a regular tetrahedron. (a) An axis through a vertex and the centre of the opposite face; the turns by $120^\circ$ and $240^\circ$ have order 3, and the four such axes give eight elements. (b) An axis through the midpoints of two opposite edges; the half turn has order 2, and the three such axes give three elements.
:::

So the five groups of order 12 split by $n_3$. In four of them the Sylow 3-subgroup is normal, and they are built from it and a group of order 4. In $A_4$ the Sylow 2-subgroup is normal instead, and $A_4 \cong (\mathbb{Z}/2 \times \mathbb{Z}/2) \rtimes \mathbb{Z}/3$, where a 3-cycle permutes the three elements of order 2.

::: check chk:cls-order-twelve
1. Find an element of order 6 in $D_6$, and show that $D_6$ has no element of order 4.
2. Let $G = \mathbb{Z}/3 \rtimes \mathbb{Z}/4$ as in @def:cls-dicyclic. Compute $(b y)^2$ and the order of $b y$.
3. Which of the five groups of order 12 have a normal Sylow 2-subgroup?
:::
