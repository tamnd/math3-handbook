---
title: Almost simple groups
---

The group $S_5$ embeds in $\operatorname{Aut}(A_5)$, because its generalized Fitting subgroup is $A_5$. Many groups sit in the same way between a simple group and its automorphism group. In this section we find out how much room there is. The best example is $S_6$, which has more automorphisms than one expects.

## Between a simple group and its automorphisms

Let $T$ be a group and $c_t$ the conjugation $x \mapsto txt^{-1}$ of $T$. The inner automorphisms $c_t$ form the group $\operatorname{Inn}(T)$. For $\alpha \in \operatorname{Aut}(T)$ we have
$$
\alpha \, c_t \, \alpha^{-1} = c_{\alpha(t)} ,
$$ {#eq:gfit-inner-conjugate}
so $\operatorname{Inn}(T)$ is normal in $\operatorname{Aut}(T)$. The quotient $\operatorname{Out}(T) = \operatorname{Aut}(T)/\operatorname{Inn}(T)$ is the **outer automorphism group** of $T$. An automorphism that is not inner is called outer. If $Z(T) = 1$, then $t \mapsto c_t$ is an isomorphism from $T$ to $\operatorname{Inn}(T)$.

::: definition def:gfit-almost-simple (Almost simple group) {lean="none: not in Mathlib"}
A finite group $G$ is an **almost simple group** if there is a nonabelian simple group $T$ such that $G$ is isomorphic to a group $H$ with $\operatorname{Inn}(T) \le H \le \operatorname{Aut}(T)$.
:::

One can decide this inside $G$, without a look at $\operatorname{Aut}(T)$.

::: proposition prop:gfit-almost-simple (Test for almost simple groups) {lean="none: Mathlib has no generalized Fitting subgroup"}
A finite group $G$ is almost simple if and only if $F^*(G)$ is a nonabelian simple group. In this case the group $T$ of the definition is isomorphic to $F^*(G)$.
:::

::: proof
Let $S = F^*(G)$ be simple and not abelian. By @thm:gfit-bender the centralizer $C_G(S)$ lies in $S$, so it is $Z(S) = 1$. By @eq:gfit-action the conjugation embeds $G$ in $\operatorname{Aut}(S)$, and it maps $S$ onto $\operatorname{Inn}(S)$. So $G$ is almost simple with $T = S$.

Conversely let $I \le G \le \operatorname{Aut}(T)$ with $I = \operatorname{Inn}(T) \cong T$. If $\alpha$ commutes with all $c_t$, then $c_{\alpha(t)} = c_t$ by @eq:gfit-inner-conjugate. As $Z(T) = 1$, this means $\alpha(t) = t$ for all $t$. So $C_G(I) = 1$. The group $I$ is normal and simple, and so it is a component of $G$. The other components and $F(G)$ commute with $I$ by @thm:gfit-layer and @eq:gfit-ef. So they are $1$, and $F^*(G) = I$.
:::

For $n \ge 5$ the groups $A_n$ and $S_n$ are almost simple. The group $A_5 \times \mathbb{Z}/2$ is not, because it is its own generalized Fitting subgroup. How large is $\operatorname{Out}(T)$? In 1926 Schreier conjectured that the group $\operatorname{Out}(T)$ is solvable for each finite simple group $T$. This is **Schreier's conjecture**. It is true, but the known proof goes through the classification of the finite simple groups. One takes the list and computes $\operatorname{Out}(T)$ for each group on it [@smith2018]. We do not prove it. When we use it in Section 7.8, it will be an assumption.

## Powers of a simple group

The socle of a group with $F(G) = 1$ is a product of simple groups by @cor:gfit-socle. So we also want the automorphisms of $T^k = T \times \dots \times T$. Some are clear: we can apply an automorphism of $T$ in each coordinate, and we can permute the coordinates.

::: theorem thm:gfit-power (Automorphisms of a power) {lean="none: not in Mathlib"}
Let $T$ be a finite nonabelian simple group and $k \ge 1$. Then
$$
\operatorname{Aut}(T^k) \cong \operatorname{Aut}(T) \wr S_k \quad \text{and} \quad \operatorname{Out}(T^k) \cong \operatorname{Out}(T) \wr S_k .
$$ {#eq:gfit-power}
:::

The plan is to recognize the $k$ factors inside $T^k$. They are its minimal normal subgroups, so each automorphism must permute them.

::: proof
Let $T_i \le T^k$ be the group of the elements that are $1$ outside the coordinate $i$. A normal subgroup of $T^k$ inside $T_i$ is normal in $T_i \cong T$. So $T_i$ is a minimal normal subgroup of $T^k$.

There are no others. Let $M$ be a minimal normal subgroup, and let $m \in M$ have a coordinate $m_i \ne 1$. As $Z(T) = 1$, some $t \in T_i$ does not commute with $m_i$. Only the coordinate $i$ of $[m, t]$ is not $1$, so $1 \ne [m, t] \in M \cap T_i$. Both $M$ and $T_i$ are minimal, hence $M = T_i$.

Now let $\alpha \in \operatorname{Aut}(T^k)$. It permutes the minimal normal subgroups, so $\alpha(T_i) = T_{\sigma(i)}$ for some $\sigma \in S_k$. Let $\pi_\sigma$ be the automorphism that moves the entry in place $i$ to place $\sigma(i)$, as in @eq:sdp-shuffle. Then $\pi_\sigma^{-1}\alpha$ maps each $T_i$ to itself. So it acts by some $\alpha_i \in \operatorname{Aut}(T)$ in the coordinate $i$. It lies in the subgroup $\operatorname{Aut}(T)^k$ of $\operatorname{Aut}(T^k)$.

Hence $\operatorname{Aut}(T^k)$ is the product of $\operatorname{Aut}(T)^k$ and the group of all $\pi_\sigma$. These two groups meet in $1$. The conjugation by $\pi_\sigma$ moves the entries of $(\alpha_1, \dots, \alpha_k)$ along $\sigma$. So the group is the wreath product of @def:sdp-wreath.

The inner automorphisms of $T^k$ form the normal subgroup $\operatorname{Inn}(T)^k$ of $\operatorname{Aut}(T)^k$. We divide by it and get $\operatorname{Out}(T)^k$ with $S_k$ on the coordinates.
:::

The proof uses twice that $T$ is not abelian, each time as $Z(T) = 1$. For $T = \mathbb{Z}/2$ and $k = 2$ the theorem is false: $\operatorname{Aut}(V_4)$ has order 6, but $\operatorname{Aut}(\mathbb{Z}/2) \wr S_2$ has order 2.

## Automorphisms of the symmetric groups

Is each automorphism of $S_n$ inner? An inner automorphism maps transpositions to transpositions. The next lemma says that this property is enough. Its second part is the same statement for $A_n$ and 3-cycles.

::: lemma lem:gfit-transpositions (Transpositions and 3-cycles) {lean="none: not in Mathlib"}

1. Let $n \ge 3$, and let $\alpha$ be an automorphism of $S_n$ that maps transpositions to transpositions. Then $\alpha$ is inner.
2. Let $n \ge 4$, and let $\alpha$ be an automorphism of $A_n$ that maps 3-cycles to 3-cycles. Then there is a $g \in S_n$ with $\alpha(x) = gxg^{-1}$ for all $x \in A_n$.
:::

::: proof
*Part 1.* For $2 \le i \le n$ let $t_i = \alpha((1\ i))$. For $i \ne j$ the transpositions $(1\ i)$ and $(1\ j)$ do not commute, so $t_i$ and $t_j$ share exactly one point. Let $t_2 = (a\ b_2)$ and $t_3 = (a\ b_3)$. We claim that all $t_i$ contain $a$. If $t_i$ does not, then it must be $(b_2\ b_3) = t_2t_3t_2$. But this is $\alpha((1\ 2)(1\ 3)(1\ 2)) = \alpha((2\ 3))$, and $(1\ i) \ne (2\ 3)$. So $t_i = (a\ b_i)$ for all $i$, and the points $a, b_2, \dots, b_n$ are different. Let $g(1) = a$ and $g(i) = b_i$. Then $\alpha$ and the conjugation by $g$ agree on all $(1\ i)$. These generate $S_n$, because $(i\ j) = (1\ i)(1\ j)(1\ i)$, and @prop:alt-transpositions-generate holds.

*Part 2.* Let $x_i = (1\ 2\ i)$ and $y_i = \alpha(x_i)$ for $3 \le i \le n$. For $i \ne j$ we have $x_ix_j = (1\ i)(2\ j)$, so $y_iy_j$ has order 2. When does the product of two 3-cycles $y, z$ have order 2? If they have no common point, the product has order 3. If they have one common point, it is a 5-cycle. If they have the same three points, it is $1$ or a 3-cycle. So they have two common points. Now $(a\ b\ c)(a\ b\ d) = (a\ c)(b\ d)$ has order 2, and $(a\ b\ c)(b\ a\ d) = (a\ d\ c)$ has not. So there are points $a, b$ such that both $y$ and $z$ map $a$ to $b$.

Let $y_3 = (a\ b\ c_3)$ and $y_4 = (a\ b\ c_4)$. We claim that $y_i$ maps $a$ to $b$ for all $i$. Suppose that $y_i$ does not, for some $i \ge 5$. Compare it with $y_3$: it maps $b$ to $c_3$ or $c_3$ to $a$. Compare it with $y_4$: it maps $b$ to $c_4$ or $c_4$ to $a$. As $c_3 \ne c_4$, it cannot map $b$ to both points, nor both points to $a$. So one of $c_3, c_4$ is the image of $b$, and the other one goes to $a$. Then $y_i$ moves the four points $a, b, c_3, c_4$, which is impossible for a 3-cycle.

So $y_i = (a\ b\ c_i)$ for all $i$. Let $g(1) = a$, $g(2) = b$ and $g(i) = c_i$. Then $\alpha$ and the conjugation by $g$ agree on all $x_i$. The $x_i$ generate $A_n$. Indeed, each even permutation is a product of an even number of transpositions $(1\ i)$, so it is a product of elements $(1\ i)(1\ j)$. We have $(1\ i)(1\ 2) = x_i$ for $i \ge 3$, and $(1\ i)(1\ j) = (1\ i)(1\ 2) \cdot (1\ 2)(1\ j) = x_ix_j^{-1}$ for $i, j \ge 3$.
:::

So we ask which automorphisms move the class of the transpositions. An automorphism maps a class of elements of order 2 to a class of elements of order 2, of the same size.

::: theorem thm:gfit-aut-symmetric (Automorphisms of $S_n$) {lean="none: not in Mathlib"}
Let $n \ne 2$ and $n \ne 6$. Then $g \mapsto c_g$ is an isomorphism from $S_n$ to $\operatorname{Aut}(S_n)$.
:::

::: proof
For $n = 1$ both groups are $1$. Let $n \ge 3$. An element that commutes with $(i\ j)$ maps the set $\{i, j\}$ to itself. If this holds for all pairs, the element fixes $\{i, j\} \cap \{i, k\} = \{i\}$ for all $i$. So $Z(S_n) = 1$, and the map $g \mapsto c_g$ is injective.

Let $\alpha$ be an automorphism of $S_n$. It maps the transpositions onto a class of elements of order 2, that is, onto the products of $m$ disjoint transpositions for some $m \ge 1$ with $2m \le n$. We compare the sizes with @prop:alt-class-size:
$$
\frac{n(n-1)}{2} = \frac{n!}{2^m \, m! \, (n-2m)!} , \quad \text{that is,} \quad (n-2)(n-3) \cdots (n-2m+1) = 2^{m-1} \, m! .
$$ {#eq:gfit-class-sizes}
Suppose $m \ge 2$. The left side is a product of $2m - 2$ consecutive integers, and the last one is $n - 2m + 1 \ge 1$. So it is at least $(2m-2)!$.

- For $m = 2$ we need $(n-2)(n-3) = 4$. The products of two consecutive positive integers are $2, 6, 12, \dots$, so this is impossible.
- For $m = 3$ we need $(n-2)(n-3)(n-4)(n-5) = 24$. This holds for $n = 6$, and for larger $n$ the left side is larger. We have excluded $n = 6$.
- For $m \ge 4$ we have $(2m-2)! > 2^{m-1}m!$. For $m = 4$ this is $720 > 192$. From $m$ to $m + 1$ the left side is multiplied by $2m(2m-1)$ and the right side only by $2(m+1)$. So there is no solution.

Hence $m = 1$, and $\alpha$ is inner by @lem:gfit-transpositions.
:::

The case $n = 2$ is a small exception, because $S_2$ is abelian and has only the trivial automorphism. The case $n = 6$ is a real one. The class of the 15 transpositions and the class of the 15 products of three transpositions have the same size, and an automorphism exchanges them.

## The outer automorphism of $S_6$

We need a second way in which $S_6$ acts on six things. Sylvester's names are useful here. A *duad* is a pair of the six points, and there are 15 of them. A *syntheme* is a set of three disjoint duads, so it is a pairing of the points. We write $12|34|56$. There are $5 \cdot 3 = 15$ synthemes. A **synthematic total** is a set of five synthemes that contains each duad exactly once. Think of six teams that play each other once in five rounds. For the points $1, \dots, 6$ one total is
$$
12|34|56, \quad 13|25|46, \quad 14|26|35, \quad 15|24|36, \quad 16|23|45 .
$$ {#eq:gfit-total}

::: theorem thm:gfit-s6 (The outer automorphism of $S_6$) {lean="none: not in Mathlib"}
There are exactly six totals. The action of $S_6$ on them gives an isomorphism from $S_6$ to the group of all permutations of the six totals. We number the totals and get an automorphism $\varphi$ of $S_6$. It maps transpositions to products of three disjoint transpositions, so it is not inner. Moreover
$$
|\operatorname{Aut}(S_6) : \operatorname{Inn}(S_6)| = 2 \quad \text{and} \quad |\operatorname{Aut}(S_6)| = 1440 .
$$ {#eq:gfit-aut-s6}
:::

First we count the totals: two disjoint synthemes determine a total. Then we see what a transposition does to the totals. The rest follows from the normal subgroups of $S_6$ and from the sizes of its classes.

::: proof
*Step 1: disjoint synthemes.* Call two synthemes disjoint if they have no common duad. A duad lies in three synthemes. If two synthemes share two duads, they are equal. So a syntheme $s$ shares exactly one duad with $3 \cdot 2 = 6$ others, and it is disjoint from $15 - 1 - 6 = 8$.

*Step 2: two disjoint synthemes $s$, $s'$ lie in exactly one total.* Join the points by the six duads of $s$ and $s'$. Each point has one duad of each kind, so we get closed paths of even length. A length of 2 would be a common duad. So the lengths are at least 4, and the only possibility is one hexagon. We number the points around it, so that $s = 12|34|56$ and $s' = 23|45|16$.

Nine duads are left: the long diagonals $14$, $25$, $36$ and the short diagonals $13$, $35$, $15$, $24$, $46$, $26$. A total with $s$ and $s'$ consists of three more synthemes that use each of these nine duads once. Suppose that one of the three contains two long diagonals. Then it is $14|25|36$, and the short diagonals must give the other two. This is impossible, because each short diagonal joins two odd or two even points, and there are three odd points. So each of the three synthemes contains one long diagonal and two short ones. This leaves only
$$
14|26|35, \quad 25|13|46, \quad 36|15|24 ,
$$ {#eq:gfit-three-synthemes}
because for $14$ the other possible partners are $25|36$, with long diagonals, and $23|56$, with duads of $s'$ and $s$. In the same way we find the partners of $25$ and $36$. The three synthemes in @eq:gfit-three-synthemes use each of the nine duads once. So together with $s$ and $s'$ they form a total, and it is the only one.

*Step 3: six totals.* @fig:gfit-totals shows them. There are $15 \cdot 8 = 120$ ordered pairs of disjoint synthemes. Each total contains $5 \cdot 4 = 20$ of them, and each pair lies in one total. So the number of totals is $120/20 = 6$.

*Step 4: the action of $\tau = (1\ 2)$.* Let $X$ be a total. It contains a syntheme $s'$ in which $1$ and $2$ are not paired, so $s' = 1a|2b|cd$. Then $\tau$ maps $s'$ to $1b|2a|cd$. This is another syntheme, and it shares the duad $cd$ with $s'$. Two different synthemes of a total are disjoint, so $\tau(s') \notin X$ and $\tau(X) \ne X$. So $\tau$ fixes no total. As $\tau^2 = 1$, it acts on the six totals as a product of three disjoint transpositions.

*Step 5: the action is faithful.* The kernel is a normal subgroup of $S_6$ that does not contain $\tau$. By @cor:alt-normal-sn it is $1$ or $A_6$. Take $\rho = (1\ 2)(3\ 4) \in A_6$ and a total $X$ that contains $15|26|34$. Then $\rho$ maps this syntheme to $25|16|34$, which is different and shares the duad $34$ with it. As in Step 4 we get $\rho(X) \ne X$. So the kernel is not $A_6$, and it is $1$. The group of all permutations of the six totals has order $720 = |S_6|$. So the action is an isomorphism. A numbering of the totals identifies this group with $S_6$, and we get $\varphi$. An inner automorphism maps $\tau$ to a transposition, so $\varphi$ is not inner by Step 4.

*Step 6: the index is 2.* The elements of order 2 in $S_6$ form three classes: 15 transpositions, 45 products of two and 15 products of three disjoint transpositions. An automorphism permutes these classes, and it preserves the class of size 45. By Step 4 $\varphi$ exchanges the other two. Let $\alpha$ be any automorphism. If it maps transpositions to transpositions, it is inner by @lem:gfit-transpositions. If not, then $\varphi\alpha$ maps transpositions to transpositions. So $\varphi\alpha$ is inner and $\alpha \in \varphi^{-1}\operatorname{Inn}(S_6)$. Hence there are exactly two cosets of $\operatorname{Inn}(S_6) \cong S_6$, and $|\operatorname{Aut}(S_6)| = 2 \cdot 720$.
:::

::: figure fig:gfit-totals {fig=a15-gfit-totals width=1.0}
The six totals of the points $1, \dots, 6$. In each panel the five synthemes have five different line styles. The thick lines are the syntheme that contains the duad $12$. It is the same in the two panels of each column, and $(1\ 2)$ exchanges these two totals.
:::

::: example ex:gfit-totals (Three images)
@fig:gfit-totals shows the totals $X_1, X_2$ in the first column, $X_3, X_4$ in the second and $X_5, X_6$ in the third. The transposition $(1\ 2)$ exchanges the two totals in each column, so $\varphi((1\ 2)) = (1\ 2)(3\ 4)(5\ 6)$. With the same numbers $\varphi((1\ 2)(3\ 4)(5\ 6)) = (1\ 2)$. The 3-cycle $(1\ 2\ 3)$ becomes $(1\ 4\ 5)(2\ 6\ 3)$, so $\varphi$ also exchanges the 40 cycles of length 3 with the 40 products of two disjoint 3-cycles. The program computes the images of all 720 elements. It also finds that $\varphi$ exchanges the 120 cycles of length 6 with the 120 elements of type $(3, 2)$, and that it preserves each of the other classes.
:::

Let $H$ be the stabilizer of a total. It has index 6 in $S_6$, and it is isomorphic to $S_5$. By Step 4 it contains no transposition. So it is not the stabilizer of a point, and in fact it is transitive on the six points. Indeed, a subgroup with an orbit of $j < 6$ points has at most $j! \, (6-j)!$ elements. This is less than 120 except for $j = 1$ and $j = 5$, and then the subgroup would be the stabilizer of a point.

## The groups above $A_6$

::: example ex:gfit-a6 (The groups between $A_6$ and its automorphism group)
Let $A = \operatorname{Aut}(A_6)$. The group $S_6$ acts on $A_6$ by conjugation, and no element except $1$ acts as the identity. The automorphism $\varphi$ of $S_6$ maps $A_6$ to itself, because $A_6$ is the only subgroup of index 2 (@cor:alt-normal-sn).

The elements of order 3 in $A_6$ form two classes of 40 elements: the 3-cycles, and the products of two disjoint 3-cycles. So an automorphism of $A_6$ preserves the two classes or exchanges them. If it preserves them, it is the conjugation by an element of $S_6$ (@lem:gfit-transpositions). As $\varphi$ exchanges them, $S_6$ has index 2 in $A$, and $|A| = 1440$.

The 144 cycles of length 5 also form two classes in $A_6$, of 72 elements each (@prop:alt-class-split). The conjugation by a transposition exchanges these. So $A$ acts on two pairs of classes, and we get a homomorphism $A \to \mathbb{Z}/2 \times \mathbb{Z}/2$. It is surjective, because the transposition moves only the second pair and $\varphi$ moves the first one. The kernel has index 4 and contains $\operatorname{Inn}(A_6)$, which has index 4 too. Hence $\operatorname{Out}(A_6) \cong \mathbb{Z}/2 \times \mathbb{Z}/2$.

So there are exactly three groups of order 720 between $A_6$ and $A$. The group $S_6$ preserves the two classes of elements of order 3. The second group preserves the two classes of 5-cycles, and the third one exchanges both pairs. They are known as $\mathrm{PGL}_2(9)$ and $M_{10}$, which we do not prove here. The program lists the orders of the elements outside $A_6$, see @fig:gfit-almost-simple. In $M_{10}$ no element outside $A_6$ has order 2. So $M_{10}$ is not a semidirect product of $A_6$ with a group of order 2.
:::

::: figure fig:gfit-almost-simple {fig=a15-gfit-almost-simple width=0.8}
The five groups between $A_6$ and its automorphism group. Each line means index 2. Under each of the three groups in the middle are the orders of its elements outside $A_6$.
:::

All five groups in the figure are almost simple with $F^* \cong A_6$. The group $\operatorname{Out}(A_6)$ is solvable, as Schreier's conjecture says. For the other alternating groups $A_n$ with $n \ge 5$ it has order 2. This follows from the second part of @lem:gfit-transpositions and a count of the elements of order 3. In @exr:gfit-aut-a5 you do the case $n = 5$.

::: check chk:gfit-almost-simple
1. Which of the groups $S_5$, $S_5 \times \mathbb{Z}/2$, $A_5 \wr \mathbb{Z}/2$ and $S_6$ are almost simple?
2. The group $\operatorname{Aut}(A_5)$ has order 120. Find the order of $\operatorname{Aut}(A_5 \times A_5)$.
3. The syntheme $12|34|56$ lies in two totals. One is @eq:gfit-total. Find the other one.
:::
