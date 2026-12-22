---
title: Hilbert-Samuel functions and the dimension theorem
---

The cone $xz = y^2$ is a surface, and its dimension $2$ was defined by chains of prime ideals. There is another way to see the number $2$: count. Among the polynomials in $x, y, z$ of degree $n$, how many stay independent on the cone? The answer is $2n + 1$, a polynomial of degree $1$ in $n$ (@fig:hsam-opening). For the whole space the count is $\binom{n + 2}{2}$, of degree $2$. The dimension is one more than the degree of growth.

::: figure fig:hsam-opening {fig=a7-hsam-opening width=0.9}
Left, the real points of the cone $xz = y^2$. Right, the number $2n + 1$ of independent forms of degree $n$ on it, for $n \le 6$. The dots lie on a line, so the growth has degree $1$, one less than the dimension of the surface.
:::

This chapter turns the count into a theory. Hilbert's theorem says that such a count is a polynomial for all large degrees. For a Noetherian local ring $(A, \mathfrak{m}, k)$ the count is the length of $A/\mathfrak{m}^n$, and it is a polynomial too. Its degree $d(A)$ equals the length of the longest chain of primes, and it equals the least number of elements that cut out the closed point. This is the dimension theorem. The leading coefficient gives a finer number, the multiplicity, which is $1$ at a smooth point and $2$ at a node, a cusp or the vertex of the cone.

## Goals

After this chapter you can:

- decide whether an ideal is homogeneous, and compute the associated graded ring of the local ring of a hypersurface;
- compute Hilbert functions, Hilbert polynomials and Hilbert series of quotients of polynomial rings, by hand and by a program;
- state and prove Hilbert's theorem and its local form, the theorem on the Hilbert-Samuel function;
- prove that the chain dimension, the degree $d(A)$ and the least number $\delta(A)$ of generators agree;
- use the theorem for quotients by one element and for completions, and decide whether given elements form a system of parameters;
- compute the multiplicity of a local ring, and read it for plane curves as the order of the equation.

## Prerequisites

From A4 you need Noetherian modules and the Hilbert basis theorem, with [[monomial-ideal|monomial ideals]], monomial orders and standard monomials (Chapter 11). From A6 you need the [[module-length|length]] of a module and its additivity (Chapter 9), Nakayama's lemma (Chapter 8) and the Hilbert series of a polynomial ring (Chapter 3). From this book you need the [[krull-dimension|Krull dimension]] (Chapter 1), [[ring-localization|localization]] (Chapter 2), [[artinian-ring|Artinian rings]] (Chapter 3) and [[associated-prime|associated primes]] (Chapter 4). Chapter 7 gives the converse of the height theorem, and Chapter 8 gives the Artin-Rees lemma and the completion.
