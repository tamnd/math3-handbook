---
title: Relations as sets of pairs
---

Take the numbers 1 to 6 and ask, for each pair, whether the first number divides the second. The number 2 divides 6, but 6 does not divide 2. The number 1 divides each of the six numbers. To record all the answers, it is enough to list the pairs $(a, b)$ for which the answer is yes. This list is the relation.

## The definition

::: definition def:relation (Relation)
Let $A$ and $B$ be sets. A **relation** from $A$ to $B$ is a subset $R$ of the Cartesian product $A \times B$. When $(a, b) \in R$ we write $a \mathrel{R} b$ and say that $a$ is related to $b$. A relation from $A$ to $A$ is a relation on $A$.
:::

::: lean def:relation
:::

So a relation is a set of ordered pairs, nothing more. The definition does not ask for a formula or a rule. Any subset of $A \times B$ is a relation, also the empty set and the whole product. In practice we often give a relation by a condition, and then $R$ is the set of the pairs that satisfy the condition.

::: example ex:rel-divides (Divisibility on six numbers)
Let $A = \{1, 2, 3, 4, 5, 6\}$, and let $a \mathrel{D} b$ mean that $a$ divides $b$. Then $D$ is the set of the 14 pairs
$$ \begin{gathered} (1,1), (1,2), (1,3), (1,4), (1,5), (1,6), (2,2), (2,4), (2,6), \\ (3,3), (3,6), (4,4), (5,5), (6,6) . \end{gathered} $$
For example $2 \mathrel{D} 4$ holds and $4 \mathrel{D} 2$ fails.
:::

::: example ex:rel-everyday (Relations you know)
1. The relation $<$ on $\mathbb{R}$ is the set of the pairs $(x, y)$ with $x < y$. In the plane it is the half plane above the line $y = x$.
2. On the power set $\mathcal{P}(X)$ of a set $X$, inclusion is the relation of the pairs $(S, T)$ with $S \subseteq T$.
3. Let $P$ be the set of the people in a town and $L$ the set of its languages. "Person $p$ speaks language $\ell$" is a relation from $P$ to $L$. One person can speak several languages, or none.
4. On any set $A$, equality is the relation $\{(a, a) : a \in A\}$. We call it the diagonal of $A$ and write $\Delta_A$.
:::

## Tables and directed graphs

A relation on a small finite set has two good pictures. In a table, row $a$ and column $b$ hold a 1 when $a \mathrel{R} b$ and a 0 when not. @fig:relation-grid shows the relation of @ex:rel-divides in this form.

::: figure fig:relation-grid {fig=f1-relation-grid width=0.42}
The relation "$a$ divides $b$" on $\{1, \dots, 6\}$ as a table. The entry in row $a$ and column $b$ is 1 when $a$ divides $b$. The shaded diagonal holds only ones, since each number divides itself.
:::

In a directed graph, each element is a dot, and there is an arrow from $a$ to $b$ when $a \mathrel{R} b$. A pair $(a, a)$ becomes a small loop at $a$. @fig:relation-digraph draws the same relation as a directed graph.

::: figure fig:relation-digraph {fig=f1-relation-digraph width=0.42}
The relation "$a$ divides $b$" on $\{1, \dots, 6\}$ as a directed graph. Arrows leave 1 toward every other number, and each number has a loop, since it divides itself.
:::

The three forms carry the same information. The list of pairs is the definition. The table is good for a computer, and later it becomes a matrix. The graph is good for the eye: the properties of the next section become visible as patterns of arrows.

## Functions are relations

By @def:graph-of-function, a function $f \colon A \to B$ has a graph $\Gamma_f$, a subset of $A \times B$. So the graph of each function is a relation from $A$ to $B$. Which relations come from functions? Exactly those in which each $a \in A$ is related to exactly one $b \in B$. In the directed graph, exactly one arrow leaves each element of $A$. Relations are more general than functions: an element may have many arrows or none.

## The inverse relation

Each relation can be read backwards.

::: example ex:rel-inverse (Reading a relation backwards)
For a relation $R$ from $A$ to $B$, the inverse relation is
$$ R^{-1} = \{(b, a) \in B \times A : (a, b) \in R\} . $$
So $b \mathrel{R^{-1}} a$ means $a \mathrel{R} b$. The inverse of $<$ on $\mathbb{R}$ is $>$. The inverse of "$a$ divides $b$" is "$b$ is a multiple of $a$". The inverse of "$p$ speaks $\ell$" is "$\ell$ is spoken by $p$". In a directed graph, you get $R^{-1}$ when you turn each arrow round, and in a table, when you exchange rows and columns.
:::

Each relation has an inverse relation, but a function has an inverse function only when it is bijective (@thm:bijective-iff-inverse). The inverse relation of the graph of a function is always a relation, but usually it is not the graph of a function.

::: check chk:rel-pairs
1. Let $A = \{1, 2, 3\}$ and let $a \mathrel{R} b$ mean $a < b$. Write $R$ as a set of pairs. How many pairs does $A \times A$ have, and how many of them lie in $R$?
2. How many relations are there on a set with 2 elements?
3. Let $R = \{(1, 2), (2, 2), (3, 1)\}$ on $\{1, 2, 3\}$. Write $R^{-1}$. Is $R$ the graph of a function from $\{1, 2, 3\}$ to itself? Is $R^{-1}$?
:::
