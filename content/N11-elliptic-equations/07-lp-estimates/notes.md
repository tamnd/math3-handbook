---
title: Notes
---

## History

Calderón and Zygmund proved the inequality in 1952 [@calderonzygmund1952]. For functions of one variable such results were known since the 1920s. Their proofs used holomorphic functions, and these do not exist in higher dimensions. The split at stopping cubes replaced them. The paper treats general kernels of the size $|x|^{-n}$ with the mean $0$ on spheres. The second derivatives of a potential are its first application.

Agmon, Douglis and Nirenberg proved the estimates up to the boundary in 1959, for equations of any even order and for general boundary conditions [@agmon1959]. The freezing in @sec:ecz-variable follows the same line as in the Schauder theory.

John and Nirenberg proved @lem:ecz-exponential in 1961 [@johnnirenberg1961]. The next years showed that their functions are the correct replacement for bounded functions in many problems.

Meyers found his theorem in 1963 [@meyers1963]. His proof is different from ours (@exr:ecz-meyers-limit). Gehring proved his lemma ten years later, in a paper on quasiconformal maps [@gehring1973]. Others saw that the lemma, joined to Caccioppoli's inequality, gives Meyers' theorem without any kernel. This proof also works for systems and for nonlinear equations, so it is the usual one today. Astala found the best exponent in the plane in 1994 [@astala1994].

## Where it goes

Chapter 8 uses @thm:ecz-solvability for the regularity of eigenfunctions and of solutions of $-\Delta u = f(u)$. Chapter 9 has the same coefficients as @sec:ecz-meyers, and it takes @lem:ecz-exponential for the step from positive to negative powers. Chapter 10 returns to strong solutions: its maximum principle needs only $u \in W^{2,n}$, and then @cor:ecz-uniqueness holds for general coefficients. Chapter 12 uses @lem:ecz-gehring for systems.

## Other books

[@gilbargtrudinger2001, Chapter 9] is the standard reference for strong solutions, and it has the estimates of @sec:ecz-variable with the exact hypotheses. [@stein1970, Chapters I and II] develops the operators for their own sake. [@giaquinta1983, Chapter V] is devoted to reverse Hölder inequalities and to systems. [@hanlin2011, Chapter 3] proves the lemma of John and Nirenberg in a few pages.

Mathlib has the layer-cake formula and the covering lemma of Vitali [@mathlib2026]. At the time of writing we found no Calderón-Zygmund inequality there. The stopping cubes are a good first target, because the proof is a recursion on dyadic cubes. The solution of @exr:ecz-lean-cubes proves the central estimate for step functions.
