---
title: Three descriptions of a Frobenius group
---

A8 defines a [[frobenius-group|Frobenius group]] by its subgroups (@def:bpq-frobenius-group). It is a finite group $G$ with a subgroup $H$ such that $1 \ne H \ne G$ and $H \cap gHg^{-1} = 1$ for all $g \in G \setminus H$. Such an $H$ is a [[frobenius-complement|Frobenius complement]]. The [[frobenius-kernel|Frobenius kernel]] $N$ consists of 1 and the elements of $G$ that lie in no conjugate of $H$. In this chapter the kernel is always called $N$.

The same groups can be seen in two other ways: as permutation groups and as semidirect products.

## The proposition

::: proposition prop:frbg-descriptions (Subgroup, action, semidirect product) {lean="none: Frobenius groups are not in Mathlib"}
Let $H$ be a subgroup of a finite group $G$ with $1 \ne H \ne G$. The following are equivalent.

1. $G$ is a Frobenius group with the complement $H$.
2. $G$ acts transitively on a set $X$ such that $H$ is the stabilizer of a point, and only the identity fixes two or more points.
3. $G$ has a normal subgroup $N$ with $G = NH$ and $N \cap H = 1$, and $hnh^{-1} \ne n$ for all $h \in H$ and $n \in N$ with $h \ne 1$ and $n \ne 1$.

The subgroup $N$ in 3 is the Frobenius kernel. In 2 it consists of 1 and the elements without a fixed point.
:::

::: proof
*From 1 to 2.* Let $X = G/H$ be the set of cosets, with $H$ as the stabilizer of the point $H$. The stabilizer of $xH$ is $xHx^{-1}$. For two different points $xH$ and $yH$ the element $g = x^{-1}y$ is not in $H$. So the elements that fix both points form the group $xHx^{-1} \cap yHy^{-1} = x(H \cap gHg^{-1})x^{-1} = 1$.

*From 2 to 1.* Let $H$ be the stabilizer of $x$, and let $g \notin H$. Then $gx \ne x$, and $gHg^{-1}$ is the stabilizer of $gx$. An element of $H \cap gHg^{-1}$ fixes the two points $x$ and $gx$, so it is 1.

*From 1 to 3.* Let $N$ be the Frobenius kernel. By @thm:bpq-frobenius-kernel it is a normal subgroup with $G = NH$ and $N \cap H = 1$. Let $hnh^{-1} = n$ with $n \in N$ and $n \ne 1$. Then $h = nhn^{-1}$ lies in $H \cap nHn^{-1}$. Since $n \notin H$, this group is trivial, and $h = 1$.

*From 3 to 1.* Let $g \in G \setminus H$. Write $g = nh$ with $n \in N$ and $h \in H$. Then $n \ne 1$ and $gHg^{-1} = nHn^{-1}$. Let $k$ be an element of $H \cap nHn^{-1}$, say $k = nk'n^{-1}$ with $k' \in H$. Modulo $N$ we have $k = k'$, and $N \cap H = 1$. So $k = k'$, and $k$ commutes with $n$. By 3 this gives $k = 1$.

*The kernel.* Let $N$ be as in 3. For $g \in G$ we have $N \cap gHg^{-1} = g(N \cap H)g^{-1} = 1$. So $N$ lies in the Frobenius kernel. Both sets have $|G : H|$ elements, by $G = NH$ and by the count in A8, Section 7.6. Hence they are equal. In 2 the conjugates of $H$ are the point stabilizers (@lem:prim-transitive). An element lies in no point stabilizer if and only if it has no fixed point.
:::

Only the step from 1 to 3 is hard, and it uses characters. If a group is given as a semidirect product, we see the kernel, and no theorem is needed. The third description also tells us how to build Frobenius groups. Take a group $N$ and a group $H \ne 1$ of automorphisms of $N$ such that each $h \ne 1$ in $H$ fixes only the element 1 of $N$. Then $N \rtimes H$ is a Frobenius group if $N \ne 1$ (@def:sdp-semidirect).

@fig:frbg-partition shows the first description. The group is the disjoint union of $\{1\}$, the set $N \setminus \{1\}$ and the sets $gHg^{-1} \setminus \{1\}$.

::: figure fig:frbg-partition {fig=a15-frbg-partition width=0.9}
The group of the 21 maps $x \mapsto ax + b$ of $\mathbb{F}_7$ with $a \in \{1, 2, 4\}$. The seven translations form the kernel $N$, in the top row. Each column below contains the two maps other than 1 that fix the point $x$. With the identity they form a conjugate of $H$.
:::

::: example ex:frbg-affine (Orders 20 and 21)
Let $q$ be a power of a prime, and let $A \ne 1$ be a subgroup of $\mathbb{F}_q^\times$. The maps $x \mapsto ax + b$ with $a \in A$ form a Frobenius group of order $q|A|$. Its kernel is the group of translations, and $H = \{x \mapsto ax\}$ is cyclic (@prop:fab-field-cyclic). Indeed, $ax = x$ with $a \ne 1$ gives $x = 0$.

1. For $q = 5$ and $|A| = 4$ the order is 20. There are 4 translations other than 1, and $5 \cdot 3 = 15$ maps with one fixed point.
2. For $q = 7$ and $A = \{1, 2, 4\}$ the order is 21. There are 6 translations other than 1, and $7 \cdot 2 = 14$ maps with one fixed point.
3. For $q = 9$ and $|A| = 8$ we get the group $G_1$ of Section 6.1.
:::

::: example ex:frbg-plane (One group acts in two ways)
Let $V = \mathbb{F}_7^2$, and let $h$ be a diagonal matrix of order 3. The number 2 has order 3 modulo 7.

1. Let $h = \operatorname{diag}(2, 4)$. The eigenvalues of $h$ and $h^2$ are different from 1. So $V \rtimes \langle h \rangle$ is a Frobenius group of order $49 \cdot 3 = 147$.
2. Let $h = \operatorname{diag}(2, 1)$. Then $h$ fixes the seven vectors $(0, t)$. The group $V \rtimes \langle h \rangle$ has the same order 147, but it is not a Frobenius group. It is the product of a group of order 21 and a group of order 7. So it has a center of order 7, and the elements of this center commute with $h$.

It is not enough that $H$ acts faithfully on $N$. Each single element $h \ne 1$ must act without fixed points.
:::

## Orders and centralizers

We saw in A8 that $|H|$ divides $|N| - 1$ (@exr:bpq-frobenius-count). The reason is that $H$ acts on $N \setminus \{1\}$ by conjugation with trivial stabilizers, so all orbits have $|H|$ elements. In particular, $|H|$ and $|N|$ are coprime.

::: lemma lem:frbg-centralizers (Centralizers and cosets) {lean="none: Frobenius groups are not in Mathlib"}
Let $G$ be a Frobenius group with the kernel $N$ and the complement $H$.

1. $C_G(n) \le N$ for each $n \in N$ with $n \ne 1$.
2. $C_G(h) \le H$ for each $h \in H$ with $h \ne 1$.
3. If $h \in H$ and $h \ne 1$, then the coset $Nh$ consists of the elements $nhn^{-1}$ with $n \in N$, and these elements are all different.
:::

::: proof
*Part 1.* Let $g$ commute with $n$, and suppose $g \notin N$. Then $g = xhx^{-1}$ with $x \in G$, $h \in H$ and $h \ne 1$. So $h$ commutes with $x^{-1}nx$, an element of $N$ other than 1. This contradicts part 3 of @prop:frbg-descriptions.

*Part 2.* Let $g$ commute with $h$. Then $h = ghg^{-1}$ lies in $H \cap gHg^{-1}$. This group is not trivial, so $g \in H$.

*Part 3.* The element $nhn^{-1} = n(hn^{-1}h^{-1})h$ lies in $Nh$. If $nhn^{-1} = mhm^{-1}$ with $m, n \in N$, then $m^{-1}n$ commutes with $h$. So $m^{-1}n = 1$. Hence we have $|N|$ different elements in a coset with $|N|$ elements.
:::

## Subgroups and quotients

A quotient of a Frobenius group by a part of its kernel is again a Frobenius group. For a subgroup there are only three possibilities.

::: proposition prop:frbg-sections (Subgroups and quotients) {lean="none: Frobenius groups are not in Mathlib"}
Let $G$ be a Frobenius group with the kernel $N$ and the complement $H$.

1. Let $M \ne N$ be a normal subgroup of $G$ that lies in $N$. Then $G/M$ is a Frobenius group with the kernel $N/M$ and the complement $HM/M \cong H$.
2. Let $U \le G$ and $M = U \cap N$. Then $U \le N$, or $U$ lies in a conjugate of $H$, or $U$ is a Frobenius group with the kernel $M$ and a complement $U \cap gHg^{-1}$ for some $g \in G$.
:::

::: proof
*Part 1.* We verify the third description for $G/M$. We have $G/M = (N/M)(HM/M)$. An element of $N \cap HM$ has the form $hm$ with $h \in N \cap H = 1$, so it lies in $M$. Hence the two subgroups meet in 1, and $HM/M \cong H$ because $H \cap M = 1$.

Suppose that some $h \ne 1$ in $H$ commutes with some $nM \ne M$ in $N/M$. Then all powers of $h$ do so too. So we may assume that $h$ has prime order $r$. Conjugation by $h$ maps the coset $nM$ to itself. It fixes no element of $nM$, because 1 is not in $nM$. So the orbits of $\langle h \rangle$ on $nM$ all have $r$ elements, and $r$ divides $|nM| = |M|$. But $r$ divides $|H|$, and $|M|$ divides $|N|$. This contradicts that $|H|$ and $|N|$ are coprime.

*Part 2.* Suppose that $U$ is not contained in $N$, and let $X = G/H$. We count the elements of $U \setminus M$. Each of them has exactly one fixed point on $X$, and the elements of $M \setminus \{1\}$ have none. So $|U| - |M|$ is the sum of $|U_x| - 1$ over all $x \in X$. Let $O$ be an orbit of $U$ on $X$ and let $e_O$ be the order of $U_x$ for the points $x \in O$. Then $|O| = |U|/e_O$ by @thm:act-orbit-stabilizer. Put $e = |U : M|$ and divide by $|U|$. This gives
$$
1 - \frac{1}{e} = \sum_{O} \Bigl(1 - \frac{1}{e_O}\Bigr) .
$$ {#eq:frbg-orbit-count}
Orbits with $e_O = 1$ contribute 0, and all others contribute at least $\frac12$. The left side is less than 1, and it is not 0 because $U \ne M$. So exactly one orbit has $e_O > 1$, and for this orbit $e_O = e$.

Take a point $x$ in this orbit. Then $U_x \cap M = 1$ and $|U_x||M| = e|M| = |U|$, so $U = MU_x$. The group $U_x$ is $U \cap gHg^{-1}$, where $gHg^{-1}$ is the stabilizer of $x$. If $M = 1$, then $U = U_x$ lies in $gHg^{-1}$. If $M \ne 1$, then $M$ and $U_x$ satisfy the third description, because an element other than 1 of $gHg^{-1}$ commutes with no element other than 1 of $N$.
:::

For example, let $G$ be the group of all maps $x \mapsto ax + b$ of $\mathbb{F}_7$, of order 42. The subgroup $U$ of the maps with $a = \pm 1$ is a Frobenius group of order 14, isomorphic to $D_7$. A subgroup without translations other than 1 has a common fixed point.

::: check chk:frbg-descriptions
1. Which of these groups are Frobenius groups: $D_6$, the group of all maps $x \mapsto ax + b$ of $\mathbb{F}_7$, the product of $\mathbb{Z}/3$ and a Frobenius group of order 20?
2. A Frobenius group has order 56. Find $|N|$ and $|H|$.
3. How many elements of order 3 does a Frobenius group of order 39 have?
:::
