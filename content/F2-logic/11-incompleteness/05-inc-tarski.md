---
title: Tarski's theorem
---

Chapter 5 defined truth in a structure by recursion on formulas (@def:fol-satisfaction). That definition is written in the metalanguage. Can the language $\mathcal{L}_A$ itself define truth in $\mathfrak{N}$, through Gödel numbers? Let
$$ \mathrm{Tr} = \{ \ulcorner \sigma \urcorner : \sigma \text{ is a sentence of } \mathcal{L}_A \text{ and } \mathfrak{N} \models \sigma \} . $$
The question is whether $\mathrm{Tr}$ is a definable set of $\mathfrak{N}$ (@def:dfn-definable).

::: theorem thm:inc-tarski (Tarski's theorem)
The set $\mathrm{Tr}$ is not definable in $\mathfrak{N}$: there is no formula $\mathrm{True}(y)$ of $\mathcal{L}_A$ such that $\mathfrak{N} \models \mathrm{True}[n]$ if and only if $n \in \mathrm{Tr}$, for each $n$.
:::

::: proof
Suppose that $\mathrm{True}(y)$ defines $\mathrm{Tr}$. Apply the diagonal lemma (@thm:inc-diagonal) to $\neg \mathrm{True}(y)$. It gives a sentence $\lambda$ with
$$ \mathsf{Q} \vdash \lambda \leftrightarrow \neg \mathrm{True}(\overline{\ulcorner \lambda \urcorner}) . $$
Each axiom of $\mathsf{Q}$ is true in $\mathfrak{N}$, so by soundness (@thm:fnd-soundness) the biconditional is true in $\mathfrak{N}$. The value of the numeral $\overline{\ulcorner \lambda \urcorner}$ in $\mathfrak{N}$ is $\ulcorner \lambda \urcorner$. So
$$ \mathfrak{N} \models \lambda \iff \mathfrak{N} \not\models \mathrm{True}[\ulcorner \lambda \urcorner] \iff \ulcorner \lambda \urcorner \notin \mathrm{Tr} \iff \mathfrak{N} \not\models \lambda , $$
where the second step uses that $\mathrm{True}$ defines $\mathrm{Tr}$, and the third the definition of $\mathrm{Tr}$. This is a contradiction.
:::

The sentence $\lambda$ says "I am not true". It is the liar paradox, "this sentence is false", made exact with Gödel numbers (@fig:inc-tarski). In natural language the paradox shows that the word "true" cannot be used without care. In arithmetic the argument is a proof, and it shows that the formula $\mathrm{True}$ does not exist. The result is called the **undefinability of truth**.

::: figure fig:inc-tarski {fig=f2-inc-tarski width=0.95}
The liar sentence. The diagonal lemma, applied to $\neg \mathrm{True}(y)$, gives a sentence $\lambda$ that is equivalent to $\neg \mathrm{True}(\overline{\ulcorner \lambda \urcorner})$. If $\lambda$ is true, then its number is not in $\mathrm{Tr}$, so $\lambda$ is false; if $\lambda$ is false, then its number is in $\mathrm{Tr}$, so $\lambda$ is true. So no formula $\mathrm{True}$ defines $\mathrm{Tr}$.
:::

The proof uses only the diagonal lemma and the soundness of $\mathsf{Q}$ in $\mathfrak{N}$. So it works for each structure in which a fixed point exists. Truth for a language can be defined in a stronger language, as the metalanguage does it in @def:fol-satisfaction, but not in the language itself.

Tarski's theorem already gives a form of incompleteness. Each set represented in $\mathsf{Q}$ is defined in $\mathfrak{N}$ by the same formula. So $\mathrm{Tr}$ is not representable, and by @prop:inc-representability no program decides it. Let $T$ be a theory with a decidable set of axioms whose axioms are true in $\mathfrak{N}$. The set of Gödel numbers of the sentences that $T$ proves is definable in $\mathfrak{N}$, by a formula built from the formula $\mathrm{Prf}_T$ of @sec:inc-statements. It is contained in $\mathrm{Tr}$, by soundness, and it is not equal to $\mathrm{Tr}$. So some true sentence is not a theorem of $T$. @sec:inc-statements finds such a sentence and drops the assumption that $T$ is true in $\mathfrak{N}$.

::: check chk:inc-tarski
1. Where does the proof of @thm:inc-tarski use that $\mathfrak{N}$ is a model of $\mathsf{Q}$?
2. The set of Gödel numbers of true bounded sentences is decidable, by @alg:pa-delta-zero. Why does this not contradict @thm:inc-tarski?
3. Let $X$ be the set of Gödel numbers of the sentences that are false in $\mathfrak{N}$. Is $X$ definable in $\mathfrak{N}$?
:::
