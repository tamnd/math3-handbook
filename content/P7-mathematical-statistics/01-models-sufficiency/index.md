---
title: Statistical models, sufficiency and exponential families
---

A detector counts the particles from a weak source in ten seconds. Do we have to keep the ten counts, or is their sum enough? If the counts follow a Poisson law with an unknown rate, the sum is enough. From the sum alone, and without the rate, a computer makes ten new counts that have the same law as the old ones. @fig:smod-ten-counts shows three such sets.

::: figure fig:smod-ten-counts {fig=p7-smod-ten-counts width=1.0 panels=4}
(a) The ten counts of the detector, with the sum $36$. (b) to (d) Three sets of new counts. For each set a program threw $36$ particles, each into one of the ten seconds with the same chance. If the counts follow a Poisson law with one rate, then (a) and each new set have the same law, for every value of the rate.
:::

A summary with this property is sufficient. This chapter studies sufficient statistics for general models. It asks which of them is the shortest, which of them hold no useless part, and which families of laws have a short one for every sample size. The last question leads to exponential families, which are the main examples of the whole volume.

## Goals

After this chapter you can:

- say when a family of laws has densities, and work with null sets that depend on the parameter;
- decide with the factorization theorem if a statistic is sufficient, and make a new sample from it;
- find a minimal sufficient statistic from ratios of densities;
- write a family in its natural form, and find means and covariances from the log-normalizer;
- prove that a statistic is complete, and use this to show that it is minimal;
- show with Basu's theorem that two statistics are independent, without a joint density;
- remove a parameter from a model by conditioning;
- decide if a maximum likelihood estimate exists in an exponential family, and compute it.

## Prerequisites

P2: @def:pest-sufficient, @def:pest-exponential-family, @def:pest-complete. P3: @def:cexp-regular, @thm:cexp-regular-exists, @thm:cexp-disintegration, @thm:pspace-doob-dynkin, @prop:chf-mgf-uniqueness, @prop:chf-vector-uniqueness. N6: @thm:radn-radon-nikodym, @prop:radn-chain-rule, @thm:lsp-holder, @thm:mct-parameter-derivative. N7: @thm:hahn-separation-open. N2: @thm:inverse-function.

In this volume $X$ is the whole data, with values $x$ in the space $\mathcal{X}$. If nothing else is said, $\mathcal{X}$ is a Borel subset of a Euclidean space with its Borel sets. The parameter is $\theta$, and it lies in a set $\Theta$. We write $P_\theta$ for the law of $X$, $E_\theta$ for a mean and $\operatorname{Cov}_\theta$ for a covariance matrix under $P_\theta$. The scalar product of two vectors is $\langle \eta, t \rangle$. All logarithms are natural.

The programs are in `examples/P7/expfamily/`.
