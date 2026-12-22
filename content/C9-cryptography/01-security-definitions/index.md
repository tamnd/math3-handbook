---
title: Security definitions and reductions
---

How can you be sure that nobody can read a message? Replace each letter of a text by another letter, by a secret alphabet. There are $26! \approx 2^{88.4}$ alphabets, and a machine that tests $10^{18}$ of them each second needs more than twelve years. But the letter counts of the text survive, in another order, as @fig:secd-letters shows. Whoever counts reads the message in an hour. A large number of keys proves nothing.

::: figure fig:secd-letters {fig=c9-secd-letters width=1.0}
Letter counts from A to Z for (a) a text of 541 letters, (b) the same text under a substitution cipher, and (c) the same text under a one-time pad. The dashed line is the mean count. The numbers are the indices of coincidence of @sec:secd-opening. A substitution moves the bars and keeps their heights. The pad makes them all nearly equal.
:::

This chapter says what security means, before the book builds a cipher. A definition names an adversary, what it sees and when it wins. Shannon's definition stops every adversary, but it needs a key as long as the message. So we bound the time of the adversary and turn security into a game with a small advantage. Then a proof of security becomes possible: whoever wins the game also solves a hard problem.

## Goals

After this chapter you can:

- describe a cipher by its three algorithms, and break the shift, substitution and Vigenère ciphers with letter counts;
- prove that the one-time pad is perfectly secret, and prove Shannon's bound on the number of its keys;
- write a security definition as a game, and compute the advantage of an adversary;
- compute the best advantage between two laws as a total variation distance, and split an advantage with a hybrid argument;
- decide whether a function is negligible, and use computational indistinguishability;
- turn an adversary into a solver of another problem, with the exact cost and loss;
- raise a small advantage to near certainty with a majority vote, and say how many runs it needs.

## Prerequisites

From P1 you need [[conditional-probability|conditional probability]] (@def:conditional-probability), the law of total probability (@thm:total-probability), Bayes's rule (@thm:bayes) and [[independent-random-variables|independent random variables]]. You also need the union bound (@thm:union-bound), Hoeffding's inequality (@thm:hoeffding) and the [[total-variation-distance|total variation distance]] (@def:total-variation, @prop:markov-tv-formula). From A3 you need the definition of a [[group|group]]. From D1 you need the [[running-time|running time]] of an algorithm (@def:running-time) and [[big-o-notation|big O]] (@def:big-o). In this volume $\Pr$ is the probability that P1 writes $\mathbb{P}$, and $\Delta$ is the distance that P1 writes $d_{TV}$.
