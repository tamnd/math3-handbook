---
title: Gödel's completeness theorem by Henkin's method
---

Chapter 6 proved soundness: each formula that a theory derives is true in each model of the theory. This chapter proves the converse. If a sentence is true in each model of a theory, then the theory derives it. In the form that the proof uses, each consistent theory has a model. So the rules of Chapter 6 are enough: no further rule of proof can derive a consequence that they miss.

To prove that a theory has a model, we must build one, and the only material is the theory itself. The proof builds the universe from the closed terms of the language, the terms with no variables, and it identifies two terms when the theory proves them equal. @fig:henk-opening shows this for a small theory.

::: figure fig:henk-opening {fig=f2-henk-opening width=0.95}
The term model of the theory $\{f(f(f(c))) = c\}$ in the language with one constant $c$ and one unary function symbol $f$. The closed terms $c$, $f(c)$, $f(f(c))$ and so on are in boxes. The theory proves $f^{n + 3}(c) = f^{n}(c)$ for each $n$, and the terms that it proves equal are in the same box. There are three boxes, and $f$ maps each box to the next one. The three boxes, with this map, form a model of the theory.
:::

Two problems arise. First, a theory that proves $\exists x \, \varphi$ may have no closed term $t$ with $\varphi[t/x]$ among its theorems, and then the term model has no element that makes $\varphi$ true. We add new constants, the Henkin witnesses, to the language, one for each such sentence. Second, a theory may prove neither $\sigma$ nor $\neg \sigma$, and then the terms do not tell us whether $\sigma$ is to be true. We extend the theory to a maximal one, as Lindenbaum's lemma did in Chapter 4. After these two steps the term model is a model of the theory, and the truth lemma says that it makes exactly the sentences of the theory true.

This method is due to L. Henkin, in 1949 [@henkin1949]. K. Gödel proved the theorem first, in 1930, by another route [@godel1930]. The plan follows Chapter 4 step by step, with the witnesses and the terms as the new parts, and @fig:henk-plan shows the four steps. @sec:henk-statement states the theorem and the plan. @sec:henk-witnesses to @sec:henk-term-model build the model, and @sec:henk-completeness assembles the proof. @sec:henk-uncountable removes the condition that the language is countable, and @sec:henk-consequences says what the theorem gives and what it does not give.

## Goals

After this chapter you can:

- state Gödel's completeness theorem and the model existence theorem, and explain why the two are equivalent;
- add Henkin witnesses to a theory and prove that this keeps the theory consistent;
- extend a consistent theory to a maximal consistent Henkin theory;
- build the term model of a theory, prove that it is well defined, and compute it for a finite set of equations between closed terms;
- prove the truth lemma and the completeness theorem, and derive the countable model and the strong form of completeness from them;
- explain why the valid sentences can be listed by a program, and why that does not make validity decidable.

## Prerequisites

You need Chapter 4 for the plan of the proof: maximal consistent sets, Lindenbaum's lemma and the truth lemma (@def:psc-maximal-consistent, @prop:psc-maximal-properties, @thm:psc-lindenbaum, @lem:psc-truth-lemma). From Chapter 5 you need terms, sentences, structures, satisfaction and the substitution lemma (@def:fol-term, @def:fol-sentence, @def:fol-structure, @def:fol-satisfaction, @def:fol-model, @thm:fol-substitution). From Chapter 6 you need the rules for the quantifiers and for equality, soundness and theories (@def:fnd-derivable, @def:fnd-eigenvariable, @prop:fnd-equality-derived, @prop:fnd-quantifier-negation, @thm:fnd-soundness, @def:fnd-consistent-theory, @prop:fnd-closure). From F1 you need [[quotient-set|quotient sets]] (@def:quotient-set) and the countable set of finite lists of natural numbers (@prop:card-finite-sequences).
