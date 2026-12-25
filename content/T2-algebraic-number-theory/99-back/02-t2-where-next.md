---
title: Where to go next
---

You can now find the integers of a number field, its discriminant and the primes over a prime number. You can solve equations with ideals, compute a class group with proof, and find fundamental units. You have proved the finiteness of the class group, Dirichlet's unit theorem and the analytic class number formula. You can pass between ideals and quadratic forms, prove the first case of Fermat's Last Theorem for regular primes, and compute with $p$-adic numbers. These skills open several roads, and most of the books below need other books as well.

## T5 Local Fields

Chapter 11 built the field $\mathbb{Q}_p$ and proved that a prime of $K$ gives a completion of degree $ef$ over it. T5 studies these completions and their extensions for their own sake. It splits an extension into an unramified part and a totally ramified part, and it refines the inertia group of Section 4.7 into a chain of ramification groups. The different of Section 4.6 comes back one prime at a time. Its milestone is the Hasse-Minkowski theorem for quadratic forms in any number of variables, of which Section 11.6 proved the case of three. It needs G1 Topology as well.

## T6 Class Field Theory

In Section 8.7 a congruence modulo 20 decided which primes have the form $x^2 + 5y^2$, and in Section 8.8 no congruence modulo 56 could do it for $x^2 + 14y^2$. T6 explains the difference. For an extension with an abelian Galois group, the splitting of a prime depends on its class in a group that is built from the lower field. The Frobenius elements of Section 4.8 give the map between the two groups. The milestone of T6 is Artin's reciprocity law, and quadratic reciprocity is a special case of it. T6 also proves Chebotarev's density theorem, and it builds the Hilbert class field, the largest unramified abelian extension. It needs T5 and A10 Homological Algebra.

## T3 Analytic Number Theory

Chapter 10 used $\zeta_K(s)$ and the functions $L(s, \chi)$ close to the point $s = 1$. T3 studies the Riemann zeta function and the functions $L(s, \chi)$ in the whole plane, where the places of their zeros control the primes. It proves the prime number theorem and its form for primes in progressions, with estimates of the error. Its milestone is the Bombieri-Vinogradov theorem. It needs only T1 and N5, so you can read it at the same time as this book.

## T4 Elliptic Curves

The reduced forms of Section 8.4 also give the elliptic curves with complex multiplication, one curve for each form. T4 studies the rational points of a cubic curve. Its proof of Mordell's theorem uses finiteness statements of the kind that Sections 6.6 and 7.7 prove for every number field. It closes with the conjecture of Birch and Swinnerton-Dyer, which has the same shape as the class number formula. T4 needs T1, A5 and N5, and you can read it before or after this book.

## T8 Diophantine Approximation

An irrational algebraic number cannot be too close to many fractions. T8 turns this idea into theorems on equations. Its milestone is Roth's theorem on the approximation of algebraic numbers. It uses the absolute values of Section 11.2 and the places of Section 11.7 together. Its Chapter 10 treats the equation $x + y = 1$ in S-units, which Section 7.7 solved for two small sets of primes, and Thue equations such as $s^3 - 9st^2 - 2t^3 = 1$ of Section 3.8. T8 needs this book and N6 Measure.

## C9 Cryptography

In Chapter 5 a lattice had small dimension, and a short vector was easy to find. In dimension 500 no fast method is known that finds a vector close to the shortest one, and C9 builds ciphers on this. It treats the dual lattice, the LLL algorithm and the learning with errors problem, whose fastest versions use ideals in the rings $\mathbb{Z}[\zeta_n]$ of Chapter 9. C9 needs T4 and P1 Probability, which are outside the closure of this book.

## Other books

Five books cover much of the ground of this one, each with its own order and taste.

- D. A. Marcus, *Number Fields*, is the closest to this book. It starts from Fermat's Last Theorem, and its many exercises lead you through whole theories in small steps.
- I. Stewart and D. Tall, *Algebraic Number Theory and Fermat's Last Theorem*, asks for less algebra. It proves Kummer's theorem, and then tells the story of the proof of Wiles.
- J. Neukirch, *Algebraic Number Theory*, treats all of this theory again from a higher point, with valuations, and goes on to class field theory and L-functions.
- D. A. Cox, *Primes of the Form* $x^2 + ny^2$, continues Chapter 8 with more genus theory, and then with class field theory and complex multiplication.
- L. C. Washington, *Introduction to Cyclotomic Fields*, continues Chapter 9 with Kummer's criterion, $p$-adic L-functions and the class groups of cyclotomic fields.

Reread your own notes with one question in mind. For each theorem, which fact of $\mathbb{Z}$ does it extend, and what replaces the fact when it fails? Numbers are no longer products of primes in one way, but ideals are. The units are no longer only $1$ and $-1$, but their logarithms form a lattice.
