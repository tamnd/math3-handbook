---
title: Products and relations as sets
---

In F1 the Cartesian product $A \times B$ was the set of all pairs $(a, b)$ with $a \in A$ and $b \in B$ (@def:cartesian-product). Now the pairs are sets, so we must ask whether the collection of these pairs is a set. No axiom of Chapter 1 forms it directly. Separation can cut it out of a larger set, if we find a set that contains all the pairs. The power set axiom gives one.

## The product

::: proposition prop:zrel-product-set (The product is a set)
For all sets $A$ and $B$ there is exactly one set whose elements are the pairs $(a, b)$ with $a \in A$ and $b \in B$.
:::

::: proof
Let $a \in A$ and $b \in B$. Then $\{a\}$ and $\{a, b\}$ are subsets of $A \cup B$, so they are elements of $\mathcal{P}(A \cup B)$. So $(a, b) = \{\{a\}, \{a, b\}\}$ is a subset of $\mathcal{P}(A \cup B)$, and an element of $\mathcal{P}(\mathcal{P}(A \cup B))$. Separation with the formula $\exists a \in A \; \exists b \in B \; z = (a, b)$ cuts out of this set the elements $z$ that are pairs of this kind. By extensionality there is only one such set.
:::

::: lean prop:zrel-product-set
:::

::: definition def:zrel-product (Product)
The *product* of the sets $A$ and $B$ is the set of @prop:zrel-product-set:
$$ A \times B = \{z \in \mathcal{P}(\mathcal{P}(A \cup B)) : \exists a \in A \; \exists b \in B \; z = (a, b)\} . $$
:::

::: lean def:zrel-product
:::

The proof uses five axioms: pairing and union for $A \cup B$, power set twice, separation once, and extensionality for uniqueness. @fig:zrel-product-inside shows the sizes for a small case. The set $\mathcal{P}(\mathcal{P}(A \cup B))$ is large, and the product is a small part of it.

::: figure fig:zrel-product-inside {fig=f3-zrel-product-inside width=0.95}
The product inside a double power set, for $A = \{a, b\}$ and $B = \{c\}$. Left: the eight subsets of $A \cup B = \{a, b, c\}$; the four in the accent colour occur in pairs. Right: $\mathcal{P}(\mathcal{P}(A \cup B))$ has $2^8 = 256$ elements. Separation keeps the two that are pairs $(a, c)$ and $(b, c)$, and drops sets such as $\{\{a\}\}$, which is the pair $(a, a)$ but has $a \notin B$.
:::

::: example ex:zrel-product-small (A small product)
Let $A = \{0, 1\}$ and $B = \{0\}$, with $0 = \emptyset$ and $1 = \{0\}$. Then
$$ A \times B = \{(0, 0), (1, 0)\} = \{\{\{0\}\}, \{\{1\}, \{0, 1\}\}\} . $$
A product of a set with $m$ elements and a set with $n$ elements has $mn$ elements, as in F1 (@prop:sets-product-size), since by @thm:zrel-pair different choices of $a$ and $b$ give different pairs.
:::

## Relations

F1 called a subset of $A \times B$ a relation from $A$ to $B$ (@def:relation). In ZFC we also want to speak of a relation without naming $A$ and $B$ first, so we call any set of pairs a relation.

A *relation* is a set $R$ whose elements are all ordered pairs. We write $x \mathrel{R} y$ for $(x, y) \in R$. Its *domain* and *range* are
$$ \operatorname{dom} R = \{x : \exists y \; (x, y) \in R\}, \qquad \operatorname{ran} R = \{y : \exists x \; (x, y) \in R\} . $$

These are written as classes. Are they sets? Separation needs a set that contains them, and the union axiom gives one. If $(x, y) \in R$, then $\{x, y\} \in (x, y)$, so $\{x, y\} \in \bigcup R$, and then $x, y \in \bigcup \bigcup R$. So
$$ \operatorname{dom} R = \{x \in \textstyle\bigcup \bigcup R : \exists y \; (x, y) \in R\}, $$
and the same with $\operatorname{ran} R$. Both are sets by separation, and $R \subseteq \operatorname{dom} R \times \operatorname{ran} R$.

::: example ex:zrel-union-union (Unions of a relation)
Let $R = \{(0, 1), (1, 2)\}$, with $2 = \{0, 1\}$. The elements of the pairs are $\{0\}$, $\{0, 1\}$, $\{1\}$ and $\{1, 2\}$, so
$$ \textstyle\bigcup R = \{\{0\}, \{0, 1\}, \{1\}, \{1, 2\}\}, \qquad \bigcup \bigcup R = \{0, 1, 2\} . $$
Here $\operatorname{dom} R = \{0, 1\}$ and $\operatorname{ran} R = \{1, 2\}$, and $\bigcup \bigcup R$ is their union. This holds for each relation: one union opens the pairs, and the second union opens the sets $\{x\}$ and $\{x, y\}$.
:::

## Operations on relations

The operations of F1 on relations give sets in the same way. Each new relation is cut out by separation from a product that we already have.

- The *inverse* of $R$ is $R^{-1} = \{(y, x) : (x, y) \in R\}$, a subset of $\operatorname{ran} R \times \operatorname{dom} R$.
- The *composition* of $R$ and $S$ is $S \circ R = \{(x, z) : \exists y \; ((x, y) \in R \wedge (y, z) \in S)\}$, a subset of $\operatorname{dom} R \times \operatorname{ran} S$.
- The *restriction* of $R$ to a set $C$ is $R \restriction C = \{(x, y) \in R : x \in C\}$, a subset of $R$.
- The *image* of $C$ under $R$ is $R[C] = \{y : \exists x \in C \; (x, y) \in R\}$, a subset of $\operatorname{ran} R$.

In each line the set in braces is written as a class, and the words after it name a set that contains it. Separation from that set gives the new relation as a set. This is the pattern of the whole chapter: to show that a collection is a set, find a set that contains it, and cut it out.

## Equivalence relations and quotients

An equivalence relation on $A$ is a relation $E \subseteq A \times A$ that is reflexive, symmetric and transitive, as in F1, Chapter 6. The class of $a \in A$ is $[a] = \{x \in A : x \mathrel{E} a\}$, a subset of $A$ by separation. The quotient set is the set of the classes:
$$ A/E = \{X \in \mathcal{P}(A) : \exists a \in A \; X = [a]\} . $$
Each class is a subset of $A$, so the quotient is cut out of $\mathcal{P}(A)$. This is the step that builds $\mathbb{Z}$ and $\mathbb{Q}$ in Section 2.7, so the quotients of F1 (@def:quotient-set) are sets of ZF.

::: check chk:zrel-relations
1. List the elements of $\{0, 1\} \times \{1\}$ as Kuratowski pairs.
2. For $R = \{(0, 1), (1, 1)\}$, compute $\bigcup R$, $\bigcup \bigcup R$, $\operatorname{dom} R$ and $R^{-1}$.
3. In which set does separation find $R \circ R$ for a relation $R$?
:::
