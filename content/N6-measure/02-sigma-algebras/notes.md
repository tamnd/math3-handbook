---
title: Notes
---

## History

Émile Borel was the first to ask for a countably additive measure of sets. In his lectures of 1898 he measures the sets of $[0, 1]$ that one reaches from intervals by countable unions of disjoint sets and by differences [@borel1898]. Each gets the sum or the difference of the measures. These are the Borel sets of @sec:salg-generated, and @exr:salg-borel-1898 shows that his two operations already reach all of them. Borel did not show in full that the value of a set does not depend on how it was built. Lebesgue's outer measure did this in 1902, and Chapter 3 follows his way.

Maurice Fréchet took the step from the line to any set in 1915 [@frechet1915]. He considered a family of subsets of an abstract set closed under countable unions and differences, a countably additive set function on it, and the integral with respect to such a function. With this paper a measure is no longer tied to length. Andrey Kolmogorov based probability on the same notions in 1933: a probability is a measure of total mass $1$ on a σ-algebra of events, and a random variable is a measurable function [@kolmogorov1933].

The π-λ theorem has two sources. Wacław Sierpiński proved in 1928 a general theorem on families of sets closed under certain operations [@sierpinski1928], which already contains the argument of @thm:salg-pi-lambda. Eugene Dynkin made the theorem a standard tool of probability in his book on Markov processes [@dynkin1961], and the families of @def:salg-dynkin carry his name. The monotone class theorem of @exr:salg-monotone-class is an older form of the same idea.

## Where it goes

Chapter 3 builds Lebesgue measure on $\mathcal{B}(\mathbb{R})$ and on its completion, and with it the measures of increasing functions, whose uniqueness is @cor:salg-line. Chapter 4 defines measurable functions, and the fact that $\sigma(\mathcal{C})$ is the smallest σ-algebra that contains $\mathcal{C}$ reduces the test for measurability to the generators. Chapter 7 builds the product of two measures and uses the π-λ theorem to show that it is unique. Chapter 12 shows that a Radon measure is fixed by the integrals of continuous functions. In probability, P3 builds conditional expectations and independent σ-algebras on the same tools.

## Other books

Billingsley's book develops the material of this chapter for probability, with π-systems and Dynkin systems from the first chapter on [@billingsley1995, Chapter 1]. Folland's book proves the π-λ theorem in the form of the monotone class theorem and gives Borel measures on the line through distribution functions [@folland1999, Chapter 1]. In Mathlib a σ-algebra on a type is the class `MeasurableSpace`, its members satisfy `MeasurableSet`, the generated σ-algebra is `MeasurableSpace.generateFrom`, and the Borel σ-algebra is `borel`. Measures are `MeasureTheory.Measure`, with `Measure.count` and `Measure.dirac`. The families of @sec:salg-pi-lambda are `IsPiSystem` and `MeasurableSpace.DynkinSystem`, the π-λ theorem is `MeasurableSpace.induction_on_inter`, and @thm:salg-uniqueness is `MeasureTheory.ext_of_generate_finite` [@mathlib2026].
