---
title: Summary
---

- The places of $\mathbb{F}_q(t)$ are the monic irreducible polynomials and $\infty$. For odd $q$ a place splits, stays inert or ramifies in a quadratic extension by one rule, and there is no special prime $2$ (@prop:lpos-quadratic).
- The field $\mathbb{F}_q((t))$ has exactly one inseparable extension of degree $p$ in a given algebraic closure (@prop:lpos-inseparable).
- Each cyclic extension of $\mathbb{F}_q((t))$ of degree $p$ comes from an equation $y^p - y = a$ with a reduced $a$. The pole of the reduced element gives the break $m$, and the exponent of the different is $(p - 1)(m + 1)$ (@thm:lpos-artin-schreier). Each $m \geq 1$ with $p \nmid m$ is a break, so there are infinitely many such extensions (@cor:lpos-infinitely-many).
- For odd $q$ and different monic irreducible $P$ and $Q$ the product of the two symbols is $(-1)^{\frac{q - 1}2\deg P\deg Q}$ (@thm:lpos-reciprocity). The proof writes the symbol as a power of a resultant.
- The zeta function of $\mathbb{F}_q[t]$ is $\frac1{1 - qu}$ with $u = q^{-s}$. The L-function of $F(\sqrt g)$ is a polynomial of degree at most $\deg g - 1$ (@prop:lpos-zeta).
- The zeros of the polynomial $C_P(x)$ of Carlitz generate a Galois extension of $\mathbb{F}_q(t)$ with the group $(A/P)^\times$. Among the monic irreducible polynomials only $P$ ramifies in it (@thm:lpos-carlitz).
- If the sum of the degrees is smaller than the number of variables, then the number of common zeros over $\mathbb{F}_q$ is divisible by $p$ (@thm:lpos-chevalley-warning). So $\mathbb{F}_q$ is a $C_1$ field.
- Each form of degree $d$ in more than $d^2$ variables over $\mathbb{F}_q((t))$ has a nontrivial zero (@thm:lpos-lang). For $\mathbb{Q}_2$ this is false: Terjanian's form of degree $4$ has $18$ variables and only the trivial zero (@thm:lpos-terjanian).

## Symbols

In this chapter $A = \mathbb{F}_q[t]$ and $F = \mathbb{F}_q(t)$.

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lvert a \rvert$ | the number $q^{\deg a}$ for a polynomial $a \neq 0$ | chapter page |
| $\wp(y)$ | the map $y \mapsto y^p - y$ | @sec:lpos-artin-schreier |
| $c_0$ | a fixed element of $\mathbb{F}_q$ with the trace $1$ | @sec:lpos-artin-schreier |
| $\left(\frac ab\right)$ | the quadratic symbol for polynomials | @sec:lpos-reciprocity |
| $\chi(c)$ | $1$ if $c \in \mathbb{F}_q^\times$ is a square, and $-1$ if not | @sec:lpos-reciprocity |
| $\operatorname{Res}(P, Q)$ | the resultant | @sec:lpos-reciprocity |
| $Z(u)$ | the zeta function of $\mathbb{F}_q[t]$ as a series in $u$ | @sec:lpos-zeta |
| $L(u, g)$ | the L-function of the extension by $\sqrt g$ | @sec:lpos-zeta |
| $C_a(x)$ | the polynomial of Carlitz for $a \in A$ | @sec:lpos-carlitz |
| $\Lambda_P$ | the set of the zeros of $C_P(x)$ | @sec:lpos-carlitz |

## The two columns

| Question | The field $\mathbb{Q}$ or $\mathbb{Q}_p$ | The field $\mathbb{F}_q(t)$ or $\mathbb{F}_q((t))$ |
| --- | --- | --- |
| extensions of degree $p$ of the local field | finitely many | infinitely many, and one is inseparable |
| breaks for degree $p$ | at most $\frac{p\,e_K}{p - 1}$ | all $m \geq 1$ with $p \nmid m$ |
| extensions unramified at all primes | none of degree $n > 1$ | one by constants for each $n$ |
| Riemann hypothesis | no refereed proof (December 2026) | proved by Weil |
| the group $(R/P)^\times$ as a Galois group | roots of unity | zeros of $C_P(x)$ |
| forms of degree $4$ in $17$ variables | may have only the trivial zero for $p = 2$ | always have a nontrivial zero |
