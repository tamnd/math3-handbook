---
title: Summary
---

- The $n$-th roots of unity in a field form a cyclic group. There are $n$ of them in a splitting field of $x^n - 1$ when the characteristic does not divide $n$ (@prop:cycl-roots-cyclic). The cyclotomic field $\mathbb{Q}(\zeta_n)$ is the splitting field of $x^n - 1$ over $\mathbb{Q}$ (@sec:cycl-roots).
- The cyclotomic polynomial $\Phi_n$ is the product of $x - \zeta$ over the primitive $n$-th roots $\zeta$ (@def:cycl-cyclotomic-polynomial). It satisfies $x^n - 1 = \prod_{d \mid n}\Phi_d$ (@prop:cycl-product), and it is monic with integer coefficients (@thm:cycl-integer-coeffs).
- The coefficients of $\Phi_n$ are $0$ and $\pm 1$ for $n < 105$, but $\Phi_{105}$ has $-2$ at $x^7$ and $x^{41}$ (@prop:cycl-phi105).
- $\Phi_n$ is irreducible over $\mathbb{Q}$, so $[\mathbb{Q}(\zeta_n) : \mathbb{Q}] = \varphi(n)$ (@thm:cycl-irreducible). The proof reduces modulo each prime $p \nmid n$ and uses the Frobenius map to show that $\zeta^p$ is a conjugate of $\zeta$.
- $\operatorname{Gal}(\mathbb{Q}(\zeta_n)/\mathbb{Q}) \cong (\mathbb{Z}/n\mathbb{Z})^\times$, with $\sigma_a(\zeta) = \zeta^a$ (@thm:cycl-galois-group). The compositum of $\mathbb{Q}(\zeta_m)$ and $\mathbb{Q}(\zeta_n)$ is $\mathbb{Q}(\zeta_{\operatorname{lcm}(m,n)})$, and their intersection is $\mathbb{Q}(\zeta_{\gcd(m,n)})$ (@prop:cycl-compositum).
- A Gauss period is a sum of $\zeta_p^a$ over a coset of a subgroup $H$ of $(\mathbb{Z}/p\mathbb{Z})^\times$ (@def:cycl-gauss-period). It generates the fixed field of $H$, and its conjugates are the other periods (@prop:cycl-periods-fixed).
- For $p = 17$ the periods of lengths 8, 4 and 2 are found by four quadratic equations (@prop:cycl-periods-17), which give Gauss's formula for $16\cos(2\pi/17)$ (@ex:cycl-gauss-formula). The regular $n$-gon is constructible exactly when $\varphi(n)$ is a power of 2 (@thm:cycl-gauss-wantzel).
- For an odd prime $p$, the period of the squares minus the period of the non-squares squares to $p^* = (-1)^{(p-1)/2}p$, so the quadratic subfield of $\mathbb{Q}(\zeta_p)$ is $\mathbb{Q}(\sqrt{p^*})$ (@prop:cycl-quadratic-subfield). Every quadratic field lies in a cyclotomic field (@cor:cycl-quadratic-cyclotomic).
- An abelian extension is a Galois extension with abelian group (@def:cycl-abelian-extension). Every subfield of a cyclotomic field is abelian over $\mathbb{Q}$, and the Kronecker-Weber theorem, stated without proof, gives the converse (@thm:cycl-kronecker-weber).
- Modulo a prime $q \nmid n$, $\Phi_n$ is a product of $\varphi(n)/e$ distinct irreducibles of degree $e$, the order of $q$ modulo $n$ (@thm:cycl-mod-q). A prime $q \nmid n$ that divides $\Phi_n(a)$ is $\equiv 1 \pmod n$, and there are infinitely many such primes (@prop:cycl-primes-1-mod-n).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Phi_n(x)$ | the $n$-th cyclotomic polynomial, the product of $x - \zeta$ over the primitive $n$-th roots of unity $\zeta$ | @sec:cycl-polynomials |
| $\varphi(n)$ | Euler's phi function: the number of $k$ with $1 \le k \le n$ coprime to $n$ | @sec:cycl-roots |
| $(\mathbb{Z}/n\mathbb{Z})^{\times}$ | the units modulo $n$, the classes that have an inverse | @sec:cycl-galois |
