---
title: "Decision theory: risk, admissibility, Bayes and minimax rules"
---

A coin with an unknown chance $p$ of heads shows $X$ heads in ten tosses. The usual estimate of $p$ is $X/10$. Another one is $(X + 1.58)/13.16$, which pulls the share of heads toward $\frac12$. @fig:dcsn-two-risks shows the mean squared errors of the two. No curve lies below the other one for all $p$. So which estimate is better?

::: figure fig:dcsn-two-risks {fig=p7-dcsn-two-risks width=0.8}
The mean squared errors of two estimates of the chance $p$ of heads after ten tosses. The curve belongs to $X/10$. Its largest value is $0.025$. The horizontal line at the height $0.01443$ belongs to $(X + \frac12 \sqrt{10})/(10 + \sqrt{10})$. The two are equal at $p = 0.1749$ and at $p = 0.8251$ (dots).
:::

A person who asks for the best estimate has to say what "best" means. This chapter gives the three usual answers. A rule can be admissible, which means that no rule beats it everywhere. A rule can have the smallest mean error for a given prior law of the parameter. Or its largest error can be as small as possible. The three answers belong together: rules that are best for a prior are often admissible, and one of them has the smallest largest error.

The chapter also has a surprise. For the means of three or more normal variables, the observations themselves are not an admissible estimate, if the total squared error counts.

## Goals

After this chapter you can:

- describe an estimate or a test as a decision rule, and compute its risk;
- replace a rule by a better one that uses only a sufficient statistic;
- find a Bayes rule from the posterior law, and say when it is admissible;
- prove that a rule is minimax with one prior or with a sequence of priors;
- prove that the mean of normal data is admissible in one dimension;
- compute the risk of a shrinkage rule with Stein's identity, and use such a rule on data;
- draw the risk set of a test between two laws, and read off a minimax rule;
- find the best equivariant estimator of a location parameter;
- compute a least favorable prior by repeated play, with a bound for the error.

## Prerequisites

Chapter 1: @def:smod-sufficient, @prop:smod-simulate, @lem:smod-regular-vector. P2: @def:conj-bayes-estimator, @thm:conj-beta-binomial, @thm:conj-normal-normal, @prop:conj-posterior-median, @prop:nlm-noncentral-mean. P1: @lem:lln-hoeffding-lemma. P3: @thm:cexp-disintegration, @prop:cexp-best-predictor. N6: @thm:fub-tonelli, @thm:fub-fubini, @thm:mct-dominated, @thm:ldiff-ftc. N7: @thm:hahn-separation-open. N2: @thm:bolzano-weierstrass-rn.

In this chapter $\pi$ is a prior law, and $\pi$ without an argument in a formula for a density is the number $3.14159\ldots$. The dimension of a normal mean is $d$. The matrix $\mathbf{1}_d$ is the identity matrix, and $\varphi_0$ is the density of $N(0, 1)$. The length of a vector is $\lvert x \rvert$. "Better" is a word with an exact meaning from @def:dcsn-admissible on.

The programs are in `examples/P7/risk/`.
