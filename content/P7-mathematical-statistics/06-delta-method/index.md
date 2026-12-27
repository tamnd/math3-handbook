---
title: "The delta method and the Wilks theorem"
---

One $2 \times 2$ table has three test statistics with one limit law (@fig:dlth-three-tests). This chapter explains why. It finds the limit laws of functions of estimates, of quantiles, of ranks and of likelihood ratios.

::: figure fig:dlth-three-tests {fig=p7-dlth-three-tests width=0.85}
The largest log-likelihood of the table for each value $\beta$ of the log odds ratio, minus its value at $\hat\beta = 1.504$. The dashed line is the tangent at $\beta = 0$. The likelihood ratio test measures the drop $2.567$, Wald's test the horizontal distance $1.504$, and the score test the slope $3.5$.
:::

## Goals

After this chapter you can:

- find the limit law of a smooth function of an estimate, also where the derivative is $0$;
- write quantiles, $U$-statistics and rank statistics as a sum plus a small error;
- prove Wilks's theorem, and use the likelihood ratio, Wald and score tests;
- count the degrees of freedom of Pearson's statistic with estimated parameters;
- test a parameter on the edge of its range;
- say when the $F$ test and the bootstrap are right in the limit, and when they fail.

## Prerequisites

Chapters 3 to 5: @def:unbi-u-statistic, @thm:unbi-u-variance, @ex:unbi-u-variance, @prop:unbi-information-rules, @ex:umpt-table, @thm:mzes-asymptotic-normal, @cor:mzes-mle, @eq:mzes-local-lln, @eq:mzes-mle-law, @eq:mzes-segment. P2: @prop:sdist-delta-method, @prop:sdist-quantile-asymptotic, @def:hyt-lrt, @thm:hyt-wilks, @pit:hyt-wilks-boundary, @prop:hyt-pearson-df, @prop:hyt-independence-test, @ex:hyt-horse-fit, @thm:hyt-duality, @thm:nlm-idempotent-chi-squared, @eq:nlm-f, @prop:nlm-large-sample, @prop:perm-rank-sum-moments, @prop:perm-u-pairs, @thm:boot-mean-consistent, @thm:boot-max-fails. P3: @thm:wconv-mapping, @thm:wconv-slutsky, @thm:chf-cramer-wold, @thm:lind-multivariate, @thm:lind-lindeberg-feller. N2: @thm:inverse-function. N6: @thm:lsp-dense.

In this chapter $\varphi$ is a map or the function that gives the rank scores, and $\varphi_0$ and $\Phi$ are the density and the distribution function of $N(0, 1)$. The matrix $\mathbf{1}_k$ is the identity matrix. The letter $r$ is the sample correlation, the order of a kernel or the number of conditions.

The programs are in `examples/P7/asymp/`.
