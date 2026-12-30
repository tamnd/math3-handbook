---
title: The Weyl algebra and rings of differential operators
---

Differentiation and multiplication by $x$ do not commute: the derivative of $x f$ is $f + x f'$. This one fact, written as $\partial x = x \partial + 1$, defines a ring. The chapter studies that ring and its versions in $n$ variables. They are the first examples of the volume, and they test every theorem in it. At the end of the chapter we meet an old problem of Dixmier and prove that it is linked to the Jacobian conjecture. A map announced in July 2026 then settles the problem in three and more variables.

::: figure fig:weya-opening {fig=a18-weya-opening width=0.8}
The rewriting of $\partial^2 x^2$ in normal order, with all $x$ to the left of all $\partial$. Each step replaces one pair $\partial x$ by $x \partial + 1$. The words branch, and the leaves collect into $x^2 \partial^2 + 4 x \partial + 2$.
:::

## Goals

After this chapter you can:

- compute in the Weyl algebra $A_n(k)$ with its basis of monomials $x^a \partial^b$, and say which facts depend on the characteristic of $k$;
- define a filtered ring, compute symbols for the order and the Bernstein filtration, and use the associated graded ring to prove that $A_n(k)$ is a Noetherian domain;
- prove that $A_n(k)$ is simple with center $k$ in characteristic 0, and find the center and its rank in characteristic $p$;
- define the ring of differential operators of a commutative algebra and identify it with $A_n(k)$ for a polynomial ring in characteristic 0;
- prove that the Dixmier conjecture for $A_n$ implies the Jacobian conjecture in dimension $n$, and check by hand the map that disproves both for $n \geq 3$;
- state what is known and what is open about the Weyl algebras on 2026-12-29.

## Prerequisites

You need [[ring|rings]], [[ideal|ideals]] and [[quotient-ring|quotient rings]] (@def:rquo-quotient-ring, @prop:rquo-universal) and [[polynomial-ring|polynomial rings]] in several variables from A4. You need [[left-module|left modules]] (@def:lmod-left-module), the [[weyl-algebra|Weyl algebra]] $A_1(k)$ of A6 (@def:lmod-weyl-algebra) and the [[free-algebra|free algebra]] (@def:talg-free-algebra). @sec:weya-noetherian uses the chain conditions of A4 and A6 (@thm:noeth-equivalent, @def:flen-left-artinian). The [[characteristic|characteristic]] of a field comes from A2. Section 1.8 uses the Jacobian determinant of a polynomial map as a formal object: we take partial derivatives of polynomials, and no analysis.
