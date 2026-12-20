---
title: Summary
---

- A Diophantine set is the set of parameters for which a polynomial equation with integer coefficients has a solution in $\mathbb{N}$. Such sets are closed under $\vee$, $\wedge$ and $\exists$ (@def:mrdp-diophantine, @prop:mrdp-closure, @fig:mrdp-examples).
- Diophantine sets are c.e., and the MRDP theorem gives the converse. So Hilbert's tenth problem has no algorithm, and there are a universal equation and a polynomial for the primes (@thm:mrdp-ce, @thm:mrdp-mrdp, @thm:mrdp-tenth, @prop:mrdp-primes).
- The solutions of $x^2 - (a^2 - 1) y^2 = 1$ are the Pell sequences. Their congruences and the step-down lemma recover an index from residues (@def:mrdp-pell-sequence, @thm:mrdp-pell-solutions, @prop:mrdp-congruences, @prop:mrdp-step-down).
- $y = y_k(a)$ and $m = n^k$ are Diophantine, and so are binomials, factorials, products and $\preceq$ (@thm:mrdp-exponential, @prop:mrdp-binomial).
- The Chinese remainder theorem packs a bounded $\forall$ into one number (@thm:mrdp-bounded, @cor:mrdp-bounded).
- Two proofs of the MRDP theorem: by induction on bounded formulas, and by the digits of a register machine run (@prop:mrdp-register, @alg:mrdp-arithmetize).

| Symbol | Meaning | Section |
| --- | --- | --- |
| $x_n(a)$, $y_n(a)$ | the Pell sequences, $x_n + y_n \sqrt{a^2 - 1} = (a + \sqrt{a^2 - 1})^n$ | @sec:mrdp-pell |
| $a \preceq b$ | each binary digit $1$ of $a$ is a digit $1$ of $b$ | @sec:mrdp-exponential |
