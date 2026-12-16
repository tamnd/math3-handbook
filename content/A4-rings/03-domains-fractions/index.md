---
title: Integral domains and fields of fractions
---

In the integers, $6 = 2 \cdot 3$, and this is the only way to write $6$ as a product of two integers that are not $\pm 1$, up to order and signs. Now add a square root of $-5$ to the integers. The ring $\mathbb{Z}[\sqrt{-5}]$ of the numbers $a + b\sqrt{-5}$ with integers $a$ and $b$ has a second product:
$$ 6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5}) . $$
Draw $a + b\sqrt{-5}$ as the point $(a, b\sqrt 5)$ of the plane, as in @fig:idom-opening. The squared distance from $0$ is $a^2 + 5b^2$, and it multiplies: the four factors lie on the circles of squared radius $4$, $9$, $6$ and $6$, and $4 \cdot 9 = 6 \cdot 6 = 36$. No point lies on the circles of squared radius $2$ or $3$. So none of the four factors splits further, and $6$ has two different factorizations.

::: figure fig:idom-opening {fig=a4-idom-opening width=0.8}
The numbers $a + b\sqrt{-5}$ as the points $(a, b\sqrt 5)$, with the circles about $0$ of squared radius $N = 1, 4, 5, 6, 9$. The marked points $2$, $3$, $1 + \sqrt{-5}$ and $1 - \sqrt{-5}$ lie on the circles $N = 4$, $9$, $6$ and $6$. No point lies at squared distance $2$, $3$, $7$ or $8$.
:::

The ring $\mathbb{Z}[\sqrt{-5}]$ has no zero divisors, like $\mathbb{Z}$. Rings of this kind are the integral domains, and they are the subject of this chapter. They are the rings where cancellation works, where factorization makes sense, and which sit inside a field. The squared distance above is the norm of a quadratic integer ring, the main tool for factorization in these rings.

The chapter defines the domains and gives the first examples, among them the quadratic integer rings $\mathbb{Z}[\sqrt d]$. It then studies the characteristic of a domain, which is $0$ or a prime, and the Frobenius map $x \mapsto x^p$ in characteristic $p$. The second half builds the field of fractions of a domain, as the rationals are built from the integers. A universal property makes this field the smallest field that contains the domain. The last section inverts only some of the elements, and gives the rings of fractions such as $\mathbb{Z}_{(p)}$.

## Goals

After this chapter you can:

- decide whether a ring is an integral domain, and use cancellation in a domain;
- prove that $\mathbb{Z}/n$ is a domain exactly when $n$ is prime, and that a finite domain is a field;
- compute in $\mathbb{Z}[\sqrt d]$ with the norm, find its units, and list the factorizations of an element of $\mathbb{Z}[\sqrt d]$ for $d < 0$;
- find the characteristic of a ring, and prove that the characteristic of a domain is $0$ or a prime;
- use the rule $(a + b)^p = a^p + b^p$ in characteristic $p$, and use the Frobenius map of a finite field;
- build the field of fractions of a domain, and compute in $\mathbb{Q}(i)$ and in $F(x)$;
- extend an injective homomorphism from a domain to a field by the universal property;
- form the ring of fractions $S^{-1}R$ for a multiplicative set $S$, and find the units and the ideals of $\mathbb{Z}_{(p)}$.

## Prerequisites

From Chapter 1 you need [[commutative-ring|commutative rings]], [[zero-divisor|zero divisors]] and [[ring-unit|units]], [[subring|subrings]], [[ring-homomorphism|ring homomorphisms]] and [[ideal|ideals]]. From Chapter 2 you need [[quotient-ring|quotient rings]], [[prime-ideal|prime ideals]] and [[maximal-ideal|maximal ideals]], and the field $\mathbb{F}_9$ built with an [[adjoined-root|adjoined root]]. From A2, Chapter 1 you need the [[characteristic]] and the [[prime-field|prime field]] of a field. From the companion volume on proofs you need [[equivalence-relation|equivalence relations]] and [[equivalence-class|equivalence classes]] (Chapter 6), [[binomial-coefficient|binomial coefficients]] (Chapter 7), [[fermat-little-theorem|Fermat's little theorem]] (Chapter 9), and the rationals as classes of pairs of integers (Chapter 11).
