---
title: Summary
---

- The induction axiom of a Peano system speaks about all subsets. First-order logic can state induction only for the sets that formulas define, one axiom for each formula (@def:pa-induction-schema).
- Robinson arithmetic $\mathsf{Q}$ has eight axioms on $0$, $S$, $+$, $\cdot$ and $<$ (@def:pa-robinson). It computes with numerals (@prop:pa-numerals), but it does not prove general laws such as $x + y = y + x$ (@prop:pa-q-not-commutative).
- Peano arithmetic $\mathsf{PA}$ is $\mathsf{Q}$ with the induction schema (@def:pa-peano-arithmetic). It proves the laws of arithmetic and order, the least number principle and division with remainder (@prop:pa-add-commutative, @prop:pa-order, @prop:pa-least-number, @prop:pa-division).
- $\mathsf{Q}$ decides each bounded sentence (@prop:pa-delta-zero-absolute) and proves each true $\Sigma_1$ sentence. A bounded search computes the truth of a bounded formula (@alg:pa-delta-zero).
- Each set of sentences true in $\mathfrak{N}$ has a countable nonstandard model (@thm:pa-nonstandard-exists). Its standard part is an initial segment (@prop:pa-standard-initial), and its order type is $\mathbb{N} + \mathbb{Q} \times \mathbb{Z}$ (@thm:pa-order-type).
- Overspill: a formula true at each standard element is true at a nonstandard one (@thm:pa-overspill). So the standard part is not definable (@prop:pa-standard-not-definable), and there is a nonstandard element divisible by each standard number (@prop:pa-divisible-element).
- Presburger arithmetic, the theory of addition without multiplication, is complete and decidable (@thm:pa-presburger-complete). Multiplication is not definable from addition (@prop:pa-mul-not-definable).
- Goodstein's theorem and the Paris-Harrington theorem are true in $\mathfrak{N}$ but not provable in $\mathsf{PA}$ (@thm:pa-goodstein). No nonstandard model of $\mathsf{PA}$ has computable operations (@thm:pa-tennenbaum).
