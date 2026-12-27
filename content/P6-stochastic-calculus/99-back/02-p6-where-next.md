---
title: Where to go next
---

You can now integrate against a Brownian motion and against any continuous semimartingale, and you can compute with Itô's formula. You can solve a stochastic differential equation, change the measure to remove a drift, price an option by a martingale, and write the solution of a parabolic equation as a mean over paths. These skills open several roads.

## The planned volume P11 Stochastic PDE

This book drives an equation by a Brownian motion in time. The planned volume P11 Stochastic PDE drives an equation by a noise in space and time, as in the stochastic heat equation $\partial_t u = \frac12 \Delta u + \xi$ with a white noise $\xi$. In one space dimension the solution is a continuous function, and the tools are the integral of Chapter 2 and the bounds of Chapter 4. The equation of Kardar, Parisi and Zhang (1986) for a growing surface has a square of the derivative, and this square has no meaning for a solution so rough. Lyons (1998) found in rough paths a meaning for equations driven by a path that is not a semimartingale. Hairer solved the equation of Kardar, Parisi and Zhang with rough paths (2013), and then built the theory of regularity structures (2014), which treats many equations of its kind. The Stratonovich integral of Section 2.7 and the flows of Section 5.4 are the first steps. The planned volume needs N11 Elliptic Equations as well.

## The planned volume C22 Mathematical Finance

Chapter 11 prices options on one stock in a complete market. The planned volume C22 Mathematical Finance treats markets with many assets, markets in discrete time, interest rates and American options. Its first theorem is the theorem of Delbaen and Schachermayer (1994), which Section 11.7 states. It says that a market with continuous prices has no free lunch with vanishing risk if and only if it has an equivalent measure under which the discounted prices are local martingales. Girsanov's theorem of Chapter 7, the representation of Chapter 8 and the optimal stopping of Section 10.7 are its tools. It needs C4 Optimization as well.

## The planned volume N35 Mean Field Games

Chapter 10 controls one diffusion. The planned volume N35 Mean Field Games controls a large number of players, each of whom reacts to the law of all the others. Lasry and Lions (2007), and Huang, Malhamé and Caines (2006), found that in the limit the problem becomes a pair of equations. One is an equation of Hamilton, Jacobi and Bellman backward in time for one player, and the other is a forward equation of Fokker and Planck for the law of all. The verification theorem of Section 10.4 and the forward equation of Section 12.7 are the two halves. The planned volume needs the planned volume N21 Optimal Transport as well.

## The planned volume P12 Schramm-Loewner Evolution and Liouville Quantum Gravity

Schramm (2000) found that a random curve in the plane whose law is conformally invariant and has the domain Markov property must belong to one family of curves. These curves are driven by the equation of Loewner with the input $\sqrt{\kappa}\,B_t$. The planned volume P12 Schramm-Loewner Evolution and Liouville Quantum Gravity proves the properties of these curves and shows that some curves of statistical physics converge to them. Its proofs use Itô's formula on complex processes, as in Section 4.4, the Bessel processes of Section 3.6, the time changes of Section 4.3 and the local times of Chapter 9. The planned volume needs the planned volume P10 Percolation and Lattice Models as well.

## The planned volume C36 Mathematics of Evolution

In a population of N genes of two types, the Wright-Fisher model draws each generation from the last at random. Speed up time by N and the fraction of one type tends to the diffusion $dX_t = \sqrt{X_t(1 - X_t)}\, dB_t$, an approximation that Fisher and Wright used and that Feller made precise in 1951. Limits of this kind are proved with the martingale problem of Chapter 6, though this book does not prove this one. The coefficient $\sqrt{x(1 - x)}$ is Hölder with exponent $\frac12$, so Section 5.8 gives pathwise uniqueness. A type with a small advantage $s/N$ per generation adds the drift $sX_t(1 - X_t)$, and the probability that it takes over the whole population from the fraction $x$ is $u(x) = (1 - e^{-2sx})/(1 - e^{-2s})$, the formula of Kimura (1962). It solves $\frac12 x(1 - x) u'' + s x(1 - x) u' = 0$ with $u(0) = 0$ and $u(1) = 1$, an exit problem of the kind of Section 12.6. The planned volume C36 Mathematics of Evolution starts from these diffusions and goes on to the genealogies of the genes, the coalescent of Kingman, and evolution in space. It needs the planned volume C23 Mathematical Biology as well.

## The planned volume C24 Control Theory

Section 10.5 solves the linear quadratic regulator with noise, and the deterministic problem is the case without noise. The planned volume C24 Control Theory treats controllability and observability, stabilization, the filter of Kalman and the maximum principle of Pontryagin, which is its milestone. Its chapter on dynamic programming meets the viscosity solutions of Section 10.8 again. It needs N10 Dynamical Systems, C4 Optimization and P4 Stochastic Processes, and not this book.

## The planned volume N22 Evolution Equations

Section 12.7 states the theorem of Hille and Yosida (1948) and uses it for the semigroup of a diffusion. The planned volume N22 Evolution Equations proves it in its first chapter, and goes on to parabolic, hyperbolic and dispersive equations and to the weak solutions of Leray for the equations of Navier and Stokes. It needs N11 Elliptic Equations and N13 Harmonic Analysis, and not this book.

## P8 High-Dimensional Probability

Section 8.4 writes each square-integrable functional of a Brownian path as a sum of multiple integrals. P8 High-Dimensional Probability proves the concentration of Gaussian measure, the logarithmic Sobolev inequality of Gross, and bounds on the tails of quadratic forms, which are chaos of order two. Its Gaussian processes indexed by a general set answer the question of how large the maximum of a process can be. P8 does not need this book.

## N9 Partial Differential Equations

The formula of Feynman and Kac in Chapter 12 solves the heat equation with a potential, and Section 12.6 solves the Dirichlet problem by exit positions. N9 Partial Differential Equations treats these equations by analysis. Its Chapters 3 and 4 treat the equation of Laplace and the functions of Green, and its Chapter 5 treats the heat equation. Its Chapter 9 treats the equation of Hamilton and Jacobi with the formula of Hopf and Lax. Read the two books side by side, and compare each formula that is proved by paths with its proof by integrals.

## Other books

Six books cover much of the ground of this one, each with its own order and taste.

- I. Karatzas and S. E. Shreve, *Brownian Motion and Stochastic Calculus*, covers our Chapters 1 to 7 and 9, the representation theorem of Chapter 8, the formula of Feynman and Kac and the prices of options. It gives full proofs and many exercises, and it has a long chapter on local time.
- D. Revuz and M. Yor, *Continuous Martingales and Brownian Motion*, goes further into local time, the theorems of Ray and Knight and excursions, and treats Bessel processes in detail.
- J.-F. Le Gall, *Brownian Motion, Martingales, and Stochastic Calculus*, is a short and careful course. It covers our Chapters 1 to 5, 7 and 9, the representation theorem of Chapter 8 and the generators of Chapter 12.
- B. Øksendal, *Stochastic Differential Equations*, starts from the applications and goes fast to filtering, optimal stopping and control.
- W. H. Fleming and H. M. Soner, *Controlled Markov Processes and Viscosity Solutions*, continues Chapter 10, with proofs of the principle of dynamic programming and of the comparison principle that this book states.
- D. Nualart, *The Malliavin Calculus and Related Topics*, continues Chapter 8 with the derivative on Wiener space and its use for the densities of diffusions.

Reread your own notes with one question in mind. For each proof, which process was the martingale, and what bound made it a true martingale and not only a local one? A reader who can answer this for a proof can find the proof again.
