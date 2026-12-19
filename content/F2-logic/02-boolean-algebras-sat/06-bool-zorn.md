---
title: Ultrafilters in general
---

## The ultrafilter lemma by Zorn's lemma {#sec:bool-zorn-link link=A2}

This section links the chapter to [[zorns-lemma|Zorn's lemma]] of A2 (@thm:fld-zorn), and the rest of the book does not depend on it, except for one use in Chapter 8. It removes the condition "countable" from @lem:bool-ultrafilter-exists, and so from Stone's theorem.

::: theorem thm:bool-ultrafilter-lemma (Ultrafilter lemma)
Let $B$ be a Boolean algebra. Each proper filter $F$ of $B$ is contained in an ultrafilter.
:::

::: proof
Let $P$ be the set of the proper filters of $B$ that contain $F$, ordered by $\subseteq$. It is not empty, since $F \in P$. Let $C$ be a nonempty chain in $P$ and $G$ the union of its members. Two elements of $G$ lie in members $G_1$ and $G_2$ of $C$, and one of these contains the other since $C$ is a chain. So both elements lie in one proper filter of $C$, and the conditions of a filter hold for $G$. Also $0 \notin G$. So $G \in P$, and $G$ is an upper bound of $C$. By Zorn's lemma $P$ has a maximal element $U$. A proper filter $U_1 \supseteq U$ also contains $F$, so it lies in $P$, and $U_1 = U$ by maximality. So $U$ is an ultrafilter.
:::

::: lean thm:bool-ultrafilter-lemma
:::

With @thm:bool-stone, each Boolean algebra is isomorphic to an algebra of sets. The proof of @lem:bool-ultrafilter-exists made a list of decisions; Zorn's lemma replaces the list, and it gives no method to find $U$.

Apply the lemma to the filter of the cofinite subsets of an infinite set $I$ in $\mathcal{P}(I)$. It gives an ultrafilter $U$ that contains each cofinite set. No finite set lies in $U$, since its complement does. So $U$ is not the principal filter $\{A : i \in A\}$ of a point $i$: it is a non-principal ultrafilter. The proof gives no description of such an ultrafilter of $\mathcal{P}(\mathbb{N})$, but they exist, and Chapter 8 builds ultraproducts with them.
