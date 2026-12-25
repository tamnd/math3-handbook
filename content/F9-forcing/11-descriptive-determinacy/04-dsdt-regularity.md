---
title: Category and measure
---

A set of reals can be small in two ways: it can be meagre (@def:baire-meagre), or it can have measure zero (@def:leb-measure-zero). Neither implies the other. But many proofs work for both notions with the same words. In this section one proof shows that analytic sets are well behaved for both. It uses the axiom of choice.

## Good sets up to a small error

::: definition def:dsdt-baire-property (Property of Baire)
A set $A \subseteq X$ has the **property of Baire** if there is an open set $O$ such that the symmetric difference $A \mathbin{\triangle} O$ is meagre.
:::

Each Borel set has this property. An open set has it. If $A \mathbin{\triangle} O$ is meagre, then the complement of $A$ differs from the open set $X \setminus \overline{O}$ by a subset of $(A \mathbin{\triangle} O) \cup (\overline{O} \setminus O)$, and the boundary $\overline{O} \setminus O$ of an open set is nowhere dense. For a countable union we take the union of the open sets.

For the measure we need one fact that belongs to measure theory. The volume N6 constructs measures. Here we take it from the literature [@oxtoby1980; @kechris1995, Section 17].

> *The coin measure.* There is exactly one function $\mu$ on the Borel sets of $\mathcal{C}$ that is countably additive, so $\mu(\bigcup_i B_i) = \sum_i \mu(B_i)$ for disjoint sets $B_0, B_1, \dots$, and that has the value $\mu([s]) = 2^{-\operatorname{len}(s)}$ for each finite sequence $s$ of bits. For each Borel set $B$ and each $\varepsilon > 0$ there is an open set $O \supseteq B$ with $\mu(O) < \mu(B) + \varepsilon$.

So $\mu([s])$ is the probability that a fair coin gives the bits of $s$. A set $A \subseteq \mathcal{C}$ is a *null set* if it is contained in Borel sets of arbitrarily small measure. Then it is contained in a Borel set of measure $0$. A set $A \subseteq \mathcal{C}$ is *measurable* if $A \mathbin{\triangle} B$ is a null set for some Borel set $B$, and then $\mu(A) = \mu(B)$.

This is the same as Lebesgue measurability. The binary digits map $\mathcal{C}$ onto $[0, 1]$, and $[s]$ goes to an interval of the length $2^{-\operatorname{len}(s)}$. Only countably many points have two preimages. A set $A \subseteq [0, 1]$ is Lebesgue measurable if for each $\varepsilon > 0$ there are a closed set $F$ and an open set $O$ with $F \subseteq A \subseteq O$ such that $O \setminus F$ has a measure below $\varepsilon$. Then the union of such sets $F$ for $\varepsilon = 1, 1/2, 1/3, \dots$ is a Borel set that differs from $A$ by a null set. The converse holds because each Borel set can be approximated in this way, by the fact above for the set and its complement.

## One proof for both

Let $\mathcal{I}$ be a family of subsets of $X$. It is a *σ-ideal* if it contains each subset of its members and each countable union of its members. We consider a σ-ideal with two further properties:

1. each member of $\mathcal{I}$ is contained in a Borel set that is in $\mathcal{I}$;
2. each family of pairwise disjoint Borel sets that are not in $\mathcal{I}$ is countable.

A set is *$\mathcal{I}$-measurable* if it differs from some Borel set by a member of $\mathcal{I}$.

::: lemma lem:dsdt-two-ideals (The two cases)
The meagre subsets of $X$ and the null sets of $\mathcal{C}$ are σ-ideals with the properties 1 and 2. For the meagre sets, "$\mathcal{I}$-measurable" means "with the property of Baire".
:::

::: proof
*Meagre sets.* A meagre set is contained in a countable union of closed nowhere dense sets. This gives property 1. For property 2 let $(B_i)_{i \in I}$ be disjoint Borel sets that are not meagre. Choose open sets $O_i$ such that $B_i \mathbin{\triangle} O_i$ is meagre. Then $O_i \ne \emptyset$. For $i \ne j$ the open set $O_i \cap O_j$ is meagre, since $B_i \cap B_j = \emptyset$. So it is empty by the Baire category theorem (@thm:baire-category). Each $O_i$ contains a basic set $[s]$, and there are only countably many of these. So $I$ is countable. The last claim is true since each Borel set has the property of Baire.

*Null sets.* Property 1 is part of the definition. Let $(B_i)_{i \in I}$ be disjoint Borel sets of positive measure. For each $n \ge 1$ at most $n$ of them have a measure of at least $1/n$, since the sum is at most $1$. So $I$ is countable.
:::

::: lemma lem:dsdt-envelope (Envelopes)
Let $\mathcal{I}$ be a σ-ideal on $X$ with the properties 1 and 2. For each set $A \subseteq X$ there is a Borel set $\hat{A} \supseteq A$ such that $\hat{A} \setminus B \in \mathcal{I}$ for each Borel set $B \supseteq A$.
:::

::: proof
By Zorn's lemma there is a maximal family of pairwise disjoint Borel sets that are not in $\mathcal{I}$ and do not meet $A$. It is countable by property 2. Let $\hat{A}$ be the complement of its union. This is a Borel set that contains $A$. Let $B \supseteq A$ be a Borel set. The set $\hat{A} \setminus B$ is Borel, does not meet $A$ and is disjoint from all members of the family. If it were not in $\mathcal{I}$, we could add it to the family.
:::

::: theorem thm:dsdt-baire-property (Analytic sets are regular)
Let $\mathcal{I}$ be a σ-ideal on $\mathcal{N}$ or $\mathcal{C}$ with the properties 1 and 2. Then each analytic set is $\mathcal{I}$-measurable. In particular, each analytic and each coanalytic set of reals has the property of Baire, and each analytic and each coanalytic subset of $\mathcal{C}$ is measurable.
:::

::: proof
Let $A$ be analytic, with a tree $T$ as in @lem:dsdt-tree-form. For $t \in \omega^{<\omega}$ let
$$ A_t = \{x : (x, y) \in [T] \text{ for some } y \supseteq t\} , \qquad C_t = \{x : (x \restriction \operatorname{len}(t), t) \in T\} . $$ {#eq:dsdt-pieces}
Then $A_\emptyset = A$ and $A_t \subseteq C_t$. The set $C_t$ is open and closed, since only finitely many terms of $x$ count. Let $B_t = \hat{A_t} \cap C_t$ with the envelope from @lem:dsdt-envelope. So $B_t$ is a Borel set with $A_t \subseteq B_t \subseteq C_t$.

*The errors.* We have $A_t = \bigcup_n A_{t^\frown n} \subseteq \bigcup_n B_{t^\frown n}$, and the last set is Borel. So by the property of the envelope the set
$$ N_t = B_t \setminus \bigcup_{n \in \omega} B_{t^\frown n} $$ {#eq:dsdt-errors}
is in $\mathcal{I}$. There are only countably many $t$, so $N = \bigcup_t N_t$ is in $\mathcal{I}$.

*No other errors.* We claim that $B_\emptyset \setminus N \subseteq A$. Let $x \in B_\emptyset \setminus N$. As $x \notin N_\emptyset$, there is a $y_0$ with $x \in B_{(y_0)}$. As $x \notin N_{(y_0)}$, there is a $y_1$ with $x \in B_{(y_0, y_1)}$, and so on. This gives a $y \in \mathcal{N}$ with $x \in B_{y \restriction n} \subseteq C_{y \restriction n}$ for all $n$. So $(x \restriction n, y \restriction n) \in T$ for all $n$, and $x \in A$.

So $B_\emptyset \setminus N \subseteq A \subseteq B_\emptyset$, and $A$ differs from the Borel set $B_\emptyset$ by a member of $\mathcal{I}$. For coanalytic sets we take complements.
:::

In the proof we follow the tree and repair at each node an error that we can neglect. There are only countably many nodes, so the sum of the errors can be neglected too. The envelopes are needed because we do not know at the start that the pieces $A_t$ are measurable.

::: example ex:dsdt-flips (A test for small sets)
A set $A \subseteq \mathcal{C}$ is *invariant under finite changes* if $x \in A$ implies $x' \in A$ whenever $x'$ differs from $x$ at only finitely many places. The set $P$ of the sequences with infinitely many ones is an example.

Let such an $A$ have the property of Baire. Then $A$ is meagre or its complement is. If $A$ is not meagre, then $A \mathbin{\triangle} O$ is meagre for an open $O \ne \emptyset$. So for some $s$ the set $[s] \setminus A$ is meagre. For each $t$ of the same length as $s$, the exchange of the first bits maps $[s]$ onto $[t]$, preserves meagre sets, and maps $[s] \setminus A$ onto $[t] \setminus A$. So $\mathcal{C} \setminus A$ is a finite union of meagre sets.

So for an analytic set with this invariance there is no middle way: it is meagre or its complement is meagre. For the measure a similar law holds: $\mu(A)$ is $0$ or $1$.
:::

How far does this go? The proof needs a tree on $\omega$. A $\mathbf{\Sigma}^1_2$ set has a similar tree, but on an uncountable ordinal (Section 11.5), and a union of $\aleph_1$ small sets need not be small. Section 11.6 shows that this is no weakness of the proof: ZFC cannot prove the theorem for the next level, if ZFC is consistent.

::: check chk:dsdt-regularity
1. Which open set $O$ shows that the set $P$ of @ex:dsdt-infinitely-many has the property of Baire?
2. Let $\mathcal{I}$ be the family of the countable subsets of $\mathcal{C}$. Which of the properties 1 and 2 fails?
3. Let $\hat{A}$ and $A^*$ be two envelopes of $A$. Show that $\hat{A} \mathbin{\triangle} A^* \in \mathcal{I}$.
4. Where does the proof of @thm:dsdt-baire-property use that $T$ is a tree on $\omega \times \omega$, and not on $\omega \times \omega_1$?
:::
