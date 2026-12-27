---
title: The theorems of Jordan
---

Suppose that you know one element of a primitive group, and that it moves few points. Jordan proved in the 1870s that this says almost everything about the group. For instance, a primitive group of degree 100 that contains a single transposition is $S_{100}$. For an imprimitive group nothing of this kind is true: the group of $D_4$ on the corners of a square contains the transposition of two opposite corners and has 8 elements.

## From a small set to many points

The idea is to look at an element that fixes a large set $Y$ of points. Its powers form a subgroup of the pointwise stabilizer $G_{(Y)}$. If $G_{(Y)}$ acts well on the other points, then we can move $Y$ a little and grow the set on which we control the group.

::: lemma lem:prim-jordan-set (Primitive on the rest) {lean="none: Mathlib has a close theorem in its file on Jordan, and the tie is not made yet"}
Let $G$ be a primitive permutation group on $X$ with $|X| = n$. Let $Y \subset X$ be a set of $m$ points with $1 \le m \le n - 2$. If $G_{(Y)}$ is transitive and primitive on $X \setminus Y$, then $G$ is $(m + 1)$-transitive on $X$.
:::

::: proof
We use induction on $m$. Let $Z = X \setminus Y$ and $H = G_{(Y)}$. So $H$ fixes every point of $Y$ and is primitive on $Z$, and $2 \le |Z| < n$.

If $m = 1$, then $H$ is the stabilizer of a point, and it is transitive on the rest. As $G$ is transitive, @lem:prim-one-point-more shows that $G$ is 2-transitive.

Let $m \ge 2$. The plan is to move $Z$ by an element $g$ such that $gZ$ has only one new point $w$. Then $H$ and $gHg^{-1}$ together act 2-transitively on $Z \cup \{w\}$, and we can remove $w$ from $Y$.

*Finding $g$.* The set $Z$ has at least two points and is not $X$. As $G$ is primitive, $Z$ is not a block. So there are elements $g$ with $gZ \ne Z$ and $gZ \cap Z \ne \varnothing$. Among all $g$ with $gZ \ne Z$ choose one for which $|gZ \cap Z|$ is as large as possible, and let $E = Z \setminus gZ$. Since $|gZ| = |Z|$, the set $gZ \setminus Z$ has $|E|$ points too. We claim that $|E| = 1$.

Suppose that $|E| \ge 2$. We have $E \ne Z$, and $H$ is primitive on $Z$. So $E$ is not a block for $H$, and there is an $h \in H$ with $hE \ne E$ and $hE \cap E \ne \varnothing$. The element $h$ maps $Z$ to itself and fixes each point outside $Z$. So the set $hgZ$ contains all points of $gZ \setminus Z$, and its part in $Z$ is $Z \setminus hE$. Now compare $hgZ$ with $gZ$. They have the $|E|$ points of $gZ \setminus Z$ in common, and in $Z$ they have the points outside $E \cup hE$ in common. Therefore
$$
|hgZ \cap gZ| = |E| + |Z| - |E \cup hE| = |Z| - |hE \setminus E| > |Z| - |E| = |gZ \cap Z| .
$$
The inequality holds because $hE$ meets $E$. Put $g' = g^{-1}hg$. Then $|g'Z \cap Z| = |hgZ \cap gZ| > |gZ \cap Z|$, and $g'Z \ne Z$ because $hE \ne E$. This contradicts the choice of $g$. So $|E| = 1$.

*Growing the set.* Let $w$ be the point of $gZ \setminus Z$, and let $L = \langle H, gHg^{-1} \rangle$. The group $gHg^{-1}$ is transitive on $gZ$ and fixes every point outside $gZ$. So $L$ fixes every point of $Y \setminus \{w\}$. The sets $Z$ and $gZ$ have a common point, and their union is $Z \cup \{w\}$. So $L$ is transitive on $Z \cup \{w\}$. The stabilizer of $w$ in $L$ contains $H$, which is transitive on $Z$. Hence $L$ is 2-transitive on $Z \cup \{w\}$, and it is primitive there by @prop:prim-two-transitive. The larger group $G_{(Y \setminus \{w\})}$ is then also transitive and primitive on $Z \cup \{w\}$.

*Conclusion.* The set $Y \setminus \{w\}$ has $m - 1 \ge 1$ points. By induction $G$ is $m$-transitive. The group $G_{(Y)}$ for the $m$ points of $Y$ is transitive on the rest. By @lem:prim-one-point-more, $G$ is $(m + 1)$-transitive.
:::

The primitivity of $G_{(Y)}$ on the rest was used for the claim $|E| = 1$. If $G_{(Y)}$ is only transitive on $X \setminus Y$, the conclusion is weaker. Example: the affine group of $\mathbb{F}_2^3$ is 3-transitive on 8 points. The pointwise stabilizer of a plane with 4 points is transitive on the other 4 points. But the group is not 5-transitive, since a map that fixes three points of a plane fixes the fourth one.

## Short cycles

::: theorem thm:prim-jordan-three (Transpositions and 3-cycles) {lean="none: Mathlib has this theorem, and the tie is not made yet"}
Let $G$ be a primitive permutation group of degree $n$. If $G$ contains a transposition, then $G = S_n$. If $G$ contains a 3-cycle, then $G \ge A_n$.
:::

::: proof
Let $c \in G$ be a cycle of length $p$ with $p = 2$ or $p = 3$, let $Z$ be the set of the $p$ points that it moves, and let $Y = X \setminus Z$. If $n = p$, then $G$ contains $\langle c \rangle$, which is $S_2$ or $A_3$. Let $n > p$. The group $G_{(Y)}$ contains $c$. So it is transitive on $Z$, and it is primitive there since $p$ is a prime (@prop:prim-two-transitive). By @lem:prim-jordan-set with $m = n - p$, the group $G$ is $(n - p + 1)$-transitive.

If $p = 2$, then $G$ is $(n - 1)$-transitive, and @lem:prim-one-point-more gives $|G| \ge n(n - 1) \cdots 2 = n!$. If $p = 3$, then $G$ is $(n - 2)$-transitive and $|G| \ge n!/2$. So $G$ has index 1 or 2 in $S_n$, and it is normal. In the group $S_n/G$ of order at most 2 every 3-cycle $a = (a^{2})^{2}$ becomes a square and hence 1. So $G$ contains all 3-cycles, and these generate $A_n$ by @prop:alt-three-cycles-generate.
:::

The theorem explains why large primitive groups other than $A_n$ and $S_n$ move many points with each element. In the group of order 95040 every element other than 1 moves at least 8 of the 12 places. In $\mathrm{PGL}_2(5)$ every element other than 1 moves at least 4 of the 6 points.

## Cycles of prime length

::: theorem thm:prim-jordan-prime (Cycles of prime length) {lean="none: Mathlib has this theorem, and the tie is not made yet"}
Let $G$ be a primitive permutation group of degree $n$ that contains a cycle of prime length $p$ with $p \le n - 3$. Then $G \ge A_n$.
:::

This is the **theorem of Jordan on primitive groups** that is used most.

::: proof
Let $c \in G$ be the cycle, $Z$ the set of the $p$ points that it moves, $Y = X \setminus Z$, and $m = |Y| = n - p \ge 3$. The plan is to find an element of $G$ that centralizes $c$ and permutes $Y$ as a 3-cycle. A power of it is a 3-cycle in $G$, and @thm:prim-jordan-three finishes the proof.

*The group is highly transitive.* As before, $H = G_{(Y)}$ contains $c$, so it is transitive and primitive on the $p$ points of $Z$. By @lem:prim-jordan-set, $G$ is $(m + 1)$-transitive. In particular the setwise stabilizer $K = G_{\{Y\}}$ induces every permutation of $Y$. The group $H$ is the kernel of the action of $K$ on $Y$, so $H \trianglelefteq K$.

*A Sylow subgroup.* Let $P = \langle c \rangle$. The group $H$ acts faithfully on $Z$, so $|H|$ divides $p!$, and $p^2$ does not divide $p!$. Hence $P$ is a Sylow $p$-subgroup of $H$. The Frattini argument (@prop:syl-frattini) gives $K = HN$ with $N = N_K(P)$. As $H$ fixes every point of $Y$, the group $N$ also induces every permutation of $Y$.

*A commutator.* The group $N$ acts on $P$ by conjugation, and the kernel is $C = C_K(P)$. So $N/C$ is isomorphic to a subgroup of $\operatorname{Aut}(P)$, which is abelian by @prop:hom-aut-cyclic. Therefore every commutator of elements of $N$ lies in $C$. Take three points $y_1, y_2, y_3$ of $Y$, and take $a, b \in N$ that induce the transpositions $(y_1\ y_2)$ and $(y_1\ y_3)$ on $Y$. The commutator $d = aba^{-1}b^{-1}$ lies in $C$. On $Y$ it induces the square of $(y_1\ y_2)(y_1\ y_3)$, which is a 3-cycle.

*A power.* On $Z$ the element $d$ commutes with the cycle $c$. The group $\langle c \rangle$ is transitive and abelian on $Z$, and by @thm:prim-centralizer its centralizer in $\operatorname{Sym}(Z)$ has $p$ elements. So $d$ acts on $Z$ as a power of $c$, and $d^p$ fixes every point of $Z$. If $p \ne 3$, then $d^p$ is a 3-cycle on $Y$, and it is an element of $G$ that moves only three points. If $p = 3$, then $c$ itself is a 3-cycle. In both cases $G \ge A_n$ by @thm:prim-jordan-three.
:::

::: pitfall pit:prim-jordan-limits (All conditions are needed)
The bound $p \le n - 3$ cannot be improved. The group $\mathrm{PGL}_2(5)$ of degree 6 contains a cycle of length $5 = n - 1$. The group $\mathrm{PGL}_2(8)$ of degree 9 has order 504 and contains the map $x \mapsto ax$, where $a$ has order 7. This is a cycle of length $7 = n - 2$. A cycle of length $p = n$ lies in the cyclic group that it generates.

The group must be primitive. The permutations $(1\ 2\ 3)$ and $(1\ 4)(2\ 5)(3\ 6)$ generate a transitive group on 6 points that contains a 3-cycle. It has only 18 elements, and the blocks are $\{1, 2, 3\}$ and $\{4, 5, 6\}$.
:::

What about cycles of a length that is not a prime? With the classification of the finite simple groups one can prove that a primitive group with a cycle that fixes at least three points contains $A_n$ [@jones2014]. For the test in the next section primes are enough.

::: check chk:prim-jordan
1. A primitive group of degree 10 contains a permutation of the cycle type $5 \cdot 2 \cdot 2 \cdot 1$. Show that it contains $A_{10}$.
2. Which part of the proof of @thm:prim-jordan-prime fails for $m = 2$?
3. A transitive group of degree 7 contains a transposition. Which group is it?
:::
