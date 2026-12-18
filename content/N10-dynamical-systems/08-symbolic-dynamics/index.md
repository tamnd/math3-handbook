---
title: Symbolic dynamics
---

Take the logistic map $f(x) = 4.5\, x (1 - x)$. Its top lies at the height $1.125$, above the unit square, so the points of the middle of $[0, 1]$ leave the interval after one step and never come back. Which points stay in $[0, 1]$ forever? @fig:symb-opening shows the points that stay for one, two and three steps. They form $2$, $4$ and $8$ intervals, and each interval of the row above splits into two of the row below. Name each interval by a word in $0$ and $1$. The $k$-th letter says whether the $k$-th point of the orbit lies in the left or in the right interval of the first row. The points that stay forever form a Cantor set, and each of them is named by an infinite sequence of $0$s and $1$s.

::: figure fig:symb-opening {fig=n10-symb-opening panels=1 width=0.8}
The logistic map $f(x) = 4.5\, x (1 - x)$ and the points whose orbits stay in $[0, 1]$ for one, two and three steps. The first row has the intervals $I_0 = [0, \frac13]$ and $I_1 = [\frac23, 1]$, the third row eight intervals, each labelled by the first three symbols of its itinerary. The order $000, 001, 011, 010, 110, 111, 101, 100$ is not the order of binary numbers, since $f$ reverses the orientation on $I_1$.
:::

The name of a point turns the map into a rule on sequences: the name of $f(x)$ is the name of $x$ with its first letter deleted. This rule, the shift, is the subject of the chapter. Its periodic points can be counted and its orbits written down. It describes the logistic map above, the doubling and the tent maps of Chapter 1, and the cat map of Chapter 4. Restricting the sequences by a list of allowed pairs of letters gives a subshift of finite type, described by a matrix of $0$s and $1$s and by its graph. Its periodic points are counted by the traces of the powers of the matrix. The number of its words grows as the powers of the Perron root (A2, @thm:man-perron-frobenius), and its zeta function is the inverse of a determinant.

## Goals

After this chapter you can:

- work with the metric space of sequences, its cylinder sets, and its homeomorphism with the Cantor set;
- prove that the shift is continuous, count its periodic points, and write down a dense orbit;
- describe a subshift of finite type by a matrix and a graph, and count its words and its periodic points by the powers of the matrix;
- find the growth rate of the words from the Perron root, and decide transitivity and mixing from the matrix;
- code the logistic map with $\mu > 4$ by itineraries, and prove that the coding is a conjugacy when $\mu > 2 + \sqrt5$;
- build Markov partitions of piecewise monotone maps and the semiconjugacy from a subshift;
- compute the zeta function of a subshift of finite type as $1/\det(I - tA)$.

## Prerequisites

From Chapter 1 you need periodic points and their counts (@def:orb-periodic-point, @lem:orb-prime-period, @eq:orb-divisor-sum), the doubling map and the tent map (@eq:orb-doubling-binary, @prop:orb-doubling-periodic, @prop:orb-tent-logistic) and conjugacy (@def:orb-conjugacy). From N3 you need the Cantor set (@def:cpt-cantor-set, @prop:cpt-cantor-digits, @thm:cpt-cantor-set) and countable products of compact spaces (@thm:cpt-countable-product). From G1 you need the Cantor cube (@def:tych-cantor-cube, @thm:tych-cantor-cube), and from A2 the theorem of Perron and Frobenius (@def:man-irreducible, @def:man-primitive, @thm:man-perron-frobenius).
