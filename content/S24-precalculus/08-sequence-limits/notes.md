---
title: Notes
---

## History

Recursive rules for roots are older than the idea of a limit. Heron of Alexandria, in the first century, explains in his *Metrica* how to find the square root of 720. He averages a guess and 720 divided by the guess, and repeats this to get a better value [@heath1921]. A Babylonian clay tablet more than a thousand years older gives $\sqrt2$ correct to five decimals, written in base 60, and the method may go back that far. Archimedes, in the third century before our era, enclosed the circle between polygons with 6, 12, 24, 48 and 96 sides and found $3\frac{10}{71} < \pi < 3\frac17$ [@heath1921]. He never spoke of a limit: he proved by contradiction that the area of a circle could be neither larger nor smaller than a given value, which the Greeks called the method of exhaustion.

Leonhard Euler wrote the number $e$ as the value of $\left(1 + \frac1i\right)^i$ for an infinitely large number $i$, and expanded it into the series $1 + 1 + \frac{1}{2!} + \frac{1}{3!} + \dots$ in his *Introductio* of 1748 [@euler1748]. He had already shown in 1737 that $e$ is irrational, with continued fractions. The short proof of @thm:sql-e-irrational is usually credited to Joseph Fourier and was printed in 1815 [@maor1994].

The definition of a limit took a long time. Augustin-Louis Cauchy, in his *Cours d'analyse* of 1821, described a limit as a value that a variable approaches as close as one wants, and he used inequalities in his proofs [@cauchy1821]. Bernard Bolzano had used a similar idea in 1817. The form with $\varepsilon$ and $N$, in which every phrase about "approaching" is replaced by inequalities, became standard through the Berlin lectures of Karl Weierstrass in the 1860s. Around 1872, Richard Dedekind and Georg Cantor defined the real numbers in a way that proves the completeness that @thm:sql-monotone needs [@stillwell2010].

## Where it goes

The next two chapters use limits of sequences without saying so at every step. Chapter 9 finds the slope of a curve as the limit of the slopes of secant lines, and Chapter 10 finds the area under a curve as the limit of sums of rectangles. N1 Calculus starts from the completeness of the real numbers, proves @thm:sql-monotone from it, and builds the limits of functions, continuity, derivatives and integrals on the definition of this chapter. The ratio test of @prop:sql-ratio becomes the ratio test for series, and the ladder of growth becomes a tool to compare the terms of series. The recursive rules of @sec:sql-tables lead to the study of iteration and of the speed of methods such as Heron's, which is a case of Newton's method.

## Other books

Simmons [@simmons1981] and Axler [@axler2012] both treat sequences and their limits before calculus, with many examples. Wu [@wu2020c] gives careful definitions and proofs at the level of this chapter. Rusczyk [@rusczyk2009] has problems on recursive sequences and on limits, and Gelfand, Glagoleva and Shnol [@gelfand1990b] show how to read the behaviour of a function from its graph, which helps with cobwebs. Abbott [@abbott2015] is a first book of analysis that starts from the definition of a limit and proves the theorems of this chapter in full. Maor [@maor1994] tells the story of the number $e$, and Stillwell [@stillwell2010] the story of the limit and of the real numbers.
