---
title: Notes
---

## History

Itô solved a stochastic integral equation by successive approximation in 1946 [@ito1946]. His memoir of 1951 built the theory of @thm:ssde-existence and proved the Markov property of the solutions [@ito1951b]. Maruyama approximated the solutions in 1955 by the scheme that now carries his name with Euler's [@maruyama1955]. Yamada and Watanabe proved @thm:ssde-yamada in 1971, in the same paper as their theorem that weak existence and pathwise uniqueness give a strong solution [@yamadawatanabe1971]. Milstein added the correction term of @alg:ssde-milstein in 1974 and obtained the strong order $1$ [@milstein1974]. The test of @thm:ssde-khasminskii is from Khasminskii's book on stochastic stability [@hasminskii1980]. Cox, Ingersoll and Ross derived the equation of @ex:ssde-cir in 1985 as a model of the short interest rate [@coxingersollross1985]. Kunita's monograph of 1990 shows that for smooth coefficients the solutions form flows of diffeomorphisms [@kunita1990].

## Where it goes

Chapter 6 drops the given Brownian motion: a weak solution comes with its own space, and the theorem of Yamada and Watanabe shows that pathwise uniqueness makes the law unique and the solution strong. The equation $dX = \operatorname{sgn}(X) \, dB$ of Section 5.2 returns there and in Chapter 9. Chapter 7 changes the drift of an equation by a change of measure. Chapter 11 prices options on the price of Section 5.1, and Chapter 12 identifies the generator of the semigroup of Section 5.5 with the operator $\mathcal{L}$ of Section 5.7 and solves equations of Kolmogorov and of Feynman and Kac with it.

## Other books

[@karatzasshreve1991, Section 5.2] proves the theorems of Itô and of Yamada and Watanabe, and its Section 5.5 gives the test of Feller for explosion. [@revuzyor1999, Chapter IX] treats strong and weak solutions together, with the comparison of solutions in dimension one. [@oksendal2003, Chapter 5] solves many linear equations. [@legall2016, Chapter 8] gives short proofs of the theorem of Itô and of the Markov property. [@kloedenplaten1992, Chapters 10 and 14] proves the strong and the weak orders of the schemes.

Mathlib has Grönwall's bound as `gronwallBound`, with `norm_le_gronwallBound_of_norm_deriv_right_le` for functions whose derivative is bounded by $K \lvert f \rvert + \varepsilon$, and uniqueness for ordinary equations with a Lipschitz field as `ODE_solution_unique`. It has the processes of the criterion of Kolmogorov as `ProbabilityTheory.IsKolmogorovProcess`. It has no stochastic integral and no stochastic differential equation at the commit used for this volume [@mathlib2026]. @exr:ssde-gronwall-lean proves the bound of @lem:ssde-gronwall for a differentiable function in Lean.
