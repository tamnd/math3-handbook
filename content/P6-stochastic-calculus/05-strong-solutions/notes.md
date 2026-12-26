---
title: Notes
---

## History

Itô solved a stochastic integral equation driven by Brownian motion in 1946, by successive approximation under a Lipschitz condition [@ito1946]. His memoir of 1951 built the theory of @thm:ssde-existence and proved the Markov property of the solutions [@ito1951b]. Maruyama studied diffusions as solutions of such equations in 1955 and approximated them by the scheme with coefficients frozen on each step, which now carries his name together with Euler's [@maruyama1955]. Yamada and Watanabe proved @thm:ssde-yamada in 1971, in the same paper as their theorem that weak existence and pathwise uniqueness give a strong solution [@yamadawatanabe1971]. Milstein added the correction term of @alg:ssde-milstein in 1974 and obtained the strong order $1$ [@milstein1974]. The test of @thm:ssde-khasminskii comes from Khasminskii's book on stochastic stability, whose English translation appeared in 1980 [@hasminskii1980]. Cox, Ingersoll and Ross derived the equation of @ex:ssde-cir in 1985 as a model of the short interest rate [@coxingersollross1985]. Kunita's monograph of 1990 showed that the solutions for smooth coefficients form flows of homeomorphisms and of diffeomorphisms [@kunita1990].

## Where it goes

Chapter 6 drops the given Brownian motion: a weak solution comes with its own space, and the theorem of Yamada and Watanabe shows that pathwise uniqueness makes the law unique and the solution strong. The equation $dX = \operatorname{sgn}(X) \, dB$ of Section 5.2 returns there and in Chapter 9. Chapter 7 changes the drift of an equation by a change of measure. Chapter 11 prices options on the price of Section 5.1, and Chapter 12 identifies the generator of the semigroup of Section 5.5 with the operator $\mathcal{L}$ of Section 5.7 and solves equations of Kolmogorov and of Feynman and Kac with it.

## Other books

[@karatzasshreve1991, Section 5.2] proves existence and uniqueness for Lipschitz coefficients and the theorem of Yamada and Watanabe, and Section 5.5 of that book treats equations in dimension one, with the test of Feller for explosion. [@revuzyor1999, Chapter IX] treats strong and weak solutions together, with the comparison of solutions in dimension one. [@oksendal2003, Chapter 5] gives the existence proof with many solved linear equations. [@legall2016, Chapter 8] proves the theorem of Itô and the Markov property in a short form. [@kloedenplaten1992, Chapter 10] proves the strong orders of the schemes of Euler and Maruyama and of Milstein, and Chapter 14 of that book proves the weak orders.

Mathlib has Grönwall's bound as `gronwallBound`, with `norm_le_gronwallBound_of_norm_deriv_right_le` for functions whose derivative is bounded by $K \lvert f \rvert + \varepsilon$, and uniqueness for ordinary equations with a Lipschitz field as `ODE_solution_unique`. It has the processes of the criterion of Kolmogorov as `ProbabilityTheory.IsKolmogorovProcess`. It has no stochastic integral and no stochastic differential equation at the commit used for this volume [@mathlib2026]. @exr:ssde-gronwall-lean proves the bound of @lem:ssde-gronwall for a differentiable function in Lean.
