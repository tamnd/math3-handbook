---
title: Notes
---

## History

Riemann's paper of 1857 on Abelian functions [@riemann1857] pictured an algebraic function as a surface spread over the plane, with sheets joined along cuts at the branch points. He counted the genus of such a surface from its branching, the count that Section 2.4 proves. Puiseux had studied the branches of an algebraic function near a critical point in 1850 [@puiseux1850], with the fractional power series of @eq:brc-puiseux and the cycles of the roots round each point.

Hurwitz made the counting precise in 1891 [@hurwitz1891a]. He described a surface over the sphere with given branch points by the permutations of its sheets round them, and counted the surfaces of each type. This is the form of the existence theorem stated after @thm:brc-existence. In 1893 he proved that a surface of genus $g \ge 2$ has at most $84 (g - 1)$ automorphisms [@hurwitz1893]. Klein had found the quartic of Section 2.7 and its $168$ symmetries in 1879 [@klein1879], in a study of the transformation of elliptic functions of order $7$. Fricke found a second surface that reaches the bound, of genus $7$ with $504$ automorphisms. Macbeath proved in 1961 that the bound is reached for infinitely many genera [@macbeath1961], and studied the surface of genus $7$ in 1965 [@macbeath1965]. The essays in Levy's volume on the Klein quartic [@levy1999] tell its story, and Elkies [@elkies1999] gives its arithmetic.

## Where it goes

Chapter 3 puts differential forms on a surface, and uses the Riemann-Hurwitz formula to show that the zeros minus the poles of a meromorphic differential number $2g - 2$. Chapter 8 proves that each compact Riemann surface is the surface of an algebraic function, which completes the existence theorem of Section 2.6. Chapter 10 tiles the Klein quartic by heptagons, and its group of $168$ automorphisms appears again as a quotient of the $(2, 3, 7)$ triangle group.

In Mathlib [@mathlib2026], a covering map is `IsCoveringMap`. The exponential $\mathbb{C} \to \mathbb{C} \setminus \{ 0 \}$ is a covering map by `Complex.isCoveringMap_exp`, and so is $\mathbb{R} \to \mathbb{R} / \mathbb{Z}$ by `AddCircle.isCoveringMap_coe`. Path lifting is `IsCoveringMap.liftPath`, and the action of path classes on a fibre, the monodromy of @def:brc-monodromy, is `IsCoveringMap.monodromy`. Branched coverings, their degree and the Riemann-Hurwitz formula are not yet in Mathlib.

## Other books

Ahlfors [@ahlfors1979, Chapter 8] builds the surface of an algebraic function from germs and continuation, as in Sections 2.5 and 2.8. Hatcher [@hatcher2002, Section 1.3] proves the classification of coverings used in Section 2.6.
