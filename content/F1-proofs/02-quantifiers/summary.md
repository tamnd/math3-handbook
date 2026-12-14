---
title: Summary
---

- A predicate $P(x)$ on a domain $D$ gives a statement $P(a)$ for each object $a$ of $D$ (@def:predicate). Its truth set is made of the objects $a$ with $P(a)$ true, and it depends on the domain.
- The statement $\forall x \, P(x)$ is true when $P(a)$ is true for each $a$ in the domain, and $\exists x \, P(x)$ is true when $P(a)$ is true for at least one $a$ (@def:universal-quantifier, @def:existential-quantifier). On a finite domain they are a long "and" and a long "or".
- A quantifier binds its letter, and a bound letter can get another name. A condition goes into an implication after $\forall$ and into an "and" after $\exists$.
- To prove $\exists x \, P(x)$, give a witness. To prove $\forall x \, P(x)$, take an arbitrary object and prove $P$ for it. One counterexample disproves $\forall x \, P(x)$.
- The swap rule: $\neg \forall x \, P(x)$ means $\exists x \, \neg P(x)$, and $\neg \exists x \, P(x)$ means $\forall x \, \neg P(x)$ (@prop:negate-forall, @prop:negate-exists). The condition of a quantifier stays as it is.
- In nested quantifiers the order of a $\forall$ and an $\exists$ matters. $\exists y \, \forall x \, P(x, y)$ implies $\forall x \, \exists y \, P(x, y)$, and the converse fails (@prop:exists-forall-implies-forall-exists).
- A nested statement is a game: the Doubter chooses at $\forall$ and the Prover at $\exists$, and the statement is true when the Prover has a winning rule. The definition of a limit is such a game with three moves.
- $\exists! \, x \, P(x)$ says that exactly one object has $P$ (@def:unique-existence). Its proof has two parts: existence and uniqueness.
- In Lean a proof of `∀` is a function, a proof of `∃` is a pair of a witness and a proof, and `push_neg` applies the swap rule.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\forall x \, P(x)$ | for all $x$, $P(x)$ | @sec:for-all-there-exists |
| $\exists x \, P(x)$ | there exists $x$ with $P(x)$ | @sec:for-all-there-exists |
| $\exists! \, x \, P(x)$ | there exists exactly one $x$ with $P(x)$ | @sec:unique-existence |
| `∀ ∃ ∃!` | the quantifiers in Lean | @sec:quantifiers-in-lean |
