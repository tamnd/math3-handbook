---
title: Notes
---

## History

In 1885 Poincaré studied how the figures of equilibrium of a rotating fluid change as the speed of rotation grows. He introduced the word bifurcation for the points where two families of figures meet [@poincare1885a]. The normal form theorem, @thm:bif-normal-form, comes from his thesis and his later work on differential equations. Andronov and his school in Gorky studied the birth of periodic orbits in the plane in the 1930s. Their book [@andronov1966] contains the Hopf bifurcation of planar systems, with the Lyapunov coefficient and the subcritical case.

Hopf proved the theorem for analytic systems in any dimension in 1942 [@hopf1942]. Marsden and McCracken translated his paper, reduced the theorem to the plane by the centre manifold, and gave the formula for the coefficient that decides stability [@marsden1976]. The bifurcation of an invariant closed curve from a fixed point of a map was found by Neimark in 1959 [@neimark1959] and proved in detail by Sacker in 1965 [@sacker1965]. Guckenheimer and Holmes [@guckenheimer1983] and Kuznetsov [@kuznetsov2004] made the normal forms and the tests of this chapter into a standard toolkit.

## Where it goes

Chapter 6 studies the motion on the invariant circle of @sec:bif-neimark-sacker, and its tongues are the intervals where the rotation number locks. Chapter 7 follows the flips of the logistic map past the first one, to the cascade of period doublings and its Feigenbaum constants. The homoclinic orbits of @sec:bif-global are the planar shadow of the transverse homoclinic points of Chapter 3; in higher dimensions a homoclinic orbit of a saddle-focus brings a horseshoe, which Chapter 9 constructs.

## Other books

[@kuznetsov2004, Chapters 3 and 4] proves the fold, flip, Hopf and Neimark-Sacker theorems with the same tests, and gives the formulas for the coefficients in any dimension. [@guckenheimer1983, Chapter 3] treats the normal forms and the codimension one bifurcations, with the Lyapunov coefficient of @eq:bif-lyapunov-coefficient. [@strogatz2018, Chapters 3 and 8] has many applications at a lower level.

Mathlib has no bifurcation theory, no normal forms of vector fields and no Lyapunov coefficients [@mathlib2026]. It has the implicit function theorem, `ImplicitFunctionData` and `HasStrictFDerivAt.implicitFunction`, from which the saddle-node theorem would start, and @exr:bif-lean proves in Lean the formula for the fixed points of the logistic map used in @prop:bif-logistic-flip.
