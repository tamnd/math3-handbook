---
title: When two groups are the same
---

The integers modulo 4 under addition and the units modulo 5 under multiplication look different. One uses $+$, the other uses $\times$, and their elements are different numbers. Yet their tables have the same pattern. This section makes "the same pattern" precise, and gives tests that show when two groups are not the same.

## Renaming a table

List $\mathbb{Z}/4$ as $0, 1, 2, 3$ and $U(5)$ as $1, 2, 4, 3$. These are the powers $2^0, 2^1, 2^2, 2^3$ modulo 5. Now rename each $k$ in $\mathbb{Z}/4$ as $2^k \bmod 5$. The sum $1 + 2 = 3$ becomes the product $2 \cdot 4 = 8 = 3$, and the sum $3 + 3 = 2$ becomes $3 \cdot 3 = 9 = 4$. @fig:grp-same-tables checks all 16 entries: after the renaming the first table is the second.

::: figure fig:grp-same-tables {fig=a3-grp-same-tables width=0.75}
The table of $\mathbb{Z}/4$ under addition and the table of $U(5)$ under multiplication, with the elements of $U(5)$ listed as $1, 2, 4, 3$. A cell has the colour of the position of its entry in the list. The two tables have the same colours in the same cells.
:::

The renaming works because $2^{a+b} = 2^a 2^b$, and because $2^4 = 16 = 1$ modulo 5 makes the exponents count modulo 4. A renaming of this kind is the idea of the next definition.

::: definition def:grp-isomorphism (Isomorphism of groups)
Let $G$ and $H$ be groups. An **isomorphism** from $G$ to $H$ is a bijection $\varphi \colon G \to H$ with
$$ \varphi(ab) = \varphi(a)\,\varphi(b) \quad \text{for all } a, b \in G . $$ {#eq:grp-hom-rule}
If there is an isomorphism from $G$ to $H$, the groups are isomorphic, written $G \cong H$.
:::

::: lean def:grp-isomorphism
:::

The product $ab$ on the left is taken in $G$, and the product on the right in $H$. If a group is written with $+$, the rule reads with $+$ on that side: for $\varphi(k) = 2^k$ above, it reads $\varphi(a + b) = \varphi(a)\varphi(b)$. In terms of tables, $\varphi$ maps the entry in the row of $a$ and the column of $b$ to the entry in the row of $\varphi(a)$ and the column of $\varphi(b)$. So an isomorphism is a renaming of the elements that turns one [[cayley-table|Cayley table]] into the other.

Two more examples. The map $\mathbb{Z}/2 \to \{1, -1\}$ with $0 \mapsto 1$ and $1 \mapsto -1$ is an isomorphism to the group $\{1, -1\}$ under multiplication: $1 + 1 = 0$ goes to $(-1)(-1) = 1$. The exponential function $x \mapsto e^x$ is a bijection from $\mathbb{R}$ onto the positive reals, and $e^{a+b} = e^a e^b$. So the real numbers under addition and the positive reals under multiplication are isomorphic, and the logarithm is the inverse isomorphism. Tables of logarithms turned products into sums by this isomorphism for three centuries.

## What an isomorphism keeps

::: proposition prop:grp-isomorphism-basics (Identity, inverses and powers)
Let $\varphi \colon G \to H$ be an isomorphism. Then $\varphi(e_G) = e_H$, $\varphi(g^{-1}) = \varphi(g)^{-1}$ and $\varphi(g^n) = \varphi(g)^n$ for all $g$ in $G$ and all integers $n$. The inverse map $\varphi^{-1} \colon H \to G$ is an isomorphism.
:::

::: proof
From $e_G e_G = e_G$ we get $\varphi(e_G)\varphi(e_G) = \varphi(e_G)$, and cancellation (@prop:grp-cancellation) gives $\varphi(e_G) = e_H$. Next, $\varphi(g)\varphi(g^{-1}) = \varphi(g g^{-1}) = e_H$, so $\varphi(g^{-1})$ is the inverse of $\varphi(g)$. For $n \geq 0$ the power rule follows by induction from @eq:grp-hom-rule, and for $n < 0$ apply it to $g^{-1}$.

The inverse $\varphi^{-1}$ is a bijection (@thm:bijective-iff-inverse). Take $x$ and $y$ in $H$, and put $a = \varphi^{-1}(x)$ and $b = \varphi^{-1}(y)$. Then $\varphi(ab) = xy$, so $\varphi^{-1}(xy) = ab = \varphi^{-1}(x)\varphi^{-1}(y)$.
:::

::: lean prop:grp-isomorphism-basics
:::

Isomorphism behaves like equality. Each group is isomorphic to itself by the identity map. If $G \cong H$ then $H \cong G$ by the proposition. If $\varphi \colon G \to H$ and $\psi \colon H \to K$ are isomorphisms, then $\psi \circ \varphi$ is a bijection (@cor:fun-comp-bijective) and $\psi(\varphi(ab)) = \psi(\varphi(a))\,\psi(\varphi(b))$. So $\cong$ has the three properties of an [[equivalence-relation|equivalence relation]] on any set of groups.

::: proposition prop:grp-isomorphism-invariants (Invariants of isomorphism)
Let $G \cong H$. Then:

1. $|G| = |H|$;
2. $G$ is abelian exactly when $H$ is abelian;
3. for each $n \geq 1$, $G$ and $H$ have the same number of elements of order $n$.
:::

::: proof
An isomorphism $\varphi$ is a bijection, which gives the first claim. If $G$ is abelian, take $x = \varphi(a)$ and $y = \varphi(b)$ in $H$. Then $xy = \varphi(ab) = \varphi(ba) = yx$. The same argument with $\varphi^{-1}$ gives the converse. For the third claim, $g^k = e_G$ exactly when $\varphi(g)^k = \varphi(g^k) = e_H$, since $\varphi$ is one to one and maps $e_G$ to $e_H$. So $g$ and $\varphi(g)$ have the same order, and $\varphi$ maps the elements of order $n$ in $G$ onto those of order $n$ in $H$.
:::

::: lean prop:grp-isomorphism-invariants
:::

The invariants answer "are these groups different?" The groups $\mathbb{Z}/6$ and $S_3$ both have six elements, but $\mathbb{Z}/6$ is abelian and $S_3$ is not, so they are not isomorphic. The groups $\mathbb{Z}/4$ and $U(8)$ are both abelian of order 4. But $1$ has order 4 in $\mathbb{Z}/4$, and every element of $U(8)$ other than $1$ has order 2. So $U(8) \not\cong \mathbb{Z}/4$, and the Klein four-group is a second group of order 4.

::: pitfall pit:grp-invariants-not-enough
The three invariants can agree for groups that are not isomorphic. The smallest examples have order 16. So the invariants prove that two groups differ, but they do not prove that two groups are the same. For that you need an isomorphism.
:::

## Finding an isomorphism

To prove $G \cong H$, write down a bijection and check @eq:grp-hom-rule. For groups given by generators, the check is short. The next example shows this for the triangle.

::: example ex:grp-d3-s3 (The triangle group is $S_3$)
Send each symmetry of the triangle to the permutation of the places 1, 2, 3 that it makes. The turn $r$ goes to $(1\ 2\ 3)$, and the reflection $s$ in the axis through the place 1 goes to $(2\ 3)$. A symmetry is fixed by what it does to three corners that do not lie on a line (@lem:grp-three-points). So different symmetries give different permutations, and the map is one to one. Both groups have six elements, so it is a bijection. The product rule holds because composing the moves composes their effect on the places. Hence $D_3 \cong S_3$. For $n \geq 4$ the same map is one to one but not onto, since $2n < n!$.
:::

In the same way, @sec:grp-permutations gave a copy of $S_n$ inside $GL_n$: the map $\sigma \mapsto M_\sigma$ satisfies $M_\sigma M_\tau = M_{\sigma\tau}$, and it is an isomorphism from $S_n$ onto the group of permutation matrices.

How many groups of order 4 are there, up to isomorphism? @exr:grp-cayley-1854 shows that there are two, $\mathbb{Z}/4$ and the Klein four-group, and that there are two of order 6, $\mathbb{Z}/6$ and $S_3$. Arthur Cayley found both counts in 1854. Chapter 12 extends the list to all orders up to 15.

::: check chk:grp-isomorphic
1. Write down an isomorphism from $\mathbb{Z}/2$ to the group of the two symmetries $e$ and $s$ of an isosceles triangle that is not equilateral.
2. Are $\mathbb{Z}/6$ and $U(7)$ isomorphic? Find the order of $3$ in $U(7)$.
3. Is $\mathbb{Z}/8$ isomorphic to $D_4$? Is $D_4$ isomorphic to $U(15)$?
:::
