---
title: Summary
---

- Self-application makes the untyped calculus unfit for a logic (@sec:stlc-why); simple types rule it out.
- Simple types are built from atoms by $\to$ (@def:stlc-type). The rules var, ${\to}\mathrm{I}$ and ${\to}\mathrm{E}$ derive judgements $\Gamma \vdash M : A$ (@def:stlc-context, @def:stlc-typing, @fig:stlc-rules), in the style of Church or of Curry (@fig:stlc-church-curry), and `Check` builds the derivations (@alg:stlc-check).
- Typing has weakening, generation and, in the style of Church, unique types (@prop:stlc-weakening, @prop:stlc-generation, @prop:stlc-unique-type). No typable term contains $x x$ (@prop:stlc-no-omega). β-steps keep types (@prop:stlc-substitution, @thm:stlc-subject-reduction); β-expansions need not.
- The types of a pure term are the solutions of its type equations (@prop:stlc-equations). Robinson's unification solves them or fails at the occurs check (@alg:stlc-infer, @prop:stlc-unification, @fig:stlc-unification), so every typable term has a principal type (@def:stlc-unifier, @thm:stlc-principal).
- A step creates only redexes of smaller degree (@def:stlc-degree, @lem:stlc-created), so every typed term has a normal form (@thm:stlc-weak-normalization, @alg:stlc-normalize, @fig:stlc-degrees), possibly after a tower of exponentials of steps (@eq:stlc-tower-lower, @fig:stlc-tower).
- Tait's reducible terms satisfy CR1 to CR3 (@def:stlc-reducible, @fig:stlc-reducibility, @prop:stlc-reducible-sn), and with @lem:stlc-abstraction every typed term is reducible (@thm:stlc-tait), so strongly normalizing (@thm:stlc-strong-normalization).
- At $N$ the closed normal terms are the numerals and $\lambda f.f$ (@lem:stlc-closed-normal). The definable functions are the extended polynomials (@fig:stlc-numerals, @thm:stlc-schwichtenberg), so the predecessor is not (@prop:stlc-no-predecessor), and the calculus cannot interpret itself at $N$ (@prop:stlc-no-interpreter).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $o$, $o'$ | base types | @sec:stlc-rules |
| $A \to B$ | the type of functions from $A$ to $B$ | @sec:stlc-rules |
| $\Gamma \vdash M : A$ | the term $M$ has the type $A$ in the context $\Gamma$ | @sec:stlc-rules |
| $\operatorname{dom}(\Gamma)$ | the variables of the context $\Gamma$ | @sec:stlc-rules |
| $\lvert M \rvert$ | the erasure of a Church-style term, its pure term | @sec:stlc-rules |
| $A \times B$, $A + B$ | the product and the sum of two types | @sec:stlc-rules |
| $\tau(M)$, $E(M)$ | the type with variables and the equations of a pure term | @sec:stlc-inference |
| $\delta(A)$ | the degree of a type, its height | @sec:stlc-weak |
| $N_A$ | the type $(A \to A) \to A \to A$ of the numerals at $A$; $N$ is $N_o$ | @sec:stlc-weak |
| $2 \uparrow\uparrow k$ | the tower of $k$ twos | @sec:stlc-weak |
| $\mathrm{Red}_A$ | the reducible terms of the type $A$ | @sec:stlc-tait |
| $M[\vec{x} := \vec{N}]$ | simultaneous substitution | @sec:stlc-tait |
| $\overline{n}_A$ | the Church numeral of $n$ at the type $A$ | @sec:stlc-expressive |
