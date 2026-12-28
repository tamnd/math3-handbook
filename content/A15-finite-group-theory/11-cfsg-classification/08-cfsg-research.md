---
title: Open and solved problems
---

Some questions on finite groups are easy to state and were open for decades. For several of them the answer came with the classification, and we look at six subjects with small examples. *None of the theorems of this section is proved here.* The dates are correct on 28 December 2026.

## Commutators

Let $G$ be a nonabelian simple group. The commutators $xyx^{-1}y^{-1}$ generate $G' = G$. But is every element of $G$ one commutator? In 1951 Ore proved this for $A_n$ with $n \ge 5$ and conjectured it for the other groups [@ore1951].

::: theorem thm:cfsg-ore (Ore's conjecture) {lean="none: stated without proof, it needs the classification"}
By the classification, each element of a nonabelian finite simple group is a commutator.
:::

Liebeck, O'Brien, Shalev and Tiep finished the proof in 2010 [@liebeck2010]. The largest cases left were groups of matrices over small fields. The main tool is a formula of Frobenius: the number of pairs $(x, y)$ in $G \times G$ with $xyx^{-1}y^{-1} = g$ is
$$
|G| \sum_\chi \frac{\chi(g)}{\chi(1)} .
$$ {#eq:cfsg-commutators}
The sum runs over the irreducible characters of $G$. So one must show that this sum is not 0.

::: example ex:cfsg-commutators (The commutators in $A_5$)
The characters of $A_5$ have the degrees 1, 3, 3, 4 and 5. For an element of order 2 the values are $1, -1, -1, 0, 1$. The sum is $1 - \frac13 - \frac13 + 0 + \frac15 = \frac{8}{15}$, and there are 32 pairs. In the same way each element of order 3 comes from 63 pairs, each element of order 5 from 65 pairs, and the element 1 from 300 pairs. All pairs are counted: $300 + 15 \cdot 32 + 20 \cdot 63 + 24 \cdot 65 = 3600 = 60^2$.
:::

Thompson asked for more: does $G$ have a conjugacy class $C$ such that each element is a product of two elements of $C$? This would give Ore's conjecture at once. If $1 = ab$ with $a, b \in C$, then $C$ contains the inverse of $a$. So each element has the form $c\,yc^{-1}y^{-1}$ with $c \in C$. A preprint of August 2026 claims the last cases of this statement [@liao2026]. We found no review of it.

## Characters of odd degree

::: theorem thm:cfsg-mckay (McKay's conjecture) {lean="none: stated without proof, it needs the classification"}
Let $G$ be a finite group, $p$ a prime and $P$ a Sylow $p$-subgroup of $G$. Then, by the classification, $G$ and $N_G(P)$ have the same number of irreducible characters whose degree is not divisible by $p$.
:::

In 1972 McKay printed his observation for $p = 2$ and some simple groups [@mckay1972]. In 2007 Isaacs, Malle and Navarro reduced the statement to a property of the finite simple groups [@isaacsmallenavarro2007]. The property then had to be shown for each family and each prime. Cabanes and Späth finished the last case. Their paper was put on the arXiv in 2024 and appeared in 2026 [@cabanes2026].

::: example ex:cfsg-mckay (The group $A_5$ again)
Take $p = 2$. Four of the degrees 1, 3, 3, 4 and 5 are odd. Here $P = V_4$ and $N_G(P) = A_4$, whose irreducible characters have the degrees 1, 1, 1 and 3. All four are odd. For $p = 5$ the degrees not divisible by 5 are 1, 3, 3 and 4. The normalizer is the dihedral group $D_5$, with the degrees 1, 1, 2 and 2. Again there are four on both sides.
:::

For a second theorem recall from A8 (@def:modr-block) that a prime $p$ divides the irreducible characters of $G$ into *blocks*. To each block belongs a $p$-subgroup $D$ of $G$, up to conjugation, which is called a *defect group*. For the block of the trivial character it is a Sylow $p$-subgroup. Write $n_p$ for the largest power of $p$ that divides $n$.

::: theorem thm:cfsg-height-zero (Brauer's height zero conjecture) {lean="none: stated without proof, it needs the classification"}
Let $B$ be a block of a finite group $G$ for the prime $p$, with the defect group $D$. Then, by the classification, $D$ is abelian if and only if $\chi(1)_p = |G : D|_p$ for all irreducible characters $\chi$ in $B$.
:::

Kessar and Malle completed one direction in 2013 [@kessarmalle2013]. The other one was proved for $p = 2$ by Ruhstorfer [@ruhstorfer2025], and for odd $p$ by Malle, Navarro, Schaeffer Fry and Tiep [@malle2024]. In $A_5$ with $p = 2$ the characters of degree 1, 3, 3 and 5 form a block. Its defect group is the abelian group $V_4$, and all four degrees are odd. The character of degree 4 is a block for itself with $D = 1$, and $4 = 60_2$.

## Solutions of an equation

Let $n$ be a divisor of $|G|$. Frobenius proved in 1895 that the number of solutions of $x^n = 1$ in $G$ is a multiple of $n$. He also made a conjecture on the case that the number is exactly $n$ [@iiyoriyamaki1991].

::: theorem thm:cfsg-frobenius (Frobenius's conjecture) {lean="none: stated without proof, it needs the classification"}
Let $n$ divide the order of the finite group $G$. If $x^n = 1$ has exactly $n$ solutions in $G$, then, by the classification, the solutions form a subgroup.
:::

The set of solutions is invariant under conjugation, so the subgroup is normal. In $A_4$ the equation $x^4 = 1$ has the four solutions $V_4$. The equation $x^3 = 1$ has nine solutions, a multiple of 3, and they form no subgroup. In 1954 Zemlin showed that a smallest counterexample is a nonabelian simple group. After that each family had to be treated. Iiyori and Yamaki announced the end of this work in 1991 [@iiyoriyamaki1991].

## Isomorphism of graphs

Two graphs with $n$ vertices are given. Is there a bijection of the vertices that respects the edges? This is a problem on permutation groups in another dress. In 1980 Luks solved it for graphs of bounded degree by going down through blocks and primitive groups [@luks1980]. For all graphs he had a bound $\exp(c\sqrt{n\log n})$ in 1983, and it stood for three decades [@babai2016].

In December 2015 Babai posted a paper with an algorithm with the bound $\exp((\log n)^c)$ for a constant $c$ [@babai2016]. On 4 January 2017 he withdrew the bound, because Helfgott had found an error in the analysis. Five days later he announced a repaired step, and the bound was restored [@babai2017]. Helfgott wrote a complete account for the Bourbaki seminar [@helfgott2019]. In the first version the classification is used at two places. One is a list of the primitive groups of large order, and the other is Schreier's conjecture. Babai remarks that the first use can be avoided. A preprint of Pyber of May 2016 claims a weaker bound of the same kind without the classification [@pyber2016].

An algorithm that needs only a polynomial number of steps is not known to us, and neither is a proof that there is none.

## Few points that see everything

A *base* of a permutation group $G$ is a set of points such that only $1$ fixes all of them. In a stabilizer chain we fix the points of a base one after another. For $S_n$ a base needs $n - 1$ points. Cameron conjectured that most other primitive groups have bases of a few points.

::: theorem thm:cfsg-base (Base sizes) {lean="none: stated without proof, it needs the classification"}
Let $G$ be an almost simple primitive group with the socle $T$. Exclude the *standard* actions: those of $T = A_m$ on sets of letters or on partitions of the $m$ letters into equal parts, and those of classical groups on subspaces and a few close relatives. Then, by the classification, $G$ has a base of at most seven points. The number 7 is needed only for $M_{24}$ on 24 points.
:::

The proof is spread over four papers from 2007 to 2011 [@burness2007; @burness2009; @burness2010; @burnessguralnicksaxl2011]. The first of them has the exact list of the standard actions.

## What is open

The classification itself leaves questions. Is there a proof that a single person can read? Is there a reason why there are 26 exceptional groups, other than that the search has stopped? Nobody has an answer that we could state as a theorem. There is also work of the opposite kind: to find proofs of consequences that avoid the list, as in Flavell's case.

::: check chk:cfsg-research
1. How many pairs $(x, y)$ in $S_3$ have the commutator $1$? Use @eq:cfsg-commutators.
2. Test McKay's equality for $G = S_4$ and $p = 3$. The degrees of $S_4$ are 1, 1, 2, 3 and 3.
3. Which numbers $n$ have the property that $x^n = 1$ has exactly $n$ solutions in $S_3$, where $n$ divides 6?
:::
