---
title: Notes
---

## History

The last entry of Gauss's mathematical diary, dated 9 July 1814, counts the solutions of $x^2 + y^2 + x^2y^2 \equiv 1$ modulo a prime $p \equiv 1 \pmod 4$. With four points at infinity added, his count is $(A - 1)^2 + B^2 = p + 1 - 2A$, with $A$ and $B$ as in @sec:ecff-supersingular. This is also the count of $y^2 = x^3 - x$.

Emil Artin's thesis of 1924 studied the quadratic extensions of the field of rational functions over $\mathbb{F}_p$, the function fields of the curves $y^2 = f(x)$ [@artin1924]. He defined their zeta functions, and checked in many examples that the zeros lie on the line $\operatorname{Re} s = \tfrac12$. Helmut Hasse proved this for elliptic curves in 1933, and published the proof in three papers [@hasse1936]. His proof uses the ring of endomorphisms, as @sec:ecff-hasse does.

Max Deuring classified the endomorphism rings of elliptic curves over all fields [@deuring1941]. He found the supersingular curves, whose endomorphisms can form a noncommutative ring, and proved @thm:ecff-deuring. André Weil proved the Riemann hypothesis for every curve over a finite field in 1948, and stated his conjectures for varieties of every dimension in 1949 [@weil1949].

## Where it goes

Chapter 7 uses the groups $E(\mathbb{F}_p)$ for cryptography and for Lenstra's factoring method, where Hasse's bound controls the group orders. Chapter 9 proves the facts of @prop:ecff-degree, given cited results on the dual and on differentials. Chapter 10 explains Gauss's formula $a_p = 2A$ by complex multiplication. In Chapter 12 the numbers $a_p$ for all primes $p$ build the $L$-function of a curve over $\mathbb{Q}$.

## Other books

[@silverman2009, Chapter V] proves Hasse's bound (Theorem V.1.1), and the rationality of the zeta function and the Riemann hypothesis for elliptic curves (Section V.2). It also gives several descriptions of supersingular curves (Theorem V.3.1). [@silvermantate2015, Chapter 4] counts points over finite fields at the level of this chapter, with the reduction of curves over $\mathbb{Q}$.

In Mathlib [@mathlib2026], `WeierstrassCurve.baseChange` moves a curve from $\mathbb{F}_q$ to an extension such as $\mathbb{F}_{q^n}$. For a curve over a local field with good reduction, `WeierstrassCurve.localPolynomial` is the polynomial $1 - aT + qT^2$ of @eq:ecff-zeta-rational for the reduced curve, and `WeierstrassCurve.localEulerFactor` is the Euler factor built from it.

## Links

A5, Chapter 5 builds the finite fields and the Frobenius automorphism (@def:ffld-frobenius). A5, Chapter 12 identifies the Galois group of $\overline{\mathbb{F}}_p$ over $\mathbb{F}_p$ with the profinite integers, and the $k$th power of the Frobenius automorphism with the integer $k$ (@thm:igal-galois-fp). T1, Chapter 2 gives baby steps and giant steps (@alg:ord-bsgs), and T1, Chapter 3 gives the Legendre symbol and Euler's criterion (@thm:qres-euler-criterion). N5, Chapter 12 states the Riemann hypothesis for the Riemann zeta function, of which @sec:ecff-zeta proves the analogue for $E$.
