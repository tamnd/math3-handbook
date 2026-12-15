---
title: Notes
---

## History

In the summer of 1654 Blaise Pascal and Pierre de Fermat wrote five letters to each other about games of chance [@oconnor1996p]. One of the problems was to find how many times one must throw a pair of dice to expect a double six. In a letter to Fermat of July 1654, Pascal told the story of de Méré [@fermat1679, p. 181]. De Méré knew that a six with one die in 4 throws has an advantage of 671 to 625. He also knew that a double six with two dice in 24 throws is a disadvantage, although 24 is to 36 as 4 is to 6. In the words of Pascal, this was his great scandal: it made him say that the propositions were not constant and that arithmetic contradicted itself [@fermat1679, p. 181]. The numbers 671 and 625 are the numerator of $1 - \left(\frac{5}{6}\right)^4$ and of $\left(\frac{5}{6}\right)^4$, over 1296.

Abraham de Moivre gave the definitions in words in the Introduction of his Doctrine of Chances [@demoivre1738]. For him, two events are independent "when they have no connexion one with the other". Then "the happening of one neither forwards nor obstructs the happening of the other". Dependent events are those where "the Probability of either's happening is alter'd by the happening of the other". He then multiplied the probabilities of independent events, as in @sec:idp-repeat.

Andrey Kolmogorov gave the definition by the product rule, for two events and for any finite number of events, in his book of 1933 that set probability on axioms [@kolmogorov1933]. This is @def:idp-independent and @def:idp-mutual.

## Where it goes

Chapter 10 uses conditional probability to reverse the news, and the medical test there assumes that a test result depends on the illness, so the two events are dependent on purpose. Chapter 12 counts the paths of a tree of $n$ independent trials, as in @ex:idp-three-shots, and finds the binomial distribution. In P1 the definition of @def:idp-mutual is the basis of independence for any probability space, the same product rule defines independent random variables, and independent trials become product spaces.

## Other books

Grinstead and Snell treat independent events in their chapter on conditional probability, with many exercises [@grinstead1997]. Blitzstein and Hwang give independence of events in Chapter 2, with the warning that pairwise independence is not enough [@blitzstein2019]. Feller treats conditional probability and independence in Chapter V, and repeated independent trials after it [@feller1968].
