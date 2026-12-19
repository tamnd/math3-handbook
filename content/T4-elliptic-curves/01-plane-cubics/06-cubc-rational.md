---
title: Rational and non-rational cubics
---

T1 found all rational points of the circle with one family of lines (@prop:dio-conic-line). The slope $t$ of a line through $(-1, 0)$ gave the point
$$ \left( \frac{1 - t^2}{1 + t^2}, \frac{2t}{1 + t^2} \right) , $$
and every rational point other than $(-1, 0)$ arises this way. A curve whose points come from the values of rational functions of one parameter is called rational. The node and the cusp of @sec:cubc-singular are rational. This section proves that the nonsingular cubic $y^2 = x^3 - x$ is not, and so answers a question that A5 left open.

## Parametrizing by lines through the singular point

A line through a singular point $R$ of a cubic meets it twice at $R$. By @thm:cubc-line-cubic it meets the cubic once more, and the third point is rational when the line is. So the lines through $R$ play the part that the lines through one point of a conic played in T1.

On the node $y^2 = x^3 + x^2$ the line $y = tx$ gives $t^2x^2 = x^3 + x^2$, that is $x^2\bigl(x - (t^2 - 1)\bigr) = 0$. The third point is
$$ (x, y) = (t^2 - 1,\ t^3 - t) , $$
the map of @prop:cubc-node-cusp. Conversely $t = y/x$ at every point other than $(0, 0)$. On the cusp $y^2 = x^3$ the same lines give $(t^2, t^3)$, with $t = y/x$ again. @fig:cubc-parametrize shows four lines through the node.

::: figure fig:cubc-parametrize {fig=t4-cubc-parametrize width=0.8}
The node $y^2 = x^3 + x^2$ and four lines $y = tx$ through it. The slopes $t = 1/2$, $-1/2$, $3/2$, $2$ give the points $(-3/4, -3/8)$, $(-3/4, 3/8)$, $(5/4, 15/8)$ and $(3, 6)$. The lines $y = x$ and $y = -x$ are the tangents at the node, and give the node itself.
:::

In the language of A5 the function field $\mathbb{Q}(x, y)$ of the node, with $y^2 = x^3 + x^2$, equals $\mathbb{Q}(t)$ with $t = y/x$. It is purely transcendental (@def:aclo-pure), as A5 showed for the circle (@prop:aclo-circle).

## A cubic with four rational points

The cubic $y^2 = x^3 - x$ is nonsingular, with $\Delta = 4$. Its rational points are few, and the reason is Fermat's descent. T1 proved by descent that $x^4 + y^4 = z^2$ (@thm:dio-fermat-four) and $x^4 - y^4 = z^2$ (@lem:dio-four-minus) have no solutions in positive integers, and drew from it that no right triangle with rational sides has an area that is the square of a rational number (@thm:dio-right-triangle).

::: proposition prop:cubc-e3-points (The rational points of the third curve)
The rational points of $y^2 = x^3 - x$ are $O$, $(0, 0)$, $(1, 0)$ and $(-1, 0)$.
:::

::: proof
These four points lie on the curve. Let $(x, y)$ be a rational point with $y \neq 0$. Then $x \neq 0$ and $x \neq \pm 1$, since there $x^3 - x = 0$. Put
$$ a = \frac{x^2 - 1}{y} , \qquad b = \frac{2x}{y} , \qquad c = \frac{x^2 + 1}{y} . $$
These are nonzero rationals, and
$$ a^2 + b^2 = \frac{(x^2 - 1)^2 + 4x^2}{y^2} = \frac{(x^2 + 1)^2}{y^2} = c^2 . $$
So $|a|$, $|b|$, $|c|$ are the sides of a right triangle. Its area is
$$ \frac{|ab|}{2} = \frac{|x^3 - x|}{y^2} = 1 = 1^2 , $$
the square of a rational number. This contradicts @thm:dio-right-triangle. So every rational point has $y = 0$, and then $x^3 - x = 0$.
:::

The four points form a closed set under the chord-and-tangent rule, as @thm:cubc-rational-third says they must. Each affine point $P$ has a vertical tangent, so $P + P = O$.

::: theorem thm:cubc-not-rational (The third curve is not rational)
There are no rational functions $\varphi, \psi \in \mathbb{Q}(t)$, not both constant, with
$$ \psi^2 = \varphi^3 - \varphi . $$
:::

::: proof
Suppose $\varphi$ and $\psi$ exist. If $\varphi$ is constant, then $\psi^2$ is constant. Writing $\psi = g/h$ in lowest terms, $g^2 = c h^2$ forces $g$ and $h$ to have degree 0, so $\psi$ is constant too. So $\varphi$ is not constant.

Write $\varphi = g/h$ with $g, h \in \mathbb{Q}[t]$ coprime. For each $c \in \mathbb{Q}$ the equation $\varphi(t) = c$ says $g(t) - ch(t) = 0$. Since $\varphi$ is not constant, $g - ch$ is not the zero polynomial, so it has at most $\max(\deg g, \deg h)$ roots. The rationals $t_0$ at which $h$ or the denominator of $\psi$ vanishes are finite in number. The other $t_0 \in \mathbb{Q}$, of which there are infinitely many, give rational points $(\varphi(t_0), \psi(t_0))$ of the curve, and their $x$-coordinates take infinitely many values. This contradicts @prop:cubc-e3-points.
:::

The proof used the arithmetic of $\mathbb{Q}$, through Fermat's descent, to prove a statement about rational functions. The statement holds over every field, and also over $\mathbb{C}$: no nonsingular plane cubic is rational. The proof in general needs the genus of a curve, which is beyond this chapter.

::: corollary cor:cubc-function-field (A function field that is not purely transcendental)
Let $\mathbb{Q}(x, y)$ be the function field of $y^2 = x^3 - x$, the fraction field of $\mathbb{Q}[x, y]/(y^2 - x^3 + x)$. It is not purely transcendental over $\mathbb{Q}$: there is no $t$ with $\mathbb{Q}(x, y) = \mathbb{Q}(t)$.
:::

::: proof
The polynomial $y^2 - (x^3 - x)$ is irreducible, since $x^3 - x$ is not a square in $\mathbb{Q}(x)$. Every element of $\mathbb{Q}[x, y]/(y^2 - x^3 + x)$ is $u(x) + v(x)y$ in one way, so $x$ is transcendental over $\mathbb{Q}$. Suppose $\mathbb{Q}(x, y) = \mathbb{Q}(t)$. Then $t$ is transcendental, and $x = \varphi(t)$, $y = \psi(t)$ for rational functions $\varphi$, $\psi$ with $\psi^2 = \varphi^3 - \varphi$. The function $\varphi$ is not constant, since $x \notin \mathbb{Q}$. This contradicts @thm:cubc-not-rational.
:::

This is the answer to A5. The function field of $y^2 = x^3 - x$ has transcendence degree 1, like that of a line, but no single element generates it. By Lüroth's theorem (@thm:aclo-luroth) every field between $\mathbb{Q}$ and $\mathbb{Q}(t)$, other than $\mathbb{Q}$, is purely transcendental. So this function field does not embed in $\mathbb{Q}(t)$, and the curve is not the image of a line under a nonconstant map given by rational functions.

The cubics of this chapter now split in two. A cubic with a node or a cusp is rational, and its points over $\mathbb{Q}$ come from one parameter. A nonsingular cubic is not rational, and its points over $\mathbb{Q}$ come instead from the chord-and-tangent rule, starting from a few points. These are the elliptic curves of the rest of the book ([[elliptic-curve]]).

::: check chk:cubc-rational
1. On the node $y^2 = x^3 + x^2$, which $t$ gives the point $(3, 6)$, and which point does $t = 3$ give?
2. Check that $(-3, 9)$ lies on $y^2 = x^3 - 36x$, and that $(x^2 - 36)/y$, $12x/y$, $(x^2 + 36)/y$ give, up to sign, the sides of the right triangle with sides 3, 4, 5. What is its area?
3. Why does a nonconstant $\varphi \in \mathbb{Q}(t)$ take infinitely many values at rational $t$?
:::
