---
title: Notes
---

## History

Partial differential equations entered mathematics with the vibrating string. D'Alembert found the wave equation and its solution as two traveling waves in a memoir of the Berlin Academy for 1747 [@dalembert1747]. Fourier derived the heat equation from the balance of heat and his law for the flux, and solved it with trigonometric series, in his book of 1822 [@fourier1822].

Cauchy proved in 1842 with majorants that some analytic problems have analytic solutions [@cauchy1842]. Kovalevskaya, a student of Weierstrass, found the general theorem independently. She published it in 1875 as part of her doctoral work [@kovalevskaya1875]. The paper shows with the heat equation that the formal series can diverge, as in @prop:pcl-heat-diverges. So the surface must not be characteristic. Cooke's book follows her papers [@cooke1984].

Hadamard asked in 1902 which problems of physics have exactly one solution [@hadamard1902]. His lectures at Yale contain the example of @prop:pcl-hadamard and the theory of characteristics for equations of order $2$ [@hadamard1923]. Lewy's equation of 1957 surprised the experts, who had expected that smooth linear equations have local solutions [@lewy1957].

## Where it goes

Chapter 2 solves equations of order $1$ by their characteristic curves. Chapters 3 and 4 treat the Laplace equation, Chapter 5 the heat equation and Chapter 6 the wave equation, and each proves that its problems are well posed. Chapter 11 returns to the symbol: the Fourier transform turns a differential operator with constant coefficients into multiplication by a polynomial.

## Other books

[@strauss2008, Chapter 1] derives the model equations from physics, and introduces well-posed problems and types. [@evans2010, Chapter 1] is a short list of important equations, and Section 4.6 of the same book proves the nonlinear Cauchy-Kovalevskaya theorem with majorants. [@john1982, Chapters 1 to 3] treats characteristics, canonical forms and Holmgren's theorem. [@isakov2017] is a research text on problems that are not well posed.

Mathlib has no definition of the type of an equation. It has the Laplacian as `InnerProductSpace.laplacian`. Cauchy's estimates are `Complex.norm_iteratedDeriv_le_of_forall_mem_sphere_norm_le` [@mathlib2026]. The Cauchy-Kovalevskaya theorem is not in Mathlib.
