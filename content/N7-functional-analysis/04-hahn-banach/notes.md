---
title: Notes
---

## History

Hans Hahn proved the extension theorem with the same norm in 1927, for real normed spaces [@hahn1927]. His question was when a system of linear equations $f(x_i) = c_i$ has a solution $f$ with a bound on its norm, as in @exr:hahn-moments-1927. Hahn made the extension one step at a time, as in @prop:hahn-one-step, and used transfinite induction for the whole space.

Stefan Banach found the theorem again in 1929, and he replaced the norm by a sublinear functional [@banach1929]. This is @thm:hahn-dominated. The second paper of the series drew the consequences for the duals of Banach spaces and for linear equations [@banach1929b]. Banach's book of 1932 put the theorem at the base of the theory, and it built the Banach limits of Section 4.7 [@banach1932]. Banach had used the same kind of argument already in 1923, for an invariant measure on the line, as in @exr:hahn-invariant-mean-1923 [@banach1923].

Stanisław Mazur gave the geometric form in 1933 [@mazur1933]. He separated a convex set with an interior point from a point outside it by a closed hyperplane, with the help of the Minkowski functional, as in Sections 4.5 and 4.6. H. F. Bohnenblust and A. Sobczyk proved the complex form in 1938, by the step from the real part to the functional of @thm:hahn-complex [@bohnenblustsobczyk1938].

## Where it goes

Chapter 5 uses the norming functionals of @thm:hahn-norming to show that a weakly bounded set is bounded. Chapter 6 finds the duals of the spaces $L^p$. It shows that the dual of $L^\infty[0, 1]$ is larger than $L^1[0, 1]$, by a functional built from a Banach limit, and it studies the reflexive spaces, where the canonical embedding $J$ is onto. Chapter 7 shows in Section 7.3 that closed convex sets are weakly closed, by @cor:hahn-closed-convex. Section 7.7 proves the Krein-Milman theorem with @thm:hahn-separation-strict.

## Other books

[@folland1999, Section 5.2] proves the Hahn-Banach theorem in its analytic form, the complex form and the consequences of Section 4.3. [@brezis2011, Chapter 1] proves the analytic form, the two geometric forms of Section 4.6 with the gauge of a convex set, and the embedding into the bidual.

In Mathlib [@mathlib2026], @thm:hahn-dominated is `exists_extension_of_le_sublinear`, and the extension with the same norm of @thm:hahn-norming is `exists_extension_norm_eq`. The norming functional is `exists_dual_vector`, as in @exr:hahn-lean. The dual of a normed space is `StrongDual 𝕜 E`. The Minkowski functional of a set is `gauge`. The separation theorems are `geometric_hahn_banach_open` (@thm:hahn-separation-open), `geometric_hahn_banach_closed_compact` (@thm:hahn-separation-strict) and `geometric_hahn_banach_point_closed` (@cor:hahn-closed-convex). The canonical embedding into the bidual, with @prop:hahn-bidual-isometry, is `NormedSpace.inclusionInDoubleDualLi`.
