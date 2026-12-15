---
title: Classic discrete distributions
---

From 1875 to 1894 the Prussian army recorded, for each army corps and each year, the number of soldiers killed by the kick of a horse. Such a death is rare, and nobody can predict it. Yet the counts follow a law. In 1898 Ladislaus von Bortkiewicz took 200 of these corps-years and counted how many had no death, one death, two deaths and so on [@bortkiewicz1898]. @fig:dl-rare-events compares his counts with the predictions of one formula, $200 \, e^{-\lambda} \lambda^k / k!$ with $\lambda = 0.61$. The two sets of bars are nearly equal.

::: figure fig:dl-rare-events {fig=p1-rare-events width=1}
The horse kick data. (a) The number of corps-years with 0, 1, 2, 3 and 4 deaths (bars), and the number that the Poisson law with the mean 0.61 predicts (dots). (b) The same comparison as fractions of the 200 corps-years, on a scale that makes the small cells visible.
:::

The formula is the Poisson distribution, and this chapter explains why it fits. Each soldier has a small chance of death in a year, and there are many soldiers. A count of rare events among many independent chances is close to Poisson, whatever the chances are in detail. The same law counts typing errors on a page, calls to a help desk in a minute and decays of atoms in a second.

The Poisson law is one of six classic discrete distributions. All of them come from one simple model: a sequence of trials, each a success or a failure. The Bernoulli distribution describes one trial. The binomial distribution counts the successes in $n$ independent trials. The geometric and negative binomial distributions count the trials up to the first or the $r$-th success. The hypergeometric distribution counts the successes when we draw without replacement from an urn. The Poisson distribution is the limit of the binomial when the trials are many and the successes rare. Chapter 3 met four of these laws as examples (@ex:rv-pmf-examples). Here each one gets its mean, its variance, its shape and the situations it describes. At the end, a table collects them.

## Goals

After this chapter you can:

- recognize the Bernoulli, binomial, geometric, negative binomial, hypergeometric and Poisson distributions in a description of an experiment;
- compute probabilities, means and variances for each of them, and prove the formulas for the means and variances;
- prove the memoryless property of the geometric law, and explain what it means for a waiting time;
- decide when the hypergeometric law is close to the binomial law, and prove the limit;
- prove that binomial laws with $np \to \lambda$ tend to the Poisson law with the mean $\lambda$, and use the Poisson law for rare events;
- fit a Poisson law to counts such as the horse kick data, and judge the fit.

## Prerequisites

From Chapter 2 you need independent events and the model of infinite coin tossing (@def:mutually-independent, @thm:cp-coin-tossing). From Chapter 3 you need discrete random variables and their probability mass functions (@def:rv-discrete, @def:pmf). From Chapter 4 you need the expectation, linearity, the variance and the tail formula (@def:expectation-discrete, @thm:linearity-expectation, @prop:variance-formula, @prop:tail-formula). From the calculus course you need the geometric series (@eq:ser-geometric), the differentiation of power series (@thm:power-series-differentiable), the binomial series (@thm:binomial-series) and the limit $(1 + x/n)^n \to e^x$ (@prop:elem-exp-limit).
