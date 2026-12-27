---
title: Notes
---

## History

Alfred Tauber proved his two theorems in 1897, in a paper of five pages [@tauber1897]. In 1910 Godfrey Harold Hardy showed that for arithmetic means the condition $n a_n = O(1)$ is enough [@hardy1910]. In the same year Edmund Landau saw that a bound from one side is enough there [@landau1910]. The case of Abel's method was harder. John Edensor Littlewood proved it in 1911, and he also showed that the condition cannot be weakened [@littlewood1911]. Hardy and Littlewood used the word Tauberian for theorems of this kind. In 1914 they found the condition from one side for power series [@hardylittlewood1914].

Their proof used derivatives of high order. In 1930 Jovan Karamata gave a proof of two pages with polynomials [@karamata1930]. A year later he treated the integrals of Laplace and Stieltjes in the same way [@karamata1931]. That is @exr:taub-stieltjes.

Norbert Wiener looked for one theorem behind all the special methods. His first paper on Tauberian theorems with Fourier transforms is of 1928 [@wiener1928]. The general theorem is in a paper of 1932, which also deduces the prime number theorem [@wiener1932], and in his book of 1933 [@wiener1933]. Shikao Ikehara worked with Wiener. In 1931 he published the theorem on Dirichlet series that has both names today [@ikehara1931]. Harry Raymond Pitt found in 1938 the form for functions that decrease slowly [@pitt1938]. Albert Edward Ingham saw in 1945 how to come from factorials to $\psi$ with Wiener's theorem and with few calculations [@ingham1945]. Our @sec:taub-prime follows his idea. In 1980 Donald Newman replaced the Fourier transform by a short contour integral [@newman1980]. This is the way of T3.

## Where it goes

Chapter 3 of this volume studies methods of summation, and in Section 3.7 those with a kernel. A theorem of this chapter goes back from such a method. In Chapter 10 the inverse Laplace transform needs information about a function on a whole line, as the theorem of Wiener and Ikehara does. Section 11.5 treats sums whose Dirichlet series has a pole of higher order, like the one in @ex:taub-divisors.

In probability, @exr:taub-stieltjes connects the behavior of a Laplace transform near 0 with the size of a distribution function at infinity. The theorem on translates is also in N7, in the language of [[banach-algebra|Banach algebras]].

## Other books

[@korevaar2004, Chapters 1 to 3] treats the theorems of Tauber, of Hardy and Littlewood, and of Wiener with many variants. [@hardy1949, Chapter 7] has the theorems on power series, and Chapter 12 there is about Wiener's theorem. For the prime number theorem with error terms see [@montgomeryvaughan2007].

In Mathlib [@mathlib2026], the prime number theorem is there in several forms: `Chebyshev.tendsto_psi_div_atTop` for $\psi$, `Chebyshev.isEquivalent_theta_id` for the sum of $\ln p$, and `Nat.isEquivalent_primeCounting` for $\pi$. The bound of @lem:taub-chebyshev is `Chebyshev.psi_le_const_mul_self`, and `riemannZeta_ne_zero_of_one_le_re` says that $\zeta$ has no zero with $\operatorname{Re} s \ge 1$. The theorem `WienerIkehara.tendsto_sum_div` has the form for Dirichlet series, with a bound for the sums as an extra hypothesis. The lemma of Riemann and Lebesgue is `Real.zero_at_infty_fourier`. Mathlib has no theorem of Tauber, Karamata, Hardy and Littlewood, Wiener or Pitt. A proof of @thm:taub-tauber-first in Lean is in the solution of @exr:taub-lean.
