---
title: Rational and non-rational cubics
---

T1 found all rational points of the circle with one family of lines (@prop:dio-conic-line). The slope $t$ of a line through $(-1, 0)$ gave the point $\left( \frac{1 - t^2}{1 + t^2}, \frac{2t}{1 + t^2} \right)$, and every other rational point arises this way. A curve whose points come from rational functions of one parameter is called rational. The node and the cusp are rational; this section proves that $y^2 = x^3 - x$ is not, answering a question that A5 left open.

## Parametrizing by lines through the singular point

A line through a singular point $R$ of a cubic meets it twice at $R$, and once more at a point that is rational when the line is. On the node $y^2 = x^3 + x^2$ the line $y = tx$ gives $t^2x^2 = x^3 + x^2$, that is $x^2\bigl(x - (t^2 - 1)\bigr) = 0$. The third point is $(x, y) = (t^2 - 1,\ t^3 - t)$, the map of @prop:cubc-node-cusp, with $t = y/x$. On the cusp the same lines give $(t^2, t^3)$. @fig:cubc-parametrize shows four lines through the node.

::: figure fig:cubc-parametrize {fig=t4-cubc-parametrize width=0.8}
The node $y^2 = x^3 + x^2$ and four lines $y = tx$ through it. The slopes $t = 1/2$, $-1/2$, $3/2$, $2$ give the points $(-3/4, -3/8)$, $(-3/4, 3/8)$, $(5/4, 15/8)$ and $(3, 6)$. The lines $y = x$ and $y = -x$ are the tangents at the node, and give the node itself.
:::

In the language of A5 the function field $\mathbb{Q}(x, y)$ of the node equals $\mathbb{Q}(t)$ with $t = y/x$, so it is purely transcendental (@def:aclo-pure), like that of the circle (@prop:aclo-circle).

## A cubic with four rational points

The rational points of $y^2 = x^3 - x$ are few, by Fermat's descent. T1 proved by descent that $x^4 + y^4 = z^2$ (@thm:dio-fermat-four) and $x^4 - y^4 = z^2$ (@lem:dio-four-minus) have no solution in positive integers. From it, no right triangle with rational sides has a square area (@thm:dio-right-triangle).

::: proposition prop:cubc-e3-points (The rational points of the third curve)
The rational points of $y^2 = x^3 - x$ are $O$, $(0, 0)$, $(1, 0)$ and $(-1, 0)$.
:::

::: proof
These four points lie on the curve. Let $(x, y)$ be a rational point with $y \neq 0$. Then $x \neq 0$ and $x \neq \pm 1$, since there $x^3 - x = 0$. Put
$$ a = \frac{x^2 - 1}{y} , \qquad b = \frac{2x}{y} , \qquad c = \frac{x^2 + 1}{y} . $$
These are nonzero rationals, and
$$ a^2 + b^2 = \frac{(x^2 - 1)^2 + 4x^2}{y^2} = \frac{(x^2 + 1)^2}{y^2} = c^2 . $$
So $|a|$, $|b|$, $|c|$ are the sides of a right triangle. Its area is $\frac{|ab|}{2} = \frac{|x^3 - x|}{y^2} = 1 = 1^2$, the square of a rational number. This contradicts @thm:dio-right-triangle. So every rational point has $y = 0$, and then $x^3 - x = 0$.
:::

Each affine point $P$ of the four has a vertical tangent, so $P + P = O$.

::: theorem thm:cubc-not-rational (The third curve is not rational)
There are no rational functions $\varphi, \psi \in \mathbb{Q}(t)$, not both constant, with $\psi^2 = \varphi^3 - \varphi$.
:::

::: proof
Suppose $\varphi$ and $\psi$ exist. If $\varphi$ is constant, so is $\psi^2$, and then $\psi$, since $g^2 = ch^2$ with $g$, $h$ coprime forces degree 0. So $\varphi = g/h$ is not constant, with $g$, $h$ coprime. For each $c \in \mathbb{Q}$ the nonzero polynomial $g - ch$ has at most $\max(\deg g, \deg h)$ roots. So the infinitely many $t_0 \in \mathbb{Q}$ outside the finitely many poles give rational points $(\varphi(t_0), \psi(t_0))$ with infinitely many $x$-coordinates. This contradicts @prop:cubc-e3-points.
:::

The proof used the arithmetic of $\mathbb{Q}$ to prove a statement about rational functions. Over every field no nonsingular plane cubic is rational, but the general proof needs the genus of a curve.

::: corollary cor:cubc-function-field (A function field that is not purely transcendental)
Let $\mathbb{Q}(x, y)$ be the function field of $y^2 = x^3 - x$, the fraction field of $\mathbb{Q}[x, y]/(y^2 - x^3 + x)$. It is not purely transcendental over $\mathbb{Q}$: there is no $t$ with $\mathbb{Q}(x, y) = \mathbb{Q}(t)$.
:::

::: proof
The polynomial $y^2 - (x^3 - x)$ is irreducible, and every element of the quotient ring is $u(x) + v(x)y$ in one way, so $x$ is transcendental over $\mathbb{Q}$. Suppose $\mathbb{Q}(x, y) = \mathbb{Q}(t)$. Then $t$ is transcendental, and $x = \varphi(t)$, $y = \psi(t)$ for rational functions $\varphi$, $\psi$ with $\psi^2 = \varphi^3 - \varphi$. The function $\varphi$ is not constant, since $x \notin \mathbb{Q}$. This contradicts @thm:cubc-not-rational.
:::

This answers A5: the field has transcendence degree 1 but no single generator. By Lüroth's theorem (@thm:aclo-luroth) it does not even embed in $\mathbb{Q}(t)$. So the cubics split in two. A cubic with a node or a cusp is rational, its points coming from one parameter. A nonsingular cubic is not, and its points come from the chord-and-tangent rule: these are the [[elliptic-curve|elliptic curves]] of the rest of the book.

::: check chk:cubc-rational
1. On the node $y^2 = x^3 + x^2$, which $t$ gives the point $(3, 6)$, and which point does $t = 3$ give?
2. Check that $(-3, 9)$ lies on $y^2 = x^3 - 36x$, and that $(x^2 - 36)/y$, $12x/y$, $(x^2 + 36)/y$ give, up to sign, the sides of the right triangle with sides 3, 4, 5. What is its area?
3. Why does a nonconstant $\varphi \in \mathbb{Q}(t)$ take infinitely many values at rational $t$?
:::
