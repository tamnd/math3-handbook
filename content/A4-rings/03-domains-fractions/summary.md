---
title: Summary
---

- An integral domain is a commutative ring with $1 \neq 0$ and no zero divisors (@def:idom-domain). In a domain we may cancel a nonzero factor (@prop:idom-cancellation), and a polynomial of degree $n$ has at most $n$ roots (@prop:idom-roots). $\mathbb{Z}/n$ is a domain exactly when $n$ is prime, and a finite domain is a field (@thm:idom-finite-domain-field).
- The quadratic integer ring $\mathbb{Z}[\sqrt d]$ has the norm $N(a + b\sqrt d) = a^2 - db^2$, and $N(xy) = N(x)N(y)$ (@prop:idom-norm-multiplicative). An element is a unit exactly when its norm is $\pm 1$. For $d < 0$ there are at most four units. The units of $\mathbb{Z}[\sqrt 2]$ are the numbers $\pm(1 + \sqrt 2)^n$ (@prop:idom-sqrt2-units).
- The norm limits the factors of an element to finitely many candidates for $d < 0$ (@alg:idom-factor-norm). In $\mathbb{Z}[\sqrt{-5}]$, $6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5})$ has two different factorizations.
- The characteristic of a domain is $0$ or a prime $p$ (@thm:idom-characteristic). A finite domain has $p^k$ elements (@cor:idom-finite-domain-size).
- In a commutative ring of prime characteristic $p$, $(a + b)^p = a^p + b^p$. So the Frobenius map $\operatorname{Fr}(a) = a^p$ is a ring homomorphism, one to one on a domain and onto on a finite field (@prop:idom-frobenius-hom). On $\mathbb{F}_p$ it is the identity, which is Fermat's little theorem (@cor:idom-fermat).
- For a domain $R$, the pairs $(a, b)$ with $b \neq 0$ and the relation $ad = bc$ give the field of fractions $\operatorname{Frac} R$ (@thm:idom-fraction-field). It gives $\mathbb{Q}$ from $\mathbb{Z}$, $F(x)$ from $F[x]$ and $\mathbb{Q}(i)$ from $\mathbb{Z}[i]$. The construction fails for rings with zero divisors.
- Every one to one homomorphism from a domain $R$ to a field $K$ extends in exactly one way to $\operatorname{Frac} R$ (@thm:idom-universal). So $\operatorname{Frac} R$ is the smallest field that contains $R$ (@cor:idom-smallest-field).
- For a multiplicative set $S$ with $0 \notin S$, the ring of fractions $S^{-1}R$ inverts only the elements of $S$ (@def:idom-ring-of-fractions). Examples are $\mathbb{Z}[\tfrac12]$ and $\mathbb{Z}_{(p)}$. The ring $\mathbb{Z}_{(p)}$ has exactly one maximal ideal, $p\mathbb{Z}_{(p)}$ (@prop:idom-local).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{Z}[\sqrt d]$ | the ring of the numbers $a + b \sqrt{d}$ with integers $a$ and $b$ | @sec:idom-quadratic |
| $N(x)$ | the norm $a^2 - d b^2$ of $a + b\sqrt{d}$ | @sec:idom-quadratic |
| $\operatorname{char} R$ | the characteristic of a ring $R$ | @sec:idom-characteristic |
| $\operatorname{Fr}$ | the Frobenius map $a \mapsto a^p$ of a ring of characteristic $p$ | @sec:idom-frobenius |
| $\operatorname{Frac} R$ | the field of fractions of an integral domain $R$ | @sec:idom-fractions |
| $S^{-1}R$ | the ring of fractions of $R$ with denominators in $S$ | @sec:idom-localization |
| $\mathbb{Z}_{(p)}$ | the ring of the fractions $a/b$ with $b$ prime to $p$ | @sec:idom-localization |
