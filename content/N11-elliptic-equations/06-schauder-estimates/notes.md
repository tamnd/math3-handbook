---
title: Notes
---

## History

Hölder found his condition in 1882, in a dissertation on the potential of a mass [@holder1882]. If the density satisfies $|f(x) - f(y)| \le C |x - y|^\gamma$, then the potential has continuous second derivatives. Petrini showed in 1908 that a continuous density is not enough [@petrini1908]. So the example of @sec:esc-opening is more than a hundred years old.

Kellogg studied the derivatives of harmonic functions up to the boundary in 1931 [@kellogg1931]. Three years later Schauder treated operators with variable coefficients and proved the global estimate [@schauder1934]. He froze the coefficients, and he estimated the potentials directly. @exr:esc-potential follows him.

The walk from one equation to another is older. Bernstein solved equations with a parameter in this way in 1906 [@bernstein1906]. Schauder joined the walk to his estimate, and since then the two belong together.

Campanato found the integral form of Hölder continuity in 1963 [@campanato1963]. Two years later he derived the Schauder estimates from it, without potentials [@campanato1965]. This is the way of the present chapter. Its advantage is that it needs no formula for the solution, so it works for systems too. Agmon, Douglis and Nirenberg proved the estimates for equations of any even order with general boundary conditions in 1959 [@agmon1959].

## Where it goes

Chapter 7 proves the companion of this chapter for $f \in L^p$. Chapter 8 uses @prop:esc-semilinear for the solutions of $-\Delta u = f(u)$. In Chapter 9 the coefficients are only measurable, and @thm:esc-divergence is the last step from a Hölder continuous gradient to a smooth minimizer. Chapter 11 needs @thm:esc-solvability for the linear problems inside a nonlinear one. There the method of continuity is replaced by a fixed point theorem that needs no linearity. @lem:esc-iteration comes back in Chapter 12 for systems.

## Other books

[@gilbargtrudinger2001, Chapters 4 and 6] proves the estimates with the Newtonian potential and is the standard reference for the exact hypotheses. [@hanlin2011, Chapter 3] is short and uses integrals over balls for equations in divergence form, as we do. [@giaquinta1983, Chapter III] has the same method for systems.

Mathlib has Hölder continuous functions as `HolderWith`, and the seminorm as `nnHolderNorm` [@mathlib2026]. At the time of writing we found no Schauder estimate there. The method of continuity needs only Banach spaces and the Neumann series, so it can be stated and proved now. The solution of @exr:esc-lean-scales proves the iteration over scales for a sequence.
