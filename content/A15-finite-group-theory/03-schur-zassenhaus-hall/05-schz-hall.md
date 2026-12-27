---
title: Hall subgroups
---

A Sylow $p$-subgroup has the full power of $p$ as its order. What if we ask for the full powers of several primes at once? In $A_5$ there was no subgroup of order 15. In solvable groups the answer is as good as Sylow's theorem.

::: definition def:schz-hall (Hall subgroup) {lean="none: Mathlib has no Hall subgroups"}
Let $\pi$ be a set of primes. A **Hall subgroup** for $\pi$, or *Hall $\pi$-subgroup*, of a finite group $G$ is a subgroup $H$ such that $|H|$ is a $\pi$-number and $|G : H|$ is a $\pi'$-number.
:::

So $|H|$ is the product of the full powers $p^a$ in $|G|$ for the primes $p \in \pi$. The Hall $p$-subgroups are the Sylow $p$-subgroups. A subgroup $H$ is a Hall subgroup for some $\pi$ if and only if $|H|$ is prime to $|G : H|$. A Hall $p'$-subgroup is called a *$p$-complement*, because a Sylow $p$-subgroup $P$ and a $p$-complement $H$ satisfy $P \cap H = 1$ and $PH = G$ by @lem:schz-coprime-index. Here neither group need be normal.

::: lemma lem:schz-hall-quotient (Hall subgroups of quotients) {lean="none: not in Mathlib"}
Let $H$ be a Hall $\pi$-subgroup of $G$, and let $N \trianglelefteq G$. Then $HN/N$ is a Hall $\pi$-subgroup of $G/N$, and $H \cap N$ is one of $N$.
:::

::: proof
The order of $HN/N \cong H/(H \cap N)$ divides $|H|$. Its index in $G/N$ is $|G : HN|$, a divisor of $|G : H|$. The order of $H \cap N$ divides $|H|$. Its index in $N$ is $|N : H \cap N| = |HN : H|$, which divides $|G : H|$ too.
:::

## Hall's theorem

::: theorem thm:schz-hall (Hall's theorem) {lean="none: not in Mathlib"}
Let $G$ be a finite solvable group, and let $\pi$ be a set of primes.

1. $G$ has a Hall $\pi$-subgroup.
2. If $H$ is a Hall $\pi$-subgroup and $U$ is a $\pi$-subgroup of $G$, then $U \le gHg^{-1}$ for some $g \in G$.
3. All Hall $\pi$-subgroups of $G$ are conjugate.
:::

::: proof
Part 3 follows from part 2, since two Hall $\pi$-subgroups have the same order. We prove parts 1 and 2 by induction on $|G|$. For $G = 1$ they are clear. Let $G \ne 1$, and let $M$ be a minimal normal subgroup of $G$. As in the proof of @thm:schz-conjugacy, $M$ is an elementary abelian $p$-group for a prime $p$, because $G$ is solvable. The plan is to solve the problem in $G/M$ and to use the Schur-Zassenhaus theorem if $p \notin \pi$.

*Existence.* By induction $G/M$ has a Hall $\pi$-subgroup $K/M$. The index $|G : K|$ is a $\pi'$-number. If $p \in \pi$, then $|K|$ is a $\pi$-number, and $K$ is a Hall $\pi$-subgroup of $G$. If $p \notin \pi$, then $|M|$ is prime to $|K : M|$. By @thm:schz-abelian $M$ has a complement $H$ in $K$. Its order $|K : M|$ is a $\pi$-number, and its index $|G : K|\,|M|$ is a $\pi'$-number.

*Subgroups.* Let $H$ and $U$ be as in part 2. By @lem:schz-hall-quotient $HM/M$ is a Hall $\pi$-subgroup of $G/M$. The $\pi$-group $UM/M$ lies in a conjugate of it by induction. We replace $H$ by a conjugate and may assume $U \le HM$. If $p \in \pi$, then $HM$ is a $\pi$-group. Its index over $H$ is a $\pi$-number and divides the $\pi'$-number $|G : H|$. So $HM = H$ and $U \le H$. If $p \notin \pi$, then $H$ is a complement of the abelian group $M$ in $HM$, and $|M|$ is prime to $|H|$ and to $|U|$. By @cor:schz-into-complement, applied in $HM$, $U$ lies in a conjugate of $H$.
:::

So in a solvable group the maximal $\pi$-subgroups form one conjugacy class, for each set $\pi$ of primes.

::: example ex:schz-hall-s4 (A group of order 60)
Let $G = S_3 \times D_5$ as in @sec:schz-opening, and let $\pi$ be a set of primes. A Hall $\pi$-subgroup of a product $G_1 \times G_2$ is a product of Hall $\pi$-subgroups of the factors, by @lem:schz-hall-quotient. So we can read them off:

| $\pi$ | order | Hall $\pi$-subgroups | how many |
| --- | --- | --- | --- |
| $\{2\}$ | 4 | $\langle t \rangle \times \langle s \rangle$ | 15 |
| $\{3\}$ | 3 | $\mathbb{Z}/3 \times 1$ | 1 |
| $\{5\}$ | 5 | $1 \times \mathbb{Z}/5$ | 1 |
| $\{2, 3\}$ | 12 | $S_3 \times \langle s \rangle$ | 5 |
| $\{2, 5\}$ | 20 | $\langle t \rangle \times D_5$ | 3 |
| $\{3, 5\}$ | 15 | $\mathbb{Z}/3 \times \mathbb{Z}/5$ | 1 |

Here $t$ is one of the three reflections of $S_3 = D_3$, and $s$ is one of the five reflections of $D_5$. @fig:schz-hall shows how the 15 Sylow 2-subgroups lie in the others. The group $S_4$ is less interesting. Its Hall subgroups are 1, the four Sylow 3-subgroups, the three Sylow 2-subgroups and $S_4$.
:::

::: figure fig:schz-hall {fig=a15-schz-hall width=0.85}
The Sylow 2-subgroups $\langle t \rangle \times \langle s \rangle$ of $S_3 \times D_5$ as 15 dots, with a row for each $t$ and a column for each $s$. A column belongs to one Hall subgroup of order 12, and a row to one of order 20. Each dot lies in one row and one column, because each Sylow 2-subgroup is the intersection of the two Hall subgroups of orders 12 and 20 that contain it.
:::

## What fails in other groups

Without solvability each part of the theorem can fail. We saw that $A_5$ has no Hall subgroup for $\{2, 5\}$ and none for $\{3, 5\}$. So part 1 fails.

Part 2 can fail although Hall subgroups exist. For $\{2, 3\}$ the group $A_5$ has the Hall subgroup $A_4$, the stabilizer of the point 5. The group $U = \langle (1\ 2\ 3), (1\ 2)(4\ 5) \rangle$ is isomorphic to $S_3$ and has order 6. It lies in no conjugate of $A_4$, because it fixes no point.

Part 3 can fail too.

::: example ex:schz-two-classes (Isomorphic but not conjugate)
The group $G = \mathrm{GL}_3(2)$ has order $7 \cdot 6 \cdot 4 = 168 = 24 \cdot 7$. It acts on the space $V = \mathbb{F}_2^3$, which has seven vectors other than 0 and seven planes through 0. These are the points and the lines of the Fano plane in @fig:schz-two-classes. On both sets $G$ is transitive. So the stabilizer $H$ of a point and the stabilizer $K$ of a line have the index 7 and the order 24. They are Hall subgroups for $\{2, 3\}$.

They are isomorphic. The map $g \mapsto (g^{\mathsf{T}})^{-1}$ is an automorphism of $G$. If $g$ fixes the vector $v$, then $(g^{\mathsf{T}})^{-1}$ maps the plane $\{w : v^{\mathsf{T}}w = 0\}$ to itself. So the automorphism maps a stabilizer of a point to a stabilizer of a line.

They are not conjugate. Every conjugate of $H$ fixes a point. Let $K$ be the stabilizer of the plane $W$. An invertible linear map of $W$ extends to $V$ such that it sends a given vector outside $W$ to another given one. So $K$ permutes the three points of its line transitively and the other four points transitively. Hence $K$ fixes no point.
:::

::: figure fig:schz-two-classes {fig=a15-schz-two-classes width=0.95}
The Fano plane with seven points and seven lines, one of them drawn as a circle. Left: the stabilizer of the filled point has the orbits of 1 and 6 points. Right: the stabilizer of the thick line has the orbits of 3 and 4 points. So the two subgroups of order 24 are not conjugate.
:::

::: check chk:schz-hall
1. Find the number of Hall subgroups for $\{2, 3\}$, $\{2, 5\}$ and $\{3, 5\}$ in $A_4 \times \mathbb{Z}/5$.
2. Let $H$ be a Hall $\pi$-subgroup of a solvable group $G$. Show that $N_G(N_G(H)) = N_G(H)$.
3. Show that the subgroup $U$ of $A_5$ above is a maximal $\{2, 3\}$-subgroup of $A_5$.
:::
