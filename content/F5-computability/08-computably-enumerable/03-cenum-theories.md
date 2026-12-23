---
title: Theorems of a theory
---

F2 proved that a program lists the valid first-order sentences (@prop:henk-listable). This section restates that result, and two of its consequences, in the language of c.e. sets. Sentences are coded by numbers, as in @sec:inc-numbering. The set of codes of sentences is decidable, and so is the relation "$d$ codes a derivation of $\sigma$ from the assumptions $\alpha_1, \dots, \alpha_n$" (@prop:inc-derivation-check).

::: theorem thm:cenum-theories (Theorems form a c.e. set) {lean="none: Mathlib has no numbering of formulas and no proof system for first order logic"}
Let $T$ be a theory in a finite language whose set of axioms is c.e. Then the set $\{ \sigma : T \models \sigma \}$ of its consequences is c.e.
:::

::: proof
If $T$ has no axioms, its consequences are the valid sentences, and @prop:henk-listable lists them. Otherwise, by @thm:cenum-equivalent-forms, the axioms are the values $g(0), g(1), \dots$ of a total computable $g$. Let $R(\sigma, z)$ say that $z = \pi(d, n)$ and $d$ codes a derivation of $\sigma$ whose open assumptions are among $g(0), \dots, g(n)$. Then $R$ is decidable. By completeness, $T \models \sigma$ exactly when $\exists z \, R(\sigma, z)$, which is form 4.
:::

The list is ordered by the size of the witness $z$, roughly by the length of the derivation. @fig:cenum-theory lists the theorems of Hofstadter's MIU system in this way [@hofstadter1979]. Its one axiom is $\mathrm{MI}$, and it has four rules of rewriting. The list reaches each theorem in finite time. It never says that $\mathrm{MU}$ is missing, and that question needs an invariant: the number of letters $\mathrm{I}$ is never a multiple of $3$.

::: figure fig:cenum-theory {fig=f5-cenum-theory width=1.0}
The theorems of the MIU system by the length of their shortest derivation, from $0$ to $3$ steps. The rules are $x\mathrm{I} \to x\mathrm{IU}$ (1), $\mathrm{M}x \to \mathrm{M}xx$ (2), $\mathrm{III} \to \mathrm{U}$ (3) and $\mathrm{UU} \to$ nothing (4). An arrow carries the number of the rule that it applies. The next level adds $14$ theorems. The word $\mathrm{MU}$ never appears.
:::

For the finite language of Church's theorem (@thm:rice-church), the valid sentences are c.e. and not decidable. So they are a second example of a set that is c.e. and not co-c.e. The sentences that are not valid are those with a countermodel, and no program lists them.

A complete theory is in a better position. For each sentence, it proves the sentence or its negation, and a program can wait for whichever comes first.

::: proposition prop:cenum-complete-decidable (Complete theories are decidable) {lean="none: Mathlib has no numbering of formulas and no proof system for first order logic"}
A complete theory in a finite language with a c.e. set of axioms is decidable: the set of its consequences is decidable.
:::

::: proof
Let $C$ be the set of consequences, which is c.e. by @thm:cenum-theories. A complete theory has a model (@def:dfn-complete-theory), so it does not prove both $\sigma$ and $\neg \sigma$. Hence a number lies outside $C$ exactly when it is not a sentence or the code of $\neg \sigma$ lies in $C$. The two conditions define c.e. sets, so $\overline{C}$ is c.e. by @prop:cenum-union, and @thm:cenum-complement applies.
:::

This proves @rem:dfn-complete-decidable of F2 for a finite language. Read backwards, it says that an undecidable complete theory has no c.e. set of axioms. The theory of the natural numbers is complete. So the fact that no program lists it (@exr:inc-th-not-listable) is the statement that it is not decidable. Chapter 9 proves this from the halting problem.

::: check chk:cenum-theories
1. Is the set of sentences that are not valid c.e.?
2. Why does the list of @fig:cenum-theory never show that $\mathrm{MU}$ is not a theorem?
3. A complete theory $T$ has a c.e. set of axioms. On the input $\sigma$, for which two sentences does the decider wait?
:::
