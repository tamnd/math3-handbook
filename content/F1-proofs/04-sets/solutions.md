---
title: Solutions
---

## Check yourself

::: answer chk:sets-elements
1. $\{-2, -1, 0, 1, 2\}$, and $\{0, 1, 4\}$: the squares of the five numbers are $4, 1, 0, 1, 4$, and a set lists each of them once.
2. Two, one and two. The set $\{\{1, 2\}\}$ has one element, the set $\{1, 2\}$. The set $\{\varnothing, \{\varnothing\}\}$ has the two different elements $\varnothing$ and $\{\varnothing\}$.
3. No: the elements are $\{1\}$ and $2$, and the number 1 is neither of them. Yes: $\{1\}$ is an element.
:::

::: answer chk:sets-subsets
1. True, false, false, true, false. The set $\{2\}$ is not a subset of $\{1, \{2\}\}$, because $2$ is not an element of it. The interval $[0, 1]$ contains 0, and $0 \notin (0, 2)$.
2. Let $n = 4k$ with $k \in \mathbb{Z}$. Then $n = 2(2k)$ with $2k \in \mathbb{Z}$, so $n$ is even. The inclusion is proper: $2$ is even, but $4k = 2$ has no integer solution $k$.
3. $\varnothing$, $\{a\}$, $\{b\}$ and $\{a, b\}$.
:::

::: answer chk:sets-operations
1. $A \cup B = \{1, 2, 3, 4, 5, 6, 8, 10\}$, $A \cap B = \{2, 4\}$, $A \setminus B = \{1, 3, 5\}$, $B \setminus A = \{6, 8, 10\}$ and $A^{c} = \{6, 7, 8, 9, 10\}$.
2. $(0, 5) \cap [3, 8) = [3, 5)$ and $(0, 5) \setminus [3, 8) = (0, 3)$.
3. $A \setminus (B \cup C)$ is region 1. $(A \cup B) \cap C$ consists of the regions 5, 6 and 7.
:::

::: answer chk:sets-laws
1. $B \cap C$ consists of the regions 6 and 7, so the left side consists of the regions 1, 4, 5, 6, 7. $A \cup B$ consists of 1, 2, 4, 5, 6, 7 and $A \cup C$ of 1, 3, 4, 5, 6, 7. Their common regions are 1, 4, 5, 6, 7. The two sides agree.
2. For $x \in U$: $x \in A \setminus B \iff (x \in A \text{ and } x \notin B) \iff (x \in A \text{ and } x \in B^{c}) \iff x \in A \cap B^{c}$.
3. No. With $A = B = C = \{1\}$, the left side is $\{1\} \setminus \varnothing = \{1\}$, and the right side is $\varnothing \setminus \{1\} = \varnothing$.
:::

::: answer chk:sets-families
1. The union is $\mathbb{N}$, since each $n$ lies in $A_n$. $A_3 \cap A_4 = \{3, 4\} \cap \{4, 5\} = \{4\}$.
2. $\bigcup_{n=1}^{\infty} [0, n] = [0, \infty)$, since each $x \geq 0$ is at most some integer $n$. $\bigcap_{n=1}^{\infty} [0, \tfrac1n] = \{0\}$: the number 0 is in every interval, and each $x > 0$ leaves the interval once $\tfrac1n < x$.
3. The intervals $[0, \tfrac1n]$ are closed, so they all contain 0. The intervals $(0, \tfrac1n)$ leave out 0, and each positive number leaves them at some $n$.
:::

::: answer chk:sets-power-products
1. $\{a, b\}$, $\{a, c\}$ and $\{b, c\}$. $\mathcal{P}(\{1\})$ has 2 elements, so $\mathcal{P}(\mathcal{P}(\{1\}))$ has $2^2 = 4$.
2. $\{(0, 0), (0, 1), (1, 0), (1, 1)\}$. $\{0, 1\}^3$ has $2^3 = 8$ elements.
3. Yes: $1 \in \{1, 2\}$ and $\{2\} \in \mathcal{P}(\{2\})$.
:::

::: answer chk:sets-russell
1. Yes, the entry in row $s_2$ and column $s_2$ is 1. So $s_2$ does not have the property $x \notin x$, and $s_2$ is not in $R$: the entry of $R$ in row $s_2$ is 0.
2. $\varnothing \notin \varnothing$ and $\{\varnothing\} \notin \{\varnothing\}$, so the set is $\{\varnothing, \{\varnothing\}\} = A$. It is not an element of $A$: it has two elements, while $\varnothing$ has none and $\{\varnothing\}$ has one.
3. The rule speaks only of men, so it says nothing about the barber herself. She may shave herself or not, and no statement leads to its own negation.
:::

## Exercises

::: solution exr:sets-list-elements
1. $\{-2, -1, 0, 1, 2\}$.
2. $x^2 = 2x$ means $x(x - 2) = 0$, so the set is $\{0, 2\}$.
3. $\{1, 4, 7, 10\}$.
4. The divisors of 30 are 1, 2, 3, 5, 6, 10, 15, 30, and the odd ones form $\{1, 3, 5, 15\}$.
5. $x + 5 = 2$ gives $x = -3$, which is not in $\mathbb{N}$. The set is $\varnothing$.
:::

::: solution exr:sets-member-or-subset
1. True.
2. Both true: $\{1\}$ is an element of $A$, and its only element 1 is in $A$.
3. False: 2 is an element of the element $\{2, 3\}$, not of $A$.
4. False, since $2 \notin A$. (But $\{2, 3\} \in A$ is true.)
5. $\varnothing \in A$ is false. $\varnothing \subseteq A$ is true, as for every set.
6. True: the elements are $1$, $\{1\}$ and $\{2, 3\}$.
:::

::: solution exr:sets-operations-compute
Here $A = \{2, 4, 6, 8, 10, 12\}$, $B = \{1, 2, 3, 4, 6, 12\}$ and $C = \{8, 9, 10, 11, 12\}$. Then $A \cap B = \{2, 4, 6, 12\}$, $A \cup C = \{2, 4, 6, 8, 9, 10, 11, 12\}$, $B \setminus A = \{1, 3\}$, $C^{c} = \{1, 2, \dots, 7\}$, $(A \cup B)^{c} = \{5, 7, 9, 11\}$ and $A \cap B \cap C = \{12\}$.
:::

::: solution exr:sets-intervals
1. $(2, 4)$.
2. $[-1, 6]$.
3. $[-1, 2]$: the numbers from $-1$ up to 2 stay, and 2 stays because the interval $(2, 6]$ leaves it out.
4. $\{x \in \mathbb{R} \mid x \leq 0\} \cup (1, \infty)$, which we also write as $(-\infty, 0] \cup (1, \infty)$.
5. $x^2 > 4$ holds when $x > 2$ or $x < -2$, so the set is $(-\infty, -2) \cup (2, \infty)$.
:::

::: solution exr:sets-power-set-compute
1. $\varnothing$, $\{a\}$, $\{b\}$, $\{c\}$, $\{a, b\}$, $\{a, c\}$, $\{b, c\}$, $\{a, b, c\}$.
2. $\mathcal{P}(\varnothing) = \{\varnothing\}$ and $\mathcal{P}(\mathcal{P}(\varnothing)) = \mathcal{P}(\{\varnothing\}) = \{\varnothing, \{\varnothing\}\}$.
3. $2^5 = 32$. The set $\mathcal{P}(\{1, 2\})$ has 4 elements, so its power set has $2^4 = 16$ elements.
:::

::: solution exr:sets-product-compute
1. $A \times B = \{(1, x), (1, y), (1, z), (2, x), (2, y), (2, z)\}$ and
   $$ B \times A = \{(x, 1), (y, 1), (z, 1), (x, 2), (y, 2), (z, 2)\} . $$
2. $A \times A = \{(1, 1), (1, 2), (2, 1), (2, 2)\}$, and $\lvert A \times B \times A \rvert = 2 \cdot 3 \cdot 2 = 12$.
3. A pair in both sets has its first entry in $A$ and in $B$. Since $A \cap B = \varnothing$, there is no such pair, and the intersection is $\varnothing$.
:::

::: solution exr:sets-union-subset
Suppose $A \subseteq B$. By part 5 of @prop:sets-basic-laws, $B \subseteq A \cup B$. For the other inclusion let $x \in A \cup B$. Then $x \in A$ or $x \in B$. In the first case $x \in B$ since $A \subseteq B$, and in the second case $x \in B$ at once. So $A \cup B \subseteq B$, and $A \cup B = B$.

Conversely, suppose $A \cup B = B$, and let $x \in A$. Then $x \in A \cup B$, and $A \cup B = B$, so $x \in B$. Thus $A \subseteq B$.
:::

::: solution exr:sets-difference-laws
1. For each $x$: $x \in A \setminus (B \cup C)$ means $x \in A$ and not ($x \in B$ or $x \in C$). By De Morgan's law this is $x \in A$ and $x \notin B$ and $x \notin C$. This is the same as ($x \in A$ and $x \notin B$) and ($x \in A$ and $x \notin C$), that is, $x \in (A \setminus B) \cap (A \setminus C)$.
2. In the same way: $x \in A$ and not ($x \in B$ and $x \in C$) means $x \in A$ and ($x \notin B$ or $x \notin C$). By the distributive law this is ($x \in A$ and $x \notin B$) or ($x \in A$ and $x \notin C$), that is, $x \in (A \setminus B) \cup (A \setminus C)$.
3. $x \in A \setminus (A \setminus B)$ means $x \in A$ and not ($x \in A$ and $x \notin B$), that is, $x \in A$ and ($x \notin A$ or $x \in B$). If $x \in A$, the case $x \notin A$ is impossible, so this says $x \in A$ and $x \in B$, that is, $x \in A \cap B$.
:::

::: solution exr:sets-false-laws
1. $A = \varnothing$ and $B = \{1\}$: the left side is $\{1\}$, the right side $\varnothing$. In general $(A \setminus B) \cup B = A \cup B$.
2. $A = \{1\}$ and $B = C = \varnothing$: the left side is $\{1\}$, the right side $\varnothing$. The left side holds all of $A$; the right side only the part of $A$ inside $C$.
3. $A = B = C = \{1\}$: the left side is $\{1\}$, the right side $\varnothing$. The left side keeps the part of $A$ inside $B \cap C$, and the right side does not.
4. $A = \{1\}$, $B = \varnothing$, $C = \{1\}$: both unions are $\{1\}$, but $A \neq B$. The union cannot see the part of $A$ inside $C$.
:::

::: solution exr:sets-power-set-laws
1. Suppose $A \subseteq B$, and let $S \in \mathcal{P}(A)$. Then $S \subseteq A$ and $A \subseteq B$, so $S \subseteq B$ by @prop:sets-subset-basics, and $S \in \mathcal{P}(B)$. Conversely, suppose $\mathcal{P}(A) \subseteq \mathcal{P}(B)$. Since $A \in \mathcal{P}(A)$, also $A \in \mathcal{P}(B)$, that is, $A \subseteq B$.
2. Let $S \in \mathcal{P}(A \cap B)$. Since $A \cap B \subseteq A$ and $A \cap B \subseteq B$, we get $S \subseteq A$ and $S \subseteq B$, so $S \in \mathcal{P}(A) \cap \mathcal{P}(B)$. Conversely, let $S \subseteq A$ and $S \subseteq B$. Each $x \in S$ is then in $A$ and in $B$, so $S \subseteq A \cap B$.
3. If $S \subseteq A$, then $S \subseteq A \cup B$, and the same holds for $S \subseteq B$. For $A = \{1\}$ and $B = \{2\}$, the set $\{1, 2\}$ is in $\mathcal{P}(A \cup B)$ but not in $\mathcal{P}(A) \cup \mathcal{P}(B)$.
:::

::: solution exr:sets-product-laws
The elements of each side are ordered pairs. For a pair $(x, y)$:
$$ \begin{aligned} (x, y) \in A \times (B \cup C) &\iff x \in A \text{ and } (y \in B \text{ or } y \in C) \\ &\iff (x \in A \text{ and } y \in B) \text{ or } (x \in A \text{ and } y \in C), \end{aligned} $$
and the last statement says $(x, y) \in (A \times B) \cup (A \times C)$. The middle step is the distributive law of "and" over "or". The second law has the same proof with "and" in place of "or". In a grid, $A \times (B \cup C)$ is the set of the rows of the elements of $B \cup C$, and it is the union of the rows of $B$ and the rows of $C$.
:::

::: solution exr:sets-lean-laws
1. After `ext x` the goal is `x ∈ A ∩ (B ∪ C) ↔ x ∈ A ∩ B ∪ A ∩ C`. The tactic `simp only [Set.mem_inter_iff, Set.mem_union]` turns each membership into the statements `x ∈ A`, `x ∈ B` and `x ∈ C` joined by `∧` and `∨`. The goal is then a law of logic, and the tactic `tauto` proves it. Mathlib has the law as `Set.inter_union_distrib_left`.
2. After `ext x`, the tactic `simp only [Set.mem_compl_iff, Set.mem_union, Set.mem_inter_iff]` gives the goal `¬(x ∈ A ∨ x ∈ B) ↔ x ∉ A ∧ x ∉ B`, which is De Morgan's law for statements, and `tauto` proves it. Mathlib has the law as `Set.compl_union`.
:::

::: hint exr:sets-symmetric-difference
1. $\{1, 2, 5\}$. For part 2, an element is in exactly one of two sets when it is in the union but not in the intersection. For part 3, show that both sides are the set of the elements that lie in an odd number of the sets $A$, $B$, $C$, that is, in exactly one or in all three. In @fig:venn-three both sides consist of the regions 1, 2, 3 and 7. For part 4, try $X = A \mathbin{\triangle} B$, and use parts 2 and 3 to show that each solution equals it.
:::

::: hint exr:sets-interval-families
1. $(0, 2)$. Each $x$ with $0 < x < 2$ satisfies $\tfrac1n \leq x \leq 2 - \tfrac1n$ for large $n$, by the Archimedean property; 0 and 2 are in no interval.
2. $\{0\}$, as in @ex:sets-intersection-intervals.
3. $\varnothing$: each real number $x$ fails to lie in $[n, \infty)$ for an integer $n > x$.
4. $\mathbb{R}$ and $\{1\}$.
:::

::: hint exr:sets-kuratowski
If $a = b$, the set $\{\{a\}, \{a, b\}\}$ is $\{\{a\}\}$, with one element. So the two sets have the same number of elements, and $a = b$ exactly when $c = d$. In the case $a \neq b$, the one-element set $\{a\}$ must equal the one-element set $\{c\}$, and then $\{a, b\} = \{c, d\}$ gives $b = d$. For the simpler choice try $a = \{1\}$, $b = 2$, $c = \{2\}$ and $d = 1$.
:::

::: hint exr:sets-count-union
1. The three sets are disjoint, $\lvert A \rvert = \lvert A \setminus B \rvert + \lvert A \cap B \rvert$, and the same for $B$.
2. $\lvert A \cup B \cup C \rvert = \lvert A \rvert + \lvert B \rvert + \lvert C \rvert - \lvert A \cap B \rvert - \lvert A \cap C \rvert - \lvert B \cap C \rvert + \lvert A \cap B \cap C \rvert$. Check how often each of the regions 1 to 7 is counted on the right side.
3. $500 + 333 + 200 - 166 - 100 - 66 + 33 = 734$.
:::

::: hint exr:sets-power-set-induction
The subsets that do not contain $a$ are the subsets of $A \setminus \{a\}$. The subsets $S$ that contain $a$ match the subsets $S \setminus \{a\}$ of $A \setminus \{a\}$, and adding $a$ back undoes this. So $\mathcal{P}(A)$ is the union of two disjoint groups of $\lvert \mathcal{P}(A \setminus \{a\}) \rvert$ subsets each. The Mathlib lemma says that the number of elements of `s.powerset` is `2 ^ s.card`.
:::

::: hint exr:sets-no-universal-set
1. If $R_A \in A$, then for $x = R_A$ the definition gives $R_A \in R_A$ if and only if $R_A \notin R_A$, as in @thm:russell.
2. If a set $V$ contained every set, then $R_V$ would be a set, and part 1 gives $R_V \notin V$.
3. Part 1 gives the set $R_A$. For $A = \{\varnothing\}$, $R_A = \{\varnothing\}$, and $\{\varnothing\} \notin \{\varnothing\}$.
4. If $W$ were the set of all sets $\{x\}$, then the union of the elements of $W$ would contain every set $x$, against part 2.
:::
