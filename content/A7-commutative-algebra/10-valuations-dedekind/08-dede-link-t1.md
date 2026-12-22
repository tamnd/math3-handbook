---
title: "Link: valuations in elementary number theory"
---

T1 Elementary Number Theory works with the exponent of a prime in an integer. A reader who knows T1 can read parts of it in the language of this chapter. The later chapters do not depend on this section.

## Exponents, lifting and sums of two squares {#sec:dede-link-t1-dictionary link=T1}

The number $v_p(n)$ of @def:cheb-valuation is the value of $n$ under the valuation of the DVR $\mathbb{Z}_{(p)}$. T1 defines it for nonzero integers, and $v_p(a/b) = v_p(a) - v_p(b)$ extends it to $\mathbb{Q}^\times$. The formula $n = \pm\prod_p p^{v_p(n)}$ is @thm:dede-factorization for $\mathbb{Z}$. The statement that $m \mid n$ exactly when $v_p(m) \le v_p(n)$ for all $p$ is the comparison after @eq:dede-exponents.

A root of a polynomial modulo $p$ can lift to roots modulo $p^2$ in several ways or in none. For a simple root, @thm:zn-hensel lifts it to every power of $p$ in exactly one way. The limit of the lifts lives in the ring $\mathbb{Z}_p$ of $p$-adic integers, which is again a DVR with uniformizer $p$. T1 is the home of this lifting.

By @thm:sqs-two-squares, an integer $n \ge 1$ is a sum of two squares exactly when every prime $q \equiv 3 \pmod 4$ divides it to an even power. The ring $\mathbb{Z}[i]$ is a principal ideal domain, so $n = a^2 + b^2$ for some integers exactly when $\mathbb{Z}[i]$ has an ideal of norm $n$. By @prop:intx-gaussian-fibres the primes of $\mathbb{Z}[i]$ have norm $2$, or $p$ for $p \equiv 1 \pmod 4$, or $q^2$ for $q \equiv 3 \pmod 4$. By @thm:dede-factorization and @lem:dede-norm the norms of ideals are the products of these numbers. In such a product the exponent of each $q$ is even, and every exponent of the other primes occurs. This is the theorem of T1.

For $\mathbb{Z}[\sqrt{-5}]$ the same argument counts norms of ideals, and not numbers $a^2 + 5b^2$. The ideal $P$ has norm $2$, but $2$ is not of this form. The class group is the obstruction.
