---
title: Notes
---

## History

Abraham de Moivre (1667 to 1754) was a French mathematician who lived in London. In a Latin pamphlet of 13 November 1733 he showed that the binomial distribution for many tosses of a coin is close to a curve that we now call the normal curve [@oconnor2004m]. This is the first use of the normal curve as an approximation. He printed the result in English in later editions of his book on chance [@demoivre1756]. In the language of this chapter, he found that the number of heads $X$ in $n$ tosses has a distribution with the normal shape when $n$ is large.

Pierre-Simon Laplace (1749 to 1827) wrote his Théorie analytique des probabilités in 1812 [@laplace1812; @oconnor1999la]. He studied sums of many small errors of observation, and he found the normal shape also for these sums. The exact conditions of the theorem came later. Fischer tells this history from Laplace to modern probability theory [@fischer2011].

In 1908 William Gosset, who wrote as Student, found the exact sampling distribution of a statistic for small samples from a normal population [@student1908]. Chapter 9 tells this part of the story.

## Where it goes

Chapter 9 turns @prop:sdi-95 around. If $\hat{p}$ is within $1.96\operatorname{SE}$ of $p$ in 95% of all samples, then $p$ is within $1.96\operatorname{SE}$ of $\hat{p}$ in 95% of all samples. This gives the confidence interval. Chapter 10 asks whether a sample result is far from a claimed value, measured in standard errors. Both chapters need the standard error of this chapter. P1 proves the rule for the variance of a sum and the law of large numbers for general random variables. It also derives the central limit theorem from two facts about moment generating functions, and P3 proves this theorem in full.

## Other books

Freedman, Pisani and Purves [@freedman2007] explain the standard error with a box model: the population is a box of tickets, and a sample is a set of draws from the box. Their exercises on the square root law are good practice. Diez, Çetinkaya-Rundel and Barr [@diez2019] build the sampling distribution of $\hat{p}$ by simulation, as Section 2 does, and give the rule of 10 successes and 10 failures. Stigler [@stigler1986] tells the history of the normal approximation from de Moivre to Laplace and later.
