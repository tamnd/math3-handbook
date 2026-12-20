---
title: Notes
---

## History

Jacobson defined the radical in 1945 for an arbitrary ring, with or without $1$, by quasi-regular elements [@jacobson1945], as in @exr:jrad-jacobson1945. For a ring with $1$ this radical is the intersection of the maximal right ideals, and the paper shows that the left and right forms agree. That is the last part of @thm:jrad-characterizations. Earlier radicals were nilpotent ideals of algebras or of Artinian rings, as in @exr:artw-wedderburn1908.

Hopkins in 1939 [@hopkins1939] and Levitzki in 1940 [@levitzki1940] showed independently that the minimum condition on one-sided ideals implies the maximum condition when the ring has a $1$. That is @thm:jrad-hopkins-levitzki. @exr:jrad-hopkins1939 shows why the $1$ is needed.

Nakayama's note of 1951 [@nakayama1951] states @thm:jrad-nakayama for rings that need not be commutative. The note credits Krull and Azumaya with earlier forms. Azumaya's paper of the same year [@azumaya1951] uses the lemma in this generality. Some books call the result the lemma of Krull, Azumaya and Nakayama.

## Where it goes

A7 uses Nakayama's lemma over commutative local rings all the time. It bounds numbers of generators, it shows that finitely generated projective modules over a local ring are free (@prop:jrad-local-free), and it leads to the dimension $\dim_k \mathfrak{m}/\mathfrak{m}^2$ of a local ring. A8 studies the group algebras $k[G]$ with $\operatorname{char} k$ dividing $|G|$. There the radical is not $0$, and the principal indecomposable modules of @def:jrad-principal-indecomposable are the projective modules of modular representation theory.

In Mathlib [@mathlib2026], `Ring.jacobson R` is @def:jrad-jacobson-radical, defined as `Module.jacobson R R`, the intersection of the maximal left ideals. `Ideal.jacobson I` is the intersection of the maximal left ideals that contain $I$, for any ring. `Ideal.mem_jacobson_iff` says that $x \in \operatorname{jacobson}(I)$ exactly when for each $y$ there is a $z$ with $zyx + z - 1 \in I$, a form of condition 3 of @thm:jrad-characterizations. `IsNilpotent.isUnit_one_sub` is part 1 of @prop:jrad-unit-criterion, for any ring. For a commutative ring, `Ideal.isUnit_of_sub_one_mem_jacobson` says that $r$ is a unit if $r - 1 \in J(R)$, a case of part 2. `IsLocalRing.ringJacobson_eq_maximalIdeal` says that `Ring.jacobson R` of a commutative local ring is its maximal ideal, and `IsLocalRing.jacobson_eq_maximalIdeal` gives the same for `Ideal.jacobson I` with $I$ proper.

`Submodule.FG.eq_bot_of_le_jacobson_smul` is part 1 of @thm:jrad-nakayama, for any ring; `Submodule.eq_bot_of_le_smul_of_le_jacobson` is a commutative form.

`IsArtinianRing.isNilpotent_jacobson` is @thm:jrad-artinian-nilpotent. The class `IsSemiprimaryRing` asks that $R/J(R)$ is semisimple and $J(R)$ is nilpotent. `IsSemiprimaryRing.isNoetherian_iff_isArtinian` says that a module over such a ring is Noetherian exactly when it is Artinian. `IsArtinianRing.tfae` adds that, over a left Artinian ring, this holds exactly when the module is finitely generated, or of finite length. That is @thm:jrad-hopkins-levitzki, and an instance draws the last part, that $R$ is left Noetherian. `IsArtinianRing.isSemisimpleRing_iff_jacobson` says that a left Artinian ring is semisimple exactly when $J(R) = 0$, which fits @thm:jrad-semisimple-quotient.

For a ring map $f$ whose kernel consists of nilpotent elements, `exists_isIdempotentElem_eq_of_ker_isNilpotent` lifts an idempotent of the image, as in @thm:jrad-lifting-idempotents. `OrthogonalIdempotents.lift_of_isNilpotent_ker` lifts a finite family of orthogonal idempotents. `CompleteOrthogonalIdempotents.lift_of_isNilpotent_ker` is @prop:jrad-lift-orthogonal, and `existsUnique_isIdempotentElem_eq_of_ker_isNilpotent` is part 1 of @exr:jrad-lift-conjugate. Not in Mathlib are @prop:jrad-minimal-generators over rings that need not be commutative, the trace test of @prop:jrad-finite-dimensional, the step $a \mapsto 3a^2 - 2a^3$ as such, and @prop:jrad-pim-simple.

## Other books

[@lam2001] treats the radical in Chapter 2, with many examples, and the lifting of idempotents in Chapter 7. [@andersonfuller1992] treats the radical of rings and of modules, and builds the theory of principal indecomposable modules over rings where idempotents lift.
