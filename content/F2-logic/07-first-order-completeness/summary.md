---
title: Summary
---

- Gödel's completeness theorem says that $T \models \varphi$ implies $T \vdash \varphi$ (@thm:henk-completeness). It is equivalent to the model existence theorem: each consistent theory has a model (@thm:henk-model-existence). With soundness, $\vdash$ and $\models$ are the same relation (@cor:henk-strong-completeness).
- The proof has four steps (@fig:henk-plan): witnesses, a maximal consistent theory, the term model and the truth lemma.
- Each sentence $\exists x \, \varphi$ gets a new constant $c$ and the witness axiom $\exists x \, \varphi \to \varphi[c/x]$, in stages $\mathcal{L} \subseteq \mathcal{L}_1 \subseteq \mathcal{L}_2 \subseteq \cdots$ (@def:henk-witness). A new constant acts as a variable (@lem:henk-new-constant). So the witness axioms keep a theory consistent and prove no new sentence of $\mathcal{L}$ (@thm:henk-witness-conservative).
- Lindenbaum's lemma of Chapter 4, applied to a list of the sentences of $\mathcal{L}^{+}$, gives a maximal consistent Henkin theory $T^{*}$ (@thm:henk-lindenbaum). It contains $\exists x \, \varphi$ exactly when it contains some instance $\varphi[t/x]$ (@prop:henk-maximal-properties).
- The term model has the closed terms modulo provable equality as its elements (@def:henk-term-model). The rules for equality make it well defined, and it makes an atomic sentence true exactly when the theory derives it (@prop:henk-well-defined).
- The truth lemma says that the term model of $T^{*}$ satisfies exactly the sentences of $T^{*}$ (@thm:henk-truth-lemma). It is proved by induction on the number of connectives and quantifiers, with the witnesses in the case of $\exists$.
- A consistent theory in a countable language has a countable model (@cor:henk-countable-model). With Zorn's lemma the theorem holds for languages of any size (@prop:henk-any-language).
- Congruence closure computes which closed equations a finite set of closed equations derives, with union-find (@alg:henk-congruence-closure, @prop:henk-closure-correct).
- A program can list the valid sentences (@prop:henk-listable), but no program decides validity (@thm:henk-church). Completeness is about the logic. The incompleteness of Chapter 11 is about theories.
