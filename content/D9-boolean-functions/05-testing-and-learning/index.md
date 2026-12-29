---
title: Testing and learning
---

A table of values can be too long to read. This chapter asks what a few random values of a Boolean function tell us about the whole function. Two tasks use the Fourier coefficients in this way. A test reads a few random values and accepts or rejects. When we repeat it, it tells with a small chance of error if the function is a parity, or a dictator, or far from all of them. A learning algorithm sees random inputs with their values, and it must predict the value at a new input. Both tasks turn into estimates of coefficients, and both succeed when the Fourier weight sits on few sets.

::: figure fig:tlrn-three-points {fig=d9-tlrn-three-points width=0.55}
The cube $\{-1, 1\}^3$ with three marked points: $x = (1, -1, -1)$, $y = (-1, -1, 1)$ and their product $xy = (-1, 1, -1)$. The test of Blum, Luby and Rubinfeld reads $f$ at these three points and accepts when the product of the three values is $1$.
:::

## Goals

After this chapter you can:

- compute the probability that the test of Blum, Luby and Rubinfeld accepts a function, and prove that a function that passes with probability $1 - \delta$ has distance at most $\delta$ from a parity;
- correct a table that is close to a parity at any one point, and combine two tests into a test for dictators;
- prove that a function is concentrated on low degrees from its total influence, its noise sensitivity or a decision tree;
- learn a class of functions that are concentrated on low degrees with the low-degree algorithm, and give the number of examples with explicit constants;
- find all large Fourier coefficients of a function with queries by the search of Goldreich and Levin, and learn decision trees in this way;
- explain why the parity of many bits is hard for these methods.

## Prerequisites

From Chapter 1 you need the [[fourier-expansion-cube|Fourier expansion]] (@thm:wcub-expansion), Parseval's identity (@thm:wcub-parseval), the link between correlation and distance (@prop:wcub-distance), the [[fourier-weight|Fourier weights]] (@def:wcub-weight), the [[convolution-on-cube|convolution]] (@prop:wcub-convolution) and the coefficients of a [[random-restriction|restriction]] (@prop:wcub-restriction). From Chapter 2 you need the [[total-influence|total influence]] and its formula by coefficients (@prop:infl-fourier), and the bound for increasing functions (@thm:infl-majority). From Chapter 3 you need [[boolean-decision-tree|decision trees]] (@def:dsen-tree). From Chapter 4 you need the noise operator, the noise stability and the noise sensitivity (@def:nstb-noise-operator, @prop:nstb-stability), the election with three candidates (@thm:nstb-kalai) and halfspaces (@def:nstb-halfspace) and Peres's theorem for them (@thm:nstb-peres). From probability you need Hoeffding's inequality (@thm:hoeffding), Markov's inequality (@thm:markov-inequality), Jensen's inequality (@thm:jensen) and the union bound.
