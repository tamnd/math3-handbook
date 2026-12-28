---
title: Diagonal type
---

In this section $T$ is a finite nonabelian simple group, $k \ge 2$, and $N = T^k$. We take a full diagonal subgroup of $N$ as the point stabilizer and ask which larger groups are primitive.

## The points and the socle

Let $D = \{(t, \dots, t) : t \in T\}$ be the standard diagonal, and let $X = N/D$ be the set of its cosets. We write $[t_1, \dots, t_k]$ for the coset $(t_1, \dots, t_k)D$. So
$$
[t_1, \dots, t_k] = [t_1s, \dots, t_ks] \qquad \text{for } s \in T ,
$$ {#eq:onan-points}
and $X$ has $|T|^{k-1}$ points. The group $N$ acts by left multiplication. Each point has exactly one name with the last entry $1$, so we can think of $X$ as the set $T^{k-1}$.

For $k = 2$ the point $[t_1, t_2] = [t_1t_2^{-1}, 1]$ is the element $x = t_1t_2^{-1}$ of $T$. Then $(a, b) \in T^2$ sends $x$ to $axb^{-1}$. This is the action of @ex:prim-two-minimal.

For $k = 3$ the points $[x, y, 1]$ form a square with the sides $T$ and $T$. The first factor of $T^3$ changes $x$, and the second one changes $y$. The third factor sends $[x, y, 1]$ to $[x, y, s] = [xs^{-1}, ys^{-1}, 1]$. It moves the points along a third family of lines, see @fig:onan-diagonal. No factor is special here: the definition @eq:onan-points treats all coordinates in the same way.

::: figure fig:onan-diagonal {fig=a15-onan-diagonal width=0.55}
The points $[x, y, 1]$ for $k = 3$ as a square. Through each point go three lines, the orbits of the three factors of $T^3$. The first factor moves the points on the horizontal lines, and the second one on the vertical lines. The third one moves them on the lines on which $xy^{-1}$ is constant. A slanted line that leaves the square at the top goes on at the bottom. The picture is drawn with the cyclic group of order 7 in place of $T$.
:::

## The largest group

Which permutations of $X$ normalize $N$? Two kinds are clear. An automorphism $a$ of $T$ sends $[t_1, \dots, t_k]$ to $[a(t_1), \dots, a(t_k)]$. A permutation $\sigma \in S_k$ moves the entry in place $i$ to place $\sigma(i)$, as in @eq:sdp-shuffle. Both fix the point $[1, \dots, 1]$. Together with $N$ they generate a group. Its elements have the form
$$
[t_1, \dots, t_k] \mapsto [n_1a(t_{\sigma^{-1}(1)}), \dots, n_ka(t_{\sigma^{-1}(k)})] , \qquad n_i \in T, \ a \in \operatorname{Aut}(T), \ \sigma \in S_k .
$$ {#eq:onan-diagonal-action}

::: definition def:onan-diagonal (Diagonal type) {lean="none: not in Mathlib"}
The group of all permutations @eq:onan-diagonal-action of $X$ is the *largest diagonal group* $W(T, k)$. Let $T$ be a finite nonabelian simple group and $k \ge 2$. A **primitive group of diagonal type** is a primitive group $G$ that is permutation isomorphic to a group between $T^k$ and $W(T, k)$. We also say that $G$ is of diagonal type.
:::

::: proposition prop:onan-normalizer (The normalizer of the socle) {lean="none: not in Mathlib"}

1. The group $N = T^k$ acts faithfully on $X$, and its centralizer in $\operatorname{Sym}(X)$ is $1$.
2. $W(T, k)$ is the normalizer of $N$ in $\operatorname{Sym}(X)$.
3. The stabilizer of $x = [1, \dots, 1]$ in $W(T, k)$ is $\operatorname{Aut}(T) \times S_k$. So $W(T, k)$ has the order $|T|^k \cdot |\operatorname{Out}(T)| \cdot k!$, and $W(T, k)/N \cong \operatorname{Out}(T) \times S_k$.
:::

::: proof
1. The kernel of the action of $N$ is a normal subgroup $R$ of $N$ inside $D$. If $(t, \dots, t) \in R$, then the commutator with $(u, 1, \dots, 1)$ is $([t, u], 1, \dots, 1)$. It lies in $R \le D$, so it is $1$ because $k \ge 2$. So $t \in Z(T) = 1$. By @thm:prim-centralizer the centralizer of $N$ in $\operatorname{Sym}(X)$ is isomorphic to $N_N(D)/D$, and this is $1$ by @lem:onan-self-normalizing.
2. Let $M$ be the normalizer. The maps with $n_i = 1$ in @eq:onan-diagonal-action act on $N$ by conjugation as the automorphisms $(t_i) \mapsto (a(t_{\sigma^{-1}(i)}))$. So $W(T, k) \le M$. For the other direction, $M$ acts on $N$ by conjugation, and the kernel is $1$ by part 1. As $N$ is transitive, $M = NM_x$. Let $g \in M_x$. By @thm:gfit-power it acts on $N$ as $(t_i) \mapsto (a_i(t_{\sigma^{-1}(i)}))$ with $a_i \in \operatorname{Aut}(T)$ and $\sigma \in S_k$. As $g$ fixes $x$, it normalizes $N_x = D$. So $(a_1(t), \dots, a_k(t))$ lies in $D$ for each $t \in T$, and $a_1 = \dots = a_k$. Hence $g$ acts on $N$ in the same way as an element of $W(T, k)$. Since the kernel is $1$, it is this element. So $M_x \le W(T, k)$.
3. By the proof of part 2 the stabilizer consists of the pairs $(a, \sigma)$. Different pairs act on $N$ in different ways, and $a$ commutes with $\sigma$. So the stabilizer is $\operatorname{Aut}(T) \times S_k$. The order of $W(T, k)$ is $|X|$ times its order, that is, $|T|^{k-1}|\operatorname{Aut}(T)| \, k!$, and $|\operatorname{Aut}(T)| = |T| \cdot |\operatorname{Out}(T)|$. In the stabilizer $D$ is the group $\operatorname{Inn}(T)$. As $W(T, k) = NW(T, k)_x$, the quotient is $(\operatorname{Aut}(T) \times S_k)/\operatorname{Inn}(T)$.
:::

So a group with this socle and this action is determined by a subgroup of the small group $\operatorname{Out}(T) \times S_k$. When is it primitive?

## Which diagonal groups are primitive

Let $N \le G \le W(T, k)$. The group $G$ permutes the factors $T_1, \dots, T_k$ of $N$, and this gives a homomorphism $G \to S_k$. Let $P$ be its image, the *top group*.

::: theorem thm:onan-diagonal (Primitive groups of diagonal type) {lean="none: not in Mathlib"}
Let $k \ge 2$ and $T^k \le G \le W(T, k)$, and let $P \le S_k$ be the top group of $G$. Then $G$ is primitive on $X$ if and only if one of these conditions holds:

1. $P$ is primitive on $\{1, \dots, k\}$.
2. $k = 2$ and $P = 1$.

In case 1 the group $N = T^k$ is the only minimal normal subgroup of $G$. In case 2 the two factors are the minimal normal subgroups. In both cases $\operatorname{Soc}(G) = N$.
:::

By @lem:onan-maximal-invariant we must find the $G_x$-invariant subgroups between $D$ and $N$. Scott's lemma translates them into partitions of $\{1, \dots, k\}$.

::: proof
For a partition $\Pi$ of $\{1, \dots, k\}$ let
$$
D_\Pi = \{(t_1, \dots, t_k) \in T^k : t_i = t_j \text{ if } i \text{ and } j \text{ lie in the same block of } \Pi\} .
$$ {#eq:onan-partition-group}

*The subgroups between $D$ and $N$ are the groups $D_\Pi$.* Let $D \le J \le N$. Then $J$ is a subdirect product, because $D$ is one. By @lem:onan-scott $J$ is a product of full diagonal subgroups $J_\Delta$ for the blocks $\Delta$ of a partition $\Pi$. For each $t \in T$ the elements of $D$ show that the constant family $(t)_{i \in \Delta}$ lies in $J_\Delta$. There are $|T|$ such families, and $|J_\Delta| = |T|$. So $J_\Delta$ consists of the constant families, and $J = D_\Pi$. Different partitions give different groups.

*The action of $G_x$.* An element $(a, \sigma) \in G_x$ maps $D_\Pi$ to $D_{\sigma(\Pi)}$. As $N$ is transitive, $G = NG_x$, and $G_x$ gives the same permutations of the factors as $G$. So $D_\Pi$ is $G_x$-invariant if and only if $\Pi$ is preserved by $P$. By @lem:onan-maximal-invariant $G$ is primitive if and only if $P$ preserves only the two trivial partitions. These are the partition with one block, for $D$, and the one into single points, for $N$.

*Case 1.* If $P$ is transitive, then the partitions that it preserves are its block systems. So the condition says that $P$ is primitive.

*Case 2.* Let $P$ be intransitive. For $k = 2$ we have $P = 1$, and $\{1, 2\}$ has only the two trivial partitions. So $G$ is primitive. For $k \ge 3$ we give a nontrivial partition that $P$ preserves. If $P$ has an orbit $O$ with at least two points, take the block $O$ and single points otherwise. This is not trivial, since $O$ is not the whole set. If all orbits are single points, then $P = 1$, and we take $\{1, 2\}$ and single points otherwise.

*The socle.* By part 1 of @prop:onan-normalizer $C_G(N) = 1$. In case 1 the group $P$ is transitive. A normal subgroup of $G$ inside $N$ is a product of some factors (@thm:prim-minimal-normal), so it is $1$ or $N$. Hence $N$ is a minimal normal subgroup. Another one would centralize $N$, so there is none. In case 2 both factors are normal in $G$ and simple, so they are minimal normal subgroups. By @thm:prim-two-minimal there are at most two.
:::

The trivial group on two points is not transitive, so case 2 is a true exception to case 1. A group $S_2$ on two points is primitive, so for $k = 2$ every group $G$ between $T^2$ and $W(T, 2)$ is primitive. For $k = 3$ the group $P$ must be $A_3$ or $S_3$. For $k = 4$ it must be $A_4$ or $S_4$. The number $k$ need not be a prime.

::: example ex:onan-a5-sixty (Five groups on 60 points)
Let $T = A_5$ and $k = 2$, so $|X| = 60$. The points are the elements of $A_5$. We have $\operatorname{Out}(T) \times S_2 \cong \mathbb{Z}/2 \times \mathbb{Z}/2$. This group has five subgroups, so there are five groups $G$, and all are primitive. The group $W(T, 2)$ is generated by the maps $x \mapsto axb^{-1}$, by $\tau \colon x \mapsto (1\ 2)x(1\ 2)$ and by $\iota \colon x \mapsto x^{-1}$, which exchanges the factors.

| Group | Order | Minimal normal subgroups | Rank |
| --- | --- | --- | --- |
| $N = A_5 \times A_5$ | 3600 | 2 | 5 |
| $N\langle \tau \rangle$ | 7200 | 2 | 4 |
| $N\langle \iota \rangle$ | 7200 | 1 | 5 |
| $N\langle \tau\iota \rangle$ | 7200 | 1 | 4 |
| $W(A_5, 2) = N\langle \tau, \iota \rangle$ | 14400 | 1 | 4 |

The rank is the number of orbits of the stabilizer of the point $1$. For $N$ these are the conjugacy classes of $A_5$: the identity, 15 elements of order 2, 20 of order 3, and two classes of 12 elements of order 5. The map $\tau$ exchanges the last two. Each element of $A_5$ is conjugate to its inverse, so $\iota$ maps each class to itself. No two of the five groups are permutation isomorphic. Such an isomorphism would normalize $N$, so it would lie in $W(A_5, 2)$. But the quotient $W(A_5, 2)/N$ is abelian, and conjugation in it maps each subgroup to itself. The program confirms orders, ranks and types in `TestDiagonalPairs`.
:::

::: example ex:onan-cube (The groups with socle $A_5^3$)
For $k = 3$ the degree is $60^2 = 3600$. The group $T^3$ is not primitive, and with the swap of two factors it is not primitive either. A cycle of the three factors makes it primitive. The smallest primitive group of this kind is $T^3 \rtimes \mathbb{Z}/3$ of order $216000 \cdot 3 = 648000$. The test `TestDegree3600` checks these statements by the two methods of Chapter 1.
:::

::: check chk:onan-diagonal
1. What is the smallest degree of a primitive group of diagonal type?
2. Let $T = A_5$ and $k = 4$, and let the top group be cyclic of order 4. Give a partition that shows that $G$ is not primitive.
3. Find the order of $W(A_6, 2)$.
:::
