---
title: The alternating group
---

The alternating group $A_n$ has index 2 in $S_n$. This section finds generators for it and its conjugacy classes. Both are the tools for the proof of simplicity in the next section.

## Three-cycles generate

A 3-cycle is even, by @prop:alt-sign-hom. Products of two transpositions are 3-cycles or products of 3-cycles. If the two transpositions share a point,
$$ (a\ b)(a\ c) = (a\ c\ b) , $$
and if they are disjoint,
$$ (a\ b)(c\ d) = (a\ b\ c)(b\ c\ d) . $$
To check the second rule, follow the points from right to left: $a \mapsto a \mapsto b$, $b \mapsto c \mapsto a$, $c \mapsto d \mapsto d$ and $d \mapsto b \mapsto c$.

::: proposition prop:alt-three-cycles-generate (Three-cycles generate)
For $n \geq 3$, the 3-cycles generate $A_n$.
:::

::: proof
The 3-cycles lie in $A_n$. Conversely, let $\sigma \in A_n$. By @prop:alt-transpositions-generate and @prop:alt-sign-hom, $\sigma$ is a product of an even number of transpositions. Group them in pairs from the left. A pair with equal factors is $e$, a pair with one common point is a 3-cycle, and a pair of disjoint transpositions is a product of two 3-cycles, by the two rules above. So $\sigma$ is a product of 3-cycles.
:::

::: lean prop:alt-three-cycles-generate
:::

@exr:alt-three-cycles-proof shows that fewer 3-cycles suffice: the $n - 2$ cycles $(1\ 2\ k)$ for $k = 3, \dots, n$ generate $A_n$.

## Classes of the alternating group

Since $A_n$ is normal in $S_n$, a conjugate of an even permutation is even. So each class of $S_n$ lies in $A_n$ or outside it. But two even permutations that are conjugate in $S_n$ need not be conjugate in $A_n$, since all the permutations that conjugate one to the other can be odd. In $A_4$, the 3-cycles $(1\ 2\ 3)$ and $(1\ 3\ 2)$ are an example, as we now show.

::: proposition prop:alt-class-split (Classes that split)
Let $n \geq 2$ and $\sigma \in A_n$, and let $K$ be the class of $\sigma$ in $S_n$.

1. If the centralizer $C_{S_n}(\sigma)$ contains an odd permutation, then $K$ is one class of $A_n$.
2. If $C_{S_n}(\sigma) \subseteq A_n$, then $K$ is the union of two classes of $A_n$, each with $|K|/2$ elements.
:::

::: proof
Let $C = C_{S_n}(\sigma)$. The centralizer of $\sigma$ in $A_n$ is $C \cap A_n$, so by @prop:act-class-size the class of $\sigma$ in $A_n$ has $[A_n : C \cap A_n]$ elements.

1. If $C$ contains an odd permutation, the sign maps $C$ onto $\{1, -1\}$ with kernel $C \cap A_n$, so $|C \cap A_n| = |C|/2$. Then the class of $\sigma$ in $A_n$ has $(n!/2)/(|C|/2) = n!/|C| = |K|$ elements. It lies in $K$, so it is $K$.
2. If $C \subseteq A_n$, the class of $\sigma$ in $A_n$ has $(n!/2)/|C| = |K|/2$ elements. Let $t = (1\ 2)$. Every element of $S_n$ is $a$ or $at$ with $a \in A_n$, so every element of $K$ is $a\sigma a^{-1}$ or $a(t\sigma t^{-1})a^{-1}$. So $K$ is the union of the classes of $\sigma$ and of $t\sigma t^{-1}$ in $A_n$. Both have $|K|/2$ elements, since conjugation by $t$ is an automorphism of $A_n$ that takes one class onto the other. As the class of $\sigma$ is not all of $K$, the two classes are different.
:::

::: lean prop:alt-class-split
:::

The centralizer is easy to test with the cycle type. If $\sigma$ has a cycle of even length, this cycle commutes with $\sigma$ and is odd. If $\sigma$ has two cycles of the same odd length $k$, fixed points included, then the product of the $k$ transpositions that exchange them point by point commutes with $\sigma$, and it is odd. In both cases the class does not split. If the cycle lengths are odd and distinct, the formula of @prop:alt-class-size gives $|C_{S_n}(\sigma)| = \prod k$, the product of the lengths. The powers of the cycles of $\sigma$ give that many elements of the centralizer, all of them even. So the class splits exactly when the cycle lengths of $\sigma$ are odd and distinct.

::: example ex:alt-classes-a4 (The classes of $A_4$)
The even classes of $S_4$ have the types $1+1+1+1$, $2+2$ and $3+1$, with $1$, $3$ and $8$ elements. The type $2 + 2$ has cycles of even length, so its class stays whole. The type $3 + 1$ has distinct odd lengths, so its class splits into two classes of 4 elements:
$$ \{ (1\ 2\ 3), (1\ 4\ 2), (1\ 3\ 4), (2\ 4\ 3) \} \quad\text{and}\quad \{ (1\ 3\ 2), (1\ 2\ 4), (1\ 4\ 3), (2\ 3\ 4) \} . $$
So $A_4$ has the class equation $12 = 1 + 3 + 4 + 4$. In particular $(1\ 2\ 3)$ and $(1\ 3\ 2)$ are not conjugate in $A_4$. The union of the first two classes is the group $V = \{ e, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3) \}$, so $V$ is normal in $A_4$.
:::

::: example ex:alt-classes-a5 (The classes of $A_5$)
The even classes of $S_5$ have the types $1+1+1+1+1$, $2+2+1$, $3+1+1$ and $5$ (@fig:alt-classes-s5). The type $2 + 2 + 1$ has cycles of even length, and the type $3 + 1 + 1$ has two fixed points, so these classes stay whole, with 15 and 20 elements. The type $5$ has one odd length, so the 24 five-cycles split into two classes of 12. For example, $(1\ 2\ 3\ 4\ 5)$ and $(1\ 3\ 5\ 2\ 4) = (1\ 2\ 3\ 4\ 5)^2$ lie in different classes of $A_5$ (@exr:alt-inverse-conjugate). So $A_5$ has the class equation
$$ 60 = 1 + 15 + 20 + 12 + 12 . $$ {#eq:alt-a5-classes}
:::

::: check chk:alt-alternating
1. Write $(1\ 2)(3\ 4)(1\ 5)(2\ 3)$ as a product of 3-cycles.
2. Does the class of $(1\ 2\ 3)(4\ 5\ 6)$ in $S_6$ split in $A_6$?
3. Does the class of $(1\ 2\ 3\ 4\ 5\ 6\ 7)$ in $S_7$ split in $A_7$? How large are the parts?
:::
