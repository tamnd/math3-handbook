---
title: Notes
---

## History

Kolmogorov wrote the backward and the forward equations for Markov processes of diffusion type in 1931 [@kolmogorov1931b]. Kakutani solved the Dirichlet problem with Brownian motion in 1944 [@kakutani1944]. Feynman wrote the solution of the Schrödinger equation as an integral over paths in 1948 [@feynman1948]. The heat equation is the Schrödinger equation with the time $it$ replaced by $t$. Kac saw that for it the same idea gives a true mean over Brownian paths, and he used it in 1949 for the law of $\int_0^t V(B_s) \, ds$ and for the arcsine law [@kac1949]. Feller described the semigroups of the diffusions on an interval and their boundary conditions in 1952 [@feller1952]. Dynkin's book of 1961 set out the foundations of the theory of Markov processes [@dynkin1961]. Friedman's book of 1975 proved the smoothness of $P_t f$ that Sections 12.3 and 12.8 use [@friedman1975b]. Anderson found the reversed equation in 1982 [@anderson1982], and Haussmann and Pardoux proved it under weak hypotheses in 1986 [@haussmannpardoux1986]. The generative models of Ho, Jain and Abbeel [@hojainabbeel2020] and of Song and coauthors [@song2021] date from 2020 and 2021.

## Where it goes

Chapter 11 uses the formula of Feynman and Kac with a constant potential as the pricing equation of Black and Scholes. N9 Chapter 5 treats the heat equation by Fourier methods, and the heat kernel of @exr:fkac-lean is its fundamental solution. P4 Chapter 6 has the forward equation for chains. The planned volume N22 Evolution Equations proves the theorem of Hille and Yosida, and the planned volume P11 Stochastic PDE adds noise to the equations of this chapter.

## Other books

Karatzas and Shreve [@karatzasshreve1991, Sections 4.2, 4.4 and 5.7] solve the Dirichlet problem with regular points, and prove the formula of Feynman and Kac, with Kac's proof of the arcsine law. They also give the link between diffusions and partial differential equations. Øksendal [@oksendal2003, Chapters 7 to 9] gives Itô diffusions, generators, the formula of Feynman and Kac and boundary value problems at an easy pace. Le Gall [@legall2016, Chapter 7] treats Brownian motion and the Dirichlet and heat equations. Revuz and Yor [@revuzyor1999, Chapter VII] treat generators and Feller processes. Pavliotis [@pavliotis2014, Chapter 4] treats the Fokker-Planck equation, Langevin dynamics and the convergence to the Gibbs law.

Mathlib has Brownian motion on the line, `ProbabilityTheory.IsBrownianReal`, the Gaussian law `ProbabilityTheory.gaussianReal` with `integral_gaussian`, stopping times `MeasureTheory.IsStoppingTime`, and the hitting times `MeasureTheory.hittingBtwn` and `MeasureTheory.hittingAfter`, the kind of time that an exit time is. There is no `MeasureTheory.hitting` at the commit used for this volume. Mathlib has no generators of diffusions, no Feller semigroups and no formula of Feynman and Kac there [@mathlib2026]. Outside Mathlib, Degenne, Ledvinka, Marion and Pfaffelhuber build Brownian motion in Lean [@degenneledvinkamarionpfaffelhuber2025], and Coelho builds the Itô integral against Brownian motion on top of their work [@coelho2026]. Both were preprints, not refereed, on 2026-12-24. @exr:fkac-lean proves in Lean that the heat kernel solves the heat equation.
