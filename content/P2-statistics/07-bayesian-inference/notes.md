---
title: Notes
---

## History

Thomas Bayes died in 1761. His friend Richard Price found an essay among his papers and sent it to the Royal Society, which printed it in the volume for 1763 [@bayes1763]. In the essay a ball is thrown on a level table, so that its position is uniform, and further throws land to its left or right. Bayes found the probability that the unknown position lies between two limits, the first posterior probability of a parameter. The physical setup made his uniform prior part of the experiment.

Pierre-Simon Laplace wrote his memoir on the probability of causes in 1773 and published it in 1774 [@laplace1774]. He stated the principle that the probabilities of the causes are proportional to the probabilities of the event given each cause, which is Bayes's rule with equal prior probabilities. In the same memoir he found, for tickets drawn from an urn, the result now called the rule of succession. Stephen Stigler translated the memoir and describes it in his history, where he notes that Laplace did not know of Bayes's work when he wrote it [@stigler1986, Chapter 3].

Ladislaus von Bortkiewicz published the horse-kick counts in 1898, in a study of rare events [@bortkiewicz1898]. Harold Jeffreys proposed the invariant prior in 1946, for one and for several parameters [@jeffreys1946]. Dennis Lindley described the conflict between significance tests and posterior probabilities in large samples in 1957 [@lindley1957].

## Where it goes

Conjugate priors give exact answers for a few models. For other models the posterior has no closed form, and later volumes compute it by Markov chain Monte Carlo, with the convergence results of the volume on Markov chains. P7 develops decision theory, admissibility and minimax estimators from the Bayes risk of @sec:conj-decision, and proves the Bernstein-von Mises theorem. P17 puts priors on infinite-dimensional sets, such as the Dirichlet process on laws. Machine learning uses the same ideas: regularized estimates are posterior modes, ridge regression is the posterior mean under a normal prior, and the posterior predictive law is the basis of Bayesian prediction.

## Further reading

Gelman and coauthors (2013) treat conjugate models, hierarchical models and model checking with real data [@gelman2013]. Wasserman (2004) compares Bayesian and frequentist inference in one chapter [@wasserman2004]. Efron and Hastie (2016) discuss the place of Bayesian methods in modern statistics, including empirical Bayes [@efron2016].

## Lean

Mathlib defines the posterior of a prior and a Markov kernel as `ProbabilityTheory.posterior` in `Mathlib/Probability/Kernel/Posterior.lean`, the form of @def:conj-posterior for general spaces. Bayes's rule for events is `ProbabilityTheory.cond_eq_inv_mul_cond_mul`. The Bayes risk of @def:conj-bayes-estimator is `ProbabilityTheory.bayesRisk`, the risk averaged over the prior is `ProbabilityTheory.avgRisk`, and a Bayes estimator is the predicate `ProbabilityTheory.IsBayesEstimator`. The beta and gamma laws are `ProbabilityTheory.betaPDFReal`, `ProbabilityTheory.betaMeasure`, `ProbabilityTheory.gammaPDFReal` and `ProbabilityTheory.gammaMeasure`. A Lean module `Math3/P2/Ch07BayesianInference.lean` would prove @thm:conj-beta-binomial, @thm:conj-normal-normal and @thm:conj-posterior-mean-optimal, which have no counterpart in Mathlib.
