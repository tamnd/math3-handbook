---
title: The image is algebraic
---

An embedding gives a compact subset $\varphi_D(X)$ of $\mathbb{P}^n$. We now show that it is the set of the common zeros of polynomials. First we say what a curve in $\mathbb{P}^n$ is.

## Smooth projective curves

A homogeneous polynomial $G$ in $X_0, \dots, X_n$ has a well defined zero set in $\mathbb{P}^n$. Its gradient $\nabla G = (\partial G/\partial X_0, \dots, \partial G/\partial X_n)$ at a point $q$ is determined up to a nonzero factor by the choice of the coordinates of $q$.

::: definition def:acrv-projective-curve (Smooth projective algebraic curve)
Let $n \geq 1$. A **smooth projective algebraic curve** in $\mathbb{P}^n$ is a connected subset $C \subseteq \mathbb{P}^n$ with more than one point such that

1. $C$ is the set of the common zeros of a set of homogeneous polynomials, which may be empty;
2. for each $q \in C$ there are $n - 1$ homogeneous polynomials that vanish on $C$ and have linearly independent gradients at $q$.
:::

::: lean def:acrv-projective-curve
:::

For $n = 1$ the second condition is empty, and $C = \mathbb{P}^1$ is the only case. A smooth projective plane curve of @def:rsurf-projective-curve is an example with $n = 2$, since it is connected by @prop:brc-plane-curve-genus.

::: lemma lem:acrv-curve-surface (A smooth curve is a surface) {lean="none: the proof needs charts on a smooth projective curve by the implicit function theorem, and Mathlib has no complex manifold structure on projective space"}
A smooth projective algebraic curve $C$ is a compact Riemann surface, on which near each point some quotient $X_j/X_k$ of coordinates is a chart. The inclusion $C \to \mathbb{P}^n$ is an embedding.
:::

::: proof
Let $q \in C$, and choose $k$ with $X_k(q) \neq 0$. We use the affine coordinates $x_j = X_j/X_k$, $j \neq k$. Let $G_1, \dots, G_{n - 1}$ be as in condition 2. By Euler's formula @eq:rsurf-euler each $\nabla G_i(q)$ is orthogonal to the coordinate vector $(X_0(q), \dots, X_n(q))$, that is, $\sum_j X_j \, \partial G_i/\partial X_j = 0$ at $q$. So the derivatives for $X_k$ are combinations of the others, with the same coefficients for all $i$. Hence the Jacobian matrix of $G_1, \dots, G_{n - 1}$ in the $n$ affine coordinates has rank $n - 1$ at $q$.

By @thm:implicit-function, used as in the proof of @thm:rsurf-affine-curve, the common zeros of $G_1, \dots, G_{n - 1}$ near $q$ are the image $Z$ of a disc under a holomorphic map $\psi$. One of the coordinates $x_j$ is the parameter of the disc. Near $q$ we have $C \subseteq Z$, and $C$ consists of the points $\psi(t)$ where the functions $H \circ \psi$ are $0$, for the polynomials $H$ of condition 1. If one of these holomorphic functions is not $0$ near the parameter of $q$, then $q$ is an isolated point of $C$. This is impossible, since $C$ is connected and has more than one point. So $C = Z$ near $q$, and $x_j$ is a chart. The changes of charts are holomorphic, since on $Z$ every quotient of coordinates is a holomorphic function of the parameter. As a closed subset of $\mathbb{P}^n$, $C$ is compact, Hausdorff and has a countable base. One of the coordinates is a chart, so the inclusion is an immersion.
:::

## Projection to a line

Let $\varphi \colon X \to \mathbb{P}^n$ be holomorphic and not constant, let $C = \varphi(X)$, and let $L_0, L_1$ be two linear forms in the $X_j$. If $L_0$ does not vanish on all of $C$, the quotient $L_1/L_0$ gives a meromorphic function $f = (L_1/L_0) \circ \varphi$ on $X$. It is the projection of $C$ to $\mathbb{P}^1$ from the subspace $L_0 = L_1 = 0$. If $C$ does not meet this subspace, the projection satisfies an equation of the best possible degree.

::: lemma lem:acrv-projection (The equation of a projection) {lean="none: the proof uses the degree of a holomorphic map and the symmetric functions of a fibre, which Mathlib does not have"}
Let $\varphi$, $C$, $L_0$, $L_1$ be as above, and suppose that $L_0$ is not $0$ on all of $C$, and that $L_0$ and $L_1$ have no common zero on $C$. Then $f$ is not constant. Let $d$ be its degree. For each linear form $M$ there is a homogeneous polynomial
$$ G = M^d + c_1(L_0, L_1) \, M^{d - 1} + \dots + c_d(L_0, L_1) , $$ {#eq:acrv-projection}
with $c_j$ homogeneous of degree $j$ in two variables, that vanishes on $C$. If $L_0(q) \neq 0$ for a point $q \in \mathbb{P}^n$, and $p_1, \dots, p_d$ are the points of the fibre $f^{-1}(t)$ over $t = (L_1/L_0)(q)$, repeated by multiplicity, then
$$ \frac{G}{L_0^d}(q) = \prod_{i = 1}^d \Big( \frac{M}{L_0}(q) - \frac{M}{L_0}(\varphi(p_i)) \Big) . $$ {#eq:acrv-projection-product}
:::

::: proof
Suppose that $f$ is a constant $c$. Then $L_1 = c L_0$ on $C$, so $L_0$ has no zero on $C$. All functions $(X_j/L_0) \circ \varphi$ are then holomorphic on $X$, hence constant, and $\varphi$ is constant. This is excluded.

Let $h = (M/L_0) \circ \varphi$. A pole $p$ of $h$ is a zero of $L_0$ on $C$. There $L_1 \neq 0$, so $p$ is a pole of $f$, and $h/f = (M/L_1) \circ \varphi$ is bounded near each pole of $f$. By part 2 of @lem:acrv-symmetric the symmetric functions of the values of $h$ on the fibres of $f$ are polynomials in $t$ of degree at most $j$. Multiply the $j$-th by $(-1)^j$, and call it $\tilde{c}_j(t)$. Then $c_j(L_0, L_1) = L_0^j \, \tilde{c}_j(L_1/L_0)$ is a homogeneous polynomial of degree $j$. For $t$ outside a finite set, @eq:acrv-projection-product is the definition of the $\tilde{c}_j$. When $t$ tends to one of the remaining points $t_0 \in \mathbb{C}$, the points of the fibre over $t$ tend to those over $t_0$ with their multiplicities, by @thm:rsurf-local-normal-form. Both sides are continuous, so @eq:acrv-projection-product holds for each $t \in \mathbb{C}$. It shows $G = 0$ at the points $q \in C$ with $L_0(q) \neq 0$, since then $q = \varphi(p_i)$ for some $i$. The other points of $C$ are finitely many images of zeros of $L_0$, and $G$ vanishes there by continuity.
:::

The product is $0$ when some $\varphi(p_i)$ has the same projection as $q$ and the same value of $M/L_0$. The next proof chooses $M$ so that this does not happen (@fig:acrv-projection).

::: figure fig:acrv-projection {fig=g6-acrv-projection width=0.95}
A projection can create singular points. (a) The twisted cubic $(s, s^2, s^3)$ for $|s| \leq 1.35$, and the dashed line through its two points $s = \pm 1$. The gray curve is its projection to the bottom plane. (b) The projection along the direction of this line. The two points have the same image, and the image $y^2 = x^3 + x^2$ with $x = s^2 - 1$, $y = s^3 - s$ has two branches there.
:::

## The theorem

::: theorem thm:acrv-algebraic (Compact Riemann surfaces are algebraic curves) {lean="none: the proof uses embeddings into projective space by very ample divisors, which rest on the Riemann-Roch theorem that Mathlib does not have"}
Let $X$ be a compact Riemann surface.

1. For each holomorphic map $\varphi \colon X \to \mathbb{P}^n$ that is not constant, $\varphi(X)$ is the set of the common zeros of the homogeneous polynomials that vanish on it.
2. If $\varphi$ is an embedding, then $C = \varphi(X)$ is a smooth projective algebraic curve, and $\varphi \colon X \to C$ is biholomorphic.
3. If $X$ has genus $g$, then $X$ is biholomorphic to a smooth projective algebraic curve in $\mathbb{P}^{g + 1}$.
:::

::: proof
*Part 1.* Let $C = \varphi(X)$ and $q \notin C$. We need a homogeneous polynomial $G$ that vanishes on $C$ and not at $q$. We choose three linear forms. Each condition below excludes the zeros of finitely many nonzero linear forms on the space of the linear forms, so it can be satisfied.

- Choose $L_0$ with $L_0(q) \neq 0$ and $L_0 \neq 0$ at one point of $C$. Then $L_0$ has finitely many zeros on $C$.
- Choose $L_1$ that is not $0$ at any of these zeros. This gives $f$, $d$ and $t = (L_1/L_0)(q)$ as in @lem:acrv-projection, and the fibre $p_1, \dots, p_d$ over $t$.
- The points $\varphi(p_i)$ are different from $q$. Choose $M$ with $(M/L_0)(\varphi(p_i)) \neq (M/L_0)(q)$ for each $i$.

For this $M$ the right side of @eq:acrv-projection-product is not $0$. So $G(q) \neq 0$.

*Part 2.* As an image of $X$, $C$ is connected, and it has more than one point. Condition 1 of @def:acrv-projective-curve is part 1. Let $q = \varphi(p)$. Choose $L_0$ with $L_0(q) \neq 0$. Since $\varphi$ is an immersion, some function $(X_j/L_0) \circ \varphi$ has a nonzero derivative at $p$. So we can choose $L_1$ without a common zero with $L_0$ on $C$ and such that $f$ has a nonzero derivative at $p$. The fibre of $f$ over $f(p)$ is $p_1 = p$, with multiplicity $1$, and points $p_2, \dots, p_d$ different from $p$. Since $\varphi$ is injective, $\varphi(p_i) \neq q$ for $i \geq 2$. Let $M$ be a linear form with
$$ (M/L_0)(\varphi(p_i)) \neq (M/L_0)(q) , \qquad i = 2, \dots, d . $$ {#eq:acrv-good-form}
In @eq:acrv-projection we differentiate $G$ as a polynomial in $L_0, L_1, M$. At $q$ the derivative with respect to $M$ is $L_0(q)^{d - 1}$ times the derivative of $\prod_i (T - (M/L_0)(\varphi(p_i)))$ at $T = (M/L_0)(q)$, by @eq:acrv-projection-product. This is a simple root, so the derivative is a number $e \neq 0$. By the chain rule $\nabla G(q)$ is $e \nabla M$ plus a combination of $\nabla L_0$ and $\nabla L_1$.

The forms $L_0, L_1$ are independent, since $f$ is not constant. The forms $M$ with @eq:acrv-good-form are those outside finitely many proper subspaces. So we can choose $M_1, \dots, M_{n - 1}$ one after the other, each with @eq:acrv-good-form and outside the span of $L_0, L_1$ and the forms before it. The gradients at $q$ of the $n - 1$ polynomials that belong to them are independent. This is condition 2.

By @lem:acrv-curve-surface, $C$ is a Riemann surface with quotients of coordinates as charts, so $\varphi \colon X \to C$ is holomorphic. It is bijective, so it is biholomorphic by @thm:rsurf-local-normal-form.

*Part 3.* This is part 2 for the embedding in $\mathbb{P}^{g + 1}$ of @thm:acrv-very-ample.
:::

The proof takes no closure of an affine zero set. It also works when $C$ lies in a hyperplane. For $n = 1$ there is nothing to choose in part 2.

::: corollary cor:acrv-rational-functions (Functions on the curve) {lean="none: the proof uses the theorem that a compact Riemann surface is an algebraic curve, which Mathlib does not have"}
Let $X$ be embedded in $\mathbb{P}^n$ as $C$. Every meromorphic function on $C$ is the restriction of a quotient $R/S$ of two homogeneous polynomials of the same degree, where $S$ is not $0$ on all of $C$.
:::

::: proof
Let $L_0$, $L_1$, $f$ and $d$ be as in the proof of part 2 for some point. Choose a fibre of $f$ over a point of $\mathbb{C}$ with $d$ different points. They have different images in $\mathbb{P}^n$, so there is a linear form $M$ for which $w = (M/L_0) \circ \varphi$ takes $d$ different values there. By @thm:acrv-primitive each meromorphic function is a rational expression in $L_1/L_0$ and $M/L_0$. Clear the denominators with a power of $L_0$.
:::

For $n = 2$ the equation can be made explicit.

::: lemma lem:acrv-plane-image (Embeddings in the plane) {lean="none: the proof uses the theorem that a compact Riemann surface is an algebraic curve and the equation of a projection, which Mathlib does not have"}
Let $\varphi \colon X \to \mathbb{P}^2$ be an embedding of a compact Riemann surface, and let $L_0, L_1$ and $d$ be as in @lem:acrv-projection. Then $\varphi(X)$ is a smooth projective plane curve of degree $d$.
:::

::: proof
Let $M$ be a linear form independent of $L_0, L_1$, and let $G$ be the polynomial @eq:acrv-projection of degree $d$.

*The zero set of $G$ is $C$.* Let $G(q) = 0$. If $L_0(q) \neq 0$, then by @eq:acrv-projection-product some $\varphi(p_i)$ has the same values of $L_1/L_0$ and $M/L_0$ as $q$, so $q = \varphi(p_i)$. If $L_1(q) \neq 0$, exchange the roles of $L_0$ and $L_1$. This gives the same $G$: both polynomials divided by $L_1^d$ are the product of the $(M/L_1)(q) - (M/L_1)(\varphi(p_i))$ over the fibre, where $L_0$ and $L_1$ are both not $0$. If $L_0(q) = L_1(q) = 0$, then $M(q) \neq 0$ and $G(q) = M(q)^d \neq 0$.

*Two choices give the same curve and polynomial.* Let $P(x, y)$ be $G$ with $L_0 = 1$, $L_1 = x$, $M = y$. On a fibre of $f$ with $d$ different points, the function $w = (M/L_0) \circ \varphi$ has $d$ different values, since $L_1/L_0$ and $M/L_0$ determine a point. The polynomial of @thm:acrv-primitive for $f$ and $w$ has degree $d$ in $y$ and divides $P$, and $P$ has the leading term $y^d$. So $P$ is this polynomial up to a constant. Let $G'$ belong to another choice $L_0', L_1', M'$. The degree of $G'$ is the number of zeros of $L_0'$ on $C$, with multiplicities. This is the degree of the divisor of $L_0'/L_0$ plus that number for $L_0$, so it is $d$. The polynomial $G'$ vanishes on $C$, so with $L_0 = 1$ it is a multiple of $P$, of degree at most $d$. So $G'$ is a constant times $G$.

*The gradient.* Let $q = \varphi(p)$. As in part 2 of @thm:acrv-algebraic there is a choice $L_0', L_1'$ for which $f'$ has a nonzero derivative at $p$. Any $M'$ independent of them satisfies @eq:acrv-good-form, since the other points of the fibre have the same value of $L_1'/L_0'$ and are different from $q$. So $\nabla G'(q) \neq 0$, and $\nabla G(q) \neq 0$.
:::

## Two general theorems

@thm:acrv-algebraic is a case of two theorems about complex spaces of any dimension. We state them without proof, and no proof in this chapter uses them. Chow's theorem says that each closed subset of $\mathbb{P}^n$ that is locally the zero set of holomorphic functions is the zero set of homogeneous polynomials [@chow1949]. Serre's theorem, named GAGA after the title of the paper, compares the coherent sheaves on a projective variety with the coherent analytic sheaves on it. The two theories agree [@serre1956].

::: check chk:acrv-algebraic
1. For $X = \mathbb{P}^1$ and $\varphi = (1 : z : z^2)$, take $L_0 = X_0$, $L_1 = X_2$ and $M = X_1$. Find $d$ and the polynomial $G$.
2. Why can the choice $L_0 = X_0$, $L_1 = X_1$ not be used in this example?
3. Find two homogeneous polynomials that vanish on the twisted cubic $(1 : z : z^2 : z^3)$ and have independent gradients at $(1 : 0 : 0 : 0)$.
:::
