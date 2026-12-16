---
title: Summary
---

- The polynomial ring $R[x]$ over a commutative ring $R$ is the ring of the finite sequences of coefficients, with the product by convolution (@def:pring-polynomial-ring). Over a domain, $\deg fg = \deg f + \deg g$, $R[x]$ is a domain, and its units are the units of $R$ (@prop:pring-degree, @prop:pring-units). A homomorphism out of $R[x]$ is fixed by its values on $R$ and on $x$ (@prop:pring-universal).
- Division with remainder works over every commutative ring when the divisor is monic (@thm:pring-division). The remainder of $f$ on division by $x - a$ is $f(a)$. Over a domain a nonzero polynomial of degree $n$ has at most $n$ roots (@thm:pring-roots), but $x^2 - 1$ has four roots in $\mathbb{Z}/8$. Over $\mathbb{F}_p$, $x^p - x$ is the product of all $x - a$.
- $R[x, y] = R[x][y]$, and $R[x_1, \dots, x_n]$ is built the same way. In $F[x, y]$ the ideal $(x, y)$ is not principal, and in $\mathbb{Z}[x]$ the ideal $(2, x)$ is not principal.
- Over a UFD $R$ with fraction field $K$, the content of $f$ is a gcd of its coefficients, and $f$ is primitive when its content is a unit (@def:pring-content, @def:pring-primitive). Every nonzero $f$ in $R[x]$ is its content times a primitive polynomial, and every nonzero $h$ in $K[x]$ is an element of $K$ times a primitive polynomial, uniquely up to units of $R$.
- Gauss's lemma: a product of primitive polynomials is primitive (@thm:pring-gauss-lemma). The proof reduces modulo a prime $p$, where $(R/(p))[x]$ is a domain. So $\operatorname{cont}(fg) \sim \operatorname{cont}(f) \operatorname{cont}(g)$, and a primitive polynomial is irreducible over $R$ exactly when it is irreducible over $K$ (@prop:pring-irreducible-over-fraction-field).
- If $R$ is a UFD, then so is $R[x]$ (@thm:pring-ufd). Its irreducible elements are the irreducible constants of $R$ and the primitive polynomials irreducible over $K$. So $\mathbb{Z}[x]$, $\mathbb{Z}[x_1, \dots, x_n]$ and $F[x_1, \dots, x_n]$ are UFDs, and $\mathbb{Z}[x]$ and $F[x, y]$ are UFDs that are not PIDs (@cor:pring-z-ufd).
- A root $a/b$ in lowest terms of $f \in R[x]$ has $a \mid a_0$ and $b \mid a_n$, and the roots in $K$ of a monic $f$ lie in $R$ (@cor:pring-rational-roots). Over $\mathbb{Z}$ this gives a finite search for all rational roots (@alg:pring-rational-roots).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $R[x]$ | the polynomials in $x$ with coefficients in a commutative ring $R$ | @sec:pring-polynomials |
| $\deg(f)$ | the degree of a nonzero polynomial $f$ | @sec:pring-polynomials |
| $\overline{f}$ | the reduction of $f$ modulo a prime, coefficient by coefficient | @sec:pring-polynomials |
| $R[x, y]$, $R[x_1, \dots, x_n]$ | the polynomials in several variables with coefficients in $R$ | @sec:pring-several |
| $\operatorname{cont}(f)$ | the content of $f$, a gcd of its coefficients | @sec:pring-content |
