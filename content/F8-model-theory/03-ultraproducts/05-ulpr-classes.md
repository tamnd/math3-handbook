---
title: Which classes have axioms
---

The groups, the fields of characteristic 0 and the dense linear orders are classes that a set of sentences describes. This section finds out which classes of structures have such a description. The answer mentions no sentence: it uses two operations that lead from structures to structures.

## Two operations

A class $\mathcal{C}$ of $\mathcal{L}$-structures is *closed under ultraproducts* if each ultraproduct of members of $\mathcal{C}$ is in $\mathcal{C}$, for all nonempty index sets and all ultrafilters. It is *closed under elementary equivalence* if $\mathfrak{M} \in \mathcal{C}$ and $\mathfrak{N} \equiv \mathfrak{M}$ imply $\mathfrak{N} \in \mathcal{C}$. Isomorphic structures are elementarily equivalent, so the second property contains closure under isomorphism. A class is axiomatizable if it is the class of all models of a set of sentences (@def:dfn-axiomatizable).

::: theorem thm:ulpr-elementary-class (Classes that have axioms)
A class $\mathcal{C}$ of $\mathcal{L}$-structures is axiomatizable if and only if it is closed under ultraproducts and under elementary equivalence.
:::

::: figure fig:ulpr-classes {fig=f8-ulpr-classes width=0.9}
A structure $\mathfrak{M}$ that satisfies all sentences that are true in the whole class $\mathcal{C}$. For each finite set $\Delta$ of sentences that are true in $\mathfrak{M}$ there is a member $\mathfrak{N}_\Delta$ of $\mathcal{C}$ with the same sentences. The first operation leads to an ultraproduct $\mathfrak{N}$ of these members, and the second one to $\mathfrak{M}$. Only three of the members are drawn.
:::

::: proof
Let $\mathcal{C}$ be the class of the models of $T$. By the theorem of Łoś, an ultraproduct of models of $T$ is a model of $T$. A structure that is elementarily equivalent to a model of $T$ is a model of $T$.

Conversely, let $\mathcal{C}$ be closed under both operations. Let $T$ be the set of all sentences that are true in each member of $\mathcal{C}$. Then all members of $\mathcal{C}$ are models of $T$. We show that each model $\mathfrak{M}$ of $T$ is in $\mathcal{C}$, as in @fig:ulpr-classes.

Let $I$ be the set of the finite subsets of $\operatorname{Th}(\mathfrak{M})$. For each $\Delta \in I$ there is a member of $\mathcal{C}$ in which all sentences of $\Delta$ are true. Otherwise the negation of the conjunction of $\Delta$ is true in each member of $\mathcal{C}$. Then it belongs to $T$, and it is true in $\mathfrak{M}$, against $\Delta \subseteq \operatorname{Th}(\mathfrak{M})$. Choose such a member $\mathfrak{N}_\Delta$ for each $\Delta$.

For $\sigma \in \operatorname{Th}(\mathfrak{M})$ let $X_\sigma = \{\Delta \in I : \sigma \in \Delta\}$. Finitely many of these sets have a common element, so by @lem:lsk-fip there is an ultrafilter $U$ on $I$ that contains all of them. Let $\mathfrak{N} = \prod_{\Delta \in I} \mathfrak{N}_\Delta / U$. For $\Delta \in X_\sigma$ the sentence $\sigma$ is true in $\mathfrak{N}_\Delta$, so $\sigma$ is true in $\mathfrak{N}$. Hence $\mathfrak{N}$ satisfies each sentence of $\operatorname{Th}(\mathfrak{M})$, and $\mathfrak{N} \equiv \mathfrak{M}$. Now $\mathfrak{N} \in \mathcal{C}$ by the first closure property, and $\mathfrak{M} \in \mathcal{C}$ by the second.
:::

The index set $I$ is a set, although $\mathcal{C}$ can be a proper class: its elements are finite sets of sentences. The empty class is allowed too. It is closed under both operations, and $\neg \exists x \, (x = x)$ is an axiom for it.

::: corollary cor:ulpr-finite-axioms (Finitely many axioms)
Let $\mathcal{C}$ be a class of $\mathcal{L}$-structures, and let $\mathcal{C}'$ be the class of the $\mathcal{L}$-structures that are not in $\mathcal{C}$. Then $\mathcal{C}$ is the class of the models of one sentence if and only if both $\mathcal{C}$ and $\mathcal{C}'$ are closed under ultraproducts and under elementary equivalence.
:::

::: proof
If $\mathcal{C}$ is the class of the models of $\sigma$, then $\mathcal{C}'$ is the class of the models of $\neg \sigma$, and the theorem applies to both.

Conversely, let $\mathcal{C}$ be the class of the models of $T$, and $\mathcal{C}'$ the class of the models of $T'$, by the theorem. No structure is a model of $T \cup T'$. By compactness there is a finite $T_0 \subseteq T$ such that $T_0 \cup T'$ has no model. Let $\sigma$ be the conjunction of $T_0$, or $\forall x \, (x = x)$ if $T_0$ is empty. Each member of $\mathcal{C}$ is a model of $\sigma$. A model of $\sigma$ is no model of $T'$, so it is not in $\mathcal{C}'$, and hence it is in $\mathcal{C}$.
:::

A finite list of axioms can be written as one sentence, their conjunction. For example, the class of all infinite sets has the axioms $\lambda_n$ of @prop:fol-at-least-n, and no finite list. Its complement, the finite sets, is not closed under ultraproducts by @thm:ulpr-size-countable.

## Classes without axioms

To show that a class has no axioms, we look for an ultraproduct of members that is not a member.

::: example ex:ulpr-no-axioms (Torsion groups and well-orders)
In a *torsion group* each element has finite order. The groups $\mathbb{Z}/n$ for $n \geq 1$ are torsion groups. In the ultraproduct $\prod_{n \geq 1} (\mathbb{Z}/n) / U$ with a nonprincipal $U$, let $e$ be the class of the function with the value $1$ at each $n$. For $k \geq 1$ we have $k \cdot 1 = 0$ in $\mathbb{Z}/n$ only if $n$ divides $k$, so only for finitely many $n$. Hence $k e \neq 0$ for each $k \geq 1$, and torsion groups have no axioms.

Each finite linear order is a well-order. Let $L_n = \{0 < 1 < \dots < n - 1\}$ for $n \geq 1$, and let $L = \prod_{n \geq 1} L_n / U$ with a nonprincipal $U$. For $k \in \mathbb{N}$ let $z_k(n) = n - 1 - k$ if $n > k$, and $z_k(n) = 0$ otherwise. Then $[z_0] > [z_1] > [z_2] > \cdots$ is an infinite descending sequence in $L$. So $L$ is no well-order, and well-orders have no axioms.
:::

The third example is a graph that we can describe completely.

::: example ex:ulpr-cycles (An ultraproduct of cycles)
For $n \geq 3$ let $C_n$ be the cycle with the vertices $0, 1, \dots, n - 1$, in which $x$ and $y$ are joined if $y = x \pm 1$ modulo $n$. Let $G = \prod_{n \geq 3} C_n / U$ with a nonprincipal $U$.

A sentence says that each vertex has exactly two neighbors, and it is true in each $C_n$. For $k \geq 3$ a sentence says that there is no cycle with $k$ vertices, and it is true in $C_n$ for all $n > k$. So in $G$ each vertex has exactly two neighbors, and there is no cycle. If we start at a vertex and walk on in both directions, we never come back. So each connected component of $G$ is a path that is infinite in both directions, as in @fig:ulpr-cycles.

A component is countable, and $G$ has $2^{\aleph_0}$ vertices by @thm:ulpr-size-countable. So $G$ has $2^{\aleph_0}$ components. In particular $G$ is not connected, and connected graphs have no axioms. Note that the description of $G$ does not depend on $U$, up to isomorphism.
:::

::: figure fig:ulpr-cycles {fig=f8-ulpr-cycles width=0.95}
Cycles with 4, 6, 9 and 13 vertices, and to the right a few of the components of an ultraproduct $G$ of cycles. A small piece of a large cycle looks like a piece of a path. In $G$ each component is a whole path without ends. The picture shows four of the $2^{\aleph_0}$ components, and no edge joins two of them.
:::

Where does the connection between two vertices of $G$ go? The vertices $[a]$ and $[b]$ with $a(n) = 0$ and $b(n) = \lfloor n/2 \rfloor$ are joined by a path in each $C_n$, but its length $\lfloor n/2 \rfloor$ is not bounded. A sentence can ask for a path of length at most 100, and no sentence can ask for a path of some finite length.

::: check chk:ulpr-classes
1. Is the class of all finite groups closed under elementary equivalence? Is it closed under ultraproducts?
2. The class of the fields of characteristic 0 is axiomatizable. Use $\mathbb{K}$ to show that no single sentence is an axiom for it, together with the axioms of fields.
3. Why must the proof of @thm:ulpr-elementary-class use an ultrafilter that contains all the sets $X_\sigma$, and not any ultrafilter on $I$?
:::
