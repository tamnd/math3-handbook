---
title: Union, intersection and difference
---

From two sets we can make new sets, in the same way as we make new numbers from two numbers by addition and multiplication. Take again the divisors of 12 and of 18 from @fig:sets-opening:
$$ A = \{1, 2, 3, 4, 6, 12\}, \qquad B = \{1, 2, 3, 6, 9, 18\} . $$
We can collect the numbers in at least one of the two sets, the numbers in both sets, or the numbers in $A$ but not in $B$. Each of the three new sets matches one connective of Chapter 1: "or", "and", and "and not".

::: definition def:union (Union)
The **union** of two sets $A$ and $B$ is the set of the objects that are in $A$ or in $B$:
$$ A \cup B = \{x \mid x \in A \text{ or } x \in B\} . $$
:::

::: definition def:intersection (Intersection)
The **intersection** of two sets $A$ and $B$ is the set of the objects that are in both $A$ and $B$:
$$ A \cap B = \{x \mid x \in A \text{ and } x \in B\} . $$
Two sets are **disjoint** when they have no element in common, that is, when $A \cap B = \varnothing$.
:::

::: definition def:set-difference (Difference)
The **difference** of two sets $A$ and $B$ is the set of the elements of $A$ that are not in $B$:
$$ A \setminus B = \{x \in A \mid x \notin B\} . $$
:::

Read $A \cup B$ as "$A$ union $B$", $A \cap B$ as "$A$ intersect $B$", and $A \setminus B$ as "$A$ minus $B$". For the divisors of 12 and 18,
$$ A \cup B = \{1, 2, 3, 4, 6, 9, 12, 18\}, \quad A \cap B = \{1, 2, 3, 6\}, \quad A \setminus B = \{4, 12\}, \quad B \setminus A = \{9, 18\} . $$
The set $A \setminus B$ is not the set $B \setminus A$, so the order of the two sets matters for the difference. It does not matter for the union and the intersection: $A \cup B = B \cup A$ and $A \cap B = B \cap A$.

::: pitfall pit:sets-inclusive-or
In mathematics "or" always includes the case "both". So $A \cup B$ contains the elements of $A \cap B$: in the example above, 6 is in $A \cup B$, and it is listed once. In daily speech "tea or coffee?" often means "one of the two, not both". Mathematics uses this exclusive sense only when it says so, as in "exactly one of".
:::

::: example ex:sets-interval-operations (Operations on intervals)
Let $I = [0, 2]$ and $J = [1, 3]$. A number $x$ lies in $I \cup J$ when $0 \leq x \leq 2$ or $1 \leq x \leq 3$, and this happens exactly when $0 \leq x \leq 3$. So $I \cup J = [0, 3]$. In the same way $I \cap J = [1, 2]$, $I \setminus J = [0, 1)$ and $J \setminus I = (2, 3]$. In $I \setminus J$ the end 1 is left out, because $1 \in J$. The intervals $[0, 1)$ and $[1, 2]$ are disjoint, and their union is $[0, 2]$.
:::

## Venn diagrams and the complement

In many problems all the sets are subsets of one fixed set. In a problem about integers this set is $\mathbb{Z}$, and in a problem about points of the plane it is the plane. We call this fixed set the universal set, and we write $U$.

::: definition def:complement (Complement)
Let $U$ be a set, the **universal set** of the problem, and let $A \subseteq U$. The **complement** of $A$ is the set of the elements of $U$ that are not in $A$:
$$ A^{c} = U \setminus A = \{x \in U \mid x \notin A\} . $$
:::

::: lean def:complement
:::

A Venn diagram draws $U$ as a rectangle and the sets as discs inside it. A point of the picture stands for a possible element, and a shaded region stands for the set that we form. @fig:venn-two shows the four operations.

::: figure fig:venn-two {fig=f1-venn-two width=1.0}
The operations on two sets $A$ and $B$ in a universal set $U$. (a) The union. (b) The intersection. (c) The difference $A \setminus B$: the part of $A$ outside $B$. (d) The complement of $A$: the part of $U$ outside $A$.
:::

The complement depends on the universal set. With $U = \mathbb{Z}$, the complement of $\mathbb{N}$ is the set of the negative integers $\{-1, -2, -3, \dots\}$. With $U = \mathbb{R}$, the complement of $\mathbb{N}$ also holds $\tfrac12$, $\pi$ and all the other real numbers that are not natural numbers. So we always say what $U$ is. Two facts hold for each $A \subseteq U$: $(A^{c})^{c} = A$, since "not not in $A$" means "in $A$", and $A \setminus B = A \cap B^{c}$ when $B \subseteq U$ also.

## Three sets

With three sets $A$, $B$ and $C$, each element of $U$ has eight possible patterns: in $A$ or not, in $B$ or not, in $C$ or not, and $2 \cdot 2 \cdot 2 = 8$. A Venn diagram of three discs cuts $U$ into eight regions, one for each pattern, as @fig:venn-three shows. Each set that we build from $A$, $B$ and $C$ by the operations is a union of some of the eight regions.

::: figure fig:venn-three {fig=f1-venn-three width=0.5}
Three sets in a universal set $U$ cut it into eight regions: 1, 2, 3 are in exactly one set, 4, 5, 6 in exactly two, 7 in all three (shaded), and 8 in none.
:::

For example, $A \cap B$ consists of the regions 4 and 7, and $(A \cap B) \setminus C$ is region 4. The set $A \cup B \cup C$ consists of the regions 1 to 7, and its complement is region 8. Here we wrote $A \cup B \cup C$ without brackets. The next section shows that $(A \cup B) \cup C = A \cup (B \cup C)$, so the brackets do not matter.

::: check chk:sets-operations
1. Let $U = \{1, 2, \dots, 10\}$, $A = \{1, 2, 3, 4, 5\}$ and $B = \{2, 4, 6, 8, 10\}$. Find $A \cup B$, $A \cap B$, $A \setminus B$, $B \setminus A$ and $A^{c}$.
2. Find $(0, 5) \cap [3, 8)$ and $(0, 5) \setminus [3, 8)$.
3. Which regions of @fig:venn-three make up $A \setminus (B \cup C)$? Which make up $(A \cup B) \cap C$?
:::
