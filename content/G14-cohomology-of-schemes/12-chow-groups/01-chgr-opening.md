---
title: Two conics
---

## Four points, always

Take the parabola $y = x^2$ and the circle $x^2 + y^2 + (b - 1)y + cx + d = 0$. The parabola has the parameter $x$. We put $y = x^2$ into the equation of the circle and get $x^4 + bx^2 + cx + d = 0$. So the $x$-coordinates of the common points are the roots of a polynomial of degree $4$. Over $\mathbb{C}$ it has four roots, if we count them with multiplicity.

@fig:chgr-conics shows three choices. For $x^4 - 1.8x^2 + 0.5184$ there are four different points. For $x^4 - x^2$ the circle touches the parabola at the origin, and this point counts twice. For $(x^2 - 1)^2$ each of the two points counts twice.

::: figure fig:chgr-conics {fig=g14-chgr-conics width=0.98}
The parabola $y = x^2$ and three circles. The number at a common point is its multiplicity. The sum is always $4$.
:::

In the projective plane this holds for any two conics $C = V_+(F)$ and $D = V_+(G)$ without a common component, over an algebraically closed field. For a smooth $C$ we can see it directly. Such a $C$ is a projective line, embedded by three forms of degree $2$ in $s, t$. So $G$ restricts to a form of degree $4$ in $s, t$, and this form has four zeros.

## A conic with itself

What is the answer for $D = C$? The set $C \cap C$ is a curve. But the conics $D_\varepsilon = V_+(F + \varepsilon G)$ with $\varepsilon \neq 0$ come as near to $C$ as we like. On $C$ the form $F$ is $0$, so $D_\varepsilon$ meets $C$ in the four zeros of $G$. They do not depend on $\varepsilon$. So it is natural to say that $C$ meets $C$ there. But another form $H$ in place of $G$ gives four other points.

So the product of $C$ with $C$ is a sum of points up to an equivalence that identifies the zeros of $G$ with the zeros of $H$. On $C$ the quotient $r = G/H$ is a rational function. The difference of the two sums is the divisor of $r$: its zeros minus its poles, with multiplicity. So we call a sum of points zero if it is the divisor of a rational function.

## Every dimension

On a smooth curve this is the linear equivalence of divisors. We do the same on every scheme $X$ of finite type over a field. A cycle of dimension $k$ is a sum of subvarieties of dimension $k$ with integral coefficients. It counts as zero if it is a sum of divisors of rational functions on subvarieties of dimension $k + 1$. The quotient is a group $A_k(X)$.

Three questions lead through the chapter.

1. A rational function on a variety with bad singular points must have an order of zero along each subvariety of codimension $1$. What is it, if the local ring is not a [[discrete-valuation-ring]]?
2. When does a morphism $f : X \to Y$ carry divisors of functions to divisors of functions, in one direction or in the other?
3. We cut $X$ first by a divisor $D$ and then by a divisor $D'$, or first by $D'$ and then by $D$. Do we get the same class, even if $D$ and $D'$ have common components, as for our conic?

## Conventions

In this chapter $K$ is a field and $k$ is an integer, the dimension of a cycle. All schemes are separated and of finite type over $K$, and morphisms are morphisms over $K$. A *variety* is an integral scheme of this kind, and a *subvariety* of $X$ is an integral closed subscheme. $K(V)$ is the function field of a variety $V$. For a subvariety $V$ of $X$ we write $\mathcal{O}_{X,V}$ for the local ring of $X$ at the generic point of $V$. The symbols $f_\ast$ and $f^\ast$ have a new meaning on cycles. On sheaves they keep the old one.

::: check chk:chgr-opening

1. Which equation of degree $4$ do we get for the parabola and the unit circle $x^2 + y^2 = 1$? How many common points are real?
2. Let $C$ be the conic $xz = y^2$ with the points $(s^2 : st : t^2)$. Find the four points for $G = xz - x^2$ and the four points for $H = z^2$. Write the rational function whose divisor is the difference.
3. For two lines the same argument gives one point. Which sums of points on a line $L$ stand for "$L$ meets $L$"?
:::
