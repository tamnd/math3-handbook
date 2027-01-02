---
title: Where to go next
---

You can now decide if a linear system is controllable, place its poles with a feedback, and prove stability with a Lyapunov function. You can solve a Riccati equation, filter a signal that you observe with noise, and find an optimal control with the principle of Pontryagin or with the equation of Bellman. These skills open several roads. The text below names a book for each road and says what that book needs. No proof in this book uses any of them.

## Learning by reward

Chapter 10 finds an optimal control from a known model with the equation of Bellman. A planned volume, Reinforcement Learning, asks what to do when the model is not known and each step only gives a reward. The controller must then learn while it acts, and it pays a price, the regret, for each step that it does not take in the best way. The milestone of that volume is a pair of matching upper and lower bounds on the regret for finite-horizon Markov decision processes, after Azar, Osband and Munos (2017). It needs this book and a planned volume on the mathematics of machine learning.

## Noise in continuous time

Chapter 7 filters a signal from observations with noise in discrete time, and Section 7.7 only states the filter of Kalman and Bucy in continuous time. In continuous time the noise is the derivative of a Brownian motion, which does not exist as a function, and the equations need the stochastic integral. P6 Stochastic Calculus builds this integral, the formula of Itô and stochastic differential equations. It then controls diffusions, stops them at the best time and filters them in continuous time. Its milestone is the formula of Feynman and Kac, which writes the solution of a parabolic equation as an expected value along the paths of a diffusion. P6 needs P4 Stochastic Processes and N7 Functional Analysis.

## Games

In this book one controller acts against a system that does not choose. When two or more players each choose a control, each player must also expect the choices of the others. A planned volume, Game Theory, treats this question for finite and convex games. Its milestone is the theorem of Arrow and Debreu on the existence of an equilibrium in an economy, with the proof by the fixed point theorem of Kakutani. It needs C4 Optimization and P3 Probability Theory.

## Brackets on manifolds

Chapter 11 uses the brackets of vector fields on an open set of $\mathbb{R}^n$. Many systems move on a curved space, for example the orientation of a rigid body. G4 Manifolds puts vector fields, their flows and their brackets on a manifold. Its milestone is the theorem of Stokes with the de Rham cohomology. It needs G1 Topology, A2 Advanced Linear Algebra and N2 Multivariable Calculus. G12 Lie Groups studies the groups on which many such systems move, and its milestone is the classification of compact Lie groups with the character formula of Weyl. G12 needs G4, G5 Algebraic Topology, A9 Lie Algebras and N7. In Chapter 9 the principle of Pontryagin gives a Hamiltonian system for the state and the multiplier. G16 Symplectic Geometry studies the geometry of these systems, and its milestone is the theorem of Gromov on non-squeezing. G16 needs G5 and C8 Classical Mechanics.

## Equations on domains

Chapter 12 controls the heat equation and the wave equation on an interval, with expansions in sines. On a domain in $\mathbb{R}^n$ the expansions are not explicit, and the theory needs estimates for elliptic equations. N11 Elliptic Equations gives these estimates. Its milestone is the theorem of De Giorgi, Nash and Moser on the regularity of solutions of equations with rough coefficients. It needs N9 Partial Differential Equations. A planned volume, Evolution Equations, writes the heat equation and the wave equation as $x' = A x$ in a Hilbert space, with a semigroup in place of $e^{A t}$. Its milestone is the weak solution of Leray for the equations of Navier and Stokes, with the theorem of Fujita and Kato. It needs N11 and N13 Harmonic Analysis.

## Mechanics

The cart, the broom and the pendulum in this book obey the laws of mechanics. C8 Classical Mechanics derives these laws from a variational principle, and it studies their Hamiltonian form. Its milestone is the theorem of Liouville and Arnold on integrable systems. C8 needs N4 Ordinary Differential Equations and G4.

## Signals

Chapter 8 describes a stable system by its response to sines of each frequency. C6 Signal Processing studies signals and the filters that act on them, in discrete and in continuous time. Its milestone is the recovery of a sparse signal from few measurements by the minimization of an $\ell^1$ norm, under the restricted isometry property, after Candès, Romberg and Tao and after Donoho (2006). C6 needs N8 Fourier Analysis, C3 Numerical Linear Algebra, P1 Probability and C4.

## Other books

Each of these books covers a part of the ground of this one, or goes further.

- E. D. Sontag, *Mathematical Control Theory: Deterministic Finite Dimensional Systems*, treats linear and nonlinear systems in continuous and in discrete time, with full proofs.
- K. J. Åström and R. M. Murray, *Feedback Systems: An Introduction for Scientists and Engineers*, shows how engineers use feedback, with many examples and with the methods of frequencies of Chapter 8.
- J.-M. Coron, *Control and Nonlinearity*, continues Chapters 11 and 12, with the control of nonlinear systems and of partial differential equations.
- D. Liberzon, *Calculus of Variations and Optimal Control Theory: A Concise Introduction*, gives a careful proof of the principle of Pontryagin of Chapter 9 and treats the equation of Bellman of Chapter 10.
- J. Bechhoefer, *Control Theory for Physicists*, shows feedback in experiments of physics, with the noise and the delays that real measurements have.
- H. L. Trentelman, A. A. Stoorvogel and M. Hautus, *Control Theory for Linear Systems*, treats linear systems with the geometry of invariant subspaces.
- J. P. Hespanha, *Linear Systems Theory*, is a course on linear systems that covers Part I and the linear quadratic problems of Part II.

Go back to the broom on the cart of Chapter 1 with one question in mind. Which chapter of this book gives the feedback that you would use for it, and what does each chapter add to it?
