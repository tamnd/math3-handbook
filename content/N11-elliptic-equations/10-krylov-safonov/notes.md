---
title: Notes
---

## History

Alexandrov, Bakelman and Pucci found the maximum principle of @sec:eks-abp around 1960, each on his own path [@aleksandrov1963; @bakelman1961; @pucci1966]. Alexandrov came from the geometry of convex surfaces. There the area of the set of normals of a surface is a measure of its curvature, and @eq:eks-slopes is this idea for a graph. Many authors use the initials ABP for the theorem.

For the plane, estimates with bounded measurable coefficients were known much earlier. Nirenberg used them in 1953 for nonlinear equations [@nirenberg1953b]. Cordes treated more variables in 1956 under a condition on the eigenvalues [@cordes1956], and @exr:eks-plane shows his method in the plane. After De Giorgi, Nash and Moser had settled the divergence form, the other form stayed open for about twenty years.

Krylov and Safonov closed the gap in 1979, with a theorem on random paths: a diffusion hits each set of positive measure with a positive probability [@krylovsafonov1979]. A year later they published Harnack's inequality and the Hölder estimate for parabolic equations with an analytic proof [@krylovsafonov1980]. In 1982 Evans and Krylov used these results independently of each other for the second derivatives in convex equations [@evans1982; @krylov1983]. The proof in this chapter, with a barrier, the contact set and dyadic cubes, has the form that Caffarelli gave it. His book with Cabré shows that it also works for viscosity solutions [@caffarellicabre1995].

Two examples mark the limits. Nadirashvili showed in 1997 that approximation by smooth matrices can lead to two different limits [@nadirashvili1997]. With Vlăduţ he found solutions of $F(D^2 u) = 0$ in five variables that are not of class $C^2$ [@nadirashvilivladut2013]. The scheme of @sec:eks-computing goes back to Motzkin and Wasow [@motzkinwasow1952].

## Where it goes

Chapter 11 uses the step from @eq:eks-difference again: the difference of two solutions of a quasilinear equation solves a linear one. The equations there have divergence form, so Chapter 9 gives the Hölder estimate of the gradient. Chapter 12 shows that systems have no such theorem.

N17 studies viscosity solutions. N32 proves the theorem of Evans and Krylov and treats parabolic equations. P6 constructs the diffusions that belong to $A$, and there the Alexandrov maximum principle becomes an estimate for the time that a path spends in a set.

## Other books

[@gilbargtrudinger2001, Chapter 9] has the maximum principle with unbounded lower coefficients, strong solutions, and the estimates of Krylov and Safonov up to the boundary. Its Chapter 17 treats fully nonlinear equations. [@caffarellicabre1995] is a short book on @sec:eks-nonlinear, and it starts with the tools of this chapter. [@hanlin2011] has a chapter on viscosity solutions with a proof of Harnack's inequality close to ours.

Mathlib has the change of variables for injective maps and the inequality between the geometric and the arithmetic mean [@mathlib2026]. At the time of writing we found neither the Alexandrov maximum principle nor the Krylov-Safonov theorem there. The step @eq:eks-det-trace for $2 \times 2$ matrices is @exr:eks-lean-means.
