---
title: Notes
---

## History

Schrödinger introduced the perturbation series of quantum mechanics in the third paper of his series of 1926, and computed the Stark effect of hydrogen with it [@schrodinger1926c]. Rellich made the series rigorous in five papers that began in 1937 [@rellich1937]. The first treats analytic families of bounded operators, and a later part has the relative bound condition of @thm:krel-kato-rellich. Kato gave conditions for the convergence of the series, with a lower bound for its radius, by contour integrals of the resolvent [@kato1949b]. In 1951 he showed that the atomic Hamiltonians are self-adjoint, by the theorem now named after him and Rellich [@kato1951]. Hardy proved the discrete form of his inequality in 1920 and stated the form for integrals [@hardy1920]; its proof and the form in $\mathbb{R}^n$ came later. Bender and Wu found the growth of the anharmonic series in 1969 [@benderwu1969]. Simon's survey [@simon1991] tells the story of the fifty years after Rellich.

## Where it goes

Chapter 8 proves that $H(\beta)$ of @eq:krel-anharmonic has compact resolvent and studies the essential spectrum of $-\Delta + V$, which does not change under relatively compact perturbations. Chapter 10 finds the bound states of hydrogen. Volume C14 uses @exr:krel-atoms for atoms and molecules. The Trotter formula (@thm:ston-trotter) applies to $-\Delta + V$ for the potentials of @thm:krel-kato.

## Other books

[@kato1966, Chapters IV, V, VII and VIII] is the standard reference, with analytic families in VII and asymptotic series and resolvent convergence in VIII. [@reedsimon1975, Sections X.2 and X.4] proves the Kato-Rellich and KLMN theorems and applies them to Schrödinger operators, and [@reedsimon1978, Chapter XII] treats analytic families, the anharmonic oscillator and the Stark effect. [@teschl2014] covers relative bounds and resolvent convergence in Chapter 6, and Schrödinger operators with one particle, hydrogen among them, in Chapter 10.

Mathlib has compact operators, `IsCompactOperator`, and the spectral bound `spectrum.subset_closedBall_norm` in Banach algebras. It has no unbounded operators with relative bounds, no Riesz projections for closed operators, and no Kato-Rellich theorem [@mathlib2026]. @exr:krel-lean-step proves the real inequality behind part 1 of @prop:krel-relative-resolvent.
