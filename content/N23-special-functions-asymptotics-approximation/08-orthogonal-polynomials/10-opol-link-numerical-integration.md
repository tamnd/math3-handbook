---
title: "Link: numerical integration"
---

Numerical analysis builds quadrature rules for programs. This section compares its view with ours, and it looks at one practical question: how do we know the error?

## Weights and measures {#sec:opol-link-weights link=C1}

C1 uses [[orthogonal-polynomial|orthogonal polynomials]] as a tool. It defines them for a continuous weight on an interval (@def:bap-orthogonal-polynomials). Its recurrence is for the polynomials with the first coefficient 1. So the [[three-term-recurrence]] (@thm:bap-three-term) is our @eq:opol-monic, with $\alpha_k = b_k$ and $\beta_k = a_k^2$. Its proof that the Gauss rule is exact (@thm:qdr-gauss-exact) is the division of @sec:opol-opening. The nodes come from the same matrix (@prop:qdr-golub-welsch).

A measure is more general in two ways. It allows a singular weight, as in @ex:opol-singular, and it allows sums. If $\mu$ has a mass at each integer $0, 1, 2, \dots$, then a Gauss rule replaces an infinite series by a few terms of the function at points that need not be integers. The proofs do not change, and Favard's theorem says that nothing more general is possible.

## An error estimate that is a proof {#sec:opol-link-error link=C1}

A program cannot use @thm:opol-gauss-error directly, because it does not know $f^{(2n)}$. Three answers are common.

- C1 compares rules with common nodes. [[clenshaw-curtis-quadrature|Clenshaw-Curtis quadrature]] (@def:qdr-clenshaw-curtis) uses the points $\cos\frac{k\pi}{n}$. If $n$ is doubled, all old values are used again. Gauss rules do not have this property (@pit:qdr-gauss-not-nested).
- [[adaptive-quadrature|Adaptive quadrature]] (@def:qdr-adaptive) compares two rules on each small interval and divides the intervals with a large difference. The difference is an estimate, not a bound.
- If we know the signs of two derivatives, two rules give a bound from each side.

The last idea uses this chapter. Let $\mu$ have its support in $[a, b]$, and let $f^{(2n)} \ge 0$ on $[a, b]$. By @thm:opol-gauss-error the Gauss rule with $n$ nodes is at most $\int f \, d\mu$. A rule of Radau has one more node at an end of the interval. With a node at $b$ and $n$ more nodes it is exact up to the degree $2n$. The argument of @exr:opol-radau with the measure $(b - x) \, d\mu$ gives this rule. Its error is $\frac{f^{(2n+1)}(\xi)}{(2n+1)!}$ times the integral of $(x - b) \, q(x)^2$ for a polynomial $q$, and this integral is negative. The proof is that of @thm:opol-gauss-error, with an interpolation polynomial that has the value $f(b)$ at $b$ too. So for $f^{(2n+1)} \ge 0$ the rule is at least $\int f \, d\mu$. Golub and Meurant use such pairs of bounds for the entries of functions of matrices [@golubmeurant2010].

::: example ex:opol-link-bounds (Two bounds)
Let $f(x) = e^x$ on $[-1, 1]$ with the Legendre weight. All derivatives are positive. The Gauss rule with 3 nodes gives $2.3503369$. The Radau rule with the node 1 and two more nodes gives $2.3513512$. So without any other knowledge
$$ 2.3503369 \le \int_{-1}^1 e^x \, dx \le 2.3513512 . $$
The true value is $2.3504024$. With the node $-1$ in place of 1 the Radau rule gives $2.3495063$. This is a lower bound, because then the factor is $x + 1 \ge 0$, and the Gauss rule with 3 nodes is better.
:::

How should one choose? For a smooth function, if you need a cheap rule, take the Gauss rule or the rule of Clenshaw and Curtis, and double $n$ until two values agree. For a function with a singular factor at the ends, take the Gauss rule of this factor. For a function with a peak at an unknown place, take adaptive quadrature.

::: check chk:opol-link-numerical-integration
1. Which numbers $\alpha_k$ and $\beta_k$ does C1 have for the Legendre weight?
2. Let $f(x) = \frac{1}{2 + x}$ on $[-1, 1]$. On which side of the integral does the Gauss rule lie? What about the Radau rule with a node at $1$, and the one with a node at $-1$?
:::
