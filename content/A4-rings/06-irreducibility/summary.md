---
title: Summary
---

- A polynomial of degree 2 or 3 over a field is irreducible exactly when it has no root (@thm:irrt-degree-three). Over $\mathbb{Q}$ a primitive polynomial has its rational roots among the fractions $r/s$ with $r \mid a_0$ and $s \mid a_n$. From degree 4 on, no root does not mean irreducible: $x^4 + 4 = (x^2 + 2x + 2)(x^2 - 2x + 2)$.
- Reduction modulo a prime $p$ maps $\mathbb{Z}[x]$ onto $\mathbb{F}_p[x]$ (@def:irrt-reduction). If $f$ is primitive, $p$ does not divide its leading coefficient, and $\overline{f}$ is irreducible over $\mathbb{F}_p$, then $f$ is irreducible over $\mathbb{Q}$ (@thm:irrt-mod-p). The factor degrees modulo several primes restrict the degrees of a factor over $\mathbb{Z}$, and an empty intersection proves irreducibility (@prop:irrt-mod-p-degrees).
- Eisenstein's criterion: if $p$ divides every coefficient except the leading one, and $p^2$ does not divide the constant term, then a primitive $f$ is irreducible (@thm:irrt-eisenstein). The proof reduces modulo $p$, where $\overline{f} = \overline{a_n} x^n$. So $x^n - p$ is irreducible for every $n$, and a shift $x \mapsto x + a$ extends the test (@prop:irrt-shift). With the shift, $\Phi_p(x)$ is irreducible for every prime $p$ (@prop:irrt-cyclotomic-prime).
- Over $\mathbb{F}_p$ the polynomial $x^{p^n} - x$ is the product of the monic irreducible polynomials whose degree divides $n$, each once (@prop:irrt-frobenius-product). So $p^n = \sum_{d \mid n} d N_p(d)$, Gauss's formula (@thm:irrt-count). Irreducible polynomials of every degree exist, and about one monic polynomial of degree $n$ in $n$ is irreducible (@cor:irrt-exists).
- The polynomial $x^4 + 1$ is irreducible over $\mathbb{Q}$, and reducible modulo every prime (@prop:irrt-x4-plus-1). Modulo an odd prime one of $-1$, $2$ and $-2$ is a square (@lem:irrt-squares), and each case gives a factorization. So reduction modulo primes can never prove that $x^4 + 1$ is irreducible.
- To factor over $\mathbb{F}_p$, remove repeated factors with $\gcd(f, Df)$, split by degrees with $\gcd(f, x^{p^d} - x)$, and split equal degrees with Berlekamp's method. To factor over $\mathbb{Z}$, factor modulo a prime, lift the factors modulo $p^k$, and test products of the lifted factors. The bound of @prop:irrt-factor-bound tells how large $p^k$ must be.
- Modulo a prime $q$ that does not divide $n$, every irreducible factor of $\Phi_n(x)$ has degree equal to the order of $q$ modulo $n$ (@prop:irrt-cyclotomic-mod-q). In particular $\Phi_n$ has a root modulo $q$ exactly when $q \equiv 1 \pmod n$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\overline{f}$ | the reduction modulo $p$ of $f$ in $\mathbb{Z}[x]$ | @sec:irrt-mod-p |
| $\Phi_p(x)$ | the cyclotomic polynomial $x^{p-1} + \dots + x + 1$ of a prime $p$ | @sec:irrt-eisenstein |
| $N_p(n)$ | the number of monic irreducible polynomials of degree $n$ over $\mathbb{F}_p$ | @sec:irrt-finite-fields |
| $\Phi_n(x)$ | the cyclotomic polynomial of $n$, from T1 | @sec:irrt-cyclotomic |
