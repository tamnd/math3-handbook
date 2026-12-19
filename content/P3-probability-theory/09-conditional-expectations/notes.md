---
title: Notes
---

## History

Pierre-Simon Laplace computed the chance of a head after a run of heads for a coin with an unknown bias, and stated the rule of succession $\frac{s + 1}{n + 2}$ of @prop:cexp-random-bias in his essay of 1814 [@laplace1814]. For him the bias was uniform before the tosses, and the tosses changed this law into the beta law of part 4.

Otto Nikodym extended the theorem of Radon on densities of measures to abstract measure spaces in 1930 [@nikodym1930]. Andrey Kolmogorov used this theorem in Chapter V of his Grundbegriffe of 1933 to define the conditional probability given the value of a function, and the conditional expectation [@kolmogorov1933]. He explained the paradox of Borel on the sphere in the same chapter: a condition of probability zero has a meaning only as part of a family of conditions.

Joseph Doob made the conditional expectation given a σ-algebra the central tool of his book of 1953, and proved there the existence of conditional distributions for real variables [@doob1953]. The martingales of Chapter 10 come from the same book. Rudolf Kalman published the filter of @prop:cexp-kalman in 1960, for linear systems with Gaussian noise [@kalman1960]. It guided the Apollo spacecraft within a decade, and it runs today in most navigation systems.

## Where it goes

Chapter 10 defines a martingale as a sequence $(M_n)$ with $\mathbb{E}[M_{n+1} \mid \mathcal{F}_n] = M_n$, and the dyadic averages of the opening example are its first instance. The convergence theorem of that chapter shows that the error in the table of the opening tends to $0$ for every $X \in L^2$, not only for this one. Chapter 11 uses the kernels of @def:cexp-kernel as transition laws, and the conditional independence of @sec:cexp-conditional-independence as the Markov property for the whole future. Bayesian statistics is the study of regular conditional laws of a parameter given the data, as in part 4 of @prop:cexp-random-bias. The Kalman filter extends to nonlinear models by linearisation and by particle methods.

## Further reading

David Williams (1991) builds conditional expectation from the projection in $L^2$, as @sec:cexp-projection does, and explains each step with care [@williams1991, Chapter 9]. Rick Durrett (2019) gives the properties and the regular conditional laws in a short form [@durrett2019, Section 4.1]. Patrick Billingsley (1995) treats conditional probability before conditional expectation, with many examples of the paradoxes of conditioning on null events [@billingsley1995, Sections 33 and 34].

## Lean

Mathlib writes `μ[X | m]` for `MeasureTheory.condExp m μ X`, the conditional expectation given the σ-algebra `m`. The projection in $L^2$ of @thm:cexp-l2-projection is `MeasureTheory.condExpL2`. The tower rule is `MeasureTheory.condExp_condExp_of_le`, taking out what is known is `MeasureTheory.condExp_mul_of_stronglyMeasurable_left`, and the conditional Jensen inequality is `ConvexOn.map_condExp_le`. The rule for an independent σ-algebra of @prop:cexp-independent is `MeasureTheory.condExp_indep_eq`, which @exr:cexp-lean-independent uses. Conditional independence of @def:cexp-conditional-independence is `ProbabilityTheory.CondIndep`. Kernels are `ProbabilityTheory.Kernel`, with the class `ProbabilityTheory.IsMarkovKernel` for probability kernels. The regular conditional law of @def:cexp-regular is `ProbabilityTheory.condDistrib`, and `ProbabilityTheory.compProd_map_condDistrib` is the disintegration of @thm:cexp-disintegration for the joint law.
