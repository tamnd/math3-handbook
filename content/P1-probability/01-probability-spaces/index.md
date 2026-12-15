---
title: Probability spaces
---

Roll two dice, one red and one blue. What is the chance that the two numbers add up to 7? You know the answer from school and from the discrete mathematics course: there are 36 equally likely pairs, six of them have the sum 7, so the chance is $\frac{6}{36} = \frac16$. @fig:ps-sample-space shows the 36 pairs as a grid, and the six pairs with the sum 7 as a diagonal.

::: figure fig:ps-sample-space {fig=p1-sample-space width=0.75}
The sample space of two dice as a grid of 36 outcomes. The shaded diagonal is the event $A$ "the sum is 7", with 6 outcomes. The framed column is the event $B$ "the first die shows 6". The two events meet in one outcome, $(6, 1)$.
:::

In that course, probability was counting: the chance of a set of outcomes was its size, divided by the size of the whole set. Now ask two other questions. Toss a fair coin again and again, without end. What is the chance that you never see a head? Throw a dart at a square board so that no part of the board is preferred. What is the chance that the dart lands in a given disc? Counting does not answer either question. In the first one there are infinitely many outcomes, and each infinite sequence of tosses has the chance 0. In the second one the chance of a region is its area, and area is not a count.

This chapter builds one frame for all three questions. It is the frame of Andrey Kolmogorov, from 1933 [@kolmogorov1933], and the whole of modern probability uses it. A probability space has three parts. The first is a set $\Omega$ of outcomes, the second a family $\mathcal{F}$ of subsets of $\Omega$ that we call events. The third is a function $\mathbb{P}$ that gives each event a number between 0 and 1. Three axioms tie the parts together. The most important axiom says that the probability of a union of countably many disjoint events is the sum of their probabilities.

From the axioms we prove the rules that you used with dice: the rule for complements, the rule for a union of two events, and a bound for a union of many events. Then we prove a new rule that counting never needed: probability is continuous along increasing and decreasing families of events. We build two large families of examples, the probabilities on a countable set and the uniform probability on an interval. At the end we see why $\mathcal{F}$ cannot always be the family of all subsets: on $[0, 1)$ there is a set so strange that no fair probability can measure it.

## Goals

After this chapter you can:

- describe a random experiment by its sample space, and write events in the language of sets;
- explain why the infinite coin and the dart need more than counting;
- state the definitions of a σ-algebra and of a probability space, and check them in small examples;
- prove the rules for complements, differences and unions, and use the union bound;
- prove that probability is continuous from below and from above, and use this to compute limits of probabilities;
- build a probability on a countable set from weights, and compute with it;
- compute with the uniform probability on an interval, and model Buffon's needle with it;
- explain why the uniform probability cannot be defined on all subsets of $[0, 1)$.

## Prerequisites

From the discrete mathematics course you need the finite probability space: a finite set of outcomes with weights that add up to 1. From the course on proofs you need sets, unions, intersections and complements, De Morgan's laws for families (@prop:sets-de-morgan-families), functions, and equivalence relations. From the calculus course you need series of nonnegative terms (@prop:ser-nonneg-bounded), rearrangements of absolutely convergent series (@prop:ser-rearrange-absolute), limits of sequences, intervals, suprema, and the fact that the real numbers are uncountable (@thm:reals-uncountable). A set is countable if it is finite or if its elements can be listed as a sequence $x_1, x_2, x_3, \ldots$.
