---
title: Notes
---

## History

John Arbuthnot (1667 to 1735) was a physician and a writer in London. In 1710 he sent a paper to the Royal Society on the births of boys and girls in London from 1629 to 1710 [@arbuthnot1710]. In each of the 82 years more boys than girls were born, and he argued that chance cannot explain this. The MacTutor archive calls this perhaps the first formal test of significance [@oconnor2005ar]. Arbuthnot drew a religious conclusion: it is "Art, not Chance, that governs". The arithmetic of @ex:tst-arbuthnot is his argument in modern form.

Ronald Fisher (1890 to 1962) worked at the Rothamsted agricultural station from 1919 [@oconnor2003fi]. His book Statistical Methods for Research Workers of 1925 made tests of significance a tool for scientists [@fisher1925]. About the normal curve he wrote: "The value for which P = .05, or 1 in 20, is 1.96 or nearly 2". He went on: "it is convenient to take this point as a limit in judging whether a deviation is to be considered significant or not". The level 0.05 of this chapter comes from this sentence. In The Design of Experiments of 1935 Fisher opened the second chapter with the tea test. It begins: "A LADY declares that by tasting a cup of tea made with milk she can discriminate whether the milk or the tea infusion was first added to the cup" [@fisher1935]. His design was the one of @fig:tst-opening: 8 cups, 4 of each kind, in a random order.

Fisher used the p-value as a measure of evidence. Jerzy Neyman and Egon Pearson saw a test as a rule for a decision [@neyman1933]. They wrote: "If we reject H0, we may reject it when it is true". The sentence goes on: "if we accept H0, we may be accepting it when it is false". They called these "errors of the first kind" and "errors of the second kind", and they chose the test with the highest power for a fixed chance of the first error. Fisher and Neyman argued about the two views for many years [@lehmann1993]. The tests in this chapter mix them: the p-value of Fisher with the level and the errors of Neyman and Pearson.

## Where it goes

Chapter 11 collects the mistakes that people make with statistics, and the p-value read as the chance that $H_0$ is true is one of them. The link between $P(\text{data} \mid H_0)$ and $P(H_0 \mid \text{data})$ is a question of conditional chance, as in S21. Later volumes in probability and statistics prove the central limit theorem, which makes the normal p-values of this chapter exact in the limit. They also derive the $t$ test, the test for two means and the chi-square test, and they prove that the tests of Neyman and Pearson have the highest power.

## Other books

Freedman, Pisani and Purves [@freedman2007] explain tests of significance with boxes of tickets and give many warnings about what a p-value does not show. Diez, Çetinkaya-Rundel and Barr [@diez2019] start tests with simulations, as Section 3 does, and give many real data sets.
