---
title: "Comprehension over all sets"
---

$\mathsf{ID}_1$ has the least fixed points as new signs. In second-order arithmetic one can *define* them. This section connects both views and goes one step further, to $\Pi^1_1\text{-}\mathsf{CA}_0$ (@def:soar-pi-one-one). Except for the first step, its results are taken from the literature and not proved here.

## One definition and many

Let $A(P, x)$ be a positive formula. The view from outside of @eq:impd-outside is the formula
$$ \forall Z \, \bigl( \forall y \, ( A(Z, y) \rightarrow y \in Z ) \rightarrow x \in Z \bigr) . $$ {#eq:impd-pi11-fixed}
It is a $\Pi^1_1$ formula. So the axiom of **Π¹₁ comprehension** gives the set $I$ of all $x$ with this property. This set is closed. If $A(I, x)$ holds and $Z$ is a closed set, then $I \subseteq Z$, so $A(Z, x)$ holds since $A$ is positive, and $x \in Z$. It is also contained in each closed *set*. If a formula $F$ defines a set, then the schema @eq:impd-id-least holds for $F$. Here this is so for all formulas of $\mathsf{ID}_1$: they have no quantifier over sets, so $\{ x : F(x) \}$ exists by arithmetical comprehension.

One use of [[pi11-comprehension]] without parameters gives one inductive definition. In fact the theory with comprehension only for $\Pi^1_1$ formulas without parameters proves no more about the sets $I_A$ than $\mathsf{ID}_1$ [@freund2022, Theorem 4.5]. With parameters we can go on. The set $I$ may occur in the next formula $A_2(P, x)$, and its fixed point may occur in $A_3$. For each number $n$ we get a theory $\mathsf{ID}_n$ of $n$ definitions, each of which may use the sets before it. Let $\mathsf{ID}_{< \omega}$ be all of them together.

::: theorem thm:impd-pi11 (The ordinal of Π¹₁-CA₀) {lean="none: stated without proof"}
$\Pi^1_1\text{-}\mathsf{CA}_0$ and $\mathsf{ID}_{< \omega}$ have the same proof-theoretic ordinal, $\psi_0(\Omega_\omega)$.
:::

This is a part of Theorem 5.13 of the survey [@rathjensieg2024], and it is not proved here. The ordinal needs more names. Let $\Omega_1 = \Omega$, let $\Omega_{n + 1}$ be the first ordinal of a larger cardinality than $\Omega_n$, and let $\Omega_\omega$ be their limit. The rules now have all these ordinals as signs, and a collapsing function for each $\Omega_n$ with values below it. The function for $\Omega_1$ is $\psi_0$. The survey writes $\psi_{\Omega_1}$, and it is not the same function as our $\psi$. With one sign $\Omega$ all names end at $\varepsilon_{\Omega + 1}$, but $\Omega_2$ gives a name to a larger ordinal, and the climb can go on.

## Trees with gaps

Is there a theorem about finite objects that $\Pi^1_1\text{-}\mathsf{CA}_0$ does not prove? For $\mathsf{ATR}_0$ it was the theorem of Kruskal (@sec:pdic-kruskal). H. Friedman found a stronger one. The trees now have labels, and an embedding has to respect them also at the nodes that it leaves out.

Let $N \ge 1$. We take finite rooted trees whose nodes have labels from $\{ 0, \dots, N - 1 \}$. The children of a node have no order. *Gap embeddability* $S \trianglelefteq T$ is defined by recursion [@freund2022, Definition 2.2]. It holds in two cases:

1. the roots have the same label, and the child subtrees of $S$ can be sent to *different* child subtrees of $T$ such that $S_i \trianglelefteq T_j$ for each $S_i$ and its image $T_j$;
2. the label of the root of $S$ is at most the label of the root of $T$, and $S \trianglelefteq T_i$ for some child subtree $T_i$ of $T$.

For $N = 1$ this is @lem:pdic-embedding-children. In general the condition in case 2 says something about each node of $T$ that is passed on the way: its label must not be smaller than the label of the node that we still have to place.

::: example ex:impd-gap (A gap that is too low)
Let $S$ be the path with the labels 1, 1 from the root on, and let $T$ be the path with the labels 1, 0, 1. If we ask only for equal labels, $S$ is embeddable: root to root, and leaf to leaf. But $S \trianglelefteq T$ is false. In case 1 we would need that the tree with one node 1 goes into the path 0, 1. The labels of the roots differ, and in case 2 we would need $1 \le 0$. In case 2 for $S$ itself we would need that $S$ goes into the path 0, 1, and this fails in the same way.

If the middle label of $T$ is 1, then $S \trianglelefteq T$ holds.
:::

The *theorem with gaps* says: for each $N$, these trees with $\trianglelefteq$ are a well-quasi-order. So each infinite sequence of trees has $i < j$ with $T_i \trianglelefteq T_j$. It is due to Friedman, and a proof is in [@freund2022, Theorem 2.6]. The following three facts are not proved here.

- For each single $N$, $\Pi^1_1\text{-}\mathsf{CA}_0$ proves the theorem for $N$ [@freund2022, Remark 2.7].
- It does not prove the theorem for all $N$ at once. This is a result of Friedman [@freund2022, Remark 2.7]. Simpson has written it up [@simpson1985].
- With comprehension only for $\Pi^1_1$ formulas *without* parameters, $N = 2$ is already too much [@freund2022, Corollary 7.4]. The reason is the ordinal of this chapter: one can write the notations of @sec:impd-notation, in Freund's form, as trees with the labels 0 and 1.

The same limit holds for a famous theorem of N. Robertson and P. Seymour: each infinite sequence of finite graphs has $i < j$ such that $G_i$ is a minor of $G_j$, that is, comes from it by deleting nodes and edges and contracting edges. Friedman, Robertson and Seymour showed that $\Pi^1_1\text{-}\mathsf{CA}_0$ does not prove it [@friedmanrobertsonseymour1987]. This is not proved here either [@freund2022, Remark 2.7].

::: check chk:impd-pi11

1. In which step of the argument for @eq:impd-pi11-fixed did we use that $A$ is positive?
2. Let $S$ be the path with the labels 0, 1 and $T$ the path with the labels 0, 1, 0, 1. Is $S \trianglelefteq T$? Is it so for the path 0, 0, 1 in the place of $T$?
3. "For each $N$ the theory proves the theorem for $N$, but it does not prove the theorem for all $N$." Why is this not a contradiction?
:::
