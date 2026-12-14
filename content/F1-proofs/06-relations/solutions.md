---
title: Solutions
---

## Check yourself

::: answer chk:rel-pairs
1. $R = \{(1, 2), (1, 3), (2, 3)\}$. The product $A \times A$ has 9 pairs, and 3 of them lie in $R$.
2. $A \times A$ has 4 pairs, and a relation is any subset of it, so there are $2^4 = 16$ relations.
3. $R^{-1} = \{(2, 1), (2, 2), (1, 3)\}$. $R$ is the graph of a function, since each of 1, 2, 3 is the first entry of exactly one pair. $R^{-1}$ is not: 2 is the first entry of two pairs, and 3 of none.
:::

::: answer chk:rel-properties
1. It is reflexive, symmetric and transitive, but not antisymmetric, since $(1, 2)$ and $(2, 1)$ are both in it. Its classes are $\{1, 2\}$ and $\{3\}$.
2. Reflexive: $a + a = 2a$ is even. Symmetric: $b + a = a + b$. Transitive: if $a + b$ and $b + c$ are even, then $a + c = (a + b) + (b + c) - 2b$ is even.
3. It is not reflexive, since $A$ has an element $a$ and $(a, a)$ is missing. It is symmetric and transitive, since the premises of the implications are never true.
:::

::: answer chk:rel-equivalence
1. $\{0\}$, $\{-1, 1\}$ and $\{-2, 2\}$.
2. $17 - 5 = 12$, $-3 - 5 = -8$, $29 - 5 = 24$ and $100 - 5 = 95$. So 17 and 29 lie in $[5]$, and $-3$ and 100 do not.
3. Two classes: the even integers $[0]$ and the odd integers $[1]$.
:::

::: answer chk:rel-partitions
1. The first is a partition. The second is not, since the blocks $\{1, 4\}$ and $\{3, 4, 5\}$ share 4.
2. $\{(a, a), (b, b), (b, c), (c, b), (c, c)\}$.
3. The partition into the even and the odd integers.
:::

::: answer chk:rel-quotients
1. $[5] + [9] = [14] = [2]$ and $[5] \cdot [9] = [45] = [9]$, since $45 = 3 \cdot 12 + 9$.
2. The first is well defined: if $a - a' = 6k$, then $2a - 2a' = 6 \cdot 2k$. The second is not: $[0] = [6]$ in $\mathbb{Z}_6$, but $[0] \neq [6] = [2]$ in $\mathbb{Z}_4$.
3. $(0, 5)$, since $2 + 5 = 7 + 0$. The class is the integer $-5$.
:::

::: answer chk:rel-orders
1. Yes. It is reflexive by "$a = b$". It is antisymmetric, since $a < b - 1$ and $b < a - 1$ cannot both hold. It is transitive: if $a < b - 1$ and $b < c - 1$, then $a < c - 2 < c - 1$, and the cases with equality are immediate. It is not total, since 1 and 2 are not comparable.
2. The divisors are $1, 2, 3, 6, 9, 18$. At the bottom 1; above it 2 and 3; above 3 the number 9 and above 2 and 3 the number 6; at the top 18, joined to 6 and 9. The lines are $(1, 2)$, $(1, 3)$, $(2, 6)$, $(3, 6)$, $(3, 9)$, $(6, 18)$ and $(9, 18)$.
3. $\varnothing$, $\{1\}$, $\{1, 2\}$, $\{1, 3\}$ and $\{1, 2, 3\}$.
:::

::: answer chk:rel-bounds
1. The upper bounds are the numbers $u \geq 1$, and the least upper bound is 1. The set has no greatest element, since $1 - \frac{1}{n} < 1 - \frac{1}{n + 1}$ for each $n$.
2. The least upper bound is 6 and the greatest lower bound is 1.
3. $[0, 1]$ has the least upper bound 1, which lies in the set. $[0, 1)$ has the least upper bound 1, which does not.
:::

## Exercises

::: solution exr:rel-test-properties
1. Reflexive, since $a \leq a + 1$. Not symmetric: $0 \leq 5 + 1$, but not $5 \leq 0 + 1$. Not antisymmetric: $0 \leq 1 + 1$ and $1 \leq 0 + 1$, but $0 \neq 1$. Not transitive: $2 \leq 1 + 1$ and $1 \leq 0 + 1$, but not $2 \leq 0 + 1$.
2. Not reflexive, since $0 \cdot 0 = 0$. Symmetric. Not antisymmetric: $1 \cdot 2 > 0$ and $2 \cdot 1 > 0$. Transitive: $xy > 0$ means that $x$ and $y$ are nonzero with the same sign, so $xy > 0$ and $yz > 0$ give the same sign for $x$, $y$ and $z$, and $xz > 0$.
3. Reflexive, since $x^2 \geq 0$. Symmetric. Not antisymmetric, as in part 2. Not transitive: $1 \cdot 0 \geq 0$ and $0 \cdot (-1) \geq 0$, but $1 \cdot (-1) < 0$.
4. This is congruence modulo 5: reflexive, symmetric and transitive by @ex:rel-congruence. Not antisymmetric: $0$ and $5$ are related both ways.
5. Reflexive, not symmetric (since $(3, 1)$ is missing), antisymmetric and transitive. The only path of two arrows between different elements is $1 \to 3 \to 4$, and $(1, 4)$ is present. So $R$ is a partial order: the chain $1, 3, 4$ and the element 2 apart. It is not total, since 2 is not comparable with 1.
6. Reflexive, symmetric and transitive, since each person has exactly one street. Not antisymmetric when two people share a street.
:::

::: solution exr:rel-tables-graphs
1. The table has ones in the places $(1, 2)$, $(2, 2)$, $(2, 3)$, $(3, 4)$ and $(4, 1)$, and zeros elsewhere. The graph is the cycle $1 \to 2 \to 3 \to 4 \to 1$ with a loop at 2.
2. $R^{-1} = \{(2, 1), (3, 2), (4, 3), (1, 4), (2, 2)\}$, the same cycle run backwards, with the loop at 2.
3. For reflexive add $(1, 1)$, $(3, 3)$ and $(4, 4)$. For symmetric add $(2, 1)$, $(3, 2)$, $(4, 3)$ and $(1, 4)$.
4. No: 2 is the first entry of two pairs. Neither is $R^{-1}$: 2 is the first entry of $(2, 1)$ and $(2, 2)$.
:::

::: solution exr:rel-classes-compute
1. $[0] = \{\dots, -5, 0, 5, 10, \dots\}$, $[1] = \{\dots, -4, 1, 6, 11, \dots\}$, and in the same way $[2]$, $[3]$ and $[4]$.
2. $[0] = \mathbb{Z}$, $[\frac12] = \{n + \frac12 : n \in \mathbb{Z}\}$ and $[\pi] = \{n + \pi : n \in \mathbb{Z}\}$. The representative in $[0, 1)$ of $[x]$ is $x - \lfloor x \rfloor$, so $0$, $\frac12$ and $\pi - 3$.
3. The classes are the circles centred at the origin, and the set $\{(0, 0)\}$ that holds only the origin.
4. $(0, 2)$, $(1, 3)$, $(2, 4)$ and $(3, 5)$.
:::

::: solution exr:rel-hasse-draw
1. The divisors are $1, 2, 3, 5, 6, 10, 15, 30$. The diagram is a cube: 1 at the bottom, then 2, 3, 5, then 6, 10, 15, then 30. It has the shape of @fig:hasse-subsets, because a divisor of $30 = 2 \cdot 3 \cdot 5$ is the product of a subset of $\{2, 3, 5\}$, and $d \mid d'$ exactly when the subset of $d$ is contained in the subset of $d'$.
2. The covers are $(1, 2)$, $(1, 3)$, $(1, 5)$, $(1, 7)$, $(2, 4)$, $(2, 6)$, $(3, 6)$ and $(4, 8)$. The maximal elements are 5, 6, 7 and 8, and the only minimal element is 1, which is the least element. There is no greatest element.
3. A vertical chain $1, 2, 3, 4$.
:::

::: solution exr:rel-bounds-compute
1. Upper bounds $u \geq 1$, lower bounds $\ell \leq 0$; $\sup = 1$ is the greatest element; $\inf = 0$, and there is no least element.
2. Upper bounds $u \geq 1$, lower bounds $\ell \leq 0$; $\sup = 1$, the greatest element; $\inf = 0$, and there is no least element, since $\frac{1}{n + 1} < \frac{1}{n}$.
3. The set is $(-2, 2)$: $\sup = 2$ and $\inf = -2$, and there is no greatest and no least element.
4. The set is $\{-1, 1\}$: $\sup = 1$ and $\inf = -1$, which are its greatest and least elements.
5. $\mathbb{Z}$ has no upper and no lower bounds, so no supremum and no infimum.
:::

::: solution exr:rel-five-equivalences
1. Each relation contains the three pairs $(a, a)$. The partition $\{\{1\}, \{2\}, \{3\}\}$ gives only these. The partition $\{\{1, 2\}, \{3\}\}$ adds $(1, 2), (2, 1)$; $\{\{1, 3\}, \{2\}\}$ adds $(1, 3), (3, 1)$; $\{\{2, 3\}, \{1\}\}$ adds $(2, 3), (3, 2)$; and $\{\{1, 2, 3\}\}$ gives all 9 pairs.
2. Sizes $4$: one partition. $3 + 1$: four, one for each choice of the single element. $2 + 2$: three, since the block of 1 has one of three partners and the rest forms the other block. $2 + 1 + 1$: six, one for each pair. $1 + 1 + 1 + 1$: one. In total $1 + 4 + 3 + 6 + 1 = 15$.
3. A reflexive relation contains the 3 pairs $(a, a)$ and any subset of the other 6 pairs: $2^6 = 64$ relations. For reflexive and symmetric, the other pairs come in 3 mirror pairs, and you choose each mirror pair or not: $2^3 = 8$ relations.
:::

::: solution exr:rel-congruence-classes
1. Write $a = qn + r$ and $b = q'n + r'$ with $0 \leq r, r' < n$. Then $a - b = (q - q')n + (r - r')$. If $r = r'$, then $n \mid a - b$. Conversely, if $n \mid a - b$, then $n \mid r - r'$. But $-n < r - r' < n$, and the only multiple of $n$ in this range is 0, so $r = r'$.
2. The rows for $[0], [1], [2], [3]$ are $[0], [0], [0], [0]$; then $[0], [1], [2], [3]$; then $[0], [2], [0], [2]$; then $[0], [3], [2], [1]$.
3. By the table, $[a]^2$ is $[0]$ or $[1]$ for each of the four classes, so $a^2 \equiv 0$ or $1 \pmod{4}$. A sum of two squares is then congruent to $0$, $1$ or $2$ modulo 4, never to 3.
:::

::: solution exr:rel-kernel-equivalence
1. Equality in $B$ is reflexive, symmetric and transitive, so the same holds for $f(a) = f(a')$.
2. $x \in [a]$ means $f(x) = f(a)$, that is, $f(x) \in \{f(a)\}$, that is, $x \in f^{-1}(\{f(a)\})$.
3. The hypothesis of @prop:well-defined-quotient-map is the definition of $\sim$, so $\bar f$ is a function. If $\bar f([a]) = \bar f([a'])$, then $f(a) = f(a')$, so $a \sim a'$ and $[a] = [a']$.
4. The range of $\bar f$ is the set of the values $f(a)$, which is $f(A)$. So $\bar f$, with codomain $f(A)$, is injective and surjective.
:::

::: solution exr:rel-intersection-union
1. Each property holds for $R$ and for $S$, so it holds for $R \cap S$. For example, if $(a, b)$ and $(b, c)$ lie in $R \cap S$, then $(a, c)$ lies in $R$ and in $S$. The class of $a$ under $R \cap S$ is the intersection of its class under $R$ and its class under $S$.
2. Let $R$ have the classes $\{1, 2\}, \{3\}$ and $S$ the classes $\{1\}, \{2, 3\}$. Then $(1, 2)$ and $(2, 3)$ lie in $R \cup S$, but $(1, 3)$ does not. Transitivity fails, while reflexivity and symmetry always hold for the union.
3. Yes. Reflexivity and transitivity carry over as in part 1, and antisymmetry carries over because $R \cap S \subseteq R$.
:::

::: solution exr:rel-well-defined
1. Well defined: if $6 \mid a - a'$, then $3 \mid a - a'$.
2. Not well defined: $[0] = [3]$ in $\mathbb{Z}_3$, but $[0] \neq [3]$ in $\mathbb{Z}_6$.
3. Well defined: if $a - a' = 6k$, then $3a - 3a' = 6 \cdot 3k$.
4. Well defined, by the rules of @ex:rel-addition-mod-n: $a^3 + 2a$ is built from $a$ by sums and products.
5. Not well defined: $[0] = [4]$ in $\mathbb{Z}_4$, but $2^0 = 1$ and $2^4 = 16$, and $[1] \neq [16] = [0]$.
:::

::: solution exr:rel-lean-equivalence
The missing line is `exact hab.trans hbc`. Here `hab : a % 3 = b % 3` and `hbc : b % 3 = c % 3`, and `hab.trans hbc` chains them to `a % 3 = c % 3`. For the remainder on division by 7, change `3` to `7` in the first line; the rest of the proof stays the same, since it never uses the number.
:::

## Hints

::: hint exr:rel-rationals-quotient
1. Reflexive and symmetric are immediate. For transitivity let $ad = bc$ and $cf = de$. Then $adf = bcf = bde$, so $d(af - be) = 0$, and $d \neq 0$ gives $af = be$.
2. $bd \neq 0$ since $b \neq 0$ and $d \neq 0$. Change one pair: let $ab' = a'b$. Show $(ad + bc)b'd = (a'd + b'c)bd$ by multiplying out.
3. If $ab' = a'b$, then $(ac)(b'd) = (a'c)(bd)$.
4. $(1, 2) \sim (2, 4)$, but the values are 1 and 2.
:::

::: hint exr:rel-maximal-finite
1. Each step goes to a strictly larger element. By transitivity and antisymmetry no element appears twice in the walk, so the walk stops after at most $\lvert S \rvert$ steps, at a maximal element.
2. Let $m$ be the only maximal element and $x \in A$. Walk up from $x$ as in part 1. The walk ends at a maximal element, which is $m$, so $x \preceq m$ by transitivity.
3. Each $n \in \mathbb{N}$ has $n < n + 1$, so it is not maximal. Nothing lies above $m$, so $m$ is maximal. The element $m$ is not greatest, since $0 \not\preceq m$.
:::

::: hint exr:rel-int-pairs-multiplication
1. $(a - b)(c - d) = (ac + bd) - (ad + bc)$, so $(e, f) = (ac + bd, ad + bc)$.
2. Let $(a, b) \sim (a', b')$, so $a + b' = b + a'$. Multiply this equation by $c$ and by $d$, and add the results in two ways, to get $(ac + bd) + (a'd + b'c) = (ad + bc) + (a'c + b'd)$. Then change the second pair in the same way.
3. $(e, f) = (0 \cdot 0 + 1 \cdot 1, 0 \cdot 1 + 1 \cdot 0) = (1, 0)$.
:::

::: hint exr:rel-lub-lcm
1. Let $m$ be the least common multiple. It is an upper bound of $\{a, b\}$. Each upper bound is a common multiple, hence a multiple of $m$, so $m$ divides it.
2. An upper bound would be a positive integer divisible by every positive integer, in particular by itself plus one. No such number exists, so there is no least upper bound.
3. A finite nonempty set of positive integers has the least common multiple as its least upper bound. A set that contains 0, and an infinite set, have 0 as their only upper bound. The empty set has the least upper bound 1.
:::

::: hint exr:rel-lean-dvd-trans
Write `obtain ⟨l, hl⟩ := h2`, so `hl : c = b * l`. The factor of the goal is `k * l`: `exact ⟨k * l, by rw [hl, hk, Nat.mul_assoc]⟩`. The rewrites turn the goal `c = a * (k * l)` into `a * k * l = a * (k * l)`, which is `Nat.mul_assoc`. The one-line proof is `dvd_trans h1 h2`.
:::

::: hint exr:rel-szpilrajn
1. By @exr:rel-maximal-finite, with the order turned round, each nonempty finite set has a minimal element, so the list $a_1, \dots, a_n$ exists. If $a_i \preceq a_j$ with $i > j$, then $a_i$ lies in $A \setminus \{a_1, \dots, a_{j - 1}\}$ and $a_i \prec a_j$, so $a_j$ was not minimal there. Hence $a_i \preceq a_j$ implies $i \leq j$.
2. Each order starts with 1 and ends with 12. In between, 2 comes before 4 and 6, and 3 comes before 6. There are five orders: $2, 3, 4, 6$; $2, 3, 6, 4$; $2, 4, 3, 6$; $3, 2, 4, 6$; $3, 2, 6, 4$.
3. Let $S$ come before $T$ when $S \neq T$ and the largest element of $(S \setminus T) \cup (T \setminus S)$ lies in $T$. This compares the binary numbers $\sum_{i \in S} 2^i$ and $\sum_{i \in T} 2^i$. If $S \subsetneq T$, then all the elements of the difference lie in $T$. The full theorem of Szpilrajn needs the axiom of choice, in the form of Zorn's lemma.
:::
