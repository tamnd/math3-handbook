---
title: Quotient groups
---

Write the table of $S_3$ with the rows and the columns sorted by the cosets of $A_3$, and colour each entry by its coset. The table falls into four blocks of one colour each (@fig:hom-coset-blocks). So the coset of a product depends only on the cosets of the factors, and the blocks multiply like the table of a group with two elements. Sort by the cosets of $\langle (1\ 2) \rangle$ instead, and the blocks hold mixed colours. The difference is normality.

::: figure fig:hom-coset-blocks {fig=a3-hom-coset-blocks width=0.95}
The table of $S_3$, each entry coloured by its coset. Left: sorted by the cosets of the normal subgroup $A_3$, the table falls into $3 \times 3$ blocks of one colour. Right: sorted by the left cosets of $\langle (1\ 2) \rangle$, which is not normal, several $2 \times 2$ blocks hold two or three colours.
:::

## Multiplying cosets

We want to multiply two cosets by the rule $(aN)(bN) = abN$. This is a rule on the quotient set $G/N$ of the equivalence relation of @prop:cos-cosets-partition. By @prop:well-defined-quotient-map it is a function exactly when it does not depend on the choice of the representatives $a$ and $b$.

::: proposition prop:hom-quotient-group (The quotient group)
Let $N$ be a subgroup of $G$, and let $G/N$ be the set of its left cosets.

1. The rule $(aN)(bN) = abN$ is well defined exactly when $N$ is normal.
2. If $N$ is normal, $G/N$ is a group under this rule, with identity $N = eN$ and with $(aN)^{-1} = a^{-1}N$. If $G$ is finite, $|G/N| = [G : N] = |G|/|N|$.
:::

::: proof
1. Let $N$ be normal, and let $a' = an$ and $b' = bm$ be other representatives, with $n$ and $m$ in $N$. Then
$$ a'b' = anbm = ab\,(b^{-1}nb)\,m . $$
The element $b^{-1}nb$ lies in $N$ by normality, so $a'b' \in abN$ and $a'b'N = abN$. Conversely, suppose that the rule is well defined. Take $g$ in $G$ and $n$ in $N$. The cosets $nN$ and $eN$ are equal, so $(nN)(g^{-1}N) = (eN)(g^{-1}N)$, that is, $ng^{-1}N = g^{-1}N$. Hence $g n g^{-1} \in N$, by part 3 of @prop:cos-cosets-partition, and $N$ is normal by @prop:hom-normal-test.
2. The axioms come from those of $G$: $(aN)\big((bN)(cN)\big) = a(bc)N = (ab)cN = \big((aN)(bN)\big)(cN)$, $(eN)(aN) = aN = (aN)(eN)$, and $(aN)(a^{-1}N) = eN = (a^{-1}N)(aN)$. The order is the number of cosets, and Lagrange's theorem (@thm:cos-lagrange) gives $|G|/|N|$.
:::

::: lean prop:hom-quotient-group
:::

::: definition def:hom-quotient-group (Quotient group)
Let $N$ be a normal subgroup of $G$. The group $G/N$ of @prop:hom-quotient-group is the **quotient group** of $G$ by $N$, read "$G$ modulo $N$". The map $\pi : G \to G/N$, $\pi(a) = aN$, is the quotient map.
:::

::: lean def:hom-quotient-group
:::

The quotient map is a homomorphism, since $\pi(ab) = abN = (aN)(bN)$. It is onto, and its kernel is the set of $a$ with $aN = N$, which is $N$. With @prop:hom-kernel-normal this gives a second description of normal subgroups: they are exactly the kernels of homomorphisms.

In a group written with $+$ the cosets are $a + N$, and the rule reads $(a + N) + (b + N) = (a + b) + N$. Every subgroup of an abelian group is normal, so every subgroup gives a quotient.

## Examples

::: example ex:hom-quotients (Quotient groups)
1. The quotient $\mathbb{Z}/n\mathbb{Z}$ of $\mathbb{Z}$ by $n\mathbb{Z}$ has the cosets $a + n\mathbb{Z}$, the residue classes of F1, with the sum $(a + n\mathbb{Z}) + (b + n\mathbb{Z}) = (a + b) + n\mathbb{Z}$ of @ex:rel-addition-mod-n. This is why we write $\mathbb{Z}/n$ for the integers modulo $n$.
2. The rotations $R = \langle r \rangle$ form a normal subgroup of $D_n$ with two cosets, the rotations and the reflections. In $D_n/R$ the coset of the reflections times itself is $R$: two reflections make a rotation. So $D_n/R$ is a group of order 2.
3. In $D_4$ the center $Z = \{e, r^2\}$ has the four cosets $Z$, $rZ$, $sZ$ and $rsZ$. Each squares to $Z$, since $r^2$, $s^2$ and $(rs)^2$ lie in $Z$. So $D_4/Z$ is a group of order 4 in which every element is its own inverse, the Klein four-group. @fig:hom-opening shows its table as the blocks of the table of $D_4$.
4. The quotient $\mathbb{R}/\mathbb{Z}$ has the cosets $x + \mathbb{Z}$, one for each $x$ in $[0, 1)$. The sum adds the two numbers and drops the integer part: $(0.7 + \mathbb{Z}) + (0.6 + \mathbb{Z}) = 0.3 + \mathbb{Z}$. @fig:hom-circle-quotient winds the line onto a circle of length 1 so that each coset becomes one point.
5. The quotient $\mathbb{Z}/12$ modulo $\{0, 4, 8\}$ has the four cosets of @fig:hom-fibres, and the coset of 1 generates it. So it is a cyclic group of order 4.
:::

::: figure fig:hom-circle-quotient {fig=a3-hom-circle-quotient width=0.7}
The real line wound onto a circle of length 1. The points $0.25$, $1.25$ and $2.25$ of one coset of $\mathbb{Z}$ go to one point of the circle, and so do the points $0.6$, $1.6$ and $2.6$ of another coset. The circle is $\mathbb{R}/\mathbb{Z}$.
:::

::: pitfall pit:hom-quotient-not-subgroup (A quotient is not a subgroup)
The elements of $G/N$ are subsets of $G$, not elements of $G$. So $G/N$ is not a subgroup of $G$. A quotient can also have properties that $G$ lacks. $S_3/A_3$ is abelian and $S_3$ is not. The quotient $\mathbb{Z}/n$ is finite and every element of it has finite order, while $\mathbb{Z}$ has no element of finite order other than $0$.
:::

## The table of a quotient

A program builds the table of $G/N$ from the table of $G$. It lists the cosets of $N$, numbers them, and multiplies first elements.

::: algorithm alg:hom-quotient-table (Table of a quotient)
Input: the table of a finite group $G$ and a normal subgroup $N$. Output: the cosets of $N$ and the table of $G/N$.

1. List the left cosets $C_0 = N, C_1, \dots, C_{m-1}$, and record the number $\mathrm{class}(x)$ of the coset of each element $x$.
2. For each pair $i$, $j$, let $a$ be the first element of $C_i$ and $b$ the first element of $C_j$.
3. | Set the entry $(i, j)$ of the table to $\mathrm{class}(ab)$.
:::

```go file=examples/A3/quotient/quotient.go region=quotient
q = make([][]int, len(cosets))
for i, c := range cosets {
    q[i] = make([]int, len(cosets))
    for j, d := range cosets {
        q[i][j] = class[t[c[0]][d[0]]] // (aN)(bN) = abN
    }
}
```

By @prop:hom-quotient-group the first elements give the same answer as any others, because $N$ is normal. The function `WellDefined` of the package checks this for every choice, and it agrees with the normality test on all subgroups of $S_3$, $D_4$, $A_4$ and $S_4$. On $D_4$ and its center the program returns the table of the Klein four-group, as in @fig:hom-opening.

::: check chk:hom-quotients
1. Write the table of $\mathbb{Z}/12$ modulo $\{0, 4, 8\}$.
2. What is the order of $0.75 + \mathbb{Z}$ in $\mathbb{R}/\mathbb{Z}$? Is there an element of infinite order?
3. In $Q_8/\{1, -1\}$, compute $(i\{1, -1\})(j\{1, -1\})$ and the square of each coset.
:::
