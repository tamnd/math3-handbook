---
title: Notes
---

## History

The number $e$ came from a question about money. In 1683 Jacob Bernoulli of Basel asked how much a sum grows in a year when the interest is added at each moment. He studied the amounts $\left(1 + \frac1n\right)^n$ and showed that they stay between 2 and 3. In 1690 he put the question in print in the journal Acta Eruditorum [@maor1994]. His proof used the opened brackets of @prop:enum-expand. The inequality of @prop:dbl-bernoulli, with his name, also appears in his work on series, which came out with his book Ars conjectandi in 1713 [@bernoulli1713].

Leonhard Euler gave the number its letter. He wrote $e$ in a letter to Christian Goldbach in 1731, and his book Mechanica of 1736 used it in print. Nobody knows why he chose this letter. In 1737 Euler proved that $e$ is not a fraction, by a method of continued fractions. In his Introductio of 1748 he gave the series of @thm:enum-series and many decimals of $e$ [@euler1748, Chapter 7]. He also wrote $e^x = \left(1 + \frac{x}{n}\right)^n$ for an "infinitely large" $n$. @exr:enum-not-fraction gives a shorter proof with the series. In 1873 Charles Hermite proved more: $e$ is not a root of any polynomial with whole coefficients (@fig:enum-history).

::: figure fig:enum-history {fig=s18-enum-history width=0.95}
The early history of $e$. Napier's tables of logarithms (1614) hide the number, and Bernoulli's question (1683) finds it between 2 and 3. Euler names it (1731), proves that it is not a fraction (1737) and gives its series (1748). Hermite proves that it is not a root of a polynomial (1873).
:::

The logarithms of John Napier, printed in 1614, came before the number. His tables stand close to logarithms with the base $\frac1e$, but Napier did not know this. Maor tells the full story, from Napier and Bernoulli to Euler [@maor1994].

## Where it goes

Chapter 7 defines the logarithm, and the logarithm to the base $e$ is the natural logarithm $\ln$. With it, $b^x = e^{x \ln b}$, so every exponential function is the natural one with a changed scale of $x$. The slopes $0.693$ and $1.099$ of @sec:enum-natural-exp are $\ln 2$ and $\ln 3$. Chapter 10 uses $e^{rt}$ for growth and decay in nature, and @exr:enum-doubling-time is its rule of 70.

This chapter treats the limits of $a_n$ and $s_j$ with nested intervals. N1 Calculus defines limits and derivatives in full. It proves that $a_n$ and $s_j$ have the same limit, that $e^x$ is its own derivative, and that $e^x \ge 1 + x$ for every real $x$. The series of @thm:enum-series is the first example of a Taylor series. The opened brackets of @prop:enum-expand are a case of the binomial theorem of S21, and S20 Sequences and Series studies sums like $s_j$. Simmons [@simmons1981] and Axler [@axler2012] treat $e$ and continuous compounding for a precalculus course.
