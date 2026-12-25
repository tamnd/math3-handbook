---
title: Beyond radicals
---

The Abel-Ruffini theorem limits one set of tools: the field operations and $n$-th roots. With more tools the quintic can be solved. This section describes the classical ways, without proofs. They reduce a quintic to a form with one parameter, and then solve that form with a new function of one variable.

## Bring's form

A substitution $y = g(x)$ by a polynomial $g$ changes a polynomial into another one with the roots $g(\alpha_i)$. Tschirnhaus used such substitutions in 1683 to remove terms from an equation. The idea needs one fact: the new polynomial has the same splitting field.

::: proposition prop:quin-bring (Tschirnhaus transformations keep the splitting field)
Let $K$ be a field of characteristic 0, let $f \in K[x]$ be irreducible of degree $n$ with a root $\alpha$, and let $g \in K[x]$. If $\beta = g(\alpha)$ has degree $n$ over $K$, then $K(\beta) = K(\alpha)$, and the minimal polynomial of $\beta$ has the same splitting field over $K$ as $f$.
:::

::: proof
Since $\beta = g(\alpha)$, we have $K(\beta) \subseteq K(\alpha)$. Both have degree $n$ over $K$, so they are equal by the tower law. Let $L$ be a splitting field of $f$, and $G = \operatorname{Gal}(L/K)$. The polynomial $\prod_{\sigma \in G} (x - \sigma(\beta))$ has coefficients in $L^G = K$ (@thm:ftgt-fundamental) and has $\beta$ as a root, so the minimal polynomial $h$ of $\beta$ divides it. Hence every root of $h$ is $\sigma(\beta) = g(\sigma(\alpha))$ for some $\sigma \in G$, and it lies in $L$. Thus the splitting field $M$ of $h$ inside $L$ satisfies $M \subseteq L$. Applying $\sigma$ to $K(\beta) = K(\alpha)$ gives $K(\sigma\beta) = K(\sigma\alpha)$, so $M$ contains every root $\sigma(\alpha)$ of $f$. So $M = L$.
:::

::: lean prop:quin-bring
:::

::: definition def:quin-bring-form (Bring's form)
A quintic is in **Bring's form** when it is $x^5 + x + a$ for a constant $a$.
:::

::: lean def:quin-bring-form
:::

Bring in 1786 and Jerrard in 1834 found a substitution $y = g(x)$ with $g$ of degree 4 that turns every quintic into $y^5 + by + c$. Its coefficients come from a quadratic and a cubic equation, so they need only square and cube roots. A scaling $y = \lambda z$ with $\lambda^4 = b$ then gives $z^5 + z + c/\lambda^5$, which is in Bring's form. These steps use radicals, so by @prop:quin-bring and @thm:quin-abel-ruffini the quintic $x^5 + x + a$ with $a$ a variable is not solvable by radicals. What remains is one function of one variable: the root $B(a)$ of $x^5 + x + a$ near $-a$ for small $a$, called the Bring radical. With it and radicals, every quintic is solvable.

## Modular functions and the icosahedron

Hermite in 1858 solved Bring's form with elliptic modular functions [@hermite1858]. The cubic $x^3 - 3x - 2\cos 3\theta$ has the roots $2\cos\theta$, $2\cos(\theta + 2\pi/3)$ and $2\cos(\theta + 4\pi/3)$. So a trigonometric function solves the cubic in the case of three real roots. Hermite found the same for the quintic, one level up. A modular function and its transform of order 5 satisfy an equation of degree 6, the modular equation. Hermite matched a resolvent of it to Bring's form. Kronecker found another route in the same year, and Brioschi a third.

Klein explained these solutions by geometry in his lectures on the icosahedron [@klein1884]. The rotations of the regular icosahedron form a group isomorphic to $A_5$ (@exr:alt-icosahedron-a5). It has 60 elements: the identity, 24 rotations about the 6 axes through opposite vertices, 20 about the 10 axes through opposite faces, and 15 about the 15 axes through opposite edges (@fig:quin-icosahedron). These counts are the class sizes $1, 12, 12, 20, 15$ of $A_5$. Klein projected the icosahedron onto the Riemann sphere. The function that takes the same value on each orbit of the 60 rotations is a rational function of degree 60. Solving the icosahedral equation, the inverse of that function, solves every quintic, once some square roots are adjoined, among them the square root of the discriminant.

::: figure fig:quin-icosahedron {fig=a5-quin-icosahedron width=0.6}
The regular icosahedron with one axis of each kind. Through opposite vertices: order 5. Through the centres of opposite faces: order 3. Through the midpoints of opposite edges: order 2. The 60 rotations form a group isomorphic to $A_5$.
:::

So the quintic is solvable with a function that inverts a rational function of degree 60, though not with radicals. Hilbert's thirteenth problem, posed in 1900, asked how many variables such functions need for degree 7. Kolmogorov and Arnold showed in 1957 that continuous functions of two variables suffice, so the question asks for algebraic or analytic functions. In that form it is open.

## Numerical solution

A computer finds the roots of a quintic to any precision without formulas. The Sturm count of @alg:quin-sturm isolates each real root in an interval of rational numbers, and bisection or Newton's method narrows it. For complex roots one uses the method of Durand and Kerner, or the eigenvalues of the companion matrix. The Galois group does not limit any of these. The Abel-Ruffini theorem is a theorem about one kind of formula, not about the roots.

::: check chk:quin-beyond
1. Let $\alpha$ be a root of $x^5 - 4x + 2$, and $\beta = \alpha + 1$. What is the minimal polynomial of $\beta$, and why is its group $S_5$?
2. Find $\lambda$ that turns $y^5 + 16y + 32$ into Bring's form by $y = \lambda z$, and give the resulting quintic.
3. Check that $1 + 24 + 20 + 15 = 60$ and match the four numbers to the axes of @fig:quin-icosahedron.
:::
