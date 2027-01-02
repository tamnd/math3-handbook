---
title: Notes
---

## History

Riccati studied in 1724 the equation of first order with the square of the unknown that now carries his name [@riccati1724]. Kalman solved the regulator of a linear system with a quadratic price in 1960 by a matrix Riccati equation, and found that the optimal control is a linear feedback of the state [@kalman1960b]. Kleinman replaced the quadratic equation in 1968 by a sequence of linear Lyapunov equations, the method of @sec:lqrg-kleinman [@kleinman1968]. Willems described in 1971 all symmetric solutions of the algebraic Riccati equation through the invariant subspaces of the Hamiltonian matrix, with a least and a largest solution, and allowed prices that are not definite [@willems1971]. @exr:lqrg-largest is a part of this picture.

The proof that gradient descent on the gain converges, although the price is not convex, came much later. Fazel, Ge, Kakade and Mesbahi proved it in 2018 for discrete time, together with a version that estimates the gradient from runs [@fazel2018]. Mohammadi, Zare, Soltanolkotabi and Jovanović proved the corresponding results for continuous time [@mohammadi2022].

## Where it goes

Chapter 7 uses the Riccati map of @sec:lqrg-discrete with the pair $(A^{\mathsf T}, C^{\mathsf T})$ for the Kalman filter, and joins the filter to the regulator of this chapter. Section 7.6 shows that the gain margin of @thm:lqrg-margin can be lost when the law uses an estimate of the state. Chapter 8 uses @lem:lqrg-stable-subspace with the other sign of $N$ for the bounded real lemma. Section 9.8 meets the finite horizon of @sec:lqrg-finite again through the maximum principle, with the costate $-2Px$. Section 10.3 uses it as an example of verification for the equation of Hamilton, Jacobi and Bellman.

The Lyapunov equation of @lem:lqrg-lyapunov is @thm:lyap-equation of N4, with a semidefinite right side. The proof of @thm:lqrg-policy uses maximal solutions and blow-up from N4. C4 defines the inequality of Polyak and Łojasiewicz for functions on all of $\mathbb{R}^n$, so the proof repeats the short argument for the linear rate on the open set $\mathcal{S}$. @exr:lqrg-sdp turns the least price into a semidefinite program of the kind that C4 treats.

## Other books

Chapter 8 of the book of Sontag [@sontag1998] treats the regulator with a finite and an infinite horizon in Sections 8.2 to 8.4 (pp. 363-389). Exercise 8.4.8 there gives the gain margin in the form $[\frac12, \infty)$; compare @thm:lqrg-margin and @exr:lqrg-half. Corollary 8.4.9 is the uniqueness of the positive definite solution.

In Mathlib [@mathlib2026], `Matrix.PosSemidef` and `Matrix.PosDef` are the conditions $X \succeq 0$ and $X \succ 0$. `Matrix.schur_complement_eq₁₁` writes the quadratic form of a block matrix as a sum of two forms, as in the completion of the square in @thm:lqrg-finite. `Matrix.PosDef.fromBlocks₂₂` is part 1 of @exr:lqrg-sdp. Mathlib has no control systems and no Riccati equations.
