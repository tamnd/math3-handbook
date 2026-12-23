---
title: Shadows and the colex order
---

We now turn to the third question of the first section. A family of $m$ sets of size $k$ covers sets of size $k - 1$. How few can they be?

::: definition def:sset-shadow (Shadow)
Let $k \ge 1$, and let $\mathcal{F}$ be a family of $k$-sets. The **shadow** of $\mathcal{F}$ is the family
$$ \partial \mathcal{F} = \{ F \setminus \{x\} : F \in \mathcal{F}, \; x \in F \} . $$
It consists of all $(k-1)$-sets that are subsets of a member of $\mathcal{F}$.
:::

A count in two ways gives a first bound for families in $[n]$. Each member of $\mathcal{F}$ has $k$ subsets of size $k - 1$. Each set in $\partial \mathcal{F}$ lies in at most $n - k + 1$ members. So $k \lvert \mathcal{F} \rvert \le (n - k + 1) \lvert \partial \mathcal{F} \rvert$, and this is the same as
$$ \frac{\lvert \partial \mathcal{F} \rvert}{\binom{n}{k-1}} \ge \frac{\lvert \mathcal{F} \rvert}{\binom{n}{k}} . $$ {#eq:sset-local-lym}
The shadow takes at least as large a part of its level as the family. This is sharp for the complete level, but for small families it is weak, and it depends on $n$. The exact answer does not depend on $n$.

## An order in which small elements come first

To make the shadow small we should use few elements. So we list the $k$-sets such that all $k$-sets in $[a]$ come before each set that contains a larger element.

::: definition def:sset-colex (Colexicographic order)
Let $A$ and $B$ be different finite sets of positive integers. We write $A < B$ if the largest element of $(A \setminus B) \cup (B \setminus A)$ lies in $B$. This is the **colexicographic order**, in short *colex order*.
:::

The rule compares two sets like two binary numbers. Write a set $A$ as the number $\sum_{x \in A} 2^{x-1}$. The largest element in which $A$ and $B$ differ is the first binary digit from the left in which the numbers differ. So colex order is the order of these numbers. In particular it is a total order, and the triples begin with
$$ 123, \; 124, \; 134, \; 234, \; 125, \; 135, \; 235, \; 145, \; 245, \; 345, \; 126, \dots $$ {#eq:sset-triples}
We also see that $A < B$ stays true if we add the same new element to both sets, or remove the same common element.

::: proposition prop:sset-colex-place
Let $B = \{b_1 < b_2 < \dots < b_k\}$ with $k \ge 1$ and $b_1 \ge 1$. The number of $k$-sets that come before $B$ in colex order is
$$ \binom{b_k - 1}{k} + \binom{b_{k-1} - 1}{k-1} + \dots + \binom{b_1 - 1}{1} . $$ {#eq:sset-place}
:::

::: proof
Let $A$ be a $k$-set before $B$, and let $b_i$ be the largest element in which they differ. It lies in $B$. So $A$ contains $b_{i+1}, \dots, b_k$ but not $b_i$, and the other $i$ elements of $A$ are smaller than $b_i$. Conversely each choice of $i$ elements in $[b_i - 1]$ gives such a set $A$. So there are $\binom{b_i - 1}{i}$ sets for this $i$, and we add over $i$.
:::

## Cascades

The sum in @eq:sset-place describes every number. Some of the last terms can be 0, and we leave them out.

::: proposition prop:sset-cascade (Cascade representation)
Let $k \ge 1$ and $m \ge 1$. There is exactly one way to write
$$ m = \binom{a_k}{k} + \binom{a_{k-1}}{k-1} + \dots + \binom{a_s}{s} \quad \text{with } a_k > a_{k-1} > \dots > a_s \ge s \ge 1 . $$ {#eq:sset-cascade}
:::

This is the **cascade representation** of $m$ for the size $k$. You find it by a greedy choice: take the largest $a_k$ with $\binom{a_k}{k} \le m$, and continue with the rest and $k - 1$ until the rest is 0.

::: proof
Let $B = \{b_1 < \dots < b_k\}$ be the $k$-set in place $m + 1$, so exactly $m$ sets come before it. By @prop:sset-colex-place, $m = \sum_{i=1}^{k} \binom{b_i - 1}{i}$. The numbers $b_i - 1$ increase with $i$, and $b_i - 1 \ge i - 1$. So a term is 0 exactly if $b_i = i$, and then also $b_j = j$ for all $j < i$. Since $m \ge 1$, some term is positive. Let $s$ be the smallest index with $b_s > s$. Then $a_i = b_i - 1$ for $i \ge s$ gives @eq:sset-cascade.

For the uniqueness take any numbers as in @eq:sset-cascade. Let $b_i = a_i + 1$ for $i \ge s$, and $b_i = i$ for $i < s$. Since $b_s \ge s + 1$, these numbers increase. They form a $k$-set with exactly $m$ sets before it. There is one such set, so the numbers $a_i$ and $s$ are determined by $m$.
:::

::: example ex:sset-fifteen (Fifteen triples)
Let $k = 3$ and $m = 15$. The largest $a$ with $\binom{a}{3} \le 15$ is 5, and $15 - 10 = 5$. The largest $a$ with $\binom{a}{2} \le 5$ is 3, and $5 - 3 = 2$. The last term is $\binom{2}{1} = 2$. So
$$ 15 = \binom{5}{3} + \binom{3}{2} + \binom{2}{1} = 10 + 3 + 2 . $$
The set in place 16 is $\{3, 4, 6\}$. The first 15 triples are the 10 triples in $[5]$, the three triples $126, 136, 236$, and $146, 246$.

Their shadow has three parts of the same kind. There are 10 pairs in $[5]$. The triples $126, 136, 236$ add the pairs $16, 26, 36$, and $146, 246$ add only $46$. So the shadow has $10 + 3 + 1 = 14$ pairs. @fig:sset-colex shows them.
:::

::: figure fig:sset-colex {fig=d7-sset-colex width=1}
(a) The first 20 triples in colex order, from top to bottom and then in the next column. The rows of points show the elements 1 to 6. The first 15 triples are marked. (b) The 15 pairs in $[6]$ in colex order. The 14 pairs in the shadow of the 15 marked triples are marked. They are the first 14 pairs, and only $56$ is missing.
:::

The three parts in the example follow the cascade: each term $\binom{a_i}{i}$ becomes $\binom{a_i}{i-1}$. For $m$ with the cascade @eq:sset-cascade we define
$$ \partial_k(m) = \binom{a_k}{k-1} + \binom{a_{k-1}}{k-2} + \dots + \binom{a_s}{s-1} , \qquad \partial_k(0) = 0 . $$ {#eq:sset-cascade-shadow}

::: proposition prop:sset-first-sets
Let $k \ge 1$ and $m \ge 0$. The shadow of the first $m$ sets of size $k$ in colex order consists of the first $\partial_k(m)$ sets of size $k - 1$ in colex order.
:::

::: proof
We use induction on $k$. For $m = 0$ both families are empty. For $k = 1$ and $m \ge 1$ the shadow is $\{\emptyset\}$, and $\partial_1(m) = \binom{m}{0} = 1$.

Let $k \ge 2$ and $m \ge 1$, let $a = a_k$ be the first number of the cascade, and let $m' = m - \binom{a}{k}$. The first $m$ sets are all $k$-sets in $[a]$ and the sets $G \cup \{a+1\}$, where $G$ is one of the first $m'$ sets of size $k - 1$. These sets $G$ lie in $[a]$, because $a_{k-1} < a$ gives $m' < \binom{a}{k-1}$: the $(k-1)$-set in place $m' + 1$ has the largest element $a_{k-1} + 1 \le a$, or it is $[k-1]$ for $m' = 0$.

The shadow contains all $(k-1)$-sets in $[a]$, since $a \ge k$. This includes the sets $G$. The other sets of the shadow are $H \cup \{a+1\}$, where $H$ is in the shadow of the first $m'$ sets of size $k - 1$. By the induction hypothesis these $H$ are the first $\partial_{k-1}(m')$ sets of size $k - 2$. So the shadow consists of the first $\binom{a}{k-1} + \partial_{k-1}(m')$ sets of size $k - 1$. This number is $\partial_k(m)$.
:::

::: pitfall pit:sset-colex-lex (Colex order is not the order of a dictionary)
In a dictionary the triples in $[6]$ begin with $123, 124, 125, 126, 134$. The first 10 words are the star of 1. Its shadow has all $5$ pairs with 1 and all $10$ pairs in $\{2, \dots, 6\}$, so 15 pairs. The first 10 triples in colex order are the triples in $[5]$, and their shadow has 10 pairs. The order of a dictionary also needs a bound $n$: without it the triples $123, 124, 125, \dots$ never come to an end.
:::

::: check chk:sset-shadows
1. Which of $\{2, 5, 7\}$ and $\{3, 4, 7\}$ comes first in colex order?
2. Write 23 as a cascade for $k = 3$ and compute $\partial_3(23)$.
3. Which triple has the place 24 in colex order, if $123$ has the place 1?
:::
