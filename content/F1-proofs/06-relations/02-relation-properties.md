---
title: Reflexive, symmetric, antisymmetric and transitive relations
---

Four properties of a relation on a set appear again and again. Each one is a statement with "for all", so you prove it with an arbitrary element and you disprove it with one counterexample. In this section $R$ is a relation on a set $A$.

## The four properties

::: definition def:reflexive (Reflexive relation)
The relation $R$ is **reflexive** if $a \mathrel{R} a$ for each $a \in A$.
:::

::: lean def:reflexive
:::

::: definition def:rel-symmetric (Symmetric relation)
The relation $R$ is **symmetric** if for all $a, b \in A$, $a \mathrel{R} b$ implies $b \mathrel{R} a$.
:::

::: lean def:rel-symmetric
:::

::: definition def:antisymmetric (Antisymmetric relation)
The relation $R$ is **antisymmetric** if for all $a, b \in A$, $a \mathrel{R} b$ and $b \mathrel{R} a$ together imply $a = b$.
:::

::: lean def:antisymmetric
:::

::: definition def:transitive (Transitive relation)
The relation $R$ is **transitive** if for all $a, b, c \in A$, $a \mathrel{R} b$ and $b \mathrel{R} c$ together imply $a \mathrel{R} c$.
:::

::: lean def:transitive
:::

Each property has a picture in the directed graph, and @fig:relation-properties shows one relation with each property.

- Reflexive: each dot has a loop. In the table, the diagonal holds only ones.
- Symmetric: each arrow between two dots has an arrow back. The table is the same after a reflection in the diagonal.
- Antisymmetric: no two different dots have arrows in both directions.
- Transitive: whenever two arrows make a path $a \to b \to c$, there is also the shortcut $a \to c$.

::: figure fig:relation-properties {fig=f1-relation-properties width=0.95}
Four relations on $\{1, 2, 3\}$, one with each property. (a) A loop at each dot. (b) Each arrow has an arrow back. (c) No two dots have arrows both ways, and a loop is allowed. (d) The path $1 \to 2 \to 3$ has the shortcut $1 \to 3$.
:::

## Examples

The table lists the properties of some relations that you know. In each row, "yes" means that the property holds for all elements.

| Relation | Set | Reflexive | Symmetric | Antisymmetric | Transitive |
| --- | --- | --- | --- | --- | --- |
| $a = b$ | any set | yes | yes | yes | yes |
| $a < b$ | $\mathbb{R}$ | no | no | yes | yes |
| $a \leq b$ | $\mathbb{R}$ | yes | no | yes | yes |
| $a$ divides $b$ | positive integers | yes | no | yes | yes |
| $a$ divides $b$ | $\mathbb{Z}$ | yes | no | no | yes |
| $S \subseteq T$ | $\mathcal{P}(X)$ | yes | no | yes | yes |
| $\lvert a - b \rvert \leq 1$ | $\mathbb{R}$ | yes | yes | no | no |
| $a$ is a sibling of $b$ | people | no | yes | no | no |

Some entries need a word. The relation $<$ is antisymmetric because "$a < b$ and $b < a$" is never true, so the implication in @def:antisymmetric holds with a false premise (Chapter 1). Divisibility on the integers is not antisymmetric, since $2$ divides $-2$ and $-2$ divides $2$, but $2 \neq -2$. On the positive integers this cannot happen, as the next example shows. The relation $\lvert a - b \rvert \leq 1$ is not transitive: $\lvert 0 - 1 \rvert \leq 1$ and $\lvert 1 - 2 \rvert \leq 1$, but $\lvert 0 - 2 \rvert = 2$.

## Proofs and counterexamples

The four definitions give templates, in the same way as the definitions of injective and surjective did in Chapter 5.

- To prove that $R$ is transitive: let $a, b, c \in A$ with $a \mathrel{R} b$ and $b \mathrel{R} c$, and deduce $a \mathrel{R} c$.
- To prove that $R$ is not transitive: find three elements with $a \mathrel{R} b$ and $b \mathrel{R} c$ but not $a \mathrel{R} c$.

The other three properties work in the same way.

::: example ex:rel-divides-order (Divisibility on the positive integers)
Let $A$ be the set of the positive integers, and let $a \mathrel{D} b$ mean that $a$ divides $b$.

- Reflexive: $a = a \cdot 1$, so $a \mathrel{D} a$.
- Transitive: let $a \mathrel{D} b$ and $b \mathrel{D} c$. Then $b = ak$ and $c = bl$ for some integers $k$ and $l$. So $c = (ak)l = a(kl)$, and $kl$ is an integer. Hence $a \mathrel{D} c$.
- Antisymmetric: let $a \mathrel{D} b$ and $b \mathrel{D} a$. Then $b = ak$ and $a = bl$, and $k, l$ are positive because $a$ and $b$ are. So $a = akl$, hence $kl = 1$, hence $k = l = 1$ and $a = b$.
- Not symmetric: $1 \mathrel{D} 2$, but 2 does not divide 1.
:::

The proof of antisymmetry used that $a$ and $b$ are positive. This is where the proof fails on $\mathbb{Z}$, where $k = l = -1$ is possible.

::: pitfall pit:rel-symmetric-transitive (Symmetric and transitive is not reflexive)
Here is a wrong proof that a symmetric and transitive relation is reflexive. "Let $a \in A$. Take $b$ with $a \mathrel{R} b$. By symmetry $b \mathrel{R} a$. By transitivity, from $a \mathrel{R} b$ and $b \mathrel{R} a$ we get $a \mathrel{R} a$." The mistake is the second step: there may be no $b$ with $a \mathrel{R} b$. For example, the relation $\{(1, 1)\}$ on $\{1, 2\}$ is symmetric and transitive, but it is not reflexive, since $(2, 2)$ is missing. The proof does show something true: if each $a$ is related to at least one element, then a symmetric and transitive relation is reflexive.
:::

::: remark rem:rel-antisymmetric-not-opposite (Antisymmetric is not "not symmetric")
"Antisymmetric" does not mean "not symmetric". Equality is both symmetric and antisymmetric. The relation $\{(1, 2), (2, 1), (1, 3)\}$ on $\{1, 2, 3\}$ is neither: it has the pair $(1, 2)$ and its mirror $(2, 1)$, so it is not antisymmetric, and it has $(1, 3)$ but not $(3, 1)$, so it is not symmetric.
:::

::: check chk:rel-properties
1. Which of the four properties does the relation $\{(1, 1), (1, 2), (2, 1), (2, 2), (3, 3)\}$ on $\{1, 2, 3\}$ have?
2. On $\mathbb{Z}$, let $a \mathrel{R} b$ mean that $a + b$ is even. Prove that $R$ is reflexive, symmetric and transitive.
3. Is the empty relation on a nonempty set reflexive? Symmetric? Transitive?
:::
