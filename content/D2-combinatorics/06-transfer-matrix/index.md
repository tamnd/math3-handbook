---
title: Rational generating functions and the transfer matrix method
---

A strip of 3 rows and 4 columns of unit squares can be covered by eleven dominoes in 11 ways. @fig:tfm-opening draws them. For a strip of 3 rows and $n$ columns the numbers are $1, 3, 11, 41, 153, 571, \dots$ for $n = 0, 2, 4, \dots$, and each is four times the one before, minus the one before that. Where does this rule come from, and how could you find it for 8 rows, where no rule is in sight?

::: figure fig:tfm-opening {fig=d2-tfm-opening width=1.0}
The 11 domino tilings of a strip of 3 rows and 4 columns. The dominoes that stand upright are coloured in one colour and those that lie flat in another. Each tiling cut between two columns crosses some flat dominoes, and the pattern of the cut is the state of the transfer matrix of @sec:tfm-tilings.
:::

The answer is to cut the strip into columns and to watch what crosses each cut. There are only a few patterns of crossing dominoes. A tiling is a walk through the patterns, one step for each column, and a count of tilings is a count of walks in a small graph. A1 counted walks by the powers of the adjacency matrix, and this chapter adds the generating function of the walks. It is a fraction with the denominator $\det(I - xA)$, so the counts satisfy a linear recurrence, and the largest eigenvalue of $A$ gives their growth.

The same method counts the words with no two adjacent ones, the colourings of a cycle, the tilings of a board of any width, and the words that avoid a given pattern. For patterns the graph of states is a finite automaton, and the overlaps of the pattern with itself give its generating function in closed form. The chapter ends with a game of coin flips in which each pattern has a better one, and with the growth rates of all these counts.

## Goals

After this chapter you can:

- recognize a rational generating function, and show that its coefficients are a quasipolynomial when the roots of the denominator are roots of unity, as in the count of the ways to pay with coins;
- write the generating function of the walks in a weighted graph as a quotient of determinants, and count closed walks by the trace;
- set up a transfer matrix for a counting problem, choosing the states, and get the generating function from it;
- count the domino tilings of a board of width $m$ with a transfer matrix of size $2^m$;
- build the automaton of a pattern and find the generating function of the words that avoid it from its correlation polynomial;
- read the growth rate of a count from the largest eigenvalue of its transfer matrix.

## Prerequisites

From A1 you need the [[adjacency-matrix|adjacency matrix]] and the count of [[walk|walks]] by its powers (Chapter 3), [[determinant|determinants]] and Cramer's rule (Chapter 7), and [[eigenvalue|eigenvalues]], the [[trace]] and the [[characteristic-polynomial|characteristic polynomial]] (Chapter 8). From D1 you need [[linear-recurrence|linear recurrences]] (Chapter 6) and [[ordinary-generating-function|generating functions]] with partial fractions (Chapter 7).
