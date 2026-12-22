---
title: Notes
---

## History

Hensel introduced $p$-adic numbers in a note of 1897, as expansions in powers of a prime by analogy with power series [@hensel1897]. In 1938 Krull studied the Noetherian rings with one maximal ideal and named them Stellenringe [@krull1938]. Chevalley's paper of 1943 took the English name local ring, and studied the topology that the powers of the maximal ideal define, together with the completion [@chevalley1943]. Cohen proved his structure theorem for complete local rings in 1946 [@cohen1946].

Rees's paper of 1956 gives short proofs of two theorems of Krull, the intersection theorem and the principal ideal theorem [@rees1956]. Its first lemma is the Artin-Rees lemma for ideals, proved through the ring $A[It, t^{-1}]$ of @exr:acmp-rees. Rees had submitted the paper in May 1955. It appeared in 1956, in the month in which Emil Artin lectured at a conference in Japan on his own discovery of the same result. The question who should have the credit was put to Nagata, and he answered that it is the Artin-Rees lemma [@sharp2016].

## Where it goes

Chapter 9 uses the associated graded ring and the Artin-Rees lemma to define the dimension of a local ring by the growth of $A/\mathfrak{m}^n$. Chapter 11 compares a regular local ring with its completion. Chapter 12 deduces from @thm:acmp-exact and @prop:acmp-tensor that $\hat{A}$ is flat over a Noetherian ring $A$.

In Mathlib [@mathlib2026] filtrations are `Ideal.Filtration` and `Ideal.Filtration.Stable`, with `Ideal.stableFiltration` for $(I^nM)$. @prop:acmp-same-topology is `Ideal.Filtration.Stable.bounded_difference`. The topology of a ring is `Ideal.adicTopology`. The completion is `AdicCompletion`, with the map `AdicCompletion.of`. The predicate `IsAdicComplete` joins `IsHausdorff` and `IsPrecomplete`, and @prop:acmp-complete is `AdicCompletion.isAdicComplete`, for a finitely generated ideal. For a local ring $A$, part 2 of @prop:acmp-local is `AdicCompletion.isLocalRing_of_fg`. The Rees algebra is `reesAlgebra`, @lem:acmp-stable-finite is `Ideal.Filtration.submodule_fg_iff_stable`, and @thm:acmp-artin-rees is `Ideal.exists_pow_inf_eq_pow_smul`. @thm:acmp-exact is `AdicCompletion.map_exact`, with `AdicCompletion.map_injective` and `AdicCompletion.map_surjective`. @prop:acmp-tensor is `AdicCompletion.ofTensorProduct_bijective_of_finite_of_isNoetherian`. Power series are `PowerSeries` and `MvPowerSeries`, and @cor:acmp-power-series is `MvPowerSeries.isNoetherianRing`. The parts of @thm:acmp-krull-intersection are `Ideal.mem_iInf_smul_pow_eq_bot_iff`, `Ideal.iInf_pow_smul_eq_bot_of_le_jacobson` and `Ideal.iInf_pow_eq_bot_of_isDomain`, with `Ideal.iInf_pow_eq_bot_of_isLocalRing` for local rings. @prop:acmp-hensel is `IsAdicComplete.henselianRing`, an instance of the class `HenselianRing`, for monic polynomials and without the uniqueness. The $p$-adic integers are `PadicInt`, with `hensels_lemma`. We found no form of @thm:acmp-noetherian for a general Noetherian ring in the library.

## Other books

[@atiyahmacdonald1969, Chapter 10] goes from topological groups to completions, and proves the exactness and Noetherian theorems in the same order. [@eisenbud1995] treats the associated graded ring and the Artin-Rees lemma first, and completions with Hensel's lemma after them. [@matsumura1986] joins completion and the Artin-Rees lemma in one section.
