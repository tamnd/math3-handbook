---
title: Notes
---

## History

Wiener proved the lemma of Section 11.1 in his memoir on Tauberian theorems, by local inverses and a partition of unity [@wiener1932]. The same memoir proved his Tauberian theorem for $L^1(\mathbb{R})$ and deduced the prime number theorem from it. Stone had proved the theorem on dense algebras of continuous functions in 1937 [@stone1937]. Chapter 7 used de Branges's proof by extreme points [@debranges1959].

Gelfand's paper of 1941 founded the theory of normed rings [@gelfand1941]. It proved that each spectrum is not empty, the formula for the spectral radius, and the representation of a commutative ring by functions on its maximal ideals. In the same year Gelfand used this theory for the short proof of Wiener's lemma. @exr:gelf-gelfand1941 follows its study of the radical. Gelfand and Naimark proved in 1943 that a commutative C*-algebra is a $C(K)$, and they embedded C*-algebras in $B(H)$ under further conditions [@gelfandnaimark1943]. @exr:gelf-gelfandnaimark1943 follows their embedding. Rickart later proved Gelfand's formula without complex function theory [@rickart1958].

## Where it goes

N12 proves the spectral theorem for bounded and then for unbounded self-adjoint operators. For a bounded one it extends the functional calculus of Section 11.6 to the bounded Borel functions. N8 studies the Fourier transform on $L^1(\mathbb{R})$ and builds the Pontryagin duality of locally compact abelian groups, which Section 11.7 begins.

## Other books

Mathlib has the invertible elements of a Banach algebra as an open set, `Units.isOpen`, with the series `NormedRing.inverse_one_sub` [@mathlib2026]. The spectrum is `spectrum`, with `spectrum.nonempty`, `spectrum.isCompact` and Gelfand's formula `spectrum.pow_nnNorm_pow_one_div_tendsto_nhds_spectralRadius`. The Gelfand-Mazur theorem is `NormedRing.algEquivComplexOfComplete`. The character space is `WeakDual.characterSpace`, with a `CompactSpace` instance, and the transform is `WeakDual.gelfandTransform`. C*-algebras are `CStarRing`, with `CStarRing.norm_star_mul_self`. For a commutative C*-algebra, `gelfandTransform_isometry` and `gelfandTransform_bijective` give @thm:gelf-naimark, and `gelfandStarTransform` is the isomorphism. `IsSelfAdjoint.mem_spectrum_eq_re` and `IsStarNormal.spectralRadius_eq_nnNorm` are @prop:gelf-self-adjoint-real. The continuous functional calculus is `cfc`, with the spectral mapping theorem `cfc_map_spectrum`. Mathlib has no form of Wiener's lemma (@thm:gelf-wiener).
