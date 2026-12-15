---
title: Notes
---

## History

Abraham de Moivre stated the multiplication rule in the Introduction of his Doctrine of Chances [@demoivre1738]. He called two events dependent when the probability of one of them is changed by the happening of the other. His example takes two cards from 13 cards of one colour: the ace first, with the probability $\frac{1}{13}$, and then the two, with the probability $\frac{1}{12}$ once the ace is out. He concluded that the probability of two dependent events is the probability of the first times the probability of the second, "when the first shall have been consider'd as having happen'd". The rule extends to any number of events.

Thomas Bayes gave the same rule as Proposition 3 of his essay, published after his death in the Philosophical Transactions [@bayes1763, p. 378]. His Proposition 5 is the definition of this chapter in words. Let the second event have the probability $P(B)$, and both events together the probability $P(A \cap B)$. If we learn that the second event has happened, then the first has happened too with the probability $\frac{P(A \cap B)}{P(B)}$ [@bayes1763, p. 381].

Bayes proved his propositions with the values of expectations, as in a game. Andrey Kolmogorov took the quotient $\frac{P(A \cap B)}{P(B)}$ as the definition of the conditional probability, in his book of 1933 that set probability on axioms [@kolmogorov1933]. This is the order of the present chapter.

## Where it goes

Chapter 9 asks when the news of $B$ does not change the probability of $A$, that is, when $P(A \mid B) = P(A)$. Such events are independent. Chapter 10 turns conditional probabilities around with Bayes' rule, and applies it to medical tests. In P1 Probability, the conditional probability given an event becomes a new probability measure, and conditional expectation and Markov chains rest on it.

## Other books

Grinstead and Snell [@grinstead1997, Chapter 4] treat conditional probability with many examples and simulations. Blitzstein and Hwang [@blitzstein2019, Chapter 2] put conditioning at the centre of probability, and they discuss the two children and the reversed condition with care. Feller [@feller1968, Chapter V] is the classic text at a higher level. Patrick [@patrick2007] has contest problems on probability with stages.
