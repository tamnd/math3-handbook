---
title: Indexed families of sets
---

The union of two sets extends to three sets, and by @prop:sets-basic-laws the brackets do not matter. Often we need the union of many sets at once, even of infinitely many. We give each set a name with an index, as $A_1, A_2, A_3, \dots$, and we form the union of all of them.

::: definition def:indexed-union (Union and intersection of a family)
Let $I$ be a set, and for each $i \in I$ let $A_i$ be a set. The sets $A_i$ form an **indexed family** $(A_i)_{i \in I}$ with the index set $I$. The union and the intersection of the family are
$$ \bigcup_{i \in I} A_i = \{x \mid x \in A_i \text{ for some } i \in I\}, \qquad \bigcap_{i \in I} A_i = \{x \mid x \in A_i \text{ for all } i \in I\} . $$
For the intersection we require that $I$ is not empty.
:::

The union of a family matches the quantifier "there exists", and the intersection matches "for all", from Chapter 2. When $I = \{1, 2\}$, the union of the family is $A_1 \cup A_2$, and the intersection is $A_1 \cap A_2$. So the definition extends the operations of @sec:set-operations. When $I = \{1, 2, 3, \dots\}$ we also write $\bigcup_{n=1}^{\infty} A_n$ and $\bigcap_{n=1}^{\infty} A_n$. The sign $\infty$ on top says only that the index runs through all the positive integers.

Why do we need $I \neq \varnothing$ for the intersection? If $I$ is empty, then the statement "$x \in A_i$ for all $i \in I$" holds vacuously for every object $x$. The intersection would then hold every object, and @sec:russell-paradox shows that such a collection is not a set. Inside a universal set $U$ we can agree that the empty intersection is $U$, but we do not need this.

::: example ex:sets-finite-family (A family of three sets)
Let $A_1 = \{1, 2\}$, $A_2 = \{2, 3, 4\}$ and $A_3 = \{3, 4, 5, 6\}$, a family with $I = \{1, 2, 3\}$. The union is $\{1, 2, 3, 4, 5, 6\}$. The intersection is empty: no number is in all three sets. Yet any two consecutive sets of the family meet, as $A_1 \cap A_2 = \{2\}$ and $A_2 \cap A_3 = \{3, 4\}$. An element must pass every test to be in the intersection.
:::

## Families of intervals

Infinite families give the most interesting results. Here are two of them, with intervals of the number line.

::: example ex:sets-union-intervals (A union of intervals)
For $n = 2, 3, 4, \dots$ let $A_n = (\tfrac1n, 1]$. We claim
$$ \bigcup_{n=2}^{\infty} \left(\tfrac1n, 1\right] = (0, 1] . $$
@fig:indexed-union shows the first intervals. They grow to the left, and they never reach 0.

First the inclusion $\subseteq$. Let $x$ be in the union. Then $x \in (\tfrac1n, 1]$ for some $n \geq 2$. So $0 < \tfrac1n < x \leq 1$, and $x \in (0, 1]$.

Now the inclusion $\supseteq$. Let $x \in (0, 1]$. Then $1/x$ is a positive real number, and there is an integer $n$ with $n \geq 2$ and $n > 1/x$. Then $\tfrac1n < x$, so $x \in (\tfrac1n, 1] = A_n$, and $x$ is in the union. The number 0 is in no $A_n$, so the union does not contain it.
:::

::: figure fig:indexed-union {fig=f1-indexed-union width=0.9}
The intervals $A_n = (\tfrac1n, 1]$ for $n = 2$ to $8$, each open at its left end and closed at 1. The bottom bar is their union over all $n \geq 2$, the interval $(0, 1]$, open at 0.
:::

The proof used one fact about the real numbers: for each real number $t$ there is an integer $n > t$. This fact is the Archimedean property. You know it from school, and the volume on the real numbers proves it from the axioms of $\mathbb{R}$.

::: example ex:sets-intersection-intervals (An empty intersection)
For $n = 1, 2, 3, \dots$ let $B_n = (0, \tfrac1n)$. We claim
$$ \bigcap_{n=1}^{\infty} \left(0, \tfrac1n\right) = \varnothing . $$
Suppose that some $x$ lies in the intersection. Then $x \in B_1$, so $x > 0$. Take an integer $n > 1/x$. Then $\tfrac1n < x$, so $x \notin B_n$, and $x$ is not in the intersection after all. This is a contradiction, so the intersection is empty.
:::

@fig:indexed-intersection shows the bars $B_n$. Each positive number leaves the bars at some point: the number $x = 0.3$ is in $B_1$, $B_2$ and $B_3$, but not in $B_4 = (0, 0.25)$. Compare this with a finite part of the family. For each $N$, the intersection $B_1 \cap \dots \cap B_N$ is $B_N = (0, \tfrac1N)$, which is not empty. So each finite part of the family has a nonempty intersection, while the whole family has an empty one. Infinite families can behave in ways that finite ones cannot.

::: figure fig:indexed-intersection {fig=f1-indexed-intersection width=0.9}
The intervals $B_n = (0, \tfrac1n)$ for $n = 1$ to $7$, open at both ends. The dashed line at $x = 0.3$ meets $B_1$, $B_2$ and $B_3$, but not $B_4$, since $\tfrac14 < 0.3$. No number lies in all the bars.
:::

## De Morgan's laws for families

The laws of @sec:set-algebra extend to families. Here are De Morgan's laws. Their proof uses the negation of quantifiers from Chapter 2 in place of De Morgan's laws for "and" and "or".

::: proposition prop:sets-de-morgan-families (De Morgan's laws for families)
Let $(A_i)_{i \in I}$ be a family of subsets of a universal set $U$, with $I \neq \varnothing$. Then
$$ \Bigl(\bigcup_{i \in I} A_i\Bigr)^{c} = \bigcap_{i \in I} A_i^{c} \quad\text{and}\quad \Bigl(\bigcap_{i \in I} A_i\Bigr)^{c} = \bigcup_{i \in I} A_i^{c} . $$
:::

::: proof
For each $x \in U$, the statement $x \notin \bigcup_i A_i$ means "not (there is an $i$ with $x \in A_i$)". By the negation rule of Chapter 2 this is "for all $i$, $x \notin A_i$", that is, $x \in \bigcap_i A_i^{c}$. The second law follows in the same way from the negation of "for all".
:::

::: lean prop:sets-de-morgan-families
:::

The index set can be any set, not only a set of integers. For each real number $r$, the line $L_r = \{(x, y) \in \mathbb{R}^2 \mid y = x + r\}$ is a set of points, and $(L_r)_{r \in \mathbb{R}}$ is a family with the index set $\mathbb{R}$. Its union is the whole plane, and two different lines of the family are disjoint. Chapter 5 shows that a family is a function from the index set to sets.

::: check chk:sets-families
1. Let $A_n = \{n, n + 1\}$ for $n \in \mathbb{N}$. Find $\bigcup_{n \in \mathbb{N}} A_n$ and $A_3 \cap A_4$.
2. Find $\bigcup_{n=1}^{\infty} [0, n]$ and $\bigcap_{n=1}^{\infty} [0, \tfrac1n]$.
3. Why is the intersection in part 2 not empty, while the intersection of @ex:sets-intersection-intervals is empty?
:::
