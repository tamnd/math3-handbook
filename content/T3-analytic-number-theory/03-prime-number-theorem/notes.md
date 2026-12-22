---
title: Notes
---

## History

Legendre proposed $\frac{x}{\log x - 1.08366}$ for $\pi(x)$ in 1808 [@legendre1808]. Chebyshev proved the right order of size and the postulate of Bertrand in 1852 [@chebyshev1852]. Riemann continued $\zeta(s)$ in 1859 and connected its zeros with the primes [@riemann1859]. J. Hadamard [@hadamard1896] and Ch.-J. de la Vallée Poussin [@vallee1896] proved the prime number theorem in 1896. The paper of Hadamard shows that $\zeta(s)$ has no zero on the line $\sigma = 1$, and deduces the theorem. E. Landau gave a new proof in 1903 [@landau1903]. S. Ikehara deduced the theorem from the work of N. Wiener in 1931 [@ikehara1931], and Wiener's general theorem is from 1932 [@wiener1932]. The elementary proofs are from 1949 [@selberg1949; @erdos1949]. D. J. Newman published his contour in 1980 [@newman1980]. We follow the version for integrals of D. Zagier [@zagier1997].

## Where it goes

Chapter 5 proves the theorem for the primes in arithmetic progressions with @thm:anpt-tauberian. Chapter 6 finds a region without zeros to the left of the line $\sigma = 1$. Chapter 7 turns it into an error term, connects the error with the zeros of $\zeta(s)$ and states the theorem of Littlewood. Chapter 12 comes back to $M(x)$.

## Other books

[@korevaar1982] is a short account of Newman's method. [@montgomeryvaughan2007, Sections 8.1 to 8.3] has the forms of the theorem, an elementary proof and the theorem of Wiener and Ikehara. [@ingham1932, Chapters 1 and 2] is a classical text.

Mathlib has the prime number theorem [@mathlib2026]: `Chebyshev.tendsto_psi_div_atTop`, `Chebyshev.isEquivalent_theta_id` and `Nat.isEquivalent_primeCounting`. For the primes $p_n$ it has only $p_{n + 1} \sim p_n$, as `Nat.isEquivalent_nth_prime_succ`. The proof uses `WienerIkehara.tendsto_sum_div`. The step from $\theta$ to $\pi$ is `Chebyshev.primeCounting_eq_theta_div_log_add_integral`. We found no theorem of Newman and no formula of Selberg there. A Lean module for this chapter would be `Math3/T3/Ch03PrimeNumberTheorem.lean`.
