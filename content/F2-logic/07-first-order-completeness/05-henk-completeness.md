---
title: The completeness theorem
---

We now have a maximal consistent Henkin theory $T^{*}$ and its term model. The last step shows that the term model makes true exactly the sentences of $T^{*}$. Then the three steps before give the theorem.

## The truth lemma

::: theorem thm:henk-truth-lemma (Truth lemma)
Let $T^{*}$ be a maximal consistent Henkin theory in a language $\mathcal{L}'$ with at least one constant symbol, and let $\mathfrak{A} = \mathfrak{A}_{T^{*}}$ be its term model. For each sentence $\sigma$ of $\mathcal{L}'$,
$$ \mathfrak{A} \models \sigma \quad \text{if and only if} \quad \sigma \in T^{*} . $$
:::

::: proof
By induction on the number $k$ of connectives and quantifiers in $\sigma$. We assume the claim for all sentences with fewer than $k$ of them, and we use the parts of @prop:henk-maximal-properties. The induction is on $k$ and not on the formation of $\sigma$, since the case of a quantifier uses the sentences $\varphi[t/x]$. These are not parts of $\sigma$, but they have fewer connectives and quantifiers than $\exists x \, \varphi$ and $\forall x \, \varphi$.

1. Atomic sentences. $\mathfrak{A} \not\models \bot$, and $\bot \notin T^{*}$ by part 2. Let $\sigma$ be $t = u$ or $R(t_1, \dots, t_n)$. By part 3 of @prop:henk-well-defined, $\mathfrak{A} \models \sigma$ if and only if $T^{*} \vdash \sigma$, and by part 1 this holds if and only if $\sigma \in T^{*}$.
2. $\neg \sigma$. $\mathfrak{A} \models \neg \sigma$ if and only if $\mathfrak{A} \not\models \sigma$, if and only if $\sigma \notin T^{*}$, if and only if $\neg \sigma \in T^{*}$, by part 3.
3. $\sigma \wedge \tau$, $\sigma \vee \tau$ and $\sigma \to \tau$. As in @lem:psc-truth-lemma, by parts 4, 5 and 6 and the clauses of satisfaction for the three connectives. The sentence $\sigma \leftrightarrow \tau$ and the sentence $(\sigma \to \tau) \wedge (\tau \to \sigma)$ derive each other by the rules of Chapter 3 and have the same truth value. So by part 1 the case of $\leftrightarrow$ follows from the cases of $\wedge$ and $\to$.
4. $\exists x \, \varphi$. Each element of $\mathfrak{A}$ is a class $[t] = t^{\mathfrak{A}}$ for a closed term $t$, by part 2 of @prop:henk-well-defined. A closed term is substitutable for $x$, so by the substitution lemma (@thm:fol-substitution), $\mathfrak{A} \models \varphi[t/x]$ if and only if $\varphi$ holds in $\mathfrak{A}$ when $x$ has the value $[t]$. Hence $\mathfrak{A} \models \exists x \, \varphi$ if and only if $\mathfrak{A} \models \varphi[t/x]$ for some closed term $t$. By the hypothesis of the induction, this holds if and only if $\varphi[t/x] \in T^{*}$ for some closed term $t$, and by part 7 if and only if $\exists x \, \varphi \in T^{*}$.
5. $\forall x \, \varphi$. In the same way, $\mathfrak{A} \models \forall x \, \varphi$ if and only if $\mathfrak{A} \models \varphi[t/x]$ for each closed term $t$, if and only if $\varphi[t/x] \in T^{*}$ for each closed term $t$, if and only if $\forall x \, \varphi \in T^{*}$, by part 8.
:::

The case of $\exists$ is where the witnesses do their work, as @fig:henk-truth-lemma shows. Without them part 7 fails, and the theory may contain $\exists x \, \varphi$ while no element of the term model satisfies $\varphi$. The case of $\forall$ uses the fact that each element of the term model is named by a closed term. A structure with an element that no closed term names could make each $\varphi[t/x]$ true and $\forall x \, \varphi$ false.

::: figure fig:henk-truth-lemma {fig=f2-henk-truth-lemma width=0.9}
The case of $\exists x \, \varphi$ in the truth lemma, from left to right. The sentence $\exists x \, \varphi$ is in $T^{*}$. Its witness axiom gives $\varphi[c/x] \in T^{*}$. The hypothesis of the induction gives $\mathfrak{A} \models \varphi[c/x]$. The substitution lemma gives that the element $[c]$ satisfies $\varphi$, so $\mathfrak{A} \models \exists x \, \varphi$. The way back from right to left uses ${\exists}\mathrm{I}$ in place of the witness axiom.
:::

## The theorem

::: theorem thm:henk-model-existence (Model existence)
Let $\mathcal{L}$ be a countable language. Each consistent theory in $\mathcal{L}$ has a model.
:::

::: proof
Let $T$ be consistent. By @thm:henk-lindenbaum, $T \subseteq T^{*}$ for a maximal consistent Henkin theory $T^{*}$ in $\mathcal{L}^{+}$. The language $\mathcal{L}^{+}$ has constant symbols, for example the witness of $\exists x \, (x = x)$. Let $\mathfrak{A}$ be the term model of $T^{*}$. By @thm:henk-truth-lemma, $\mathfrak{A} \models \sigma$ for each $\sigma \in T^{*}$, and in particular for each $\sigma \in T$. The structure $\mathfrak{A}$ is a structure for $\mathcal{L}^{+}$. Its reduct $\mathfrak{A}_0$ to $\mathcal{L}$ forgets the witnesses (@sec:fol-structures). The clauses of satisfaction for a formula of $\mathcal{L}$ use only the symbols of $\mathcal{L}$, so by induction on formulas, $\mathfrak{A}_0$ and $\mathfrak{A}$ satisfy the same formulas of $\mathcal{L}$ under each assignment. So $\mathfrak{A}_0$ is a model of $T$.
:::

This is the **model existence theorem**: a consistent theory has a model. It is form (B) of @sec:henk-statement, and form (A) follows from it as shown there.

::: theorem thm:henk-completeness (Gödel's completeness theorem)
Let $\mathcal{L}$ be a countable language, $T$ a theory in $\mathcal{L}$ and $\varphi$ a formula of $\mathcal{L}$. If $T \models \varphi$, then $T \vdash \varphi$.
:::

::: proof
For a sentence $\varphi$, suppose that $T \nvdash \varphi$. Then $T \cup \{\neg \varphi\}$ is consistent, and by @thm:henk-model-existence it has a model $\mathfrak{B}$. Then $\mathfrak{B} \models T$ and $\mathfrak{B} \not\models \varphi$, so $T \not\models \varphi$. For a formula with free variables, use its universal closure, as in @sec:henk-statement.
:::

This is **Gödel's completeness theorem**. With soundness it gives the next corollary, the first-order form of @cor:psc-strong-completeness.

::: corollary cor:henk-strong-completeness (Soundness and completeness)
Let $\mathcal{L}$ be countable. For each theory $T$ and each formula $\varphi$ of $\mathcal{L}$, $T \vdash \varphi$ if and only if $T \models \varphi$. A theory is consistent if and only if it has a model. In particular, $\vdash \varphi$ if and only if $\varphi$ is valid.
:::

::: proof
The first claim is @thm:fnd-soundness with @thm:henk-completeness. The second is @cor:fnd-consistent-if-model with @thm:henk-model-existence. The last claim is the case $T = \varnothing$.
:::

The relation $T \models \varphi$ speaks about all structures, of all sizes, and there is no way to look at all of them. The relation $T \vdash \varphi$ speaks about finite trees of symbols. The corollary says that the two relations are the same. So each fact about consequence has a proof that can be written down and checked by a program, such as the checker of Chapter 6.

## The size of the model

The proof gives more than a model. It gives a model built from symbols, and the number of symbols bounds its size.

::: corollary cor:henk-countable-model (Countable models)
Let $\mathcal{L}$ be countable. Each consistent theory in $\mathcal{L}$ has a model whose universe is countable.
:::

::: proof
The universe of the model $\mathfrak{A}_0$ in the proof of @thm:henk-model-existence is the quotient of the set of closed terms of $\mathcal{L}^{+}$. The closed terms are strings of symbols of $\mathcal{L}^{+}$, so they form a countable set, by the proof of @lem:henk-formulas-countable. The map $t \mapsto [t]$ is onto the universe, so the universe is countable by @cor:card-image-countable.
:::

The corollary has a surprising consequence. Let $\mathfrak{R}$ be the field of real numbers with its order, in the language $\{0, 1, +, \cdot, <\}$, and let $T$ be the set of all sentences true in $\mathfrak{R}$. Then $T$ is consistent, since it has a model, and so it has a model with a countable universe. That model satisfies each first-order sentence that $\mathbb{R}$ satisfies, but it is not $\mathbb{R}$, which is uncountable (F1, Chapter 10). So the first-order sentences true in $\mathbb{R}$ do not determine $\mathbb{R}$ up to isomorphism: a structure of another size satisfies all of them. Chapter 8 develops this, as the theorem of Löwenheim and Skolem.

The model may also be finite. For $T = \{\forall x \, \forall y \, (x = y)\}$ each model has one element, and the term model has one class. For a theory with only infinite models, the corollary gives a countably infinite one.

::: check chk:henk-completeness
1. In the proof of @thm:henk-truth-lemma, the case $\forall x \, \varphi$ uses part 8 of @prop:henk-maximal-properties. Which part does part 8 use in its proof?
2. Let $T$ be consistent in a countable language with no constant symbols. Where does the proof of @thm:henk-model-existence get closed terms?
3. A sentence $\sigma$ of a countable language is true in each countable structure. Use @cor:henk-countable-model to show that $\sigma$ is valid.
:::
