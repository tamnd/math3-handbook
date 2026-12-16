---
title: Notes
---

## History

The idea of choosing the parameter that makes the data most probable is older than its name. Stephen Stigler traces it through the work of Lagrange, Daniel Bernoulli, Euler, Laplace and Gauss, who explored it "not always in ways we would sanction today" [@stigler2007]. R. A. Fisher first presented the numerical procedure in 1912, and introduced the method of maximum likelihood in 1922 [@fisher1922; @aldrich1997]. John Aldrich follows Fisher's changing reasons for the method over that decade, the concepts he built around it, among them likelihood, sufficiency, efficiency and information, and the approaches he dropped, among them inverse probability [@aldrich1997].

Fisher also gave the bound of @sec:mle-cramer-rao in his own form. Stigler shows that Fisher's derivation of the information inequality grew out of his work on the analysis of variance. He also presents an unpublished characterization of 1930, in which Fisher set out conditions for consistency and efficiency [@stigler2007]. The bound in the form of @thm:mle-cramer-rao, proved with the Cauchy-Schwarz inequality, is due to C. R. Rao in 1945. Harald Cramér found it independently in his book of 1946, and Georges Darmois and Maurice Fréchet had similar results [@rao1945; @cramer1946; @kannan2021].

Abraham Wald proved the consistency of the MLE under general conditions in 1949 [@wald1949]. Solomon Kullback and Richard Leibler studied the divergence of @sec:mle-consistency in 1951, in a paper titled "On information and sufficiency" [@kullback1951]. James Reeds showed in 1985 that, for the Cauchy location model, the number of local maxima of the likelihood that are not global has in the limit the Poisson law with the mean $\frac1\pi$ [@reeds1985]. Arthur Dempster, Nan Laird and Donald Rubin gave the EM algorithm its general form and its name in 1977, and proved that its steps never decrease the likelihood [@dempster1977].

## Where it goes

Chapter 5 turns the standard errors of @sec:mle-standard-errors into confidence intervals, and Chapter 6 uses the likelihood ratio to build tests and explains the number 1.92 of the profile interval. Chapter 7 adds a prior law to the likelihood and obtains Bayes estimators, the route that Fisher left. Chapter 10 fits regression lines by least squares, which is maximum likelihood when the errors are normal. P7 treats the asymptotic theory of this chapter in general, with local asymptotic normality. P5 studies the Kullback-Leibler divergence as a part of information theory.

## Further reading

Lehmann and Casella (1998) give the theory of this chapter with full regularity conditions, including the multiparameter bounds [@lehmann1998]. Wasserman (2004) covers it in two short chapters [@wasserman2004]. Van der Vaart (1998) proves consistency and asymptotic normality in general, with M-estimators [@vandervaart1998]. Efron and Hastie (2016) put maximum likelihood in the context of modern computation [@efron2016]. Stigler's article on the history of the method is a good read on its own [@stigler2007].

## Lean

Mathlib defines the divergence of @def:mle-kl as `InformationTheory.klDiv`, for measures, with values in $[0, \infty]$. For finite measures it adds the correction $\nu(\text{univ}) - \mu(\text{univ})$, which is 0 for probability measures. The nonnegativity of @thm:mle-gibbs is the lemma `InformationTheory.integral_llr_add_sub_measure_univ_nonneg`, and the case of equality is `InformationTheory.klDiv_eq_zero_iff`. The Cauchy-Schwarz step in the proof of @thm:mle-cramer-rao follows from `integral_mul_le_Lp_mul_Lq_of_nonneg` with $p = q = 2$. Mathlib has no likelihood, score or Fisher information yet. A Lean module would define the likelihood of @def:mle-likelihood for a parametric family of measures with densities, and prove @thm:mle-information-identity, @thm:mle-cramer-rao, @thm:mle-consistency and @thm:mle-asymptotic-normal under explicit regularity conditions.
