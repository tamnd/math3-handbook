---
title: "Hilbert's tenth problem"
---

In 1900 Hilbert asked for a method that decides whether a polynomial equation with integer coefficients has a solution in integers. Seventy years later the answer was no. This chapter proves the theorem behind it: the c.e. sets of Chapter 8 are exactly the sets defined by polynomial equations.

::: figure fig:mrdp-opening {fig=f5-mrdp-opening width=1.0}
The plan of the proof. Pell sequences grow like powers, so exponentiation is Diophantine. A bounded universal quantifier can be packed into one number by the Chinese remainder theorem. Together they turn every $\Sigma_1$ formula into an equation. The register machines of Chapter 1 give a second route, dashed, which replaces the bounded quantifier step but still needs exponentiation.
:::

The proof joins the work of four people over twenty years: Davis, Putnam, Julia Robinson and Matiyasevich. It closes a circle in the volume: a program, a $\Sigma_1$ formula and a polynomial now define the same sets. The Go package is `examples/F5/dioph`.

## Goals

After this chapter you can:

- define Diophantine sets and show that sets such as the composites are Diophantine;
- prove the facts about Pell sequences that the proof needs, the step-down lemma among them;
- prove that $m = n^k$ is Diophantine;
- remove a bounded universal quantifier by the Chinese remainder theorem;
- prove the MRDP theorem in two ways, and deduce that Hilbert's tenth problem has no algorithm;
- derive a polynomial for the primes and a universal Diophantine equation.

## Prerequisites

Register machines and the pairing function (@def:rgm-program, @def:rgm-configuration, @alg:rgm-pair), c.e. sets (@def:cenum-ce, @thm:cenum-equivalent-forms, @prop:cenum-k-ce), $\Sigma_1$ formulas (@def:ginc-sigma-one, @thm:ginc-ce-sigma-one) and bounded formulas (@def:pa-delta-zero). Pell's equation of T1 (@def:pell-equation) helps but is not needed.
