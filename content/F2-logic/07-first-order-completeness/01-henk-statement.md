---
title: The statement
---

This section states the theorem in two forms, proves that the forms are equivalent, and gives the plan of the proof. Through @sec:henk-completeness the language $\mathcal{L}$ is countable: its set of constant, function and relation symbols is countable. @sec:henk-uncountable removes this condition.

## Two forms of the theorem

Let $T$ be a theory in $\mathcal{L}$ (@def:fnd-consistent-theory) and $\sigma$ a sentence of $\mathcal{L}$. Recall that $T \models \sigma$ means that each model of $T$ is a model of $\sigma$ (@def:fol-consequence), and that $T \vdash \sigma$ means that a first-order derivation of $\sigma$ has all its open assumptions in $T$ (@def:fnd-derivable). Soundness (@thm:fnd-soundness) says that $T \vdash \sigma$ implies $T \models \sigma$. The theorem of this chapter is the converse, in one of two forms:

- (A) for each theory $T$ and each sentence $\sigma$: if $T \models \sigma$, then $T \vdash \sigma$;
- (B) each consistent theory has a model.

The two forms say the same thing. Assume (B), and let $T \models \sigma$. If $T \nvdash \sigma$, then $T \cup \{\neg \sigma\}$ is consistent, by the facts of @prop:psc-consistent-iff for theories that @sec:fnd-theories carried over. By (B) it has a model $\mathfrak{A}$. Then $\mathfrak{A} \models T$ and $\mathfrak{A} \models \neg \sigma$, against $T \models \sigma$. So $T \vdash \sigma$. Conversely, assume (A), and let $T$ have no model. Then each model of $T$ is a model of $\bot$, since there are none, so $T \models \bot$. By (A), $T \vdash \bot$, and $T$ is inconsistent. This is (B) in the form of its contrapositive.

Form (A) also covers formulas with free variables. If $\varphi$ has the free variables $x_1, \dots, x_n$, then $T \models \varphi$ exactly when $T \models \forall x_1 \cdots \forall x_n \, \varphi$, since the axioms are sentences and the clause for $\forall$ ranges over all values. And $T \vdash \varphi$ exactly when $T \vdash \forall x_1 \cdots \forall x_n \, \varphi$, by $n$ uses of @prop:fnd-closure. So (A) for sentences gives (A) for formulas.

Form (A) is Gödel's completeness theorem as he stated it in 1930, for a system of axioms and rules of his time [@godel1930]. Form (B) is the model existence theorem, and it is the form that we prove. With soundness, the two directions say that $\vdash$ and $\models$ are the same relation, as @fig:henk-two-directions shows.

::: figure fig:henk-two-directions {fig=f2-henk-two-directions width=0.85}
The relations $T \vdash \sigma$ (derivations, finite trees) and $T \models \sigma$ (truth in all models). Soundness goes from left to right (Chapter 6), and completeness from right to left (this chapter). The lower row is form (B) and its converse: a theory is consistent exactly when it has a model. There completeness goes from left to right and soundness from right to left.
:::

## The plan of the proof

The proof of the propositional theorem in Chapter 4 had three steps. A consistent set was extended to a maximal consistent set, an assignment was read off the variables in that set, and the truth lemma showed that the assignment makes the whole set true. In first-order logic the third step has a new problem: a structure must give each $\exists$ sentence of the theory an element that makes it true. The proof below has four steps, shown in @fig:henk-plan.

::: figure fig:henk-plan {fig=f2-henk-plan width=0.95}
The four steps of the proof. A consistent theory $T$ in $\mathcal{L}$ gets the witness axioms $W$ in a larger language $\mathcal{L}^{+}$ (@sec:henk-witnesses). The theory $T \cup W$ is extended to a maximal consistent theory $T^{*}$ (@sec:henk-maximal). The term model of $T^{*}$ is built from the closed terms of $\mathcal{L}^{+}$ (@sec:henk-term-model). The truth lemma shows that this structure is a model of $T^{*}$, and so of $T$ (@sec:henk-completeness).
:::

1. Witnesses. For each sentence $\exists x \, \varphi$, add a new constant $c$ and the axiom $\exists x \, \varphi \to \varphi[c/x]$. The new theory is still consistent.
2. Maximal theory. Extend the theory to a consistent theory that contains $\sigma$ or $\neg \sigma$ for each sentence $\sigma$ of the larger language, with the proof of Lindenbaum's lemma.
3. Term model. Let the universe be the set of closed terms, with two terms identified when the theory contains their equation. Interpret each symbol by the theory.
4. Truth lemma. Prove that the term model satisfies exactly the sentences of the maximal theory, by induction on sentences. The witnesses give the case of $\exists$.

Steps 2 and 4 repeat Chapter 4. Steps 1 and 3 are new, and they are where the rules for $\exists$ and for $=$ of Chapter 6 enter. Step 1 uses ${\exists}\mathrm{E}$ and the eigenvariable condition, and step 3 uses the rules for equality to make the quotient well defined.

The proof does not tell us how to find a derivation of a given consequence. It shows that if no derivation exists, then a countermodel exists, as the proof of Chapter 4 did. @sec:henk-consequences returns to this point: the theorem gives a search for derivations that succeeds when a derivation exists, and no search can also detect the cases in which none exists.

::: check chk:henk-statement
1. Use form (B) to show that the theory $\{\forall x \, P(x), \exists x \, \neg P(x)\}$ is inconsistent, with no derivation.
2. A theory $T$ has a model with two elements and a model with three elements. Can $T$ derive $\forall x \, \forall y \, (x = y)$? Can $T$ derive its negation?
3. Which step of the plan would fail for the theory $\{\exists x \, P(x)\} \cup \{\neg P(t) : t \text{ a closed term}\}$ in the language with one constant $c$, one unary function symbol $f$ and one unary relation symbol $P$, if we skipped step 1?
:::
