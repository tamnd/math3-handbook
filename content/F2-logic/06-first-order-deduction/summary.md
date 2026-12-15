---
title: Summary
---

- The rule ${\forall}\mathrm{E}$ infers $\varphi[t/x]$ from $\forall x \, \varphi$, and ${\forall}\mathrm{I}$ infers $\forall x \, \varphi$ from $\varphi$ (@def:fnd-forall-rules). The terms must be substitutable.
- The eigenvariable condition of ${\forall}\mathrm{I}$ says that $x$ is not free in an open assumption of the premise (@def:fnd-eigenvariable). It is the formal form of "let $x$ be arbitrary", and without it the rules derive false sentences (@fig:fnd-faulty-forall).
- The rule ${\exists}\mathrm{I}$ infers $\exists x \, \varphi$ from an instance $\varphi[t/x]$. The rule ${\exists}\mathrm{E}$ derives $\psi$ from $\exists x \, \varphi$ and a derivation of $\psi$ from $\varphi$, with $x$ not free in $\psi$ or in another open assumption (@def:fnd-exists-rules). It is the form of "let $x$ be such that".
- The rules for equality are $t = t$ and the replacement of $t$ by $u$ from $t = u$ (@def:fnd-equality-rules). Symmetry, transitivity and congruence follow (@prop:fnd-equality-derived).
- First-order derivations use these rules and those of Chapter 3 (@def:fnd-derivable). They derive the negation laws of the quantifiers (@prop:fnd-quantifier-negation), the exchange $\exists x \, \forall y \, \varphi \vdash \forall y \, \exists x \, \varphi$ (@prop:fnd-exchange), the drinker formula (@prop:fnd-drinker) and facts about groups from their axioms (@prop:fnd-group-identity).
- Soundness: if $\Gamma \vdash \varphi$, then $\Gamma \models \varphi$ (@thm:fnd-soundness). The cases of ${\forall}\mathrm{I}$ and ${\exists}\mathrm{E}$ use the coincidence lemma, and that is where the eigenvariable condition is needed. A countermodel proves that no derivation exists (@cor:fnd-countermodel).
- A theory is a set of sentences, and it is consistent when it does not derive $\bot$ (@def:fnd-consistent-theory). A theory with a model is consistent (@cor:fnd-consistent-if-model). The deduction theorem holds for sentences (@thm:fnd-deduction).
- A checker tests the eigenvariable conditions in the same walk as the rules, with a stack of the conditions in force (@alg:fnd-eigenvariable). Its cost grows with the number of quantifier steps on a path (@prop:fnd-check).
