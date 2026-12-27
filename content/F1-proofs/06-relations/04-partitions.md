---
title: Partitions
---

A teacher divides a class of students into groups for a project. Each student is in a group, no student is in two groups, and no group is empty. The result is a partition of the class. This section shows that partitions and equivalence relations are two ways to describe the same thing.

## The definition

::: definition def:partition (Partition)
A **partition** of a set $A$ is a set $\mathcal{P}$ of subsets of $A$, the blocks of the partition, such that

1. each block is nonempty;
2. two different blocks are disjoint: if $S, T \in \mathcal{P}$ and $S \neq T$, then $S \cap T = \varnothing$;
3. the union of the blocks is $A$: each $a \in A$ lies in some block.
:::

::: lean def:partition
:::

Conditions 2 and 3 together say that each element of $A$ lies in exactly one block.

::: example ex:rel-partitions-small (The partitions of a set of three elements)
The set $\{1, 2, 3\}$ has exactly five partitions:
$$ \begin{gathered} \{\{1\}, \{2\}, \{3\}\}, \quad \{\{1, 2\}, \{3\}\}, \quad \{\{1, 3\}, \{2\}\}, \\ \{\{2, 3\}, \{1\}\}, \quad \{\{1, 2, 3\}\} . \end{gathered} $$
To see that there are no others, count by the size of the largest block. It is 1 in one partition, 2 in three partitions (one for each choice of the pair), and 3 in one partition. The set $\{\{1, 2\}, \{2, 3\}\}$ is not a partition, since the blocks share the element 2. Nor is $\{\{1\}, \{2\}\}$, since it misses 3.
:::

::: example ex:rel-partition-integers (Two partitions of the integers)
The even and the odd integers form a partition of $\mathbb{Z}$ with two blocks. The sets $\{0\}$, $\{1, -1\}$, $\{2, -2\}$, $\{3, -3\}$, and so on, form a partition of $\mathbb{Z}$ with infinitely many blocks.
:::

## Equivalence relations give partitions, and back

::: theorem thm:equivalence-partition (Equivalence relations and partitions)
Let $A$ be a set.

1. If $\sim$ is an equivalence relation on $A$, then the set of its equivalence classes is a partition of $A$.
2. If $\mathcal{P}$ is a partition of $A$, then the relation "$a$ and $b$ lie in the same block of $\mathcal{P}$" is an equivalence relation on $A$, and its classes are the blocks of $\mathcal{P}$.
3. The two constructions undo each other. If you start from $\sim$, form the partition by part 1 and then the relation by part 2, you get $\sim$ back. If you start from $\mathcal{P}$, form the relation and then its classes, you get $\mathcal{P}$ back.
:::

::: proof
1. We check the three conditions of @def:partition for the classes. Each class $[a]$ contains $a$, by @prop:class-equal-or-disjoint, so it is nonempty, and each $a \in A$ lies in a class, namely $[a]$. If two classes are different, then they are disjoint, by part 3 of @prop:class-equal-or-disjoint.

2. Write $a \approx b$ when $a$ and $b$ lie in the same block. Reflexive: $a$ lies in some block, and it lies in the same block as itself. Symmetric: the condition "same block" does not depend on the order of $a$ and $b$. Transitive: let $a, b$ lie in a block $S$ and $b, c$ in a block $T$. Then $b \in S \cap T$, so $S = T$ by condition 2, and $a, c$ lie in the same block $S$.

For the classes, let $a \in A$ and let $S$ be the block of $a$. Then $x \approx a$ means that $x$ lies in the block of $a$, that is, $x \in S$. So the class of $a$ is $S$. Each block is nonempty, so each block contains some $a$ and is the class of that $a$.

3. Start from $\sim$. In the partition into classes, $a$ and $b$ lie in the same block exactly when $[a] = [b]$, that is, when $a \sim b$, by @prop:class-equal-or-disjoint. So the relation of part 2 is $\sim$ again. Start from $\mathcal{P}$. By part 2 the classes of the relation "same block" are the blocks of $\mathcal{P}$, so we get $\mathcal{P}$ back.
:::

::: lean thm:equivalence-partition
:::

So to give an equivalence relation on $A$ is the same as to give a partition of $A$. Sometimes the relation is easier to describe, as for congruences, and sometimes the partition is, as for groups of students.

::: example ex:rel-partition-to-relation (From a partition to its relation)
The partition $\{\{1, 2\}, \{3\}\}$ of $\{1, 2, 3\}$ gives the relation
$$ \{(1, 1), (1, 2), (2, 1), (2, 2), (3, 3)\} . $$
Each block $S$ contributes all the pairs in $S \times S$. In the table of the relation the blocks appear as squares of ones on the diagonal, once you list the elements block by block.
:::

::: corollary cor:rel-count-equivalences (Five equivalence relations)
A set of three elements has exactly five equivalence relations.
:::

::: proof
By @thm:equivalence-partition, the equivalence relations on a set correspond one to one to its partitions. A set of three elements has five partitions, by @ex:rel-partitions-small.
:::

::: lean cor:rel-count-equivalences
:::

The number of partitions of a set of $n$ elements is the Bell number $B_n$. The first values are $B_1 = 1$, $B_2 = 2$, $B_3 = 5$, $B_4 = 15$ and $B_5 = 52$. @exr:rel-five-equivalences asks you to check $B_4 = 15$.

::: check chk:rel-partitions
1. Is $\{\{1, 4\}, \{2\}, \{3, 5\}\}$ a partition of $\{1, 2, 3, 4, 5\}$? Is $\{\{1, 4\}, \{2\}, \{3, 4, 5\}\}$?
2. Write the equivalence relation of the partition $\{\{a\}, \{b, c\}\}$ of $\{a, b, c\}$ as a set of pairs.
3. Which partition of $\mathbb{Z}$ belongs to congruence modulo 2?
:::
