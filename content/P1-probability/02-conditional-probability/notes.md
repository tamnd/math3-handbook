---
title: Notes
---

## History

The rule that bears his name appears in an essay by Thomas Bayes, published in 1763 after his death by his friend Richard Price [@bayes1763]. Bayes asked how to learn the unknown chance of an event from the number of times it has happened, a question about the probability of a cause given its effects. Pierre-Simon Laplace found the rule again in a memoir of 1774 and used it widely [@laplace1986]; the modern form with a partition is a short step from his work.

The definition of conditional probability as a quotient, and of independence as a product rule, are part of the axioms that Kolmogorov wrote in 1933 [@kolmogorov1933]. Before him, independence was a property of experiments: two tosses were independent because the coin has no memory. Kolmogorov made it a property of the probability measure, an equation that we can check.

Émile Borel studied infinite sequences of independent trials in 1909 [@borel1909]. He wanted to know how often each digit appears in the decimal expansion of a random number, and he proved a form of the first lemma on the way. Francesco Paolo Cantelli proved in 1917 that the first lemma needs no independence [@cantelli1917]. The second lemma, which needs independence, goes back to Borel's paper.

The three doors puzzle was posed by Steve Selvin in a letter of 1975 [@selvin1975]. The puzzle of the two children is older and appeared in popular columns on mathematics in the 1950s. William Thompson and Edward Schumann named the prosecutor's fallacy in 1987, after experiments that showed how often people make it [@thompson1987]. Dennis Lindley solved the secretary problem of @exr:cp-secretary in 1961 [@lindley1961]; Thomas Ferguson told its tangled history in 1989 [@ferguson1989].

## Where it goes

Chapter 3 defines independence for random variables through the events that they define, and Chapter 7 uses it for joint distributions. Chapter 8 conditions on a random variable instead of an event, including events of probability $0$ as in @ex:cp-zero-condition. Chapter 10 proves the strong law of large numbers for coin tossing with the first lemma. Chapter 12 builds Markov chains, where the next step depends on the present state but not on the past. The second lemma is the first case of the zero-one laws of P3: for independent events, some events about the far future have probability $0$ or $1$.

## Other books

[@grimmett2020, Chapter 1] covers this chapter at the same level, with the measure theoretic setting stated early. [@feller1968, Chapter V] has many examples of conditional probability and a classic treatment of Bayes's rule. [@blitzstein2019, Chapter 2] is a friendly account with many puzzles, including the three doors with all their variants, and [@grinstead1997, Chapter 4] adds simulations and history.
