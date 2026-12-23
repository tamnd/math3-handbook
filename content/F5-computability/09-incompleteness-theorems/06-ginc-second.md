---
title: The second theorem and Löb's theorem
---

The second incompleteness theorem of F2 (@thm:inc-second) says that a consistent theory $T \supseteq \mathsf{PA}$ with decidable axioms does not prove $\mathrm{Con}_T$. Its proof used the derivability conditions, which F2 stated (@prop:inc-derivability-conditions), as it stated Rosser's theorem (@cor:inc-rosser) that @sec:ginc-halting proved. This section explains where the conditions come from and derives Löb's theorem, of which the second theorem is a case.

Let $T$ be such a theory. The relation "$x$ codes a derivation of the sentence $y$ from $T$" is decidable, and let $\mathrm{Prf}_T(x, y)$ be the formula that the proof of @thm:ginc-representability builds for it. Write $\Box \varphi$ for $\mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner})$ (@def:inc-provability-predicate). So $\mathrm{Con}_T$ is $\neg \Box \bot$.

::: proposition prop:ginc-derivability (Derivability conditions) {lean="none: Mathlib has no proof system for first order logic"}
For all sentences $\varphi$ and $\psi$:

- D1: if $T \vdash \varphi$, then $T \vdash \Box \varphi$;
- D2: $T \vdash \Box (\varphi \to \psi) \to (\Box \varphi \to \Box \psi)$;
- D3: $T \vdash \Box \varphi \to \Box \Box \varphi$.

This is @prop:inc-derivability-conditions for this $\mathrm{Prf}_T$. D1 holds for every formula that represents the relation in $\mathsf{Q}$. D2 and D3 can fail for other such formulas, and this chapter states them with references.
:::

::: proof
For D1, let $n$ code a derivation of $\varphi$ from $T$. Then $\mathsf{Q} \vdash \mathrm{Prf}_T(\bar{n}, \overline{\ulcorner \varphi \urcorner})$, since $\mathrm{Prf}_T$ represents the relation, and ${\exists}\mathrm{I}$ gives $\mathsf{Q} \vdash \Box \varphi$. D2 and D3 are proved in [@hilbertbernays1939; @smith2013].
:::

D2 says that $T$ knows modus ponens: two derivations, of $\varphi \to \psi$ and of $\varphi$, combine into one of $\psi$. Its proof needs $\mathsf{PA}$ to verify that the code of the combined derivation is computed correctly.

D3 rests on the formalized $\Sigma_1$-completeness: $\mathsf{PA} \vdash \sigma \to \Box \sigma$ for each $\Sigma_1$ sentence $\sigma$. It is the proof of @thm:ginc-sigma-one-complete carried out inside $\mathsf{PA}$, by induction on the bounded formula, and $\mathsf{Q}$ is not enough for it. The formula $\psi$ of @thm:ginc-representability is not $\Sigma_1$ as written, since $z \preceq w$ hides an unbounded $\exists v$ under $\to$. But $\mathsf{PA} \vdash z \preceq w \leftrightarrow z < S(w)$. With this, and with $u < S(z)$ to bound $\forall u$, $\mathsf{PA}$ proves $\Box \varphi$ equivalent to a $\Sigma_1$ sentence $\sigma$. The formalized completeness for $\sigma$, with D1 and D2 to pass between $\sigma$ and $\Box \varphi$ under $\Box$, gives D3. @fig:ginc-derivability shows what each condition moves.

::: figure fig:ginc-derivability {fig=f5-ginc-derivability width=1.0}
The derivability conditions. D1 turns a theorem of $T$ into a theorem about $T$. D2 is modus ponens under $\Box$. D3 is D1 proved inside $T$: from $\Box \varphi$, which $\mathsf{PA}$ proves equivalent to a $\Sigma_1$ sentence, $T$ derives $\Box \Box \varphi$.
:::

## Löb's theorem

Henkin asked about a sentence $H$ with $T \vdash H \leftrightarrow \Box H$, which says "I am provable". The diagonal lemma gives such sentences. Löb's answer is that $T$ proves them, and **Löb's theorem** says more [@lob1955].

::: theorem thm:ginc-lob (Löb's theorem) {lean="none: Mathlib has no proof system for first order logic"}
Let $T$ be a theory in $\mathcal{L}_A$ that contains $\mathsf{PA}$ and has decidable axioms, and let $\varphi$ be a sentence. If $T \vdash \Box \varphi \to \varphi$, then $T \vdash \varphi$.
:::

::: proof
By the diagonal lemma (@thm:inc-diagonal) applied to $\mathrm{Prov}_T(y) \to \varphi$, there is a sentence $L$ with $T \vdash L \leftrightarrow (\Box L \to \varphi)$. From $T \vdash L \to (\Box L \to \varphi)$, D1 once and D2 twice give
$$ T \vdash \Box L \to (\Box \Box L \to \Box \varphi) . $$
With D3, $T \vdash \Box L \to \Box \varphi$. By the hypothesis, $T \vdash \Box L \to \varphi$, and so $T \vdash L$ by the choice of $L$. Then D1 gives $T \vdash \Box L$, and so $T \vdash \varphi$.
:::

@fig:ginc-lob lays out the steps. With $\varphi = \bot$, Löb's theorem says: if $T \vdash \neg \Box \bot$, then $T \vdash \bot$. So a consistent $T$ does not prove $\mathrm{Con}_T$, which is the second theorem. The proof does not use @thm:inc-first at all.

::: figure fig:ginc-lob {fig=f5-ginc-lob width=1.0}
The proof of Löb's theorem. The diagonal lemma gives $L$, which says "if I am provable, then $\varphi$". The derivability conditions show $\Box L \to \Box \varphi$, the hypothesis turns it into $\Box L \to \varphi$, which is $L$. D1 gives $\Box L$, and modus ponens gives $\varphi$.
:::

Löb's theorem also says what $T$ thinks of its own soundness. The sentence $\Box \varphi \to \varphi$ says "if $T$ proves $\varphi$, then $\varphi$". By the theorem, $T$ proves it only for the $\varphi$ that $T$ proves anyway. So $T$ cannot prove its own soundness, even for one unprovable sentence.

::: check chk:ginc-second
1. Is $\mathrm{Con}_T$ a $\Sigma_1$ or a $\Pi_1$ sentence?
2. Does $T$ prove the sentence $H$ of Henkin's question?
3. Which of D1, D2, D3 does Löb's proof use more than once?
:::
