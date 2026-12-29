---
title: The Stone space
---

Let $A$ be a Boolean algebra. Let $S(A)$ be the set of its ultrafilters, which F2 writes as $\operatorname{Ult}(A)$, and for $a \in A$ put
$$ \widehat{a} = \{ U \in S(A) : a \in U \} . $$ {#eq:stn-hat}
By @prop:stn-prime-ultrafilter and the axioms of a filter, for all $a, b \in A$,
$$ \widehat{a \wedge b} = \widehat{a} \cap \widehat{b} , \quad \widehat{a \vee b} = \widehat{a} \cup \widehat{b} , \quad \widehat{a'} = S(A) \setminus \widehat{a} , $$ {#eq:stn-hat-laws}
with $\widehat{0} = \varnothing$ and $\widehat{1} = S(A)$. So the sets $\widehat{a}$ cover $S(A)$ and are closed under finite intersections. They form a basis of a topology on $S(A)$ (@def:tsp-basis).

::: definition def:stn-stone-space (Stone space) {lean="none: Mathlib has Order.PFilter.IsPrime and Profinite at commit fc4f59e577f and no Stone space of a Boolean algebra; the tie waits for Math3/A14/Ch03Stone.lean"}
The **Stone space** of a Boolean algebra $A$ is the set $S(A)$ of its ultrafilters. Its topology has the sets $\widehat{a}$ of @eq:stn-hat as a basis.
:::

Each $\widehat{a}$ is open, and it is closed, since its complement $\widehat{a'}$ is open. @fig:stn-basis shows such a pair. The power set of $\mathbb{N}$ gives a space that G1 built.

::: figure fig:stn-basis {fig=a14-stn-basis width=0.7}
The Stone space $S(A)$ splits into the clopen sets $\widehat{a}$ and $\widehat{a'}$. An ultrafilter $U$ contains exactly one of $a$ and $a'$. A smaller element $b \le a$ gives a smaller clopen set $\widehat{b} \subseteq \widehat{a}$.
:::

::: example ex:stn-beta-n (The Stone space of the power set of the natural numbers)
The ultrafilters of $\mathcal{P}(\mathbb{N})$ are the ultrafilters on $\mathbb{N}$. For $a \subseteq \mathbb{N}$, the set $\widehat{a}$ is the basic set of @thm:tych-beta-n that belongs to the subset $a$. So $S(\mathcal{P}(\mathbb{N}))$ is the space $\beta \mathbb{N}$ of @thm:tych-beta-n, the [[stone-cech-compactification|Stone-Čech compactification]] of $\mathbb{N}$. The principal ultrafilters $\mathord{\uparrow} \{n\}$ form a dense copy of $\mathbb{N}$. Each of them is an isolated point, since $\widehat{\{n\}} = \{\mathord{\uparrow} \{n\}\}$. The other points are the non-principal ultrafilters, and by @prop:tych-beta-n-size there are $2^{\mathfrak{c}}$ of them.
:::

::: theorem thm:stn-stone-space (The Stone space is a Boolean space) {lean="none: Mathlib has BooleanAlgebra, TopologicalSpace.Clopens and Order.PFilter.IsPrime at commit fc4f59e577f and no form of this theorem; the tie waits for Math3/A14/Ch03Stone.lean"}
Let $A$ be a Boolean algebra.

1. The Stone space $S(A)$ is a Boolean space.
2. The clopen subsets of $S(A)$ are exactly the sets $\widehat{a}$, and $\widehat{a} = \widehat{b}$ only if $a = b$.
3. The map $a \mapsto \widehat{a}$ is an isomorphism of $A$ onto $\operatorname{Clop} S(A)$.
:::

::: proof
If $A$ is the one-element algebra, then $S(A) = \varnothing$, $\operatorname{Clop} S(A) = \{\varnothing\}$, and all three claims hold. Let $0 \ne 1$ in $A$. By @thm:bool-stone, whose hypothesis holds by @thm:bool-ultrafilter-lemma, the map $a \mapsto \widehat{a}$ is an injective homomorphism of $A$ into the power set of $S(A)$. In particular $\widehat{b} = S(A)$ only if $b = 1$.

*Hausdorff.* Let $U \ne V$ be ultrafilters. Neither contains the other, since both are maximal. So there is an $a \in U \setminus V$, and then $a' \in V$. The disjoint open sets $\widehat{a}$ and $\widehat{a'}$ contain $U$ and $V$.

*Zero-dimensional.* The basic sets $\widehat{a}$ are clopen.

*Compact.* Each open cover has a refinement by basic sets. So it is enough to treat a cover by the sets $\widehat{c}$ with $c$ in a set $M \subseteq A$. Suppose that no finite subfamily covers $S(A)$. For $c_1, \dots, c_n \in M$ the set $\widehat{c_1} \cup \dots \cup \widehat{c_n} = \widehat{c_1 \vee \dots \vee c_n}$ is not $S(A)$, so $c_1 \vee \dots \vee c_n \ne 1$ and $c_1' \wedge \dots \wedge c_n' \ne 0$. Thus the set $F$ of the $x$ with $x \ge c_1' \wedge \dots \wedge c_n'$ for some $c_1, \dots, c_n \in M$ is a proper filter; the case $n = 0$ gives $1 \in F$. By @thm:bool-ultrafilter-lemma some ultrafilter $U$ contains $F$. For each $c \in M$ we have $c' \in U$, so $c \notin U$ and $U \notin \widehat{c}$. So the sets $\widehat{c}$ do not cover $S(A)$, which is false. This proves (1).

For (2), let $K$ be clopen. It is a union of basic sets, since it is open. It is compact, since it is closed in a compact space (@thm:tcpt-closed-subset). So $K = \widehat{a_1} \cup \dots \cup \widehat{a_n} = \widehat{a_1 \vee \dots \vee a_n}$. Uniqueness is the injectivity above. Now (3) follows from (2) and from @thm:bool-stone.
:::

The proofs of injectivity and of compactness used the ultrafilter lemma, so they rest on Zorn's lemma. G1 notes that the ultrafilter lemma does not imply the axiom of choice (@sec:tych-choice). By (3), $a \le b$ holds exactly when $\widehat{a} \subseteq \widehat{b}$. The theorem says what the image of Stone's map in @thm:bool-stone is. It is not some algebra of sets: it is the full algebra of the clopen sets of a Boolean space. Every Boolean algebra arises in this way.

::: check chk:stn-stone-space

1. In $S(\mathcal{P}(\mathbb{N}))$, which points lie in $\widehat{a}$ for each cofinite set $a \subseteq \mathbb{N}$?
2. Let $U \in S(A)$. Show that the sets $\widehat{a}$ with $a \in U$ form a basis of the neighbourhoods of $U$.
:::
