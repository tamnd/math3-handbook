---
title: Summary
---

- Church's $\lambda x.M$ is the function with the value $M$ at $x$, and $F A$ applies $F$ to $A$ (@sec:ulc-rules). A function of several arguments is a function of one argument whose values are functions. The pure calculus keeps only variables, application and $\lambda$, and its one rule of computation, β, puts the argument for the bound variable.
- Pure λ-terms are trees built from variables by application and abstraction (@def:ulc-term, @fig:ulc-tree). $\operatorname{FV}(M)$ is the set of the free variables of $M$ (@def:ulc-free-variables). Terms that differ only in the names of their bound variables are α-equivalent, and are treated as equal (@def:ulc-alpha, @prop:ulc-alpha).
- Substitution $M[x := N]$ replaces the free occurrences of $x$ by $N$, and renames a $\lambda$ that would capture a free variable of $N$ (@def:ulc-substitution, @fig:ulc-capture). Two substitutions can be exchanged by the substitution lemma when $x \notin \operatorname{FV}(L)$ (@thm:ulc-substitution-lemma).
- With de Bruijn indices a bound variable is the number of $\lambda$ nodes between it and its binder (@def:ulc-de-bruijn, @fig:ulc-de-bruijn). The shift and the substitution on indices need no renaming (@def:ulc-shift, @alg:ulc-subst, @prop:ulc-shift). Two terms are α-equivalent exactly when their translations are equal, and substitution commutes with the translation (@alg:ulc-parse, @thm:ulc-de-bruijn). Lean's kernel stores bound variables in this way.
- β-reduction contracts $(\lambda x.M) N$ to $M[x := N]$ anywhere in a term, and η-reduction contracts $\lambda x.M x$ to $M$ when $x \notin \operatorname{FV}(M)$ (@def:ulc-beta-eta). A term is weakly normalizing if it has a normal form and strongly normalizing if it has no infinite reduction (@def:ulc-normalizing). $\Omega$ has no normal form, and $(\lambda x.y)\,\Omega$ has a normal form and an infinite reduction (@prop:ulc-omega, @fig:ulc-omega).
- A relation is confluent when its steps in sequence have the diamond property (@def:ulc-confluent). The β-steps do not have the diamond property, even with zero steps allowed (@prop:ulc-diamond-fails, @fig:ulc-diamond). Parallel reduction has it (@def:ulc-parallel, @lem:ulc-parallel), since every parallel reduct of $M$ reaches the complete development $M^*$ in one parallel step (@def:ulc-development, @thm:ulc-triangle, @fig:ulc-development, @fig:ulc-triangle). With the tiling lemma (@lem:ulc-tiling) this proves the Church-Rosser theorem (@thm:ulc-church-rosser). So a term has at most one normal form, and the calculus is consistent (@prop:ulc-unique-normal-form). η is confluent too (@prop:ulc-eta-confluent).
- Normal order contracts the leftmost redex, and applicative order the leftmost innermost one (@alg:ulc-reduce, @fig:ulc-strategies). Normal order reaches the normal form whenever there is one (@thm:ulc-normalization), while applicative order can run for ever on an argument that the function deletes. Lean's `whnf` stops at weak head normal form, and `#reduce` goes on to the normal form.
- The untyped calculus computes every computable function, with Church numerals and the fixed point combinator $Y$. So some terms have no normal form, and a logic built on the calculus, as Church's system of 1932 was, is inconsistent (see the Link section at the end of this chapter). Types, from Chapter 2 on, are the cure.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{FV}(M)$ | the set of the free variables of a λ-term | @sec:ulc-terms |
| $M[x := N]$ | the term $M$ with $N$ put for the free occurrences of $x$, renaming bound variables to avoid capture | @sec:ulc-substitution |
| $\ulcorner M \urcorner$ | the translation of a named term to de Bruijn indices | @sec:ulc-de-bruijn |
| $\mathrm{shift}^d_c(M)$ | the term with $d$ added to each index of $M$ that is at least $c$ | @sec:ulc-de-bruijn |
| $M \to_\beta N$ | one step of β-reduction | @sec:ulc-beta-eta |
| $M \twoheadrightarrow_\beta N$ | β-reduction in zero or more steps | @sec:ulc-beta-eta |
| $M \to_\eta N$ | one step of η-reduction | @sec:ulc-beta-eta |
| $M \twoheadrightarrow_\eta N$ | η-reduction in zero or more steps | @sec:ulc-beta-eta |
| $M \twoheadrightarrow_{\beta\eta} N$ | βη-reduction in zero or more steps | @sec:ulc-beta-eta |
| $\mathrm{SN}$ | the set of the strongly normalizing terms | @sec:ulc-beta-eta |
| $\nu(M)$ | the length of the longest reduction of a strongly normalizing term | @sec:ulc-beta-eta |
| $M \Rightarrow N$ | parallel reduction, any set of redexes contracted at once | @sec:ulc-confluence |
| $M^*$ | the complete development of $M$, with every redex of $M$ contracted | @sec:ulc-confluence |
