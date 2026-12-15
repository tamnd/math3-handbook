---
title: Notes
---

## History

Jacob Bernoulli studied repeated trials with a fixed chance of success in his book *Ars conjectandi*, printed in 1713, eight years after his death [@bernoulli1713]. The distribution of the number of successes goes back to this book, and the trials now carry his name [@miller2026b]. In Part IV, Bernoulli proved that the proportion of successes comes close to the chance of success with a probability near 1, when the number of trials is large. This is the first law of large numbers [@bernoulli1713], the fact behind @fig:bdi-grow and @exr:bdi-how-many.

Abraham de Moivre found that for a large number of trials the bars of the binomial distribution follow a bell-shaped curve. He printed this in Latin in 1733 and in English in the second edition of his book in 1738 [@demoivre1738]. The curve is the normal curve of S22.

The names came later. Jeff Miller finds "Bernoullian trials" in a book of J. V. Uspensky of 1937. The older name of the distribution was "binomial law". Karl Pearson used the name "binomial distribution" in a paper of 1895, and Ronald Fisher used it in his book of 1925 [@miller2026b].

The argument of @ex:bdi-arbuthnot is from a short paper of John Arbuthnot to the Royal Society in 1710 [@arbuthnot1710]. He compared the births of boys and girls in London for 82 years. His paper is perhaps the first use of probability for social statistics, and the first formal test of significance [@oconnor2005ar]. The question of @ex:bdi-pepys came to Isaac Newton from the diarist Samuel Pepys [@mosteller1965].

## Where it goes

S22 Statistics turns @sec:bdi-decide into tests of significance with rules fixed in advance. It also uses the normal curve as an approximation to the binomial distribution when $n$ is large. The volume P1 Probability proves the law of large numbers for all random variables with a finite variance. It also studies the limit of $\operatorname{Bin}(n, p)$ when $n$ grows and $np$ stays fixed, which gives the Poisson distribution.

## Other books

Grinstead and Snell [@grinstead1997, chapters 3 and 5] treat Bernoulli trials and the binomial distribution, with simulations of coin tossing, and the book is free. Blitzstein and Hwang [@blitzstein2019] derive the binomial distribution with stories and indicators. Feller [@feller1968, chapter VI] is the classic treatment of the binomial distribution and its shape. Mosteller [@mosteller1965] has the question of Pepys and other short problems on repeated trials.
