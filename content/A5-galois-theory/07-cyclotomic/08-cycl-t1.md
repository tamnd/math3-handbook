---
title: Gauss sums and reciprocity in T1
---

## Gauss sums and reciprocity in T1 {#sec:cycl-link-t1 link=T1}

This section links the chapter to the number theory volume, and the rest of the book does not depend on it. T1, Chapter 4 proves the [[quadratic-reciprocity|law of quadratic reciprocity]] (@thm:rcp-reciprocity) with a [[gauss-sum|Gauss sum]] (@def:rcp-gauss-sum). Seen from this chapter, that proof is a computation in the field $\mathbb{Q}(\zeta_p)$.

For an odd prime $p$ the [[legendre-symbol|Legendre symbol]] $\left(\frac{a}{p}\right)$ of T1 is the homomorphism $\chi$ of @sec:cycl-quadratic. So the Gauss sum $g = \sum_a \left(\frac{a}{p}\right)\zeta_p^a$ is the number $\tau = \eta_0 - \eta_1$ of @prop:cycl-quadratic-subfield. T1 proves $g^2 = \left(\frac{-1}{p}\right)p$ (@thm:rcp-gauss-sum-square) with polynomials modulo $x^p - 1$. Here the same identity says that $\mathbb{Q}(\sqrt{p^*})$ is the quadratic subfield of $\mathbb{Q}(\zeta_p)$.

Reciprocity then compares two ways of applying an odd prime $q \neq p$ to $\tau$. The automorphism $\sigma_q$ of @thm:cycl-galois-group gives
$$ \sigma_q(\tau) = \sum_a \chi(a)\zeta^{qa} = \chi(q)\sum_a \chi(qa)\zeta^{qa} = \chi(q)\tau . $$
So $\sigma_q$ fixes $\sqrt{p^*}$ exactly when $q$ is a square modulo $p$. On the other side, raising to the power $q$ is the Frobenius map modulo $q$. T1 writes this as $G(x)^q \equiv G(x^q) \pmod q$ (@prop:rcp-frobenius-sum), which says $\tau^q \equiv \sigma_q(\tau)$ modulo $q$ in $\mathbb{Z}[\zeta]$. Also $\tau^q = \tau(p^*)^{(q-1)/2}$, and Euler's criterion (@thm:qres-euler-criterion) gives $(p^*)^{(q-1)/2} \equiv \left(\frac{p^*}{q}\right) \pmod q$. Comparing, and cancelling $\tau$, which is invertible modulo $q$ since $\tau^2 = p^*$ is prime to $q$,
$$ \left(\frac{q}{p}\right) = \left(\frac{p^*}{q}\right) , $$
which is quadratic reciprocity in one line. In the language of this chapter: the automorphism $\sigma_q$, the Frobenius element of $q$, fixes $\sqrt{p^*}$ exactly when $p^*$ is a square modulo $q$, that is when $x^2 - p^*$ splits modulo $q$.

T1 also defines the [[cyclotomic-polynomial|cyclotomic polynomial]] (@def:cheb-cyclotomic) and proves that there are infinitely many primes $\equiv 1 \pmod n$ (@thm:cheb-primes-one-mod-n). That proof is the one of @prop:cycl-primes-1-mod-n. In T1 the order of $a$ modulo $q$ is the [[multiplicative-order|multiplicative order]]. The proof of part 1 of @prop:cycl-primes-1-mod-n shows that $a$ has order $n$ modulo a prime factor $q \nmid n$ of $\Phi_n(a)$.
