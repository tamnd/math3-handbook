---
title: Roth's theorem
---

Liouville allowed the exponent $n$ for an algebraic number of degree $n$, Thue $\frac n2 + 1$, and Dyson $\sqrt{2n}$. Roth's theorem of 1955 reaches $2$, which Dirichlet's theorem shows to be the end: an algebraic irrational number has only finitely many fractions with $\lvert\alpha - p/q\rvert < q^{-2-\varepsilon}$. @fig:drot-convergents shows the exponents $e$ with $\lvert\sqrt[3]2 - p/q\rvert = q^{-e}$ for the convergents of $\sqrt[3]2$.

::: figure fig:drot-convergents {fig=t8-drot-convergents width=0.9}
The exponents of the convergents $p_n/q_n$ of $\sqrt[3]2$ for $1 \leq n \leq 44$, against $\log_{10}q_n$. The lines are the exponents $3$, $2.5$, $\sqrt6$ and $2$ of Liouville, Thue and Siegel, Dyson and Roth. Only $\frac54$ is above $3$. The point at $q_{34}$ comes from the partial quotient $534$.
:::

The proof takes the method of Chapter 7 to $m$ variables. Most monomials of a polynomial in many variables have a weighted degree near the middle, so Siegel's lemma gives a polynomial with a large index at $(\alpha, \dots, \alpha)$. At $m$ good fractions the index stays large. Roth's lemma, proved with generalized Wronskians, says it must be small.

## Goals

After this chapter you can:

- compute the index of a polynomial in several variables and count the points of a box below a weighted level;
- build the auxiliary polynomial of Roth and bound its coefficients;
- use generalized Wronskians, and follow the induction of Roth's lemma;
- prove Roth's theorem with the choices in the right order, and say what the proof does not give;
- use Ridout's theorem for transcendence and for the powers of $\frac32$.

## Prerequisites

From Chapter 5 you need Siegel's lemma (@lem:dgsc-siegel), and from Chapter 7 the index (@def:dsie-index), the determinant of derivatives (@lem:dsie-nonvanishing) and the gap principle (@lem:dsie-gap). From Chapter 2 you need the exponent of a number from its partial quotients (@thm:dcfr-exponent), and from A4 Gauss's lemma (@thm:pring-gauss-lemma).
