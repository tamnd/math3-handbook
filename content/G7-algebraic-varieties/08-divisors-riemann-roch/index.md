---
title: Divisors and the Riemann-Roch theorem on curves
---

How many functions live on a curve? On the projective line you can choose the zeros and the poles as you like. The only condition is that there are as many zeros as poles, when each is counted with its order (@fig:cdiv-opening). On a smooth cubic curve the same condition is necessary, but it is not enough. No function on such a cubic has one simple pole and no other pole. So which zeros and poles can a function on a given curve have?

::: figure fig:cdiv-opening {fig=g7-cdiv-opening width=0.95}
The function $f = t^2(t - 2)/(t - 1)$ on the projective line. It has a double zero at $0$, a simple zero at $2$, a simple pole at $1$ and a double pole at $\infty$. The orders $2$, $1$, $-1$ and $-2$ have the sum $0$.
:::

This chapter answers the question for all smooth projective curves over an algebraically closed field, in every characteristic. We write the wish for zeros and poles as a divisor $D$, a finite sum of points with integer coefficients. The functions whose poles are not worse than $D$ allows form a vector space $L(D)$ of finite dimension $l(D)$. The Riemann-Roch theorem computes this dimension:
$$ l(D) - l(K - D) = \deg D + 1 - g . $$
The number $g$ is the genus of the curve, and $K$ is a divisor that belongs to the curve, up to the divisor of a function. The line has genus $0$ and a smooth cubic has genus $1$.

The proof uses the field of functions of the curve and linear algebra. No integral and no surface with handles occurs. The space $L(K - D)$ appears as the dual of a second space, the space that measures how many prescriptions of poles no function satisfies. After the proof the theorem works for us. It embeds curves in projective spaces, it describes all curves of genus $0$ and $1$, and it gives the genus of a plane curve and of a covering. The last section compares this proof with the proof by analysis over $\mathbb{C}$.

## Goals

After this chapter you can:

- find the order of a function at a point of a smooth curve, and its divisor;
- find the degree of a morphism of curves and count the points of its fibres with multiplicity;
- compute the dimension of $L(D)$ on the line, on a cubic and on the curves $y^2 = h(x)$, by hand and with a program;
- prove the Riemann-Roch theorem with repartitions, and say what each of its four terms counts;
- use the theorem to embed a curve, and to find an equation for a curve of small genus;
- find the genus of a curve from differentials, from its degree in the plane or from a covering.

## Prerequisites

From this book you need the following chapters.

- Chapter 3: morphisms and rational maps, the closed image of a projective variety, the function field.
- Chapter 4: finite morphisms, and the dimension of a set cut out by one equation.
- Chapter 5: smooth points, and the power series of a function at a smooth point.
- Chapter 7: the theorems of Bézout and of Max Noether on plane curves, with the intersection numbers. Section 8.8 needs them.

From A2 you need [[quotient-space|quotient spaces]] and [[dual-space|dual spaces]]. From A5 you need the [[transcendence-degree|transcendence degree]], [[separable-extension|separable extensions]] and the [[field-trace|trace]] of a field extension. The [[nakayama-lemma|lemma of Nakayama]] is in A6. From A7 you need [[local-ring|local rings]], the [[integral-closure|integral closure]] (Chapter 5), and [[discrete-valuation-ring|discrete valuation rings]] with [[dedekind-domain|Dedekind domains]] (Chapter 10). Section 8.10 compares the results with G6. You can read all other sections without it.
