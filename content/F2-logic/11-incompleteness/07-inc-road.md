---
title: Limits of the theorems and the road ahead
---

The incompleteness theorems are often quoted in forms that they do not support. This section first lists what they do not say. Then it draws one more consequence, the undecidability of provability, and it lists what F5 Computability proves.

## What the theorems do not say

Each hypothesis of @thm:inc-first is needed. @fig:inc-map places the theories of this volume.

1. Not each theory of arithmetic is incomplete. Presburger arithmetic is complete and decidable (@thm:pa-presburger-complete). Its language has no multiplication, so it does not contain $\mathsf{Q}$, and @thm:inc-first does not apply to it.
2. The theory $\operatorname{Th}(\mathfrak{N})$ contains $\mathsf{Q}$ and is complete (@prop:dfn-th-complete). So its set of axioms is not decidable, and no program lists it (@exr:inc-th-not-listable). Incompleteness is a property of theories that a program can check, not of arithmetic.
3. The sentence $G_T$ is not "true but unprovable" in an absolute sense. It is true in $\mathfrak{N}$ and not provable in $T$. The theory $T \cup \{G_T\}$ proves it, and this theory has its own sentence $G_{T \cup \{G_T\}}$ that it does not decide.
4. The second theorem does not say that the consistency of $\mathsf{PA}$ is in doubt. It says that $\mathsf{PA}$ does not prove $\mathrm{Con}_{\mathsf{PA}}$. Stronger theories prove it. Set theory proves that $\mathfrak{N}$ is a model of $\mathsf{PA}$, so by soundness it proves $\mathrm{Con}_{\mathsf{PA}}$. F13 Proof Theory proves $\mathrm{Con}_{\mathsf{PA}}$ in a weak theory with one added principle, induction along the ordinal $\varepsilon_0$.
5. The theorems need a theory that a program can check, but a list is enough. If a program lists the axioms $\alpha_0, \alpha_1, \dots$ of $T$, replace $\alpha_n$ by the conjunction of $n + 1$ copies of $\alpha_n$. The new set of axioms has the same theorems, and it is decidable: count the copies, then run the list up to that index.

::: figure fig:inc-map {fig=f2-inc-map width=0.95}
Theories of arithmetic. Presburger arithmetic $\mathsf{Pr}$ is complete and decidable, and it does not contain $\mathsf{Q}$. The theories $\mathsf{Q} \subseteq \mathsf{PA} \subseteq \mathsf{PA} \cup \{\mathrm{Con}_{\mathsf{PA}}\}$ have decidable sets of axioms and are not complete. The theory $\operatorname{Th}(\mathfrak{N})$ contains all of them and is complete, and no program lists it.
:::

## Provability is not decidable

The diagonal argument of Tarski's theorem works for each set that is represented in $\mathsf{Q}$. With the set of theorems of $T$ it gives the next result. The theory $T$ here need not have a decidable set of axioms.

::: corollary cor:inc-church (Undecidability of provability)
1. Let $T$ be a consistent theory in $\mathcal{L}_A$ that contains $\mathsf{Q}$. Then no program decides, for each sentence $\sigma$, whether $T \vdash \sigma$.
2. No program decides, for each sentence $\sigma$ of $\mathcal{L}_A$, whether $\sigma$ is valid.
:::

::: proof
1. Suppose that a program decides whether $T \vdash \sigma$. Then a program decides membership in the set $D$ of Gödel numbers of the theorems of $T$: decode the number with @alg:inc-decode, test that it is a sentence, and run the first program. By part 2 of @prop:inc-representability, a formula $\theta(y)$ represents $D$ in $\mathsf{Q}$. The diagonal lemma, applied to $\neg \theta(y)$, gives $\sigma$ with $\mathsf{Q} \vdash \sigma \leftrightarrow \neg \theta(\overline{\ulcorner \sigma \urcorner})$. If $T \vdash \sigma$, then $\ulcorner \sigma \urcorner \in D$, so $\mathsf{Q} \vdash \theta(\overline{\ulcorner \sigma \urcorner})$, so $\mathsf{Q} \vdash \neg \sigma$, and $T$ is inconsistent. If $T \nvdash \sigma$, then $\mathsf{Q} \vdash \neg \theta(\overline{\ulcorner \sigma \urcorner})$, so $\mathsf{Q} \vdash \sigma$, and $T \vdash \sigma$. Both cases are impossible.
2. Let $\kappa$ be the conjunction of the eight axioms of $\mathsf{Q}$. A sentence $\sigma$ is a theorem of $\mathsf{Q}$ if and only if $\vdash \kappa \to \sigma$, by ${\to}\mathrm{I}$ and ${\to}\mathrm{E}$, and if and only if $\kappa \to \sigma$ is valid, by soundness and the completeness theorem (@thm:henk-completeness). So a program that decides validity also decides provability in $\mathsf{Q}$. The theory $\mathsf{Q}$ is consistent, since $\mathfrak{N} \models \mathsf{Q}$, and part 1 applies.
:::

Part 2 is the form of Church's theorem (@thm:henk-church) for the language $\mathcal{L}_A$ [@church1936; @turing1937]. With @prop:henk-listable it shows that no program lists the sentences of $\mathcal{L}_A$ that are not valid. Part 1 also gives a second proof of the conclusion of @cor:inc-rosser. A complete theory with a listable set of axioms is decidable (@rem:dfn-complete-decidable), and by part 1 a consistent $T$ that contains $\mathsf{Q}$ is not decidable. So such a $T$ is not complete. This proof does not name a sentence that $T$ does not decide.

## What F5 proves

Two results of this chapter are stated without proof: the representability theorem (@prop:inc-representability) and the derivability conditions (@prop:inc-derivability-conditions). Both need an exact definition of a program. F5 Computability gives it, and @fig:inc-road shows how the parts fit.

::: figure fig:inc-road {fig=f2-inc-road width=0.95}
The results of this chapter. The boxes with dashed edges are stated here without proof. They are representability, which F5 proves, and the derivability conditions, of which F5 proves the first. The other boxes are proved in this chapter from them, the coding of @sec:inc-numbering and the $\beta$ function of @sec:inc-beta.
:::

F5 defines the computable functions in several ways, by machines and by recursion, and proves that the definitions agree. It proves that a set is decidable if and only if both the set and its complement are listable, and that the set of programs that stop is listable but not decidable. It proves @prop:inc-representability with the $\beta$ function of @sec:inc-beta.

Of the derivability conditions, F5 proves D1. It explains the ideas behind D2 and D3, and for their proofs it refers to the literature [@hilbertbernays1939; @smith2013]. The planned volume F13 Proof Theory is to prove all three conditions for primitive recursive arithmetic, a theory that is weaker than $\mathsf{PA}$.

F8 Model Theory returns to the nonstandard models of $\mathsf{PA}$, where $\neg G_{\mathsf{PA}}$ is true and the witness of $\mathrm{Prov}_{\mathsf{PA}}$ is a nonstandard number. F13 Proof Theory measures the strength of $\mathsf{PA}$ and proves $\mathrm{Con}_{\mathsf{PA}}$ as described above.

::: check chk:inc-road
1. Presburger arithmetic has a decidable set of axioms and is consistent. Which hypothesis of @thm:inc-first fails for it?
2. Let $\mathfrak{M}$ be a model of $\mathsf{PA} \cup \{\neg G_{\mathsf{PA}}\}$. Explain why an element $c$ with $\mathfrak{M} \models \mathrm{Prf}_{\mathsf{PA}}[c, \ulcorner G_{\mathsf{PA}} \urcorner]$ is not the value of a numeral.
3. Why does part 1 of @cor:inc-church not need a decidable set of axioms, while @thm:inc-first does?
:::
