---
title: The incompleteness theorems
---

In this section $T$ is a theory in $\mathcal{L}_A$ with two properties. First, $T$ contains $\mathsf{Q}$: each axiom of $\mathsf{Q}$ is a theorem of $T$. Second, the set of axioms of $T$ is decidable. Both $\mathsf{Q}$ and $\mathsf{PA}$ have these properties. By @prop:inc-derivation-check and part 2 of @prop:inc-representability, some formula represents the derivations from $T$ in $\mathsf{Q}$.

::: definition def:inc-provability-predicate (Provability predicate, $\omega$-consistency)
1. Let $\mathrm{Prf}_T(x, y)$ be a formula that represents in $\mathsf{Q}$ the set of pairs $(n, m)$ such that $n$ codes a derivation of the sentence with the Gödel number $m$, with all open assumptions in $T$. The **provability predicate** of $T$ is the formula $\mathrm{Prov}_T(y) = \exists x \, \mathrm{Prf}_T(x, y)$.
2. The theory $T$ is *$\omega$-consistent* when there is no formula $\varphi(x)$ such that $T \vdash \exists x \, \varphi(x)$ and $T \vdash \neg \varphi(\bar{n})$ for each $n \in \mathbb{N}$.
:::

For each sentence $\sigma$, $T \vdash \sigma$ if and only if some derivation of $\sigma$ from $T$ exists, and so if and only if $\mathfrak{N} \models \mathrm{Prov}_T[\ulcorner \sigma \urcorner]$. The theory $T$ itself sees part of this:

- if $T \vdash \sigma$, then $\mathsf{Q} \vdash \mathrm{Prov}_T(\overline{\ulcorner \sigma \urcorner})$: let $n$ be the code of a derivation of $\sigma$, so that $\mathsf{Q} \vdash \mathrm{Prf}_T(\bar{n}, \overline{\ulcorner \sigma \urcorner})$, and apply ${\exists}\mathrm{I}$;
- if $T \nvdash \sigma$, then $\mathsf{Q} \vdash \neg \mathrm{Prf}_T(\bar{n}, \overline{\ulcorner \sigma \urcorner})$ for each $n \in \mathbb{N}$, since no $n$ codes a derivation of $\sigma$.

The second item does not give $\mathsf{Q} \vdash \neg \mathrm{Prov}_T(\overline{\ulcorner \sigma \urcorner})$. It gives one proof for each $n$, and $\omega$-consistency is the condition that prevents $T$ from proving the opposite existential sentence. An $\omega$-consistent theory is consistent: an inconsistent theory proves $\exists x \, (x = x)$ and each $\neg (\bar{n} = \bar{n})$. Each theory whose axioms are true in $\mathfrak{N}$ is $\omega$-consistent, by soundness: if $T \vdash \exists x \, \varphi(x)$, then $\mathfrak{N} \models \varphi[n]$ for some $n$, and then $T \nvdash \neg \varphi(\bar{n})$.

## The first theorem

The diagonal lemma, applied to the formula $\neg \mathrm{Prov}_T(y)$, gives a sentence $G_T$ with
$$ \mathsf{Q} \vdash G_T \leftrightarrow \neg \mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner}) . $$
The sentence $G_T$ says "I am not provable in $T$". It is the liar sentence of @sec:inc-tarski with provability in place of truth. Truth is not definable, so the liar argument gave a contradiction. Provability is definable, so the same argument gives a sentence that $T$ does not decide.

::: theorem thm:inc-first (Gödel's first incompleteness theorem)
Let $T$ be a theory in $\mathcal{L}_A$ that contains $\mathsf{Q}$ and has a decidable set of axioms.

1. If $T$ is consistent, then $T \nvdash G_T$, and $\mathfrak{N} \models G_T$.
2. If $T$ is $\omega$-consistent, then $T \nvdash \neg G_T$.

So an $\omega$-consistent theory of this kind is not complete.
:::

::: proof
Since $T$ contains $\mathsf{Q}$, $T \vdash G_T \leftrightarrow \neg \mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})$.

1. Suppose $T \vdash G_T$. By the first item above, $\mathsf{Q} \vdash \mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})$, so $T$ proves it. From $T \vdash G_T$ and the biconditional, $T \vdash \neg \mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})$. So $T$ is inconsistent. Now let $T$ be consistent. Then $T \nvdash G_T$, so by the second item $\mathsf{Q} \vdash \neg \mathrm{Prf}_T(\bar{n}, \overline{\ulcorner G_T \urcorner})$ for each $n$. These sentences are true in $\mathfrak{N}$, since $\mathfrak{N} \models \mathsf{Q}$, and each element of $\mathbb{N}$ is the value of a numeral. So $\mathfrak{N} \models \neg \mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})$, and $\mathfrak{N} \models G_T$ by the biconditional and soundness.
2. Suppose $T \vdash \neg G_T$. The theory $T$ is consistent, so $T \nvdash G_T$ by part 1, and $T \vdash \neg \mathrm{Prf}_T(\bar{n}, \overline{\ulcorner G_T \urcorner})$ for each $n$. From $T \vdash \neg G_T$ and the biconditional, $T \vdash \exists x \, \mathrm{Prf}_T(x, \overline{\ulcorner G_T \urcorner})$. With $\varphi(x) = \mathrm{Prf}_T(x, \overline{\ulcorner G_T \urcorner})$, this shows that $T$ is not $\omega$-consistent.
:::

This result is the first **incompleteness theorem**. @fig:inc-goedel-sentence shows the two cases of the proof. The theory $\mathsf{PA}$ is true in $\mathfrak{N}$, so it is $\omega$-consistent, and $G_{\mathsf{PA}}$ is a true sentence of arithmetic that $\mathsf{PA}$ does not decide. The same holds for each extension of $\mathsf{PA}$ by true axioms, as long as the set of axioms stays decidable.

::: figure fig:inc-goedel-sentence {fig=f2-inc-goedel-sentence width=0.95}
The two cases of @thm:inc-first. Left: a derivation of $G_T$ has a code $n$, so $T$ proves $\mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})$ and also its negation, and $T$ is inconsistent. Right: a derivation of $\neg G_T$ makes $T$ prove $\exists x \, \mathrm{Prf}_T(x, \overline{\ulcorner G_T \urcorner})$, while $T$ refutes $\mathrm{Prf}_T(\bar{n}, \overline{\ulcorner G_T \urcorner})$ for each $n$, and $T$ is not $\omega$-consistent.
:::

The proof uses one stated result, @prop:inc-representability, for the formulas $\mathrm{Diag}$ and $\mathrm{Prf}_T$. Everything else is proved in this chapter. Part 2 needs $\omega$-consistency, and a change of the sentence removes this condition. Let $\mathrm{Neg}(y, w)$ be a formula that represents in $\mathsf{Q}$ the computable function $\ulcorner \varphi \urcorner \mapsto \ulcorner \neg \varphi \urcorner$, and let $z \leq x$ stand for $\exists v \, (v + z = x)$. The diagonal lemma gives a sentence $R_T$ with
$$ \mathsf{Q} \vdash R_T \leftrightarrow \forall x \, \Bigl( \mathrm{Prf}_T(x, \overline{\ulcorner R_T \urcorner}) \to \exists z \, \bigl( z \leq x \wedge \exists w \, (\mathrm{Neg}(\overline{\ulcorner R_T \urcorner}, w) \wedge \mathrm{Prf}_T(z, w)) \bigr) \Bigr) . $$
It says "if I am provable, then my negation has a proof with a code that is not larger". J. Barkley Rosser found this sentence [@rosser1936].

::: corollary cor:inc-rosser (Rosser's theorem, stated)
Let $T$ be a consistent theory in $\mathcal{L}_A$ that contains $\mathsf{Q}$ and has a decidable set of axioms. Then $T \nvdash R_T$ and $T \nvdash \neg R_T$. So $T$ is not complete.
:::

The proof follows the proof of @thm:inc-first, and the comparison of codes replaces $\omega$-consistency. @exr:inc-rosser asks for it.

## The second theorem

Consistency of $T$ is a statement about derivations, so it has a sentence of arithmetic. The number of the formula $\bot$ is $\ulcorner \bot \urcorner = 4$ by @ex:inc-codes. Let
$$ \mathrm{Con}_T = \neg \mathrm{Prov}_T(\bar{4}) , $$
which says "no derivation from $T$ ends with $\bot$". It is true in $\mathfrak{N}$ if and only if $T$ is consistent. The second theorem says that $T$ cannot prove $\mathrm{Con}_T$. Its proof formalizes part 1 of the first theorem inside $T$, and this needs three facts about $\mathrm{Prov}_T$.

::: proposition prop:inc-derivability-conditions (Derivability conditions, stated)
Let $T$ be a theory in $\mathcal{L}_A$ that contains $\mathsf{PA}$ and has a decidable set of axioms. There is a formula $\mathrm{Prf}_T$ as in @def:inc-provability-predicate such that for all sentences $\varphi$ and $\psi$:

- D1: if $T \vdash \varphi$, then $T \vdash \mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner})$;
- D2: $T \vdash \mathrm{Prov}_T(\overline{\ulcorner \varphi \to \psi \urcorner}) \to \bigl( \mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner}) \to \mathrm{Prov}_T(\overline{\ulcorner \psi \urcorner}) \bigr)$;
- D3: $T \vdash \mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner}) \to \mathrm{Prov}_T(\overline{\ulcorner \mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner}) \urcorner})$.
:::

D1 is the first item above, for each choice of $\mathrm{Prf}_T$. D2 says that $T$ knows the rule ${\to}\mathrm{E}$: it joins two derivations into one. D3 says that $T$ knows D1, and it is the hard part. The sentence $\mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner})$ is equivalent to a $\Sigma_1$ sentence, and the proof of D3 carries out inside $\mathsf{PA}$ the argument of @sec:pa-proves that $\mathsf{Q}$ proves each true $\Sigma_1$ sentence. D2 and D3 hold for the formula $\mathrm{Prf}_T$ that the proof of @prop:inc-representability builds from the program of @prop:inc-derivation-check, and they can fail for other formulas that represent the same set. [@smith2013] discusses the three conditions and their proofs.

::: theorem thm:inc-second (Gödel's second incompleteness theorem)
Let $T$ be a consistent theory in $\mathcal{L}_A$ that contains $\mathsf{PA}$ and has a decidable set of axioms, with $\mathrm{Prf}_T$ as in @prop:inc-derivability-conditions. Then $T \nvdash \mathrm{Con}_T$.
:::

::: proof
Write $P$ for the sentence $\mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})$, so that $T \vdash G_T \leftrightarrow \neg P$. We show $T \vdash P \to \mathrm{Prov}_T(\bar{4})$. From $T \vdash G_T \to \neg P$ we get $T \vdash G_T \to (P \to \bot)$ by the rules of Chapter 3. D1 gives $T \vdash \mathrm{Prov}_T(\overline{\ulcorner G_T \to (P \to \bot) \urcorner})$, and D2, used twice, gives
$$ T \vdash P \to \bigl( \mathrm{Prov}_T(\overline{\ulcorner P \urcorner}) \to \mathrm{Prov}_T(\bar{4}) \bigr) . $$
D3 with $\varphi = G_T$ gives $T \vdash P \to \mathrm{Prov}_T(\overline{\ulcorner P \urcorner})$. The two together give $T \vdash P \to \mathrm{Prov}_T(\bar{4})$. Take contrapositives: $T \vdash \mathrm{Con}_T \to \neg P$, and so $T \vdash \mathrm{Con}_T \to G_T$. If $T \vdash \mathrm{Con}_T$, then $T \vdash G_T$, and this contradicts part 1 of @thm:inc-first.
:::

The proof is part 1 of the first theorem, "if $T$ is consistent, then $T \nvdash G_T$", carried out inside $T$. Since $G_T$ says that it is not provable, this gives $T \vdash \mathrm{Con}_T \to G_T$, and $\mathrm{Con}_T$ cannot be a theorem. In particular $\mathsf{PA}$ does not prove $\mathrm{Con}_{\mathsf{PA}}$, and the theory $\mathsf{PA} \cup \{\neg \mathrm{Con}_{\mathsf{PA}}\}$ is consistent.

::: check chk:inc-statements
1. Show that $\mathsf{PA} \nvdash \neg G_{\mathsf{PA}}$ follows from part 2 of @thm:inc-first.
2. The theory $T = \mathsf{Q} \cup \{G_{\mathsf{Q}}\}$ contains $\mathsf{Q}$ and has a decidable set of axioms, and $T \vdash G_{\mathsf{Q}}$. Apply @thm:inc-first to $T$. Which sentence does $T$ not decide?
3. Let $T$ be inconsistent. Show that $T \vdash G_T$ and $T \vdash \mathrm{Con}_T$. Which hypothesis of the two theorems excludes this case?
:::
