---
title: "Who was asked? Studies and experiments"
---

In 1936 the American magazine Literary Digest asked the voters of the United States whom they would choose as president: Franklin Roosevelt or Alf Landon. It mailed about 10 million cards, and nearly 2.4 million came back [@lusinchi2012]. Few polls have had so many answers. The magazine predicted that Landon would win with 54% of the vote. Roosevelt won with about 61% [@lusinchi2012]. @fig:sty-opening shows the poll and the result.

::: figure fig:sty-opening {fig=s22-sty-opening width=1}
The share of the vote for each candidate in the poll of the Literary Digest and in the election of 1936, in percent. The white part of each bar is the other candidates.
:::

How can 2.4 million answers give the wrong winner, when a poll of a few thousand people often gives the right one? The answer is not in the arithmetic. It is in the way the people were chosen and in who chose to answer. In this chapter we ask, before any computation, where the data came from. Only data from a well designed sample can describe a population, and a randomized experiment is the most reliable way to show that one thing causes another.

::: note {for=teachers}
This chapter has little algebra and much reasoning, but each statement still has a proof. The proofs use combinations (Section 2), weighted means (Sections 3 and 4) and the linearity of expectation (Section 5). The usual errors are trust in a large but biased sample, and a conclusion about cause from an observational study. Ask "who was asked?" and "who chose the treatment?" each time data appears.
:::

## Goals

After this chapter you can:

1. name the population, the parameter, the sample and the statistic of a study;
2. describe a simple random sample and a stratified sample, and explain why each member of the population has the same chance to be chosen;
3. find the sampling frame of a survey and the selection bias, the nonresponse bias or the bias of wording that can spoil it;
4. tell an observational study from an experiment, and name a confounding variable that can explain a difference;
5. describe a randomized controlled double-blind experiment, and explain why only randomization lets us conclude that a treatment causes an effect.

## What you need

From S13 you need the [[population]], the [[sample-of-population|sample]], the [[biased-sample|biased sample]] and the [[random-sample|random sample]] (@def:smp-population, @def:smp-biased, @def:smp-random), and the mean of a population made of two parts (@prop:smp-parts). From S21 you need the number $\binom{N}{n}$ of combinations, the [[expected-value|expected value]] and the linearity of expectation. From S20 you need sums with the sign $\Sigma$.
