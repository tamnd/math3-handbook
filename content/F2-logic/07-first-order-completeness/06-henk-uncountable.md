---
title: Languages of any size
---

## Zorn's lemma in place of the list {#sec:henk-uncountable-link link=A2}

This section links the chapter to [[zorns-lemma|Zorn's lemma]] of A2 (@thm:fld-zorn), and the rest of the book does not depend on it. Up to now the language $\mathcal{L}$ was countable. This was used once, in @thm:henk-lindenbaum, to put the sentences of $\mathcal{L}^{+}$ in a list. Languages of any size occur in practice. Chapter 8 adds a new constant for each element of a structure, and the structure may be uncountable.

Look at the other steps for a language $\mathcal{L}$ of any size. The witness language $\mathcal{L}^{+}$ and the set $W$ of witness axioms are defined as in @def:henk-witness, with one new constant for each sentence $\exists x \, \varphi$ of each stage. The proof of @thm:henk-witness-conservative takes finitely many witness axioms at a time, and it does not use the size of the language. The term model, @prop:henk-well-defined and @thm:henk-truth-lemma use no list of sentences either. So only Lindenbaum's lemma must change, and Zorn's lemma replaces the list, as in the last section of Chapter 4.

::: proposition prop:henk-any-language (Completeness for any language)
Let $\mathcal{L}$ be a language of any size. Each consistent theory $T$ in $\mathcal{L}$ is contained in a maximal consistent Henkin theory in $\mathcal{L}^{+}$. So $T$ has a model, and for each formula $\varphi$ of $\mathcal{L}$, $T \models \varphi$ implies $T \vdash \varphi$.
:::

::: proof
Let $P$ be the set of consistent theories in $\mathcal{L}^{+}$ that contain $T \cup W$, ordered by $\subseteq$. It is not empty, since $T \cup W \in P$ by @thm:henk-witness-conservative. Let $C$ be a nonempty [[chain-in-order|chain]] in $P$ (@def:fld-chain), and let $U$ be the union of its members. A derivation of $\bot$ from $U$ would have finitely many open assumptions. Each lies in a member of $C$, and since $C$ is a chain, one of these members contains them all. That member would be inconsistent. So $U \in P$, and $U$ is an upper bound of $C$. By Zorn's lemma, $P$ has a maximal element $T^{*}$. If $T^{*} \cup \{\sigma\}$ were consistent for a sentence $\sigma \notin T^{*}$, it would be a larger member of $P$. So $T^{*}$ is maximal consistent, and it is a Henkin theory, since $W \subseteq T^{*}$. The rest is the proof of @thm:henk-model-existence and @thm:henk-completeness, with this $T^{*}$ in place of the one of @thm:henk-lindenbaum.
:::

The proof makes no list, but it uses Zorn's lemma, which is a form of the axiom of choice. For a countable language the list of @lem:henk-formulas-countable made all choices by a rule, and no form of choice was needed.

The size of the model follows the size of the language. Its universe is the image of the set of closed terms of $\mathcal{L}^{+}$, and these are finite strings of symbols. If $\mathcal{L}$ is infinite, the set of finite strings of symbols of $\mathcal{L}$ has the same size as $\mathcal{L}$, and each stage of $\mathcal{L}^{+}$ adds at most that many constants. So the term model has at most $|\mathcal{L}| + \aleph_0$ elements, where $|\mathcal{L}| + \aleph_0$ is the larger of the two sizes $|\mathcal{L}|$ and $\aleph_0$. The fact about strings is a theorem of cardinal arithmetic, which this volume does not prove. F3 Set Theory proves it, and Chapter 8 uses the bound.
