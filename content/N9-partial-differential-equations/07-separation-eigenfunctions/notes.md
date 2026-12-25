---
title: Notes
---

## History

In 1753 Daniel Bernoulli claimed that every motion of a string is a sum of sine waves, one for each tone [@bernoulli1753]. (The volume is for the year 1753, and it was printed in 1755.) His evidence came from music, since one hears several tones of a string at once. Fourier made the method into a tool for the heat equation, with integrals for the coefficients [@fourier1822]. Ernst Chladni strewed sand on plates, stroked the edge with a violin bow, and published pictures of the nodal lines in 1787 [@chladni1787].

The harmonic polynomials on the sphere come from astronomy. Legendre and Laplace needed them in the 1780s for the attraction of bodies that are almost balls. Laplace's memoir expands the potential in the series of @sec:psv-sphere [@laplace1785].

Weyl proved the law of @sec:psv-weyl in 1912, with inequalities between the eigenvalues of integral operators [@weyl1912]. The title of his paper names one reason for the question, the theory of radiation in a cavity. There one has to count the waves with a frequency below a given bound. In 1920 Courant proved it again with the min-max formula and with a bound for the error [@courant1920]. The proof with cubes in this chapter follows his idea. Kac's lecture of 1966 asked whether one can hear the shape of a drum [@kac1966]. Gordon, Webb and Wolpert found two drums with the same tones [@gordonwebbwolpert1992].

## Where it goes

Chapter 8 uses the energy space for the minimum that solves $-\Delta u = f$, and the rate $\lambda_1$ for the decay of an energy. Chapter 11 treats the equations on the whole space, where a Fourier integral takes the place of the series. N11 develops the energy space into the theory of Sobolev spaces and answers when the $\varphi_k$ are continuous up to the boundary. In N10 the operator $-\Delta$ on $V(U)$ becomes an example of an unbounded self-adjoint operator.

## Other books

[@strauss2008, Chapters 4 to 6, 10 and 11] has separation of variables, the disc and the ball with many problems, and the min-max formula with Weyl's law for plane regions. [@evans2010, Section 6.5] proves the existence of the eigenfunctions in Sobolev spaces and the property of the first one.

Mathlib has the spectral theorem for compact self-adjoint operators and `IsSelfAdjoint.hasEigenvector_of_isMinOn`, which finds an eigenvector at a minimum of the Rayleigh quotient [@mathlib2026]. The eigenfunctions of the Laplacian on an open set, Courant's formula for them, and Weyl's law are not in Mathlib.
