---
title: Extensions that do not split
---

A semidirect product has a normal subgroup $N$ and a complement $H \cong G/N$. Every group with a normal subgroup $N$ has the quotient $G/N$, but the quotient need not come back as a subgroup. In $\mathbb{Z}/4$ the subgroup $N = \{0, 2\}$ has the quotient $\mathbb{Z}/4 / N \cong \mathbb{Z}/2$. A complement would be a subgroup of order 2 that meets $N$ only in $0$. The only element of order 2 is $2$, which lies in $N$, so there is no complement. This section names the problem and gives the main examples.

## Extensions

::: definition def:sdp-split (Extension)
Let $N$ and $Q$ be groups. An **extension** of $N$ by $Q$ is a group $G$ with a normal subgroup $N'$ such that $N' \cong N$ and $G/N' \cong Q$. The extension is a **split extension** when $N'$ has a complement in $G$.
:::

::: lean def:sdp-split
:::

Some books put $N$ and $Q$ in the other order, and speak of an extension of $Q$ by $N$. By @thm:sdp-internal-semidirect, the split extensions of $N$ by $Q$ are the semidirect products $N \rtimes_\varphi Q$. Conversely each $N \rtimes_\varphi Q$ is a split extension, by @thm:sdp-semidirect-group. So a split extension is fixed by the homomorphism $\varphi \colon Q \to \operatorname{Aut}(N)$, and @sec:sdp-classify tells us when two of them give the same group.

::: example ex:sdp-extensions (Extensions of small groups)
1. *Extensions of $\mathbb{Z}/2$ by $\mathbb{Z}/2$.* A group of order 4 has a subgroup of order 2, which is normal, since every group of order 4 is abelian. So the extensions are $\mathbb{Z}/4$ and $V_4$. The group $V_4 \cong \mathbb{Z}/2 \times \mathbb{Z}/2$ splits, and $\mathbb{Z}/4$ does not.
2. *Extensions of $\mathbb{Z}/4$ by $\mathbb{Z}/2$.* These are the groups of order 8 with a cyclic subgroup of order 4, which is normal since it has index 2. The direct product $\mathbb{Z}/4 \times \mathbb{Z}/2$ and $D_4 \cong \mathbb{Z}/4 \rtimes \mathbb{Z}/2$ split. In $\mathbb{Z}/8$ the subgroup $\langle 2 \rangle$ is cyclic of order 4, and the only element of order 2 is $4 \in \langle 2 \rangle$, so $\mathbb{Z}/8$ does not split over it. In the quaternion group $Q_8$ of @def:cos-quaternion, the subgroup $\langle i \rangle$ has order 4, and $Q_8$ does not split over it either, by the proposition below.
:::

The second example shows that $N$ and $Q$ do not fix the extension, even when it does not split. Both $\mathbb{Z}/8$ and $Q_8$ are extensions of $\mathbb{Z}/4$ by $\mathbb{Z}/2$ that do not split, and only the first is abelian.

## The quaternion group

::: proposition prop:sdp-q8-non-split (The quaternion group does not split)
Every subgroup of $Q_8$ other than $\{1\}$ contains $-1$. So $Q_8$ is not a semidirect product $N \rtimes H$ of two subgroups different from $\{1\}$.
:::

::: proof
The only element of order 2 in $Q_8$ is $-1$: the elements $\pm i$, $\pm j$, $\pm k$ have square $-1$, so they have order 4. A subgroup other than $\{1\}$ has even order by Lagrange's theorem, so it has an element of order 2 by Cauchy's theorem (@thm:act-cauchy), and that element is $-1$. A semidirect product of $N$ and $H$ needs $N \cap H = \{1\}$. If $N \neq \{1\}$ and $H \neq \{1\}$, then $-1 \in N \cap H$, which is impossible.
:::

::: lean prop:sdp-q8-non-split
:::

@fig:sdp-q8-lattice compares the subgroups of $Q_8$ with those of $D_4$. In $D_4$ the subgroups $\langle r \rangle$ and $\langle s \rangle$ meet only in $\{e\}$, and $D_4 = \langle r \rangle \rtimes \langle s \rangle$. In $Q_8$ every chain of subgroups up from $\{1\}$ passes through $\langle -1 \rangle$, so no two subgroups meet only in $\{1\}$.

::: figure fig:sdp-q8-lattice {fig=a3-sdp-q8-lattice width=0.95}
The subgroups of $D_4$, left, and of $Q_8$, right, with each subgroup joined to the larger ones that contain it. In $D_4$ the coloured subgroups $\langle r \rangle$ and $\langle s \rangle$ meet only in $\{e\}$. In $Q_8$ every subgroup other than $\{1\}$ lies above $\langle -1 \rangle$.
:::

## The extension problem

Chapter 9 shows that every finite group $G$ has a chain of subgroups
$$ \{e\} = G_0 \trianglelefteq G_1 \trianglelefteq \dots \trianglelefteq G_r = G $$
in which each $G_{i-1}$ is normal in $G_i$ and each quotient $G_i / G_{i-1}$ is simple. Each $G_i$ is an extension of $G_{i-1}$ by a simple group. So, to know all finite groups, it is enough in principle to know the finite simple groups and to solve the extension problem: given $N$ and $Q$, find all extensions of $N$ by $Q$. The split extensions are the semidirect products, and the homomorphisms $Q \to \operatorname{Aut}(N)$ describe them. The extensions that do not split, like $\mathbb{Z}/4$ and $Q_8$, need other tools, such as group cohomology, which this book does not treat. The full problem is out of reach: there are 14 groups of order 16, and 56\,092 groups of order 256.

One condition on the orders forces a split.

::: theorem thm:sdp-schur-zassenhaus (Schur-Zassenhaus theorem)
Let $N$ be a normal subgroup of a finite group $G$ with $\gcd(|N|, [G : N]) = 1$. Then $N$ has a complement in $G$, so $G \cong N \rtimes_\varphi G/N$ for some $\varphi$.
:::

::: lean thm:sdp-schur-zassenhaus
:::

We do not prove the theorem in this book. @exr:sdp-schur-zassenhaus-abelian outlines a proof when $N$ is abelian. In the examples above the condition fails: $\{0, 2\}$ in $\mathbb{Z}/4$ and $\langle -1 \rangle$ in $Q_8$ have order 2 and index 2 or 4. The proof of @prop:sdp-order-pq found the complement of the normal subgroup of order $q$ by a Sylow subgroup, a case of the theorem with an easy proof. The same argument works for a normal Sylow subgroup whose index is a prime power (@exr:sdp-normal-sylow).

::: example ex:sdp-order-12 (Groups of order 12 with a normal subgroup of order 3)
Let $|G| = 12$, and let the Sylow 3-subgroup $N$ be normal. A Sylow 2-subgroup $H$ has order 4 and meets $N$ in $\{e\}$, so it is a complement, as the theorem predicts. So $G \cong \mathbb{Z}/3 \rtimes_\varphi H$ with $H \cong \mathbb{Z}/4$ or $H \cong V_4$, and $\varphi \colon H \to \operatorname{Aut}(\mathbb{Z}/3) \cong \{\pm 1\}$.

1. With $\varphi$ trivial we get $\mathbb{Z}/12$ and $\mathbb{Z}/3 \times V_4 \cong \mathbb{Z}/6 \times \mathbb{Z}/2$.
2. With $H = V_4$ there are three homomorphisms $\varphi$ that are not trivial, and the automorphisms of $V_4$ permute them, so by @prop:sdp-isomorphic-twists they give one group. It is $D_6 \cong S_3 \times \mathbb{Z}/2$ (@prop:sdp-hexagon), since $D_6$ has the normal subgroup $\langle r^2 \rangle$ of order 3 and the complement $\{e, r^3, s, r^3 s\} \cong V_4$.
3. With $H = \mathbb{Z}/4$ and $\varphi_1(x) = -x$ we get a group with six elements of order 4 (@exr:sdp-compute). It is not $D_6$, which has no element of order 4.
The fifth group of order 12, $A_4$, has four Sylow 3-subgroups, so it is not on this list.
:::

::: check chk:sdp-extensions
1. Show that $\mathbb{Z}/9$ does not split over its subgroup of order 3.
2. Does $S_4$ split over $V = \{e, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$? Try $H = \{\sigma \in S_4 : \sigma(4) = 4\}$.
3. Which of the four extensions of $\mathbb{Z}/4$ by $\mathbb{Z}/2$ in @ex:sdp-extensions does the Schur-Zassenhaus theorem cover?
:::
