---
title: "Link: the index theorem of Atiyah and Singer"
---

This section connects the chapter with the planned volume Index Theory. Nothing later depends on it. The statements on operators on manifolds are in words and without proofs.

## Two kinds of numbers {#sec:gkrn-link-numbers}

The theorem $\operatorname{ind} T(a) = -\operatorname{wind} a$ has a number from analysis on its left side. It counts the solutions of an equation and the conditions for the right side. On its right side is a number from topology. It does not change when we bend the curve, and we can find it with a pencil. We can use the equation in both directions. If we know the curve, we know that an equation has solutions. If we know the solutions, we know a fact about a curve.

The proof showed why such an equation is possible. The left side does not change if the operator is moved a little or changed by a compact operator (@cor:gkrn-calkin). So it can depend only on the part of the operator that survives in the Calkin algebra, and only on the class of this part under deformations. For Toeplitz operators this part is the symbol, a continuous function from the circle to $\mathbb{C} \setminus \{0\}$. The classes of these functions under deformations are the integers.

## Elliptic operators {#sec:gkrn-link-elliptic}

Differential operators on a closed manifold $M$, a manifold that is compact and has no boundary, have the same structure. The part of highest order of such an operator $D$ gives a function on pairs (a point of $M$, a direction $\xi \ne 0$ at this point), whose values are matrices. It is called the *principal symbol*. The operator is *elliptic* if all these matrices are invertible. This is the condition that $a$ has no zero.

An elliptic operator on a closed manifold is a Fredholm operator between suitable spaces of functions. The reason is the one of @sec:gkrn-gohberg-krein. An operator with the inverse symbol is an inverse of $D$ up to compact operators. So $D$ has an index, and it depends only on the class of the principal symbol under deformations. The question what this number is was answered by Michael Atiyah and Isadore Singer in 1963 [@atiyahsinger1963]. The index of $D$ is a number that topology computes from the principal symbol and from the manifold. In many cases it is an integral over $M$, as $\frac{1}{2\pi i} \int \frac{a'}{a} \, dz$ is an integral over the circle.

| | this chapter | elliptic operators |
| --- | --- | --- |
| space | the circle | a closed manifold $M$ |
| operator | $T(a)$ | a differential operator $D$ |
| symbol | $a(z) \ne 0$ | invertible matrices on directions $\xi \ne 0$ |
| inverse up to compact operators | $T(1/a)$ | an operator with the inverse symbol |
| index | $-\operatorname{wind} a$ | a topological number of the symbol |
| as an integral | $-\frac{1}{2\pi i} \int \frac{a'}{a} \, dz$ | an integral over $M$ |

## Two examples in words {#sec:gkrn-link-examples}

*The circle.* The operator $\frac{d}{d\theta}$ on functions on the circle has the constants as its null space, and $\frac{d}{d\theta} u = f$ has a periodic solution exactly when $\int f \, d\theta = 0$. So its index is $1 - 1 = 0$. In fact each elliptic differential operator on a closed manifold of odd dimension has the index 0. The Toeplitz operators on the circle are not differential operators. They contain the projection $P$, and this makes other indices possible.

*Surfaces.* On a closed surface with $g$ holes there is an elliptic operator from the functions and the forms of degree 2 to the forms of degree 1. It is built from the derivative $d$ and its adjoint. Its index is the Euler characteristic $2 - 2g$. The integral in this case is the integral of the curvature, divided by $2\pi$. So the theorem of Gauss and Bonnet is a special case of an index theorem.

A proof of the general theorem in the planned volume Index Theory uses a trace formula in the place of @thm:gkrn-trace-formula. There the compact errors come from the heat equation on the manifold. The idea is the same: the difference of two traces does not depend on the choice of the inverse, so we may choose the inverse that is easiest to compute.
