---
title: Summary
---

- λ-terms are taken up to α-equivalence, and substitution avoids capture (@def:lcalc-term, @prop:lcalc-substitution).
- A step contracts a redex $(\lambda x.\, M) N$ to $M[N/x]$. A β-normal form has no redex, and $\Omega$ has no normal form (@def:lcalc-beta, @def:lcalc-normal-form, @alg:lcalc-reduce).
- β-reduction is confluent (@thm:lcalc-church-rosser), so normal forms are unique, and normal order finds them (@thm:lcalc-unique-normal-form, @thm:lcalc-standardization).
- Church numerals carry arithmetic, and the predecessor iterates on pairs (@prop:lcalc-arithmetic, @prop:lcalc-predecessor).
- Recursion is a fixed point, $\mathsf{Y} F$ or $\Theta F$ (@thm:lcalc-fixed-point, @prop:lcalc-y-combinator).
- The λ-definable functions are the partial recursive functions (@thm:lcalc-equivalence).
- Bracket abstraction turns every λ-term into $\mathsf{S}$ and $\mathsf{K}$ (@thm:lcalc-bracket).

| Symbol | Meaning | Section |
| --- | --- | --- |
| $M \mathrel{=_\alpha} N$ | α-equivalence, equality up to the names of bound variables | @sec:lcalc-terms |
| $M \to_\beta N$ | one step of β-reduction | @sec:lcalc-beta |
| $M \twoheadrightarrow_\beta N$ | β-reduction in zero or more steps | @sec:lcalc-beta |
| $M \mathrel{=_\beta} N$ | β-conversion, the least equivalence relation that contains β-reduction | @sec:lcalc-beta |
| $\Omega$ | the term $(\lambda x.\, x x)(\lambda x.\, x x)$, which reduces only to itself | @sec:lcalc-beta |
| $M \Rightarrow N$ | parallel reduction of λ-terms, any set of redexes contracted at once | @sec:lcalc-church-rosser |
| $c_n$ | the Church numeral of $n$, the term $\lambda f x.\, f^n x$ | @sec:lcalc-numerals |
| $\mathsf{Y}$ | Curry's fixed point combinator $\lambda f.\, (\lambda x.\, f (x x))(\lambda x.\, f (x x))$ | @sec:lcalc-fixed-points |
| $\Theta$ | Turing's fixed point combinator $A A$, with $A = \lambda x f.\, f (x x f)$ | @sec:lcalc-fixed-points |
| $\mathsf{S}$ | the combinator $\lambda x y z.\, x z (y z)$ | @sec:lcalc-combinators |
| $\mathsf{K}$ | the combinator $\lambda x y.\, x$ | @sec:lcalc-combinators |
