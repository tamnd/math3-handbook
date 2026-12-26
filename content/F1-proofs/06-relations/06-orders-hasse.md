---
title: Partial and total orders
---

Equivalence relations say when two objects are alike. Order relations say when one object comes before another. The relations $\leq$ on numbers, $\subseteq$ on sets and "divides" on the positive integers are all orders, and the table of @sec:relation-properties shows what they have in common: they are reflexive, antisymmetric and transitive.

## Partial orders

::: definition def:partial-order (Partial order)
A **partial order** on a set $A$ is a relation on $A$ that is reflexive, antisymmetric and transitive. A set with a partial order is a partially ordered set, or poset.
:::

::: lean def:partial-order
:::

We often write $a \preceq b$ for a partial order and read it as "$a$ is below $b$" or "$a$ comes before $b$". We write $a \prec b$ when $a \preceq b$ and $a \neq b$. For $\leq$ on numbers, $\prec$ is $<$, and for $\subseteq$ on sets, $\prec$ is the proper inclusion $\subsetneq$.

::: example ex:rel-partial-orders (Partial orders)
1. The relation $\leq$ on $\mathbb{N}$, $\mathbb{Z}$, $\mathbb{Q}$ or $\mathbb{R}$.
2. Inclusion $\subseteq$ on the power set $\mathcal{P}(X)$ of a set $X$.
3. Divisibility on the positive integers, by @ex:rel-divides-order.
4. The dictionary order on words: "art" comes before "arts", which comes before "bat". Two different words are compared at the first letter where they differ, and a word comes before each longer word that starts with it.
5. On the set of the people in a family tree, "$a = b$ or $a$ is an ancestor of $b$".
:::

## Total orders

Two elements $a$ and $b$ of a poset are comparable if $a \preceq b$ or $b \preceq a$. In $(\mathbb{R}, \leq)$ any two numbers are comparable. In $(\mathcal{P}(X), \subseteq)$ they need not be: neither of $\{1\}$ and $\{2\}$ contains the other. This is the reason for the word "partial".

::: definition def:total-order (Total order)
A **total order** on $A$ is a partial order in which any two elements are comparable: for all $a, b \in A$, $a \preceq b$ or $b \preceq a$. A total order is also called a linear order.
:::

::: lean def:total-order
:::

The orders $\leq$ on the number systems and the dictionary order are total. Inclusion on $\mathcal{P}(X)$ is not total when $X$ has at least two elements. Divisibility on the positive integers is not total, since 2 and 3 are not comparable. In a family tree, two cousins are not comparable.

## Hasse diagrams

The directed graph of a partial order has many arrows: a loop at each element, by reflexivity, and an arrow for each shortcut, by transitivity. A Hasse diagram leaves out everything that the reader can recover. It keeps only the steps of the order.

::: definition def:hasse-diagram (Hasse diagram)
Let $\preceq$ be a partial order on a finite set $A$. An element $b$ covers $a$ if $a \prec b$ and there is no $c$ with $a \prec c \prec b$. The **Hasse diagram** of $\preceq$ draws each element as a dot, puts $b$ higher than $a$ whenever $a \prec b$, and joins $a$ and $b$ by a line whenever $b$ covers $a$.
:::

::: lean def:hasse-diagram
:::

To read a Hasse diagram, use the rule: $a \preceq b$ holds exactly when you can go from $a$ to $b$ along lines that always go up. A path of length zero is allowed, which gives $a \preceq a$. The order is antisymmetric, so no path goes up and comes back, and the picture has no arrows: "up" is the direction.

::: example ex:rel-hasse-divisors (The divisors of 12)
Order the divisors $1, 2, 3, 4, 6, 12$ of 12 by divisibility. The number 4 covers 2, since $2 \mid 4$ and no divisor lies strictly between them. The number 4 does not cover 1, since $1 \mid 2 \mid 4$. The pairs $(a, b)$ in which $b$ covers $a$ are $(1, 2)$, $(1, 3)$, $(2, 4)$, $(2, 6)$, $(3, 6)$, $(4, 12)$ and $(6, 12)$. @fig:hasse-divisors-12 shows the Hasse diagram. You read off that $3 \mid 12$ by the path $3, 6, 12$, and that 4 and 6 are not comparable, since no upward path joins them.
:::

::: figure fig:hasse-divisors-12 {fig=f1-hasse-divisors-12 width=0.3}
The Hasse diagram of the divisors of 12 under divisibility. A line joins $a$ below $b$ when $b$ covers $a$. Each level holds the divisors with the same number of prime factors.
:::

::: example ex:rel-hasse-subsets (The subsets of a set of three elements)
Order the eight subsets of $\{1, 2, 3\}$ by inclusion. A subset $T$ covers $S$ exactly when $T$ is $S$ with one more element. @fig:hasse-subsets shows the Hasse diagram. It is the cube of @fig:power-set-cube, drawn with the empty set at the bottom. Each path from $\varnothing$ to $\{1, 2, 3\}$ adds the three elements in some order, so there are $3! = 6$ such paths.
:::

::: figure fig:hasse-subsets {fig=f1-hasse-subsets width=0.45}
The Hasse diagram of the subsets of $\{1, 2, 3\}$ under inclusion. The coloured path adds first 1, then 2, then 3.
:::

The Hasse diagram of a total order on a finite set is a single vertical chain. So the pictures show at once how far an order is from being total.

::: check chk:rel-orders
1. Is the relation "$a = b$ or $a < b - 1$" on $\mathbb{Z}$ a partial order? Is it total?
2. Draw the Hasse diagram of the divisors of 18 under divisibility.
3. In @fig:hasse-subsets, which subsets are comparable with $\{1\}$?
:::
