---
title: Finite fields for coding
---

A program that reads a QR code multiplies bytes, and each product is again a byte. It adds bytes with one XOR. How does it multiply them, and how can it divide? For the 16 blocks of four bits, a circle shows the answer (@fig:ffc-opening).

::: figure fig:ffc-opening {fig=d5-ffc-opening width=0.8}
The 15 nonzero elements of $\mathbb{F}_{16}$ of @ex:ffld-f16, as the powers of a generator $\alpha$. The product with $\alpha^k$ turns the circle by $k$ steps. The arcs show $\alpha^2 \cdot \alpha^4 = \alpha^6$ and $\alpha^{10} \cdot \alpha^9 = \alpha^{19} = \alpha^4$.
:::

On the circle a product is a sum of exponents, so two tables replace the multiplication. This chapter collects the facts about finite fields that the next chapters need, and one program package that computes with them.

## Goals

After this chapter you can:

- multiply, divide and add in a finite field with tables of logarithms and Zech logarithms;
- test whether a polynomial is primitive, and count the primitive polynomials;
- factor $x^n - 1$ over $\mathbb{F}_q$ from the cyclotomic cosets of $q$ modulo $n$;
- write every linear functional on $\mathbb{F}_{q^m}$ with the trace;
- transform a word over a finite field, and invert the transform;
- run Euclid's algorithm, interpolate and find roots over a finite field.

## Prerequisites

From A5 you need the facts listed in @sec:ffc-opening, the [[field-trace|field trace]] (@def:fext-norm-trace, @prop:kumm-norm-product) and the [[linear-feedback-shift-register|linear feedback shift register]] (@def:ffld-lfsr). From A4 you need division in $F[x]$ (@thm:pring-division), roots and linear factors (@thm:pring-roots) and the Euclidean algorithm (@prop:ufd-euclid-gcd). From A2 you need the dual basis (@thm:dual-basis) and Lagrange interpolation (@prop:dual-lagrange).
