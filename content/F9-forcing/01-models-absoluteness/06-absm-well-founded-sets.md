---
title: The well-founded sets
---

Here is a first full use of the method of Section 1.2. We show that the axiom of foundation cannot lead to a contradiction, if the other axioms do not. The class $N$ of the method is the class of all sets that are built up from the empty set in stages.

In this section we work in ZF without the axiom of foundation. Choice is not used unless we say so. We also check each result that we take from earlier parts: its proof must not use foundation.

## Sets outside the stages

Without foundation there can be a set $x$ with $x = \{x\}$. Its only element is $x$ itself. We look for its rank: $\operatorname{rank}(x)$ is the least ordinal larger than the rank of each element, so it would be larger than $\operatorname{rank}(x)$. So $x$ has no rank, and it is in no stage $V_\alpha$. The axioms do not say that such an $x$ exists, and they do not refute it. A guided proof of this is @exr:absm-quine-atom.

The stages $V_\alpha$ are defined by recursion on the ordinals (@def:cum-stage). An ordinal is defined in F3 as a transitive set that is well-ordered by $\in$. So the theory of the ordinals, recursion on them and the stages need no foundation. The same holds for the facts on the stages and the rank in @prop:cum-stage-transitive and @prop:cum-rank-properties, for sets that are in some stage.

::: definition def:absm-wf (The class of the well-founded sets)
Let $\mathrm{WF}$ be the class of all sets $x$ such that $x \in V_\alpha$ for some ordinal $\alpha$. The elements of $\mathrm{WF}$ are the *well-founded sets*.
:::

The axiom of foundation says that $\mathrm{WF}$ is everything: F3 proves $\mathbf{V} = \mathrm{WF}$ from it (@thm:cum-foundation-hierarchy).

::: lemma lem:absm-wf (Elements and subsets of $\mathrm{WF}$)
1. $\mathrm{WF}$ is transitive, and it contains all ordinals.
2. If a set $x$ is a subset of $\mathrm{WF}$, then $x \in \mathrm{WF}$.
3. A set $x$ is in $\mathrm{WF}$ if and only if the relation $\in$ is well-founded on $\{x\} \cup \operatorname{TC}(x)$.
:::

::: proof
*Part 1.* Each $V_\alpha$ is transitive, so their union is. The rank of $\alpha$ is $\alpha$, so $\alpha \in V_{\alpha + 1}$.

*Part 2.* By replacement, $\{\operatorname{rank}(y) + 1 : y \in x\}$ is a set of ordinals. Let $\alpha$ be its supremum. Then $\operatorname{rank}(y) < \alpha$ for each $y \in x$. So $x \subseteq V_\alpha$ and $x \in V_{\alpha + 1}$.

*Part 3.* Let $x \in \mathrm{WF}$. Then $\{x\} \cup \operatorname{TC}(x) \subseteq \mathrm{WF}$ by part 1. A nonempty subset $X$ of it has an element $y$ of least rank. No $z \in X$ is an element of $y$, since it would have a smaller rank. So $y$ is $\in$-minimal in $X$. Conversely, let $\in$ be well-founded on $\{x\} \cup \operatorname{TC}(x)$, and let $X$ be the set of its elements that are not in $\mathrm{WF}$. If $X$ is not empty, it has an $\in$-minimal element $y$. Each element of $y$ is in $\operatorname{TC}(x)$ and not in $X$, so it is in $\mathrm{WF}$. By part 2, $y \in \mathrm{WF}$, which is a contradiction. So $X$ is empty, and $x \in \mathrm{WF}$.
:::

Part 3 explains the name. For a set $x = \{x\}$ the relation $\in$ on $\{x\}$ is not well-founded: $x$ is not minimal, as $x \in x$. A pair of sets $a = \{b\}$, $b = \{a\}$ with $a \ne b$ fails in the same way. Here the set $\{a, b\}$ has no minimal element.

## All axioms are true in WF

::: theorem thm:absm-wf (The model $\mathrm{WF}$)
ZF without the axiom of foundation proves each axiom of ZF, relativized to $\mathrm{WF}$. If we add the axiom of choice to the theory, it proves the axiom of choice in $\mathrm{WF}$ too.
:::

This is a scheme, by the first meaning of Section 1.2: $\mathrm{WF}$ is not a set.

::: proof
$\mathrm{WF}$ is a transitive class, so we use the tests of @prop:absm-axiom-tests. The parts 2 to 6 and 8 of that proposition, extensionality in part 1, and the first sentence of part 7 do not use foundation in $\mathbf{V}$. These are the parts that we use. In each case the set that we need is a subset of $\mathrm{WF}$, and so it is an element of $\mathrm{WF}$ by part 2 of @lem:absm-wf.

*Extensionality* holds, since $\mathrm{WF}$ is transitive.

*Foundation.* Let $x \in \mathrm{WF}$ be nonempty, and let $y \in x$ have the least rank. If $z \in y$, then $\operatorname{rank}(z) < \operatorname{rank}(y)$, so $z \notin x$. So $y \cap x = \emptyset$.

*Separation.* A subset of a set $A \in \mathrm{WF}$ is a subset of $\mathrm{WF}$.

*Pairing and union.* If $a, b, A \in \mathrm{WF}$, then $\{a, b\}$ and $\bigcup A$ are subsets of $\mathrm{WF}$.

*Power set.* Let $A \in \mathrm{WF}$. Each $x \subseteq A$ is a subset of $\mathrm{WF}$, so it is in $\mathrm{WF}$. So $\mathcal{P}(A)$ is a subset of $\mathrm{WF}$.

*Replacement.* Let $A \in \mathrm{WF}$, and let $\psi^{\mathrm{WF}}$ give for each $x \in A$ exactly one $y \in \mathrm{WF}$. By replacement and separation in $\mathbf{V}$, the set $B$ of these $y$ exists. It is a subset of $\mathrm{WF}$.

*Infinity.* $\omega \in \mathrm{WF}$, as $\mathrm{WF}$ contains all ordinals.

*Choice.* Let $A \in \mathrm{WF}$ be a set of nonempty sets, and let $f$ be a choice function for $A$. Its elements are pairs $(X, f(X))$ with $X \in \mathrm{WF}$ and $f(X) \in \mathrm{WF}$. By the step for pairing, used twice, they are in $\mathrm{WF}$. So $f \subseteq \mathrm{WF}$.
:::

::: corollary cor:absm-foundation-consistent (Foundation is harmless)
If ZF without the axiom of foundation is consistent, then ZF is consistent. If ZFC without the axiom of foundation is consistent, then ZFC is consistent.
:::

::: proof
Apply @thm:absm-relative-consistency. For the first claim, $S$ is ZF, $T$ is ZF without foundation, and $N$ is $\mathrm{WF}$. $T$ proves that $\mathrm{WF}$ is not empty, since $\emptyset \in V_1$. By @thm:absm-wf, $T$ proves each axiom of $S$ in $\mathrm{WF}$. The second claim is the same with choice added to both theories.
:::

So we can add foundation to the axioms with no new risk. The proof is short, and it is a model for Chapter 2. There the class $\mathbf{L}$ takes the place of $\mathrm{WF}$, and the axiom of choice and GCH take the place of foundation.

::: example ex:absm-wf-twice (The construction, done twice)
We can do the construction again inside $\mathrm{WF}$. Is $\mathrm{WF}^{\mathrm{WF}}$ smaller? We compute the stages there. If $A \in \mathrm{WF}$, then $\mathcal{P}(A) \in \mathrm{WF}$, and it is the power set of $A$ in $\mathrm{WF}$. $\mathrm{WF}$ has the same ordinals and unions as $\mathbf{V}$. So by induction, $V_\alpha^{\mathrm{WF}} = V_\alpha$ for each $\alpha$, and $\mathrm{WF}^{\mathrm{WF}} = \mathrm{WF}$. The second time gives nothing new.

This agrees with the axioms: foundation is true in $\mathrm{WF}$, and foundation says that each set is in some stage. The same question for $\mathbf{L}$ is the main step of Section 2.5. There the answer needs more work, since the definition of $\mathbf{L}$ must be proved to be absolute.
:::

What do we lose if we look only at $\mathrm{WF}$? With the axiom of choice, nothing that matters for ordinary mathematics. Each set $A$ has a bijection onto an ordinal, and the ordinal is in $\mathrm{WF}$. So each group, field or graph on $A$ has an isomorphic copy with all its parts in $\mathrm{WF}$. From the next section on we assume foundation again, as F3 does, and then $\mathbf{V} = \mathrm{WF}$.

::: check chk:absm-well-founded-sets
1. Let $a = \{b\}$ and $b = \{a\}$ with $a \ne b$. Which of the sets $a$, $\{a, 1\}$, $\emptyset$ and $a \cap b$ are in $\mathrm{WF}$?
2. Where does the proof of @thm:absm-wf use replacement in $\mathbf{V}$, besides the step for replacement?
3. Why is it not possible to use a set $V_\alpha$ in place of $\mathrm{WF}$ in the corollary?
:::
