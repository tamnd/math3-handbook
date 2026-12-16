---
title: Irreducibility tests for polynomials
---

Chapter 5 proved that $\mathbb{Z}[x]$ and $\mathbb{Q}[x]$ have unique factorization, and Gauss's lemma connects the two rings. But the proof does not tell us how to find the factors, or how to show that a given polynomial has none. Look at three polynomials of degree 4 and 5:
$$ x^4 + 4 , \qquad x^4 + 1 , \qquad x^5 - x - 1 . $$
None of them has a rational root. The first one still factors, as $x^4 + 4 = (x^2 + 2x + 2)(x^2 - 2x + 2)$. The other two are irreducible over $\mathbb{Q}$, but each one needs a different argument. This chapter collects the arguments into a set of tests (@fig:irrt-opening).

::: figure fig:irrt-opening {fig=a4-irrt-opening width=0.95}
A chart of the tests of this chapter for a primitive polynomial $f$ in $\mathbb{Z}[x]$. Left: the questions, from the top. Polynomials of degree 2 and 3 need only a search for roots. Next comes the reduction modulo small primes, then Eisenstein's criterion after a shift $x \mapsto x + a$, and last a complete search for factors. Right: the step at which each of three sample polynomials gets its answer.
:::

The first test is the oldest. A polynomial of degree 2 or 3 over a field factors exactly when it has a root, and the rational root test of Chapter 5 finds all rational roots. The second test reads the polynomial modulo a prime $p$. A factorization over $\mathbb{Z}$ gives a factorization modulo $p$, so a polynomial that is irreducible modulo $p$ is irreducible over $\mathbb{Z}$. The third test is Eisenstein's criterion. It asks only about the divisibility of the coefficients by one prime, and with it we prove that $x^n - 2$ and the cyclotomic polynomial $\Phi_p$ are irreducible for every $n$ and every prime $p$.

The second test leads to the polynomials over the finite field $\mathbb{F}_p$. There are only finitely many polynomials of each degree, so we can count the irreducible ones. Gauss found the count from the factorization of $x^{p^n} - x$. Then $x^4 + 1$ shows the limits of the second test: it is irreducible over $\mathbb{Q}$, but it factors modulo every prime. The chapter ends with the methods that computers use to factor polynomials, and with a link to the cyclotomic polynomials of T1. A Go package runs the tests.

## Goals

After this chapter you can:

- decide whether a polynomial of degree 2 or 3 is irreducible over $\mathbb{Q}$ or over $\mathbb{F}_p$, by a search for roots;
- reduce a polynomial with integer coefficients modulo a prime, and use the degrees of the factors modulo several primes to prove irreducibility over $\mathbb{Q}$;
- state and prove Eisenstein's criterion, and apply it after a shift $x \mapsto x + a$, for example to $\Phi_p$;
- prove that $x^{p^n} - x$ is the product of the monic irreducible polynomials over $\mathbb{F}_p$ of degree dividing $n$, and count these polynomials with Gauss's formula;
- show that $x^4 + 1$ is irreducible over $\mathbb{Q}$ and reducible modulo every prime;
- describe how polynomials are factored over $\mathbb{F}_p$ and over $\mathbb{Z}$ in practice.

## Prerequisites

From Chapter 5 you need the [[polynomial-ring|polynomial ring]] $R[x]$, the [[polynomial-content|content]] of a polynomial, [[primitive-polynomial|primitive polynomials]] and [[gauss-lemma|Gauss's lemma]], with its consequence that a primitive polynomial is irreducible over $\mathbb{Z}$ exactly when it is irreducible over $\mathbb{Q}$ (@prop:pring-irreducible-over-fraction-field). From Chapter 3 you need the [[characteristic|characteristic]] and the [[frobenius-map|Frobenius map]], and from Chapter 2 the [[quotient-ring|quotient]] $F[x]/(f)$ and the fact that it is a field when $f$ is irreducible. From A2, Chapter 5 you need [[irreducible-polynomial|irreducible polynomials]] and unique factorization in $F[x]$. From A3 you need Lagrange's theorem and the fact that the group of nonzero elements of a finite field is cyclic.
