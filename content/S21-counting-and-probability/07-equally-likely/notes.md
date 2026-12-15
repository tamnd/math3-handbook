---
title: Notes
---

## History

Girolamo Cardano (1501 to 1576) earned money at cards, dice and chess, and he wrote a book on games of chance, Liber de ludo aleae. He probably completed it by 1563, but it was published only in 1663, long after his death. It is the first known study of dice rolling based on mathematical principles [@oconnor1998].

The theory of probability as a part of mathematics is usually dated to 1654. In that summer Blaise Pascal and Pierre de Fermat exchanged five letters on two questions of chance [@oconnor1996p; @oconnor2002f]. The first was a bet on a double six with dice, and the second was the fair division of the stakes of an unfinished game. Chapter 9 returns to the bet on a double six.

Pierre-Simon Laplace wrote the rule $P(A) = \frac{|A|}{|\Omega|}$ in words: the probability of an event is the number of favourable cases divided by the number of all possible cases, if the cases are equally possible. He gave it in his Théorie analytique des probabilités of 1812, and for a general reader in his Essai philosophique sur les probabilités of 1814 [@laplace1812; @laplace1814]. The words "equally possible" show the weak point of the rule, the question of @sec:eql-model: how do we know that the cases are equally possible?

In 1933 Andrey Kolmogorov took the rules of @thm:eql-model-rules as the starting point [@kolmogorov1933]. A probability is any assignment of numbers to events that obeys these rules, and equally likely outcomes are only one example. This is the basis of the theory today.

The birthday problem is a standard example in first courses. Feller computes the probability of a shared birthday with the complement, as in @thm:eql-birthday [@feller1968]. Mosteller gives the birthday problem and also the question of @exr:eql-your-birthday, with the answer 253 [@mosteller1965].

## Where it goes

Chapter 8 asks how a probability changes when we learn that an event has happened. Chapter 9 defines independent events, which makes exact the idea that the two dice of this chapter "do not affect each other". Chapter 10 turns conditional probabilities around with Bayes' rule, Chapter 11 attaches numbers to the outcomes as random variables, and Chapter 12 counts the successes in repeated trials. P1 Probability allows sample spaces with infinitely many outcomes, where the counting rule $\frac{|A|}{|\Omega|}$ no longer works, and keeps the rules of @thm:eql-model-rules as axioms.

## Other books

Patrick [@patrick2007] has many contest problems on probability by counting, at the level of this chapter. Grinstead and Snell [@grinstead1997] is a free first course with simulations and history. Blitzstein and Hwang [@blitzstein2019] start with the counting rule of this chapter and the birthday problem, and they explain why the choice of the sample space matters.
