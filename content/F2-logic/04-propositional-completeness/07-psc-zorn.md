---
title: Trees and Zorn's lemma
---

## König's lemma for graphs and Lindenbaum's lemma for any set {#sec:psc-zorn-link link=D1,A2}

This section links the chapter to the trees of D1 and to [[zorns-lemma|Zorn's lemma]] of A2. The rest of the book does not depend on it, except Chapter 7, which uses the second part for languages of any size.

König's lemma holds for the [[rooted-tree|rooted trees]] of D1 (@def:rooted-tree) in place of the trees of binary strings. Let $T$ be a rooted tree with infinitely many vertices in which each vertex has finitely many children. Call a vertex big if infinitely many vertices lie below it, that is, have it on their path to the root. The root is big. A big vertex $u$ has finitely many children, and each vertex below $u$ other than $u$ lies below one child. A finite union of finite sets is finite, so some child of $u$ is big. Starting at the root and choosing a big child at each step gives an infinite path. When the vertices are countable, we choose the first big child in a fixed list of the vertices, as the proof of @thm:psc-konig chose $0$ before $1$. For larger trees the choice at each step uses the axiom of choice.

The condition on the children cannot be dropped. Let the root have the children $c_1, c_2, \dots$, and let a path of $n$ vertices hang from $c_n$. This tree is infinite, and each path from the root is finite. A tree of binary strings is the case of at most two children. In the tree of tilings at the end of @sec:psc-konig, a set of $k$ tiles gives a node at most $k^N$ children, where $N$ is the number of new cells of the next square.

Lindenbaum's lemma holds for any set of variables, countable or not. The formulas are built as in Chapter 1, from a set $V$ of variables of any size, and the rules and the definitions of this chapter are unchanged.

::: theorem thm:psc-lindenbaum-zorn (Lindenbaum's lemma for any set of variables)
Let the variables form any set $V$. Each consistent set of formulas is contained in a maximal consistent set.
:::

::: proof
Let $\Gamma$ be consistent, and let $P$ be the set of the consistent sets that contain $\Gamma$, ordered by $\subseteq$. It is not empty, since $\Gamma \in P$. Let $C$ be a nonempty [[chain-in-order|chain]] in $P$ (@def:fld-chain), and let $U$ be the union of its members. If $U \vdash \bot$, then a finite subset $\{\psi_1, \dots, \psi_k\}$ of $U$ derives $\bot$. Each $\psi_i$ lies in a member $C_i$ of $C$, and since $C$ is a chain, one of $C_1, \dots, C_k$ contains the others. That member derives $\bot$ by weakening, which is false. So $U$ is consistent, $U \in P$, and $U$ is an upper bound of $C$. By Zorn's lemma (@thm:fld-zorn), $P$ has a maximal element $\Gamma^*$. If $\Gamma^* \cup \{\varphi\}$ were consistent for some $\varphi \notin \Gamma^*$, it would be a larger member of $P$. So $\Gamma^*$ is maximal consistent.
:::

::: lean thm:psc-lindenbaum-zorn
:::

The proofs of the truth lemma, of completeness and of compactness do not use that $V$ is countable. With @thm:psc-lindenbaum-zorn in place of @thm:psc-lindenbaum, they hold for any set of variables. Then the map of @ex:psc-four-colors can have any number of countries, and an infinite graph can be colored with $k$ colors when each of its finite subgraphs can (@exr:psc-three-colors). Chapter 7 uses the same proof for first-order languages of any size.
