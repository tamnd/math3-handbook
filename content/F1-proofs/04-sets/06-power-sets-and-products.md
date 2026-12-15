---
title: Power sets and products
---

This section makes two new sets from given sets. The first collects all the subsets of one set. The second collects all the pairs with one entry from each of two sets. Both are much larger than the sets we start from, and we count their elements.

## The power set

::: definition def:power-set (Power set)
The **power set** of a set $A$ is the set of all subsets of $A$:
$$ \mathcal{P}(A) = \{S \mid S \subseteq A\} . $$
:::

So $S \in \mathcal{P}(A)$ means the same as $S \subseteq A$. The elements of $\mathcal{P}(A)$ are sets. The empty set and $A$ are always two of them, by @prop:sets-subset-basics.

::: example ex:sets-small-power-sets (Small power sets)
$\mathcal{P}(\{1, 2\}) = \{\varnothing, \{1\}, \{2\}, \{1, 2\}\}$, with 4 elements. $\mathcal{P}(\{1\}) = \{\varnothing, \{1\}\}$, with 2 elements. $\mathcal{P}(\varnothing) = \{\varnothing\}$, with 1 element: the empty set has one subset, itself. And $\mathcal{P}(\{1, 2, 3\})$ has the 8 elements
$$ \varnothing, \ \{1\}, \ \{2\}, \ \{3\}, \ \{1, 2\}, \ \{1, 3\}, \ \{2, 3\}, \ \{1, 2, 3\} . $$
:::

The counts 1, 2, 4, 8 suggest a rule, and the rule is true.

::: proposition prop:sets-power-set-size (The number of subsets)
If a finite set $A$ has $n$ elements, then $\mathcal{P}(A)$ has $2^n$ elements.
:::

::: proof
Write $A = \{a_1, a_2, \dots, a_n\}$ with the $a_i$ all different. To choose a subset $S$ of $A$, we answer $n$ questions: is $a_1$ in $S$? Is $a_2$ in $S$? And so on to $a_n$. Each question has two answers, yes or no. So there are $2 \cdot 2 \cdots 2 = 2^n$ lists of answers. Each list of answers gives one subset, the set of the $a_i$ with the answer yes. Two different lists give different subsets, since they differ in the answer for some $a_i$, and then $a_i$ is in one subset but not in the other. Each subset comes from a list: from the list of its own answers. So the subsets match the lists one to one, and there are $2^n$ of them.
:::

::: lean prop:sets-power-set-size
:::

The proof counted by a rule that you know from school: two choices, then two choices, and so on, give $2^n$ results. Chapter 7 gives a proof by induction that does not lean on this rule, and @exr:sets-power-set-induction prepares it. @fig:power-set-cube shows the lists of answers for $n = 3$ as the corners of a cube. A corner $(x_1, x_2, x_3)$ with $x_i = 1$ for yes and $x_i = 0$ for no stands for one subset.

::: figure fig:power-set-cube {fig=f1-power-set-cube width=0.55}
The eight subsets of $\{1, 2, 3\}$ as the corners of a cube. Each coordinate says whether an element is in the subset (1) or not (0). An edge joins two subsets that differ in one element, and the marked path adds 1, then 2, then 3.
:::

## Ordered pairs

A set has no order: $\{1, 2\} = \{2, 1\}$. Often order matters. The point $(1, 2)$ of the plane is not the point $(2, 1)$.

::: definition def:sets-ordered-pair (Ordered pair)
An **ordered pair** $(a, b)$ consists of a first entry $a$ and a second entry $b$. Two ordered pairs are equal when their first entries are equal and their second entries are equal:
$$ (a, b) = (c, d) \quad\text{if and only if}\quad a = c \text{ and } b = d . $$
:::

So $(1, 2) \neq (2, 1)$, while $\{1, 2\} = \{2, 1\}$. Also $(1, 1)$ is a pair with two equal entries, while $\{1, 1\} = \{1\}$ has one element. In the same way an ordered triple $(a, b, c)$ has three entries, and a list $(a_1, \dots, a_n)$ of length $n$ has $n$ entries in order.

::: remark rem:sets-kuratowski
A pair can be made from sets. In 1921 Kazimierz Kuratowski proposed $(a, b) = \{\{a\}, \{a, b\}\}$. This set remembers which entry comes first: $a$ is in both of its elements, $b$ only in one, unless $a = b$. With this definition the rule of @def:sets-ordered-pair becomes a theorem, and @exr:sets-kuratowski asks you to prove it. In this book we do not need the definition. We only use the rule.
:::

## The Cartesian product

::: definition def:cartesian-product (Cartesian product)
The **Cartesian product** of two sets $A$ and $B$ is the set of all ordered pairs with first entry in $A$ and second entry in $B$:
$$ A \times B = \{(a, b) \mid a \in A \text{ and } b \in B\} . $$
:::

The name honors René Descartes, who described each point of the plane by a pair of numbers. The plane of school geometry is $\mathbb{R} \times \mathbb{R}$, which we write $\mathbb{R}^2$. In the same way $A \times A$ is $A^2$, and $A_1 \times \dots \times A_n$ is the set of the lists $(a_1, \dots, a_n)$ with $a_i \in A_i$ for each $i$.

::: example ex:sets-small-product (A product of two small sets)
Let $A = \{1, 2, 3\}$ and $B = \{p, q\}$. Then
$$ A \times B = \{(1, p), (2, p), (3, p), (1, q), (2, q), (3, q)\}, $$
with $3 \cdot 2 = 6$ elements. @fig:product-grid draws them as a grid of dots. The product $B \times A$ holds the pairs $(p, 1)$, $(p, 2)$ and so on. These are different pairs, so $A \times B \neq B \times A$.
:::

::: figure fig:product-grid {fig=f1-product-grid width=0.55}
The product $\{1, 2, 3\} \times \{p, q\}$ as a grid: the elements of $A$ on the horizontal axis, those of $B$ on the vertical axis, and one dot for each pair. The shaded row holds the pairs with second entry $q$, the set $A \times \{q\}$.
:::

The grid in the figure has a row for each element of $B$, and each row holds one pair for each element of $A$. This count works for all finite sets.

::: proposition prop:sets-product-size (The number of pairs)
If $A$ has $m$ elements and $B$ has $n$ elements, then $A \times B$ has $mn$ elements: $\lvert A \times B \rvert = \lvert A \rvert \cdot \lvert B \rvert$.
:::

::: proof
For each $b \in B$, the pairs with second entry $b$ are $(a, b)$ with $a \in A$. There are $m$ of them, one for each $a$, and they are all different, since their first entries differ. For two different elements $b$ and $b'$ of $B$, the rows of $b$ and of $b'$ share no pair, since their second entries differ. Each pair of $A \times B$ lies in the row of its second entry. So $A \times B$ is the union of $n$ disjoint rows of $m$ pairs, and it has $mn$ elements.
:::

If $A$ or $B$ is empty, there are no pairs at all: $A \times \varnothing = \varnothing \times B = \varnothing$. This agrees with the count $m \cdot 0 = 0$.

::: check chk:sets-power-products
1. List the elements of $\mathcal{P}(\{a, b, c\})$ that have exactly two elements. How many elements does $\mathcal{P}(\mathcal{P}(\{1\}))$ have?
2. List $\{0, 1\} \times \{0, 1\}$. How many elements does $\{0, 1\}^3$ have?
3. Is $(1, \{2\})$ an element of $\{1, 2\} \times \mathcal{P}(\{2\})$?
:::
