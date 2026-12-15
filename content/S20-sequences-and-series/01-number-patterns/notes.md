---
title: Notes
---

## History

People have collected number patterns for a long time, but one catalogue now holds most of them. In early 1964, N. J. A. Sloane was a graduate student at Cornell, and he began to write the sequences that he met on file cards. His first book, A Handbook of Integer Sequences, came out in 1973 with 2372 sequences. The second book, The Encyclopedia of Integer Sequences, written with Simon Plouffe, came out in 1995 with 5487 sequences. In 1996 the collection went on the Internet as the On-Line Encyclopedia of Integer Sequences, and it now holds more than 400 000 sequences [@oeis2026]. Type the first terms of a sequence at oeis.org, and the site gives the sequences that start that way, with their formulas and the problems that lead to them (@fig:npt-timeline).

::: figure fig:npt-timeline {fig=s20-npt-timeline width=0.9}
The collection of sequences of Sloane, from the cards of 1964 to the site of today.
:::

The search gives many answers for a short start, and this is the lesson of @sec:npt-many-rules. The terms $1, 2, 4, 8, 16, 31$ of the circle problem are in the catalogue as the sequence A000127, with the formula of @sec:npt-many-rules.

In 1988 Richard Guy wrote an article with the title "The strong law of small numbers". It gives 35 sequences whose first terms suggest a pattern, and asks the reader which patterns hold. The regions of a circle are one of his examples [@guy1988]. His short form of the lesson is that there are not enough small numbers for the many demands made of them. Conway and Guy count the regions with a picture and find the formula $1 + \frac{n(n-1)}{2} + \frac{n(n-1)(n-2)(n-3)}{24}$ [@conway1996, pages 76 to 79].

The differences of a sequence are the start of a calculus for sequences, with sums in place of integrals. Graham, Knuth and Patashnik develop it [@graham1994, Section 2.6]. Gelfand and Shen give an introduction to algebra for school students with many problems of this kind [@gelfand1993], and Zeitz explains how to look at small cases and then prove the pattern [@zeitz2017].

## Where it goes

The rest of this volume studies special kinds of sequences. Chapter 2 treats the sequences with constant differences, the arithmetic sequences, and Chapter 3 adds their terms (@thm:gau-sum). Chapter 4 treats the sequences with a constant ratio, and Chapter 5 adds their terms for savings and loans. Chapter 6 writes sums with the sign $\sum$, and the idea of @exr:npt-sums becomes a telescoping sum there. Chapter 7 defines sequences by a step rule, as the Fibonacci numbers. Chapter 8 gives proof by induction, the tool that turns a pattern into a fact for every $n$. Chapter 9 uses the third differences of @exr:npt-cubes for the sums of squares. Chapters 10 and 11 add infinitely many terms, and the settling of @sec:npt-behaviour becomes the sum of an infinite series.

N1 Calculus makes the settling exact with the limit of a sequence. The counting in the circle problem uses the binomial coefficients of F1, and D1 studies step rules and finite differences in more depth.
