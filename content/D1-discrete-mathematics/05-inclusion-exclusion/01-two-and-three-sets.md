---
title: Two and three sets
---

The sum rule of Chapter 1 counts a union of disjoint sets: $\lvert A \cup B \rvert = \lvert A \rvert + \lvert B \rvert$ when $A \cap B = \varnothing$. When the sets overlap, the sum $\lvert A \rvert + \lvert B \rvert$ counts each element of $A \cap B$ twice, once in $A$ and once in $B$. This section repairs the sum for two sets and then for three.

## Two sets

::: proposition prop:ie-two-sets (Two sets)
Let $A$ and $B$ be finite sets. Then
$$ \lvert A \cup B \rvert = \lvert A \rvert + \lvert B \rvert - \lvert A \cap B \rvert . $$ {#eq:ie-two}
:::

::: proof
The union $A \cup B$ is the disjoint union of $A$ and $B \setminus A$, so $\lvert A \cup B \rvert = \lvert A \rvert + \lvert B \setminus A \rvert$ by @thm:sum-rule. The set $B$ is the disjoint union of $B \setminus A$ and $A \cap B$, so $\lvert B \rvert = \lvert B \setminus A \rvert + \lvert A \cap B \rvert$. Take $\lvert B \setminus A \rvert$ from the second equation and put it into the first.
:::

::: lean prop:ie-two-sets
:::

Often the question asks for the elements outside both sets. Let $U$ be a finite set that contains $A$ and $B$; we call it the universe. The elements of $U$ in neither $A$ nor $B$ form the complement of $A \cup B$ in $U$, so their number is
$$ \lvert U \rvert - \lvert A \rvert - \lvert B \rvert + \lvert A \cap B \rvert . $$ {#eq:ie-two-none}
In the class of @fig:ie-venn-two this is $30 - 18 - 15 + 8 = 5$.

::: example ex:ie-two-or-three (Divisible by 2 or by 3)
How many of the numbers $1, 2, \dots, 100$ are divisible by 2 or by 3? For a positive integer $d$, the multiples of $d$ in $[N]$ are $d, 2d, \dots, qd$ with $qd \le N < (q + 1) d$, so there are $\lfloor N / d \rfloor$ of them, where $\lfloor x \rfloor$ is the largest integer at most $x$. Let $A$ be the set of multiples of 2 in $[100]$ and $B$ the set of multiples of 3. A number is in $A \cap B$ when both 2 and 3 divide it, that is, when 6 divides it. So
$$ \lvert A \cup B \rvert = \lfloor 100/2 \rfloor + \lfloor 100/3 \rfloor - \lfloor 100/6 \rfloor = 50 + 33 - 16 = 67 , $$
and $100 - 67 = 33$ numbers are divisible by neither.
:::

## Three sets

For three sets $A$, $B$, $C$ the sum $\lvert A \rvert + \lvert B \rvert + \lvert C \rvert$ counts an element of exactly two sets twice and an element of all three sets three times. Taking away the three pairwise intersections fixes the first kind, but it takes away the second kind three times, so it must come back once more.

::: proposition prop:ie-three-sets (Three sets)
Let $A$, $B$ and $C$ be finite sets. Then
$$ \lvert A \cup B \cup C \rvert = \lvert A \rvert + \lvert B \rvert + \lvert C \rvert - \lvert A \cap B \rvert - \lvert A \cap C \rvert - \lvert B \cap C \rvert + \lvert A \cap B \cap C \rvert . $$ {#eq:ie-three}
:::

::: proof
Apply @eq:ie-two to the two sets $A \cup B$ and $C$:
$$ \lvert A \cup B \cup C \rvert = \lvert A \cup B \rvert + \lvert C \rvert - \lvert (A \cup B) \cap C \rvert . $$
The first term is $\lvert A \rvert + \lvert B \rvert - \lvert A \cap B \rvert$ by @eq:ie-two. The intersection $(A \cup B) \cap C$ is the union of $A \cap C$ and $B \cap C$, and the intersection of these two is $A \cap B \cap C$. So @eq:ie-two gives $\lvert (A \cup B) \cap C \rvert = \lvert A \cap C \rvert + \lvert B \cap C \rvert - \lvert A \cap B \cap C \rvert$. Put the two results together.
:::

::: lean prop:ie-three-sets
:::

A second proof looks at the regions of the picture, as in @fig:ie-venn-three. Each element of $A \cup B \cup C$ lies in exactly one of seven regions, and the right side of @eq:ie-three counts the elements of each region exactly once.

::: figure fig:ie-venn-three {fig=d1-venn-three width=0.7}
The seven regions of three sets and how often the right side of @eq:ie-three counts an element of each. An element in one set is counted once; in two sets, twice by the single sets and once by the pairs; in all three, three times, then three times taken away, then once added.
:::

::: example ex:ie-none-of-three (None of 2, 3, 5)
How many of the numbers $1, \dots, 100$ are divisible by none of 2, 3 and 5? Let $A$, $B$, $C$ be the multiples of 2, 3 and 5 in $[100]$. A number divisible by two of the primes is divisible by their product, so the pairwise intersections are the multiples of 6, 10 and 15, and the triple intersection is the multiples of 30. By @eq:ie-three,
$$ \lvert A \cup B \cup C \rvert = (50 + 33 + 20) - (16 + 10 + 6) + 3 = 74 , $$
and $100 - 74 = 26$ numbers are divisible by none of the three.
:::

::: pitfall pit:ie-intersections (Compute the intersections with care)
The multiples of 4 and of 6 in common are the multiples of 12, the [[least-common-multiple|least common multiple]], not the multiples of $4 \cdot 6 = 24$. For instance 12 is a multiple of both 4 and 6. The product works for 2, 3 and 5 in @ex:ie-none-of-three because they have no common factor. In general, write down what an element of the intersection must satisfy, and count that set directly.
:::

::: check chk:ie-two-three
1. In a group of 40 people, 25 like tea, 20 like coffee and 10 like both. How many like neither?
2. How many of the numbers $1, \dots, 60$ are divisible by 4 or by 6?
3. Three sets have $\lvert A \rvert = \lvert B \rvert = \lvert C \rvert = 10$, each pairwise intersection has 4 elements, and $\lvert A \cap B \cap C \rvert = 2$. Find $\lvert A \cup B \cup C \rvert$.
:::
