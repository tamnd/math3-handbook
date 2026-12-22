---
title: The universal enveloping algebra and the PBW theorem
---

In a Lie algebra $L$ there is a bracket $[x, y]$ but no product $xy$. On a module of $L$ the elements act by linear maps, and these can be multiplied. This chapter builds one associative algebra $U(L)$ that holds the products of all modules at once (@fig:pbw-opening).

::: figure fig:pbw-opening {fig=a9-pbw-opening width=0.95}
Two quotients of the tensor algebra $T(L)$. On the left the relation $xy = yx$ gives the symmetric algebra $S(L)$, the polynomials. On the right the relation $xy = yx + [x, y]$ gives the universal enveloping algebra $U(L)$. For $\mathfrak{sl}_2$ both have the same number of basis monomials in each degree.
:::

The theorem of Poincaré, Birkhoff and Witt says that $U(L)$ is as large as it can be. It has a basis of ordered monomials, like a polynomial algebra, although its product does not commute.

## Goals

After this chapter you can:

- define the universal enveloping algebra $U(L)$, prove its universal property, and turn modules over $L$ into left modules over $U(L)$ and back;
- filter an algebra, find its associated graded algebra, and compare $\operatorname{gr} U(L)$ with the symmetric algebra $S(L)$;
- prove the Poincaré-Birkhoff-Witt theorem over any field and in any dimension;
- bring an element of $U(\mathfrak{sl}_2)$ to the basis $f^a h^b e^c$, and prove that the center of $U(\mathfrak{sl}_2)$ is a polynomial ring in one variable;
- build the free Lie algebra on a set, and find the dimensions of its homogeneous parts by Witt's formula;
- present a Lie algebra by generators and relations;
- find new central elements of $U(\mathfrak{sl}_2)$ in characteristic $p$.

## Prerequisites

From Chapter 1 you need [[lie-subalgebra|subalgebras]], [[lie-ideal|ideals]] and [[quotient-lie-algebra|quotients]], [[lie-algebra-homomorphism|homomorphisms]], [[lie-module|modules]] and the map $\operatorname{ad} x$. From Chapter 2 you need the modules $V(m)$ of $\mathfrak{sl}_2$ and the operator $c$. From A6 you need [[left-module|left modules]] and the [[weyl-algebra|Weyl algebra]] (Chapter 1) and the tensor product of two algebras (Chapter 5). From Chapter 8 of A6 you need the [[tensor-algebra|tensor algebra]], the [[free-algebra|free algebra]] and the [[symmetric-algebra|symmetric algebra]]. Section 10.7 copies the [[group-presentation|presentations]] of groups in A3, Chapter 11.

## Conventions

In this chapter $k$ is any field, and a section says so when it needs more. A Lie algebra may have infinite dimension here, because the free Lie algebras of Section 10.6 do. An algebra is an associative algebra over $k$ with an identity $1$, and a homomorphism of algebras sends $1$ to $1$. We write $[a, b] = ab - ba$ in every associative algebra. By @prop:lalg-associative this makes the algebra a Lie algebra.
