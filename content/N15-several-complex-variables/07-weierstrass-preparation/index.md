---
title: The Weierstrass preparation theorem and local rings
---

Near a zero, a holomorphic function of one variable is a power $z^k$ times a function without zeros. So near this point the zeros of all functions look the same. Functions of two variables have more to show. The zeros of $e^w - 1 - w + z$ form a curve, the zeros of $zw$ form two lines that cross, and those of $w^2 - z^3$ form a curve with a cusp.

@fig:wprp-zeros looks at the first of these functions. For each fixed $z$ it is a function of $w$. For $z = 0$ it has a double zero at $w = 0$. When $z$ moves away from $0$, the double zero splits into two zeros, and both stay in the disc $|w| < 1$.

::: figure fig:wprp-zeros {fig=n15-wprp-zeros width=1.0}
The zeros of $e^w - 1 - w + z$ in the disc $|w| < 1$, for 24 points $z$ on the circle $|z| = 0.25$. Each $z$ gives two zeros. The two large dots belong to $z = 0.25$, and the two rings belong to $z = -0.25$.
:::

A polynomial of degree 2 in $w$ has two zeros too. Is there such a polynomial with the same zeros for each small $z$, and with coefficients that are holomorphic in $z$? The theorem of Weierstrass says yes, for each number of variables and each holomorphic function. This chapter proves it and draws the conclusions.

The first conclusion is a division with remainder, with a bound for the quotient and the remainder. The second one is algebra. The convergent power series at a point form a ring, and this ring has many properties of a ring of polynomials: ideals have finitely many generators, and factors are unique. The third one is about limits. If the functions of a sequence solve a linear problem near a point and converge uniformly, the limit solves the problem too. The later chapters on analytic sets and sheaves rest on these three.

## Goals

After this chapter you can:

- choose coordinates in which a given function has finitely many zeros in one direction;
- replace a holomorphic function near a zero by a polynomial in one variable, and compute the coefficients;
- divide by such a polynomial, and say on which polydisc the result holds and with which bound;
- decide if a germ is irreducible, and prove that germs have unique factors;
- write a function as a combination of given ones with bounds that do not depend on the function;
- write the roots of a polynomial over the power series in $z$ as series in $z^{1/d}$;
- compare the ring at a point of any zero set with a ring of power series in fewer variables.

## Prerequisites

Chapter 1: @thm:hsev-equivalent, @thm:hsev-taylor, @prop:hsev-estimates, @thm:hsev-identity, @thm:hsev-maximum, @thm:hsev-weierstrass and @thm:hsev-inverse. The chapter uses nothing else of this book, so you can read it directly after Section 1.6.

N5: @thm:argp-power-sums, @prop:cif-integral-holomorphic, @prop:cif-zeros-isolated, @thm:laur-riemann-removable, @thm:gz-monodromy, @thm:argp-local-form, @thm:cif-integral-formula.

A4: @prop:ufd-prime-criterion, @prop:noeth-factorization-exists, @cor:noeth-direct-sum, @prop:noeth-fg-module, @thm:pring-division, @thm:pring-ufd, @prop:pring-irreducible-over-fraction-field, @lem:pring-divides-primitive. A5: @prop:splf-newton-identities, @cor:splf-symmetric-roots, @def:cgal-discriminant, @prop:cgal-cubic-formula, @thm:sepn-multiple-root. A6: @thm:jrad-nakayama.

A7: @thm:kpit-height, @def:rlr-regular-local, @def:rlr-regular-parameters, @thm:intx-integral-criteria, @cor:intx-dimension, @prop:intx-ufd-normal, @cor:acmp-embeds, @prop:acmp-local, @prop:acmp-power-series, @lem:acmp-compare, @prop:flt-completion.

In this chapter $n \ge 1$, and a point of $\mathbb{C}^n$ is $z = (z', z_n)$ with $z' = (z_1, \dots, z_{n - 1})$. The space $\mathbb{C}^0$ is one point, and a function on it is a number. For $n = 2$ the coordinates are $(z, w)$. A polydisc $P = P' \times D$ has its center at $0$ if no other center is named. Here $P'$ is a polydisc in $\mathbb{C}^{n - 1}$ and $D = D(0, \rho)$ is a disc. A function that is holomorphic near a closed set is holomorphic on an open set that contains it. We write $\sup_P |g|$ for the supremum of $|g|$ on $P$, and it may be $\infty$.

The programs are in `examples/N15/weierstrass/`.
