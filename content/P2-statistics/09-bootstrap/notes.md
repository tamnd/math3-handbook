---
title: Notes
---

## History

Bradley Efron introduced the bootstrap in 1979, in a paper titled "Bootstrap methods: another look at the jackknife" [@efron1979]. The paper opens with the jackknife of Quenouille and Tukey, and it presents the bootstrap as a way to understand it: the jackknife turns out to be a linear approximation to the bootstrap [@efron1979, p. 1]. Its first example is the median. Section 3 computes the bootstrap law of a sample median exactly, with the binomial formula of @exr:boot-efron-median, for a sample of 13, and shows that the jackknife estimate of its variance is not consistent [@efron1979, Section 3]. The chosen name recalls Baron Munchausen, who pulled himself up by his bootstraps [@efron2016, Section 10.6].

The jackknife is older. Quenouille introduced the leave-one-out estimate of bias, and in 1956 he extended it to remove the bias of order $\frac{1}{n^2}$ as well [@quenouille1956]. Tukey saw in 1958 that the same calculations estimate a standard error, and he named the method the jackknife, a rough and ready tool for many jobs [@efron2016, Section 10.6].

The theory followed quickly. In 1981 Bickel and Freedman proved that the bootstrap is asymptotically valid for many statistics, among them t-statistics, the empirical and quantile processes and von Mises functionals, and they gave counterexamples [@bickel1981]. @thm:boot-mean-consistent is the simplest of their results, and @thm:boot-max-fails is a counterexample of the same kind.

## Where it goes

Chapter 10 resamples in regression, either the pairs $(x_i, y_i)$ or the residuals. A time series needs resamples of whole blocks, since single draws destroy the dependence. P7 treats the bootstrap in the language of statistical functionals, with Edgeworth expansions that explain why the bootstrap-t interval has a smaller coverage error than the percentile interval. P15 to P18 resample where formulas are out of reach. In machine learning, bagging averages the predictions of models fitted to many resamples, and cross-validation leaves out parts of the data, as the jackknife does.

## Further reading

Efron and Hastie (2016) give the bootstrap and the jackknife in Chapter 10 and bootstrap intervals in Chapter 11, with the history and many examples [@efron2016]. Wasserman (2004) covers statistical functionals and the bootstrap in two short chapters [@wasserman2004].

## Lean

@thm:boot-distinct-resamples is the stars and bars lemma `Sym.card_sym_eq_choose`, for the type `Sym (Fin n) n` of multisets of size $n$. The limit in @thm:boot-max-fails follows from `Real.tendsto_one_add_div_pow_exp`, which gives $(1 + \frac tn)^n \to e^t$, with $t = -1$. The strong law, used in the proof of @thm:boot-mean-consistent, is `ProbabilityTheory.strong_law_ae`. Mathlib has no Berry-Esseen bound. The module `Math3/P2/Ch09Bootstrap.lean` will define the bootstrap law of a statistic for a finite sample, and prove @thm:boot-max-fails and @thm:boot-jackknife-bias; @thm:boot-mean-consistent waits for a Berry-Esseen bound.
