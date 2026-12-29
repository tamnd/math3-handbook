---
title: Notes
---

## History

Minkowski proved the inequality for $n = 3$ in 1903, and Alexandrov proved it in general in 1937. Fenchel announced a proof that was never published [@shenfeldvanhandel2023, Section 1]. Alexandrov gave two proofs, one with polytopes and one with smooth bodies [@shenfeldvanhandel2019, Section 5]. The polytope proof of @sec:alfe-proof follows the sketch of Shenfeld and van Handel, who replace a long part of Alexandrov's argument by the inequality $\lambda^2 \ge \lambda$ and Perron's lemma [@shenfeldvanhandel2019, Sections 1 and 5]. Their paper proves @thm:alfe-mixed-discriminants in the same way [@shenfeldvanhandel2019, Section 4].

Stanley found the link to linear extensions in 1981 [@stanley1981]. In the same year Egorychev used the inequality for permanents to prove the conjecture of van der Waerden, which Falikman had proved before [@chanpak2024, Section 10.6]. Shenfeld and van Handel described the cases of equality for polytopes and for many other bodies in 2023 [@shenfeldvanhandel2023]. Chan and Pak showed that a short test for equality probably does not exist [@chanpak2024].

## Where it goes

Mathlib has `Matrix.permanent`, `Matrix.PosDef`, quadratic forms and the type `LinearExtension` of a partial order, but no mixed volumes, no mixed discriminants and no Perron-Frobenius theorem. So the only Lean tie of this chapter is @exr:alfe-lean-reversed.

The volume on matroids treats the log-concavity of the numbers of independent sets, which also has its roots in Stanley's paper. The volume on combinatorial Hodge theory treats Lorentzian polynomials, a common frame for this chapter and those results. The Hodge index theorem for algebraic surfaces is a cousin of @lem:alfe-hyperbolic: there the intersection form on curves has one positive direction. Brauner and Ortega-Moreno extend the inequality to the case where one body is replaced by a function whose Hessian satisfies a balance condition [@brauner2026]. Their paper is a preprint, and it was not refereed when we read it.

## Other books

Hug and Weil's open notes [@hugweil2011] treat mixed volumes, but they do not treat this inequality. The survey parts of [@shenfeldvanhandel2023, Sections 1 and 2] and [@chanpak2024, Sections 3 and 10] are open, and they give many more applications and references.
