---
title: Metric Diophantine approximation and the Duffin-Schaeffer theorem
---

Choose a real number at random. How well do fractions approximate it? The chapters before this one treated given numbers, such as $e$ or $\sqrt[3]2$, and there the questions are hard. For almost every number the answers are complete: a series decides them. @fig:dmet-union shows two series. The intervals of the first cover more and more of $[0, 1)$, and those of the second cover only about a third for the denominators up to $1000$.

::: figure fig:dmet-union {fig=t8-dmet-union width=0.85}
The measure of the union of the intervals of radius $\frac1{q^2\log q}$ (upper curve) and $\frac1{q^2(\log q)^2}$ (lower curve) round the reduced fractions with denominators from $10$ to $Q$, for $Q \leq 1000$. The dashed curves are the sums of the lengths.
:::

We prove the theorem of Duffin and Schaeffer, and we state the theorem of Koukoulopoulos and Maynard, which decides the question for every function. Then we look inside the sets of measure zero. A Cantor set finds their dimension, and a game with two players shows that a set of measure zero can meet all its translates. The last sections treat several numbers at once.

## Goals

After this chapter you can:

- decide with a series if almost every number has infinitely many approximations of a given quality;
- prove that the answer is always "almost all" or "almost none";
- compute the Hausdorff dimension of the numbers with a given order of approximation;
- play Schmidt's game for the badly approximable numbers;
- prove the theorem of Khinchin and Groshev for at least two variables.

## Prerequisites

From N6 you need the lemma of Borel and Cantelli (@prop:mct-borel-cantelli), points of density (@thm:ldiff-density) and the mass distribution principle (@thm:haus-mass-distribution). From T1 you need the function $\varphi$ and the mean of its values (@prop:arf-phi-sum). Chapters 1 to 3 gave badly approximable systems (@def:dgeo-bad), the irrationality exponent (@def:dcfr-irrationality-exponent) and the Liouville numbers.
