---
title: The equivalence
---

Sections 7.2 and 7.3 proved the well-ordering theorem and Zorn's lemma from the axiom of choice. This section proves the converses, and adds a fourth statement: any two sets compare in size. All four proofs work in ZF, with no use of choice beyond the statement assumed.

::: proposition prop:cho-comparability (Comparability gives well-orders)
Over ZF, suppose that for any two sets $A$ and $B$, $A$ injects into $B$ or $B$ injects into $A$. Then each set has a well-order.
:::

::: proof
Let $A$ be a set, and let $h(A)$ be its Hartogs number, from @thm:crd-hartogs. By definition, $h(A)$ does not inject into $A$. By the hypothesis, $A$ injects into $h(A)$. Let $i \colon A \to h(A)$ be injective, and define $a \prec b$ if and only if $i(a) < i(b)$. The map $i$ is an isomorphism of $(A, \prec)$ onto a subset of the ordinal $h(A)$. A subset of a well-ordered set is well-ordered, so $\prec$ is a well-order on $A$.
:::

::: lean prop:cho-comparability
:::

The proof uses Hartogs' theorem, which needs no choice. Hartogs worked in Zermelo's axioms without choice, and his paper gives this proof [@hartogs1915].

::: theorem thm:cho-equivalence (Choice, well-ordering, Zorn and comparability) {lean="none: Lean always has the axiom of choice, so an equivalence over ZF has no Lean form, and each statement is a theorem of Lean"}
Over ZF, these statements are equivalent.

1. The axiom of choice.
2. The well-ordering theorem: each set has a well-order.
3. Zorn's lemma: each partially ordered set in which each chain has an upper bound has a maximal element.
4. Comparability: for any two sets $A$ and $B$, $A$ injects into $B$ or $B$ injects into $A$.
:::

::: proof
1 implies 2 is @thm:cho-well-ordering, and 1 implies 3 is @thm:cho-zorn.

2 implies 1. Let $\mathcal{F}$ be a set of nonempty sets, and let $\prec$ be a well-order on $\bigcup \mathcal{F}$. Let $f(X)$ be the least element of $X$ under $\prec$. Then $f$ is a choice function, and separation defines it with no choice.

3 implies 1. Let $\mathcal{F}$ be a set of nonempty sets. Let $P$ be the set of the partial choice functions: the functions $g$ with $\operatorname{dom} g \subseteq \mathcal{F}$ and $g(X) \in X$ for each $X \in \operatorname{dom} g$. Order $P$ by inclusion, as sets of pairs. The empty function is in $P$. For a chain $C$ in $P$, any two members of $C$ agree where both are defined, since one contains the other. So $\bigcup C$ is a function, and it is in $P$ and an upper bound of $C$. By Zorn's lemma, $P$ has a maximal element $g$. If some $X \in \mathcal{F}$ were not in $\operatorname{dom} g$, pick one $x \in X$. Then $g \cup \{(X, x)\}$ is in $P$ and larger than $g$. So $\operatorname{dom} g = \mathcal{F}$, and $g$ is a choice function.

2 implies 4. Let $A$ and $B$ have well-orders. Then $|A|$ and $|B|$ are ordinals, and one of them is a subset of the other. If $|A| \subseteq |B|$, then $A \approx |A| \subseteq |B| \approx B$, so $A$ injects into $B$. In the other case, $B$ injects into $A$.

4 implies 2 is @prop:cho-comparability.

So 1, 2 and 4 are equivalent, and 3 is equivalent to 1. This proves all the arrows of @fig:cho-opening.
:::

In the proof that 3 implies 1, the step "pick one $x \in X$" is one choice from one set, and needs no axiom (Section 7.1). Zorn's lemma does the infinitely many choices at once.

::: pitfall
The equivalence holds over ZF, and not over a weaker theory. Each proof above uses replacement or power set. The proof of 1 implies 2 uses Hartogs' theorem, which uses replacement to collect the order types. So the theorem says: in the presence of the other axioms of ZF, each of the four statements implies the others.
:::

::: check chk:cho-equivalence
1. In the proof that 3 implies 1, why is the union of a chain of partial choice functions a function?
2. Which statement of @thm:cho-equivalence does the proof of @prop:crd-compare in Chapter 6 need, to compare the sizes of any two sets?
3. Assume the well-ordering theorem. Give a choice function for the nonempty subsets of $\mathbb{R}$, in terms of a well-order of $\mathbb{R}$.
:::
