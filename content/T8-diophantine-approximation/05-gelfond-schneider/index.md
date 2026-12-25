---
title: The Gelfond-Schneider theorem
---

Is $2^{\sqrt2}$ algebraic? The theorems of Chapter 4 say nothing here, because the exponent of $e$ in $2^{\sqrt2} = e^{\sqrt2\log2}$ is not algebraic. This chapter proves that the number is transcendental, and with it each power $\alpha^\beta$ with algebraic $\alpha \neq 0, 1$ and algebraic irrational $\beta$ (@fig:dgsc-power).

::: figure fig:dgsc-power {fig=t8-dgsc-power width=0.8}
The graph of $2^x$. The filled points have rational $x$ and an algebraic height. The hollow point has $x = \sqrt2$. Its coordinates are not both algebraic, by the theorem of this chapter.
:::

The proof uses a pattern that comes back in all later chapters of this volume. We suppose that the number is algebraic, and we build a function with many zeros. One of its values is not zero, and we bound this value from both sides. Two bounds that exclude each other end the proof. We carry out the pattern twice: with one determinant for real numbers, and with Siegel's lemma in general.

## Goals

After this chapter you can:

- state the Gelfond-Schneider theorem with the right care for the values of $\log\alpha$, and use it to decide whether a power or a quotient of logarithms is transcendental;
- bound a nonzero algebraic number from below by its denominator and its house;
- prove Siegel's lemma over $\mathbb{Z}$ and over a number field, and compute its bound;
- prove the real case with an interpolation determinant;
- follow the size of each constant through Gelfond's proof, and say where each hypothesis is used;
- state the six exponentials theorem, and give the status of the conjecture on four exponentials.

## Prerequisites

From T2 you need [[number-field|number fields]], their embeddings, the house (@def:nfld-house), the norm (@prop:nrmd-embeddings) and integral bases. From N5 you need Cauchy's integral formula (@thm:cif-integral-formula) and the maximum principle (@cor:cif-maximum-boundary). From Chapter 4 we use that $\log\alpha$ is transcendental for algebraic $\alpha \neq 0, 1$ (@cor:dlwt-functions), but only to explain why the proof divides by its powers. One exercise uses Minkowski's theorem on linear forms from Chapter 5 of T2 (@prop:geon-linear-forms).
