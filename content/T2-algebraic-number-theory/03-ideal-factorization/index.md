---
title: Factorization of ideals in rings of integers
---

Chapter 1 left a solution without an explanation. The equation $y^2 + 26 = x^3$ has the solution $1 + 26 = 27$, and the proof by unique factorization in $\mathbb{Z}[\sqrt{-26}]$ does not find it. There $27$ is $3 \cdot 3 \cdot 3$ and also $(1 + \sqrt{-26})(1 - \sqrt{-26})$, and none of these numbers factors further. But the two products agree behind the numbers. Six ideals multiply to $27$, and the two factorizations are two ways to group them (@fig:idfn-opening).

::: figure fig:idfn-opening {fig=t2-idfn-opening width=0.8}
The number $27$ in $\mathbb{Z}[\sqrt{-26}]$, with $\beta = 1 + \sqrt{-26}$ and $\beta' = 1 - \sqrt{-26}$. The ideal $(27)$ has six prime factors, $\mathfrak{q} = (3, \beta)$ and $\mathfrak{q}' = (3, \beta')$, three times each. The columns are pairs $\mathfrak{q}\mathfrak{q}' = (3)$ and give $27 = 3 \cdot 3 \cdot 3$. The rows are $\mathfrak{q}^3 = (\beta)$ and $\mathfrak{q}'^3 = (\beta')$, and give $27 = \beta\beta'$.
:::

This chapter works with the ideals of the ring $\mathcal{O}_K$ for any number field $K$. A7 proves that each nonzero ideal is a product of prime ideals in one way. We add a size, the norm of an ideal, and a way to compute with ideals as integer matrices. Then we ask how much of this comes back to numbers. The class group gives the answer, and it shows which step of the old proof was false.

## Goals

After this chapter you can:

- factor ideals of $\mathcal{O}_K$, and read divisibility, sums and intersections from the exponents;
- compute the norm of an ideal from a basis, from a generator or from a factorization;
- multiply, add and compare ideals as integer matrices in Hermite normal form;
- decide whether an ideal of an imaginary quadratic field is principal, and find its class;
- say which facts on factorization of numbers survive when the class group has order $2$, and which fail;
- solve equations such as $y^2 + 5 = x^3$ with ideals, and name the point where the method stops.

## Prerequisites

You need the [[ring-of-integers|ring of integers]] with an [[integral-basis|integral basis]] (Chapter 1), and the discriminant $d_K$ (Chapter 2). The norm of a number comes from A5, and the index of a subgroup of $\mathbb{Z}^n$ as a determinant from A3 (@prop:fab-index-det). From A7, Chapter 10, you need [[dedekind-domain|Dedekind domains]], [[fractional-ideal|fractional ideals]] and the [[ideal-class-group]]. From A4 you need [[quotient-ring|quotient rings]] (Chapter 2) and [[stacked-bases|stacked bases]] (Chapter 9), and from A6 the [[hermite-normal-form|Hermite normal form]] (Chapter 4).
