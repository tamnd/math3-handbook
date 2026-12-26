---
title: Upper bounds and least upper bounds
---

Which number is the largest element of the interval $[0, 1)$? There is none: for each $x < 1$ the number $\frac{x + 1}{2}$ is larger and still less than 1. But the number 1 is the best bound from above, although it does not lie in the set. This section gives names to these ideas in any partial order. The volume on calculus starts from them: it describes the real numbers by the property that each nonempty set that is bounded above has a least upper bound. In this section $(A, \preceq)$ is a partially ordered set.

## Greatest and maximal elements

::: definition def:maximal-element (Greatest and maximal elements)
Let $S \subseteq A$.

1. An element $g \in S$ is the **greatest element** of $S$ if $x \preceq g$ for each $x \in S$.
2. An element $m \in S$ is a **maximal element** of $S$ if no $x \in S$ satisfies $m \prec x$.

The least element and the minimal elements are defined in the same way with the order turned round.
:::

::: lean def:maximal-element
:::

The two ideas sound alike, but they differ. A greatest element is above everything in $S$. A maximal element has nothing above it, but there may be elements that are not comparable with it.

::: example ex:rel-maximal-not-greatest (Maximal but not greatest)
Let $S = \{2, 3, 4, 6\}$, ordered by divisibility. Nothing in $S$ is a multiple of 4 or of 6 except 4 and 6 themselves, so 4 and 6 are maximal elements. Neither is the greatest element, since 4 does not divide 6 and 6 does not divide 4. So $S$ has two maximal elements and no greatest element. Its minimal elements are 2 and 3. Add 12: in $\{2, 3, 4, 6, 12\}$ the number 12 is the greatest element and the only maximal element.
:::

::: proposition prop:rel-greatest-unique (Facts on greatest elements)
Let $S \subseteq A$.

1. $S$ has at most one greatest element.
2. A greatest element of $S$ is a maximal element of $S$, and it is the only maximal element.
3. If $\preceq$ is a total order, then a maximal element of $S$ is the greatest element of $S$.
:::

::: proof
1. Let $g$ and $g'$ be greatest elements. Then $g \preceq g'$, since $g'$ is greatest, and $g' \preceq g$, since $g$ is greatest. By antisymmetry $g = g'$.

2. Let $g$ be the greatest element and let $m$ be a maximal element of $S$. Then $m \preceq g$. Since $m$ is maximal, $m \prec g$ is impossible, so $m = g$. And $g$ is itself maximal: if $g \prec x$ with $x \in S$, then $x \preceq g$ too, so $x = g$ by antisymmetry, which contradicts $g \neq x$.

3. Let $m$ be maximal and $x \in S$. The order is total, so $x \preceq m$ or $m \preceq x$. In the second case $m = x$, since $m \prec x$ is impossible. In both cases $x \preceq m$.
:::

::: lean prop:rel-greatest-unique
:::

## Upper bounds

::: definition def:upper-bound (Upper and lower bounds)
Let $S \subseteq A$. An element $u \in A$ is an **upper bound** of $S$ if $s \preceq u$ for each $s \in S$. An element $\ell \in A$ is a **lower bound** of $S$ if $\ell \preceq s$ for each $s \in S$. The set $S$ is bounded above if it has an upper bound, and bounded below if it has a lower bound.
:::

::: lean def:upper-bound
:::

An upper bound need not lie in $S$. The greatest element of $S$, when it exists, is an upper bound that lies in $S$.

::: example ex:rel-upper-bounds-reals (Upper bounds in the real numbers)
In $(\mathbb{R}, \leq)$:

1. The upper bounds of $S = [0, 1)$ are the numbers $u \geq 1$. Each $u \geq 1$ is an upper bound, since $s < 1 \leq u$ for $s \in S$. A number $u < 1$ is not: if $u < 0$ then $0 \in S$ is larger, and if $0 \leq u < 1$ then $\frac{u + 1}{2} \in S$ is larger than $u$.
2. The set $\mathbb{N}$ has no upper bound in $\mathbb{R}$. Its lower bounds are the numbers $\ell \leq 0$.
3. Each real number is an upper bound of the empty set, since there is no $s \in \varnothing$ to check.
:::

## The least upper bound

The set $[0, 1)$ has many upper bounds, and among them there is a least one, the number 1. @fig:upper-bounds shows the picture.

::: figure fig:upper-bounds {fig=f1-upper-bounds width=0.55}
The set $S = [0, 1)$ on the real line. Its upper bounds form the coloured ray from 1 to the right. The least of them is 1, which is not in $S$.
:::

::: definition def:least-upper-bound (Least upper bound)
Let $S \subseteq A$. An element $b \in A$ is a **least upper bound** of $S$ if

1. $b$ is an upper bound of $S$, and
2. $b \preceq u$ for each upper bound $u$ of $S$.

In other words, $b$ is the least element of the set of the upper bounds of $S$. A **greatest lower bound** is defined in the same way: a lower bound that is above each lower bound.
:::

::: lean def:least-upper-bound
:::

The least upper bound is also called the supremum, and it is written $\sup S$. The greatest lower bound is called the infimum, written $\inf S$. The notation with "the" and with a symbol is justified by the next proposition.

::: proposition prop:lub-unique (The least upper bound is unique)
A set $S \subseteq A$ has at most one least upper bound.
:::

::: proof
Let $b$ and $b'$ be least upper bounds of $S$. Then $b'$ is an upper bound and $b$ is least, so $b \preceq b'$. In the same way $b' \preceq b$. By antisymmetry $b = b'$.
:::

::: lean prop:lub-unique
:::

The proof is the proof of part 1 of @prop:rel-greatest-unique, applied to the set of the upper bounds. If $S$ has a greatest element $g$, then $g$ is the least upper bound of $S$: it is an upper bound, and each upper bound $u$ satisfies $g \preceq u$, since $g \in S$.

::: example ex:rel-lub-examples (Least upper bounds in three orders)
1. In $(\mathbb{R}, \leq)$, $\sup [0, 1) = 1$, by @ex:rel-upper-bounds-reals. The set $\mathbb{N}$ has no least upper bound, since it has no upper bound at all.
2. In $(\mathcal{P}(X), \subseteq)$, the least upper bound of two sets $S$ and $T$ is $S \cup T$. It contains both sets, and each set that contains $S$ and $T$ contains $S \cup T$. The greatest lower bound is $S \cap T$.
3. Order the positive integers by divisibility. The upper bounds of $\{4, 6\}$ are the common multiples of 4 and 6, such as 12, 24 and 36. The least upper bound is 12, the least common multiple. The greatest lower bound is 2, the greatest common divisor. In the Hasse diagram of @fig:hasse-divisors-12 you find 12 as the lowest element above both 4 and 6.
:::

## A gap in the rational numbers

In $(\mathbb{Q}, \leq)$ a set can be bounded above and still have no least upper bound. Let
$$ S = \{x \in \mathbb{Q} : x \leq 0 \text{ or } x^2 < 2\} . $$
The rational number 2 is an upper bound of $S$, and so is $1.5$, and so is $1.42$. But there is no least rational upper bound. A least upper bound $b$ would satisfy $b^2 = 2$, and Chapter 3 proves that no rational number has this property. The volume on calculus proves the details. It begins with this gap, and it describes the real numbers as an ordered field in which each nonempty set that is bounded above has a least upper bound.

::: check chk:rel-bounds
1. In $(\mathbb{R}, \leq)$, find the upper bounds and the least upper bound of $\{1 - \frac{1}{n} : n = 1, 2, 3, \dots\}$. Does the set have a greatest element?
2. In the divisors of 12 ordered by divisibility, find the least upper bound and the greatest lower bound of $\{2, 3\}$.
3. Find a set of real numbers whose least upper bound lies in the set, and one whose least upper bound does not.
:::
