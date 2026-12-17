---
title: Notes
---

## History

Émile Borel asked in 1909 for the probability that a number picked at random has a given property of its digits [@borel1909]. He treated the binary digits of a point of $[0, 1]$ as independent tosses of a fair coin, and he proved that almost every number is normal. This is the model of binary digits of Section 1.1. His countable additivity, the "denumerable probabilities" of his title, was the step beyond the finite games of the earlier theory.

Andrey Kolmogorov gave the axioms in 1933 [@kolmogorov1933]. A probability is a measure of mass $1$ on a σ-algebra, a random variable is a measurable function, and the expectation is the integral of Lebesgue. His book also builds a probability on a space of sequences from consistent finite-dimensional laws, the extension theorem that Chapter 3 states. With it, the questions of Borel about infinite sequences of trials became questions about one probability space.

The σ-algebra of a random variable and the factorization of @thm:pspace-doob-dynkin come from the theory of conditional expectation. Joseph Doob used the factorization in his book of 1953 [@doob1953], where he built conditional expectations and martingales on the axioms of Kolmogorov. The lemma carries the names of Doob and of Eugene Dynkin.

The Cantor set appeared in a paper of Georg Cantor of 1884 [@cantor1884], with a continuous function that is constant on each removed interval. Henri Lebesgue used such functions in 1904 [@lebesgue1904] to show that a continuous increasing function need not be the integral of its derivative. The Lebesgue decomposition of a measure into an absolutely continuous and a singular part is the general form of this example. The proof of @thm:pspace-lebesgue-decomposition-law, with the sum $\nu + \gamma$, uses an idea of John von Neumann's proof of the Radon-Nikodym theorem. Giuseppe Vitali's set of 1905 [@vitali1905] is the reason why the events form a σ-algebra and not the family of all sets, as @exr:pspace-flip-vitali shows for coin tossing.

## Where it goes

Chapter 2 turns the expectation of P1 into the integral of N6 and proves the convergence theorems for random variables. Chapter 3 defines independence through σ-algebras such as $\sigma(X)$, builds product spaces, and proves Kolmogorov's 0-1 law for the tail events of a sequence. Chapter 4 proves the strong law with a finite mean on the space of @prop:pspace-quantile-sample. Chapter 5 studies the convergence of laws, where the distribution functions of Section 1.5 converge at their points of continuity. Chapter 9 defines the conditional expectation given a σ-algebra, and the Doob-Dynkin lemma turns $\mathbb{E}[Y \mid \sigma(X)]$ into a function of $X$. Chapter 10 uses increasing families of σ-algebras, as in @ex:pspace-digits-information, for martingales. P4 treats random functions as random elements of a space of paths, as in @ex:pspace-random-function.

## Further reading

Rick Durrett (2019) builds probability spaces and random variables in his first chapter, with the same measure theoretic ground [@durrett2019, Chapter 1]. David Williams (1991) gives the model of binary digits and the Doob-Dynkin lemma in a short and lively style [@williams1991, Chapters 1 to 3]. Patrick Billingsley (1995) treats Borel's normal numbers, the Cantor function and the Lebesgue decomposition with full proofs [@billingsley1995, Sections 1, 14 and 31].

## Lean

In Mathlib a random element is a measurable function `X : Ω → E`, and its law is the image measure `MeasureTheory.Measure.map X P`, as in @def:pspace-law. The lemma `MeasureTheory.Measure.map_apply` computes it on a measurable set. The σ-algebra $\sigma(X)$ of @def:pspace-generated is `MeasurableSpace.comap X inferInstance`, and `comap_measurable` says that $X$ is measurable for it. The criterion `measurable_generateFrom` is @prop:pspace-measurable-generator. The theorem `MeasureTheory.ext_of_generate_finite` is @thm:pspace-law-unique, and `MeasureTheory.Measure.ext_of_Iic` is its form for the half-lines.

The Doob-Dynkin lemma is `Measurable.exists_eq_measurable_comp`, for values in a standard Borel space (`StandardBorelSpace`), and `MeasureTheory.StronglyMeasurable.exists_eq_measurable_comp` is its form for strongly measurable functions. @exr:pspace-lean uses the first one. The completion of @prop:pspace-complete is `MeasureTheory.Measure.completion`, and `MeasureTheory.Measure.IsComplete` says that a measure is complete.

Mathlib has the two-part Lebesgue decomposition of a measure $\mu$ with respect to $\nu$: `MeasureTheory.Measure.haveLebesgueDecomposition_add` writes $\mu$ as `μ.singularPart ν + ν.withDensity (μ.rnDeriv ν)`, with the singular part `MeasureTheory.Measure.singularPart` and the relation `MeasureTheory.Measure.MutuallySingular`. The three-part form of @thm:pspace-lebesgue-decomposition-law, with the atoms split off, is not in Mathlib. The distribution function of a law on $\mathbb{R}$ is `ProbabilityTheory.cdf`.
