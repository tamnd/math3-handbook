---
title: "Approximate counting and its equivalence with sampling"
---

How many matchings does a graph have? For a small graph we can list them. The complete graph $K_4$ has $10$, and a list shows them all. A graph with $100$ vertices can have about $2.4 \cdot 10^{82}$ of them, and no list of that length can be written. This chapter counts such sets approximately, with a small relative error and a high probability, from random samples of the set. It also goes the other way: a good counter gives good samples.

::: figure fig:cntg-k4 {fig=d15-cntg-k4 width=0.9}
The $10$ matchings of $K_4$, in three rows by size: the empty matching, the $6$ matchings with one edge and the $3$ matchings with two edges. The edges of each matching are drawn thick.
:::

The main tool is a product of ratios. Remove the edges of a graph one by one. At each step the matchings that miss the removed edge are a large share of all the matchings, at least one half. A share of this size is easy to estimate with samples, and the product of the shares is the reciprocal of the count. The same plan counts colourings with the chain of Chapter 9. The method of Karp and Luby counts the solutions of a formula in disjunctive normal form, a problem where plain sampling fails. Last, the theorem of Jerrum, Valiant and Vazirani shows that for self-reducible problems, approximate counting and almost uniform sampling are equally hard.

## Goals

After this chapter you can:

- state what a fully polynomial randomized approximation scheme and a fully polynomial almost uniform sampler are, and why the median of several runs lowers the probability of failure;
- write the number of matchings of a graph, or of colourings, as a product of ratios that are bounded away from $0$;
- prove that a product of independent estimates has a small relative variance, and choose the number of samples;
- turn an almost uniform sampler into an approximation scheme, with all the constants;
- prove that the scheme of Karp and Luby counts the solutions of a formula in disjunctive normal form;
- turn an approximation scheme into an almost uniform sampler for a self-reducible problem, with a rejection step that removes the bias;
- count the proper $q$-colourings of a graph with $q > 2\Delta$ approximately, in polynomial time.

## Prerequisites

From Chapter 2 you need the [[median-trick|median trick]] (@prop:bins-median-trick), and from Chapter 9 the bound on the mixing time of Glauber dynamics for colourings (@thm:mcmc-colourings), with the idea of a [[mixing-time|mixing time]]. From P1 you need [[variance|variance]], Chebyshev's inequality (@thm:chebyshev-inequality), the union bound (@thm:union-bound) and the [[total-variation-distance|total variation distance]] (@def:total-variation). P1 Chapter 13 gives [[rejection-sampler|rejection sampling]] (@thm:rejection-correct) and the plain [[monte-carlo-estimator|Monte Carlo estimator]] (@def:monte-carlo-estimator, @thm:monte-carlo-error). From D1 Chapters 12 and 13 you need [[matching|matchings]], [[coloring|proper colourings]] and [[independent-set|independent sets]], and D3 Chapter 10 counts the [[perfect-matching|perfect matchings]] of planar graphs (@thm:gmx-kasteleyn). D14 Chapter 7 treats the class #P and approximation schemes in the language of complexity, but you do not need it: we define what we use again. From Chapter 1 you need [[las-vegas-algorithm|Las Vegas]] and [[monte-carlo-algorithm|Monte Carlo]] algorithms. @sec:cntg-karp-luby recalls the disjunctive normal form of a Boolean formula.
