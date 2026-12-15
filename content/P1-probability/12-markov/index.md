---
title: Markov chains
---

A board game moves a token by the roll of a die. The next square depends on the present square and on the roll, but not on the path that brought the token there. In a simple model, the weather, the length of a queue, the next page that a reader of the web opens and the position of a particle in a gas all have this property. A Markov chain is a random sequence in which the future depends on the past only through the present state. @fig:weather-chain shows a chain for the weather with three states, and 60 days of it.

::: figure fig:weather-chain {fig=p1-weather-chain width=1}
(a) The weather chain of @ex:markov-weather. (b) The 61 days $0, 1, \dots, 60$ of one path from a sunny day. The path has 28 sunny, 21 cloudy and 12 rainy days. @sec:markov-ergodic shows that in the long run the fractions of days are $\frac{21}{46}$, $\frac{13}{46}$ and $\frac{12}{46}$, which would be 27.8, 17.2 and 15.9 days out of 61.
:::

Chapter 10 and Chapter 11 studied sums of independent variables. A Markov chain is the simplest step away from independence. Its steps are dependent, but the dependence has a short memory, and so the laws of large numbers still hold in a new form. A chain on a finite set is a matrix of numbers, and most questions about the chain become sums over paths in a weighted directed graph. The chain can also run on a countable set, such as the integers, and then new questions come: does a random walk come back to its start?

The chapter answers four questions about a chain. Where is it after $n$ steps? Which states does it reach, and how probable is a given target? Does it come back to its start, and how long does that take? And where is it after a long time? The last question has a full answer for a finite chain that is irreducible and aperiodic. The law of $X_n$ converges to a unique stationary law at a geometric rate, and the fraction of time in each state converges to its stationary probability. The proof of the convergence is by coupling, an idea of Wolfgang Doeblin from 1938 [@doeblin1938]. The chapter ends with PageRank, the stationary law of a random walk on the web.

## Goals

After this chapter you can:

- recognize a Markov chain, write its transition matrix and draw its transition graph, and simulate it in Go;
- compute the law after $n$ steps with the Chapman-Kolmogorov equations, with sums or with matrix powers;
- find the communicating classes, the closed classes and the period of each state;
- compute hitting probabilities and mean hitting times by first step analysis, and solve the gambler's ruin;
- decide whether a state is recurrent or transient, and prove Pólya's theorem on random walks in one, two and three dimensions;
- prove that a finite irreducible chain has a unique stationary law, and find it from the balance equations, from detailed balance or by power iteration;
- prove the convergence theorem by coupling, measure the distance with total variation, and use the ergodic theorem to read long runs of a chain.

## Prerequisites

From Chapter 1 you need the continuity of probability (@thm:continuity-of-probability). From Chapter 2 you need conditional probability and the law of total probability (@def:conditional-probability, @thm:total-probability). From Chapter 4 you need expectation, its linearity and the tail formula for the mean (@def:expectation-general, @thm:linearity-expectation, @prop:tail-formula). From Chapter 5 you need the geometric and the binomial laws (@def:geometric, @def:binomial). @sec:markov-ergodic uses the strong law of large numbers from Chapter 10 (@thm:strong-law).

From D1 you need walks and connected graphs (@def:walk, @def:connected), degrees and the handshake lemma (@def:degree, @thm:handshake), bipartite graphs (@def:bipartite-graph) and linear recurrences with constant coefficients (@def:linear-recurrence). From F1 you need equivalence relations (@def:equivalence-relation) and Bézout's theorem (@thm:bezout). From N1 you need the geometric series (@prop:ser-geometric) and Stirling's formula (@thm:stirling). Matrices from A1 help in one link section, but the chapter does not need them.
