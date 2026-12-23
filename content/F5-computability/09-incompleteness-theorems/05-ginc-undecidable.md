---
title: Undecidable theories
---

@thm:ginc-undecidable is about theories that contain $\mathsf{Q}$. This section carries undecidability further: to theories that are merely consistent with $\mathsf{Q}$, and through interpretations to the integers and the rationals.

::: definition def:ginc-essentially-undecidable (Undecidable theory) {lean="none: Mathlib has no proof system for first order logic"}
A theory $T$ is **undecidable** when the set of its theorems is not decidable. A consistent theory $T$ is **essentially undecidable** when every consistent theory $T' \supseteq T$ in the same language is undecidable.
:::

::: proposition prop:ginc-q-essentially ($\mathsf{Q}$ is essentially undecidable) {lean="none: Mathlib has no proof system for first order logic"}
$\mathsf{Q}$ is essentially undecidable. Moreover, every theory $T$ in $\mathcal{L}_A$ such that $T \cup \mathsf{Q}$ is consistent is undecidable. In particular the set of valid sentences of $\mathcal{L}_A$ is undecidable.
:::

::: proof
The first claim is part 1 of @thm:ginc-undecidable. For the second, let $\bigwedge \mathsf{Q}$ be the conjunction of the eight axioms of $\mathsf{Q}$. Then $T \cup \mathsf{Q} \vdash \sigma$ exactly when $T \vdash \bigwedge \mathsf{Q} \to \sigma$. If $T$ were decidable, so would be $T \cup \mathsf{Q}$, which is consistent and contains $\mathsf{Q}$. For the last claim take $T = \emptyset$.
:::

The last claim is Church's theorem (@thm:rice-church) for the language $\mathcal{L}_A$. Chapter 7 proved it from the runs of Turing machines, and here it comes from arithmetic, as in @cor:inc-church. The proof needs $\mathsf{Q}$ to be finite. It covers $\mathsf{PA}$ all the same, since a theory consistent with $\mathsf{PA}$ is consistent with $\mathsf{Q}$.

## Interpretations

An interpretation of $\mathfrak{N}$ in a structure $\mathfrak{A}$ (@def:dfn-interpretation) translates each sentence $\sigma$ of $\mathcal{L}_A$ into a sentence $\sigma^*$ about $\mathfrak{A}$, and the translation is computable. @prop:dfn-interpretation-transfer says $\mathfrak{N} \models \sigma$ exactly when $\mathfrak{A} \models \sigma^*$.

::: proposition prop:ginc-interpretation (Interpretations carry undecidability) {lean="none: Mathlib has no proof system for first order logic and no interpretations of one theory in another"}
Let $\mathfrak{N}$ be interpretable in $\mathfrak{A}$. Then every theory $T$ with $\mathfrak{A} \models T$ is undecidable. In particular $\operatorname{Th}(\mathfrak{A})$ is undecidable.
:::

::: proof
Let $\chi$ be the conjunction of the translations of the eight axioms of $\mathsf{Q}$. Add to it the sentences that say that the formulas of the interpretation define a domain, an equivalence relation that respects the other formulas, and functions. Let $C$ be the set of $\sigma$ with $T \vdash \chi \to \sigma^*$. If $\mathsf{Q} \vdash \sigma$, then each model $\mathfrak{M}$ of $T$ and $\chi$ interprets a model of $\mathsf{Q}$, which satisfies $\sigma$, so $\mathfrak{M} \models \sigma^*$. Thus $\sigma \in C$. If $\mathsf{Q} \vdash \neg \sigma$, then $\mathfrak{N} \models \neg \sigma$, so $\mathfrak{A} \models \chi \wedge \neg \sigma^*$, and $\sigma \notin C$ since $\mathfrak{A} \models T$. If $T$ were decidable, $C$ would be decidable, against @thm:ginc-undecidable.
:::

By Lagrange's four-square theorem, the natural numbers are the integers $a^2 + b^2 + c^2 + e^2$. So the formula $\exists a \, \exists b \, \exists c \, \exists e \, (x = a \cdot a + b \cdot b + c \cdot c + e \cdot e)$ defines $\mathbb{N}$ in $(\mathbb{Z}, +, \cdot)$. The interpretation also needs $0$, $S$ and $<$ without parameters (@def:dfn-interpretation). Here $0$ is the $x$ with $x + x = x$, $1$ is the unit, $S(x) = x + 1$, and $x < y$ says $\exists a \, \exists b \, \exists c \, \exists e \, (y = x + 1 + a \cdot a + b \cdot b + c \cdot c + e \cdot e)$. The proposition gives the following.

- $\operatorname{Th}(\mathbb{Z}, +, \cdot)$ is undecidable.
- The theory of commutative rings is undecidable, since $\mathbb{Z}$ is a model of it.

::: proposition prop:ginc-robinson-q (J. Robinson, stated) {lean="none: the book states this result without a proof"}
The set $\mathbb{Z}$ is definable in the field $(\mathbb{Q}, +, \cdot)$. Hence $\operatorname{Th}(\mathbb{Q}, +, \cdot)$ and the theory of fields are undecidable [@robinson1949].
:::

Robinson's formula uses the arithmetic of quadratic forms over $\mathbb{Q}$, and this chapter does not prove it. @fig:ginc-interpretations collects the theories of this section.

::: figure fig:ginc-interpretations {fig=f5-ginc-interpretations width=1.0}
Undecidable and decidable theories. An arrow from $\mathfrak{B}$ to $\mathfrak{A}$ means that $\mathfrak{B}$ is interpretable in $\mathfrak{A}$, and undecidability moves along it. $\mathfrak{N}$ sits in $\mathbb{Z}$ by four squares and $\mathbb{Z}$ in $\mathbb{Q}$ by Robinson's formula. Presburger arithmetic $\mathsf{Pr}$ and the real field are decidable.
:::

On the other side stand Presburger arithmetic $\mathsf{Pr}$, in the language of $(\mathbb{N}, 0, S, +, <)$, which is decidable (@thm:pa-presburger-complete), and the theory of $(\mathbb{R}, +, \cdot)$, which Tarski decided by quantifier elimination [@tarski1951]. Multiplication cannot be defined from addition in $\mathbb{N}$ (@prop:pa-mul-not-definable), and in $\mathbb{R}$ the integers cannot be defined. So it is the combination of $+$ and $\cdot$ on the integers that makes arithmetic undecidable. The proof of @thm:ginc-undecidable fails for $\mathsf{Pr}$ at @prop:ginc-graph: the $\beta$ function needs multiplication.

::: check chk:ginc-undecidable
1. Is the empty theory in $\mathcal{L}_A$ essentially undecidable?
2. Name a decidable theory in $\mathcal{L}_A$ that contains $\mathsf{Q}$, or say why there is none.
3. Why does the interpretation of $\mathfrak{N}$ in $\mathbb{Z}$ need multiplication?
:::
