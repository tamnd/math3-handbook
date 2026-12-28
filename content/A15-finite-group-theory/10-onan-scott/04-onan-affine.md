---
title: Affine and almost simple groups
---

The first two kinds of primitive groups are those with a socle that is abelian or simple. Chapter 1 has treated the first kind completely.

## Affine type

A primitive group $G$ is of *affine type* if its socle is abelian. By @thm:prim-two-minimal and @thm:prim-affine the socle $V$ is then an elementary abelian regular group of order $p^d$. The points are the vectors of $V$, and $G = V \rtimes G_0$ with an irreducible subgroup $G_0$ of $\mathrm{GL}_d(p)$. Conversely, each irreducible subgroup gives such a group. So the primitive groups of affine type are the same thing as the irreducible linear groups over prime fields.

This fits @lem:onan-maximal-invariant. The group $V$ is regular, so $G$ is primitive if and only if $0$ and $V$ are the only $G_0$-invariant subgroups of $V$.

## Almost simple type

::: theorem thm:onan-almost-simple (Primitive groups with a simple socle) {lean="none: not in Mathlib"}

1. Let $G \le \operatorname{Sym}(X)$ be primitive, and let $T = \operatorname{Soc}(G)$ be a nonabelian simple group. Then conjugation gives an isomorphism from $G$ to a group between $\operatorname{Inn}(T)$ and $\operatorname{Aut}(T)$. So $G$ is almost simple. The point stabilizer $G_x$ is a maximal subgroup of $G$ that does not contain $T$, and $|X| = |T : T \cap G_x|$.
2. Conversely, let $\operatorname{Inn}(T) \le G \le \operatorname{Aut}(T)$ for a nonabelian simple group $T$, and let $M$ be a maximal subgroup of $G$ that does not contain $\operatorname{Inn}(T)$. Then the action of $G$ on the cosets of $M$ is faithful and primitive, and its socle is $\operatorname{Inn}(T)$.
:::

::: proof
1. The group $T$ is normal in $G$ and has no nontrivial proper normal subgroup, so it is a minimal normal subgroup. A second one would lie in the socle $T$. So $T$ is the only one, and $C_G(T) = 1$ by @prop:onan-embedding. Hence $G \to \operatorname{Aut}(T)$ is injective, and it maps $T$ onto $\operatorname{Inn}(T)$. By @cor:prim-maximal the group $G_x$ is maximal in $G$. The group $T$ is transitive, so it is not contained in $G_x$, and $|X| = |T : T_x|$.
2. The action on $G/M$ is primitive by @cor:prim-maximal. Let $R \ne 1$ be a normal subgroup of $G$. If $R \cap \operatorname{Inn}(T) = 1$, then $R$ centralizes $\operatorname{Inn}(T)$ by @lem:sdp-commute. By @eq:gfit-inner-conjugate an automorphism that commutes with all $c_t$ satisfies $c_{\alpha(t)} = c_t$, so $\alpha(t) = t$ for all $t$. This gives $R = 1$, a contradiction. So $R \cap \operatorname{Inn}(T) \ne 1$, and $R$ contains the simple group $\operatorname{Inn}(T)$. Hence $\operatorname{Inn}(T)$ is the only minimal normal subgroup, and it is the socle. The kernel of the action is a normal subgroup inside $M$. It does not contain $\operatorname{Inn}(T)$, so it is $1$.
:::

A primitive group is of *almost simple type* if its socle is a nonabelian simple group. The theorem translates the search for these groups into the search for the maximal subgroups of the almost simple groups. It gives no list. For a single simple group this can be a long piece of work, and Chapter 11 gives the answer only for subgroups whose index is a power of a prime.

Part 2 needs that $M$ does not contain $\operatorname{Inn}(T)$. The group $M = A_5$ is maximal in $S_5$, but the action of $S_5$ on its two cosets is not faithful.

One question stays open here: can $T$ be regular, that is, can $T \cap G_x = 1$ happen? The answer is no. Our proof assumes Schreier's conjecture, so in the end it rests on the classification of the finite simple groups. See @prop:onan-inner.

## The primitive groups of degree 5, 6, 7 and 8

::: example ex:onan-small (Degrees 5 to 8)
The table has all primitive groups of these degrees, up to permutation isomorphism. The numbers 5, 4, 7 and 7 agree with [@oeisa000019].

| Degree | Affine type | Almost simple type |
| --- | --- | --- |
| 5 | $\mathbb{Z}/5$, $D_5$, $\mathrm{AGL}_1(5)$ | $A_5$, $S_5$ |
| 6 | none | $\mathrm{PSL}_2(5)$, $\mathrm{PGL}_2(5)$, $A_6$, $S_6$ |
| 7 | $\mathbb{Z}/7$, $D_7$, $7{:}3$, $\mathrm{AGL}_1(7)$ | $\mathrm{PSL}_3(2)$, $A_7$, $S_7$ |
| 8 | $\mathrm{AGL}_1(8)$, $\mathrm{A\Gamma L}_1(8)$, $\mathrm{AGL}_3(2)$ | $\mathrm{PSL}_2(7)$, $\mathrm{PGL}_2(7)$, $A_8$, $S_8$ |

Here $7{:}3$ is the group of the maps $x \mapsto ax + b$ of $\mathbb{F}_7$ with $a \in \{1, 2, 4\}$. The group $\mathrm{A\Gamma L}_1(8)$ has the maps $x \mapsto ax^{2^i} + b$ of $\mathbb{F}_8$ with $a \ne 0$, so its order is $8 \cdot 7 \cdot 3 = 168$. The groups $\mathrm{PSL}_2(5)$ and $\mathrm{PSL}_2(7)$ act on the 6 and 8 points of a projective line, and $\mathrm{PSL}_3(2)$ acts on the 7 nonzero vectors of $\mathbb{F}_2^3$.

For a prime degree $p$ the affine groups are easy to find by hand. They are the groups $V \rtimes H$ with $H \le \mathrm{GL}_1(p)$, one for each divisor of $p - 1$. This gives three groups for $p = 5$ and four for $p = 7$. For the degree 8 we need the irreducible subgroups of $\mathrm{GL}_3(2)$, a group of order 168. They have the orders 7, 21 and 168. In degree 6 there is no affine group, since 6 is not a prime power.

The program `Small` writes generators of these groups, and `TestSmall` checks that each is primitive and finds its type. For $n \le 7$ the test `TestPairs` also goes through all pairs of permutations. The orders of the primitive groups that it finds are exactly the orders in the table.
:::

Order and degree do not determine the type. The groups $\mathrm{A\Gamma L}_1(8)$ and $\mathrm{PSL}_2(7)$ both have degree 8 and order 168. One is solvable and the other is simple.

## Two minimal normal subgroups

Case 3 of @thm:prim-two-minimal has a socle with two parts. The next proposition finds the stabilizer $N_x$ in this case.

::: proposition prop:onan-two-minimal (Two minimal normal subgroups) {lean="none: not in Mathlib"}
Let $G$ be primitive with two minimal normal subgroups $M$ and $C$, and let $N = \operatorname{Soc}(G) = M \times C$. Then
$$
N_x = \{(u, \theta(u)) : u \in M\}
$$ {#eq:onan-graph}
for an isomorphism $\theta \colon M \to C$. If $M = T_1 \times \dots \times T_m$ with simple factors, then $C = \theta(T_1) \times \dots \times \theta(T_m)$, and $N_x$ is the product of full diagonal subgroups of $T_i \times \theta(T_i)$ for $i = 1, \dots, m$. The group $G$ permutes the $m$ pairs $\{T_i, \theta(T_i)\}$ transitively.
:::

::: proof
By @thm:prim-two-minimal both $M$ and $C$ are regular. So $|N_x| = |N|/|X| = |M|$. The kernel of the projection $N_x \to M$ is $N_x \cap C = C_x = 1$, and by the orders $N_x \to M$ is an isomorphism. In the same way $N_x \to C$ is one. So $N_x$ is the graph of an isomorphism $\theta$. The simple normal subgroups of $C$ are the images of those of $M$, and the graph splits into the graphs of the maps $T_i \to \theta(T_i)$.

These graphs are the blocks of $N_x$ in @lem:onan-scott. The partition into blocks is unique, so $G_x$ permutes the blocks. Since $G$ permutes $T_1, \dots, T_m$ transitively, @lem:onan-maximal-invariant shows that $G_x$ does this too. So $G_x$ is transitive on the pairs. An element of $N$ maps each factor to itself, and $G = NG_x$.
:::

For $m = 1$ we have $N \cong T^2$, and $N_x$ is a full diagonal subgroup. The example $A_5 \times A_5$ on 60 points is of this kind. Such groups belong to the diagonal type of the next section. For $m \ge 2$ the group is of product type, as the proof of @thm:onan-scott shows.

::: check chk:onan-affine
1. How many primitive groups of affine type have degree 13? And degree 4?
2. Which maximal subgroup of $S_5$ gives a primitive action of degree 10?
3. The group $A_5$ has maximal subgroups of the orders 12, 10 and 6. What are the degrees of its primitive actions?
:::
