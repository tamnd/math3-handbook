---
title: The theorems of Jackson and Bernstein
---

Take two continuous functions on $[-1, 1]$, for example $|x|$ and $|x|^3$. Both have good polynomials nearby, by Weierstrass's theorem. But the best polynomial of degree 32 has the error $0.0087$ for $|x|$ and $0.000018$ for $|x|^3$. If we double the degree, the first error is divided by about 2 and the second one by about 8. Both functions have one special point, at 0. What the polynomials feel is the number of derivatives there. @fig:jkbn-rates shows these errors and those of two other functions.

::: figure fig:jkbn-rates {fig=n23-jkbn-rates width=0.9}
The best errors $E_n(f)$ for ten even numbers $n$ from 2 to 32 on logarithmic scales. The two flat lines with the rate $n^{-1}$ belong to $|x|$ (upper) and $\sqrt{1 - x}$ (lower), and the steep line with the rate $n^{-3}$ belongs to $|x|^3$. The dashed curve belongs to $\frac{1}{1 + 25x^2}$. It begins above all lines and crosses the first two near $n = 17$ and $n = 20$.
:::

This chapter makes the connection exact. The smoother a function is, the faster its best errors fall (Jackson). Conversely, the rate of the errors tells how smooth the function is (Bernstein). For functions on a circle the two statements fit together without a gap. The converse direction needs an inequality of its own: a trigonometric polynomial of degree $n$ with values in $[-1, 1]$ has a slope of at most $n$.

At the ends of an interval the picture changes, and for holomorphic functions the errors fall like a geometric series. At the end we return to $|x|$. The errors are $\frac\beta n$ up to smaller terms, with a number $\beta = 0.28017$ for which we found no formula.

## Goals

After this chapter you can:

- say how fast the Bernstein polynomials converge, and why no smoothness helps them beyond $\frac1n$;
- measure smoothness with the first and the second modulus of continuity, and smooth a function with Steklov means;
- prove the bounds of Favard and Jackson and use them on a circle and on an interval;
- bound the derivative of a polynomial with the inequalities of Bernstein and Markov;
- find the smoothness of a function from the rate of its best errors;
- find the rate for a holomorphic function from its nearest singularity;
- show that some linear methods have a best rate, and that the best errors can fall as slowly as one likes;
- prove that $E_n(|x|)$ has the size $\frac1n$, and say what is known about Bernstein's constant.

## Prerequisites

From Chapter 12 you need the numbers $E_n(f)$, the existence of a best approximation (@prop:chba-existence) and the lower bound with alternate signs (@prop:chba-lower-bound). No proof of the text uses Chapters 1 to 11.

From N1 you need the Bernstein polynomials (@def:bernstein-polynomial) with their moments (@lem:fs-bernstein-moments), Taylor's formula with Peano's remainder (@thm:taylor-peano) and Rolle's theorem (@thm:rolle). From N3 you need the modulus of continuity (@def:mcont-modulus) and the polynomials $T_n$ (@def:sw-chebyshev-polynomial). From N6 you need absolutely continuous functions (@def:ldiff-absolutely-continuous). They are the integrals of their derivatives (@thm:ldiff-ftc). From N8 you need the Fejér kernel (@prop:fejr-fejer-formula), Parseval's formula (@thm:ltwo-parseval-fejer) and the convergence of the Fejér means. The part on holomorphic functions uses Laurent series (@thm:laur-laurent), the maximum principle (@cor:cif-maximum-boundary) and the identity theorem (@thm:cif-identity) from N5.

Functions have real values, except where we say something else, and $\lVert f \rVert$ is the maximum of $|f|$ on the domain. A function on the circle is a function on $\mathbb{R}$ of period $2\pi$. We write $E_n(f)$ for the distance from $f$ to $\mathcal{P}_n$ on $[-1, 1]$, and $E_n^*(f)$ for the distance to the trigonometric polynomials of degree at most $n$. The numbers $n$ are integers.
