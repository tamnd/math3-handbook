---
title: Generating functions
---

A binary tree is either empty, or it has a root with a left and a right binary tree under it. How many binary trees have $n$ nodes? There is one with no node and one with one node. There are two with two nodes, five with three nodes, as in the figure, and 14 with four nodes. The counts obey a rule: a tree with $n + 1$ nodes is a root, a left tree with $k$ nodes and a right tree with $n - k$ nodes. Chapter 6 met this rule and could not solve it, because it is not linear.

::: figure fig:gf-binary-trees {fig=d1-binary-trees width=0.85}
The five binary trees with three nodes. Each node sits at the height of its depth, and a left child lies to the left of its parent. From the left, the trees go right and right, right and then left, both ways, left and then right, and left and left.
:::

This chapter puts all terms of a sequence into one object, a power series $a_0 + a_1 x + a_2 x^2 + \dots$, and computes with that object. The product of two series collects exactly the sums that the rule for trees needs. So the rule becomes one equation of degree 2 for one series, and the equation gives the formula $\frac{1}{n+1}\binom{2n}{n}$. The same tool solves the linear recurrences of Chapter 6 again, counts the ways to make change, and proves a theorem of Euler on sums of integers. A variant with $n!$ in the denominators counts the structures on labelled sets, such as derangements. We treat the series as formal objects: $x$ is a symbol, not a number, and no question of convergence comes up. The last section, a Link to N1, says when a series is also a function.

## Goals

After this chapter you can:

- compute with formal power series: add them, multiply them as convolutions, invert them and differentiate them;
- find the generating function of a sequence from a recurrence or from a counting rule, and read the coefficients off by the geometric series and partial fractions;
- count binary trees, Dyck paths, triangulations and bracketings by the Catalan numbers, and prove the formula for them in two ways;
- count integer partitions with Euler's product, and prove that partitions into odd parts and into distinct parts are equal in number, by algebra and by a bijection;
- use exponential generating functions for labelled structures, and find the counts of derangements and surjections again;
- compute the partition numbers $p(n)$ for $n$ up to 1000 with a short program.

## Prerequisites

You need [[sequence|sequences]] and the [[fibonacci-number|Fibonacci numbers]] of F1. From earlier chapters you need [[binomial-coefficient|binomial coefficients]] with the binomial theorem (@prop:bin-expansion) and stars and bars (@thm:stars-and-bars) of Chapters 2 and 3. Section 4 uses the [[lattice-path|lattice paths]] of Chapter 3, and Section 6 uses the [[derangement|derangements]] and the [[surjection-count|surjection numbers]] of Chapter 5. Section 3 repeats the method of Chapter 6 with the [[linear-recurrence|linear recurrences]] and their [[recurrence-characteristic-polynomial|characteristic polynomials]]. From school algebra you need the division of polynomials and partial fractions. The Link in Section 7 uses the power series of N1 Chapter 15; you can skip it.
