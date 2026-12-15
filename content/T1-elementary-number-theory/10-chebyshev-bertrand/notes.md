---
title: Notes
---

## History

Euler proved in 1737 that $\sum 1/p$ diverges, with the product of $(1 - p^{-s})^{-1}$ over the primes [@euler1737]. Legendre proposed $x/(\log x - 1.08366)$ for $\pi(x)$ in 1798 and 1808, and the second edition of his Essai contains the formula for the exponent of a prime in $n!$ [@legendre1798; @legendre1808]. Gauss, in a letter of 1849, recalled that he had guessed the density $1/\log x$ around 1792. Bertrand stated his postulate in 1845 and checked it up to three million [@bertrand1845]. Chebyshev proved it in 1852, in the memoir that also bounds $\psi(x)$ between $0.92129\,x$ and $1.10555\,x$ [@chebyshev1852]. Kummer's rule for binomial coefficients is in his paper of 1852 [@kummer1852], and Mertens found the constant term of $\sum 1/p$ in 1874 [@mertens1874].

Dirichlet proved his theorem on progressions in 1837 [@dirichlet1837]. Hadamard and de la Vallée Poussin proved the prime number theorem in 1896 [@hadamard1896; @vallee1896]. Ramanujan gave a short proof of Bertrand's postulate in 1919 [@ramanujan1919]. Erdős's proof of 1932, with the bound $4^n$ for the primorial, is the one of @sec:cheb-bertrand [@erdos1932], and his counting proof of the divergence of $\sum 1/p$ appeared in 1938 [@erdos1938]. The method of @sec:cheb-progressions for primes $\equiv 1 \pmod n$ goes back to the nineteenth century. Green and Tao proved in 2004 that the primes contain arbitrarily long progressions [@greentao2008].

## Where it goes

Chapter 11 needs primes of a given size. By the prime number theorem, a random number near $x$ is prime with chance about $1/\log x$. So a search for a prime of 1024 bits tries a few hundred odd numbers. T3 proves Dirichlet's theorem with characters and $L$-functions, and the prime number theorem with the Riemann zeta function, whose zeros control the error $\pi(x) - \operatorname{li}(x)$. The valuation $v_p$ of @def:cheb-valuation becomes the $p$-adic absolute value of N3 and of the $p$-adic numbers. The cyclotomic polynomials return in A3 and T2 as the minimal polynomials of the roots of unity.

## Other books

[@hardy2008] proves Chebyshev's bounds, Bertrand's postulate and the theorems of Mertens, and gives an elementary proof of the prime number theorem. [@apostol1974] treats $\theta$, $\psi$ and the equivalent forms of the prime number theorem, and proves Dirichlet's theorem. [@irelandrosen1990] proves the infinitude of the primes $\equiv 1 \pmod n$ with cyclotomic polynomials.
