---
title: Entropy and its chain rule
---

A race is over, and you were not there. A friend knows the winner, and answers your questions with yes or no. How many questions do you need? With eight horses, three questions always suffice: each answer can cut the list of candidates in half. But suppose that one horse wins every second race, and that four others win almost never. Then you should ask about the favourite first. @fig:entr-questions shows a good order of the questions. On the average it needs two questions, and no order needs fewer.

::: figure fig:entr-questions {fig=p5-entr-questions width=1}
Questions for eight horses with the chances $\frac12$, $\frac14$, $\frac18$, $\frac1{16}$ and four times $\frac1{64}$. A round node is a question, and a box is a horse with its chance. The favourite is found after one question, and an outsider after six.
:::

The number two belongs to the chances of the race, and to nothing else. It does not matter who the horses are, or which clever person asks the questions. In 1948 Claude Shannon gave a formula for such a number for each list of chances, and called it the entropy [@shannon1948]. This chapter defines the entropy of a random variable, and proves the few rules that all later chapters use. The central one is the chain rule: the uncertainty about a pair is the uncertainty about the first part, plus the mean uncertainty about the second part when you know the first.

The chapter then turns to the formula itself. Is it one choice among many? Shannon found a short list of natural demands that leave only this formula, up to the choice of a unit. The last section tests the formula in an experiment. We make a random letter with given chances from the flips of a fair coin, as cheaply as we can. The mean number of flips is at least the entropy, and the best method stays below the entropy plus 2.

## Goals

After this chapter you can:

- compute the entropy of a finite law, of a joint table and of simple laws on the whole numbers;
- prove Gibbs' inequality, and derive from it the bounds $0 \le H(X) \le \log |\mathcal{X}|$ with their cases of equality;
- use the chain rule for pairs, for $n$ variables and with a condition;
- prove that conditioning cannot increase the entropy, and explain why one observation can still make you less sure;
- state Shannon's four conditions with their hypotheses, and prove that they fix the formula up to a factor;
- bound the entropy of a mixture from both sides;
- build the best tree of coin flips for a given law, and compute its mean number of flips.

## Prerequisites

From P1 you need discrete random variables with their joint and conditional laws (@def:rv-discrete, @def:jd-joint-pmf, @def:conditional-pmf), independence (@def:independent-random-variables) and the mean of a function of a variable (@thm:lotus). From N1 you need the logarithm, series with nonnegative terms (@prop:ser-nonneg-bounded, @thm:comparison-test) and continuous functions. All logarithms have the base 2, except where we write $\ln$. The programs of the chapter are in `examples/P5/entropy/`.
