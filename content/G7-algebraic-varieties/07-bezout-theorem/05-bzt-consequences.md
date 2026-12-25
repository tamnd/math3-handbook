---
title: First consequences
---

## Smooth curves are irreducible

Chapter 6 proves the next result by dimension (@exr:pcrv-product).

::: corollary cor:bzt-smooth-irreducible (Smooth curves are irreducible) {lean="none: Mathlib has no Bezout's theorem for plane curves, which shows that two components meet in a singular point"}
Let $F$ be a form of degree at least $1$ with $m_p(F) = 1$ at every point $p$ of $V(F)$. Then the form $F$ is irreducible, and so is the variety $V(F)$. The characteristic is arbitrary.
:::

::: proof
Suppose that $F = GH$ with forms of degree at least $1$. The curves $G$ and $H$ have a common point $p$: by @thm:bzt-bezout if they have no common factor, and otherwise every point of a common component is one. Then $m_p(F) = m_p(G) + m_p(H) \ge 2$ (@exr:pcrv-product), which contradicts the hypothesis. So $F$ is irreducible, and $V(F)$ is irreducible by @eq:pcrv-ideal.
:::

In the affine plane this is false: the curve $y(y - 1) = 0$ is smooth, and its two lines meet at infinity.

## The number of singular points

A point $p$ is worth $\frac{1}{2}m_p(m_p - 1)$: this is $1$ for a double point and $3$ for a triple point.

::: proposition prop:bzt-singular-bound (The bound for singular points) {lean="none: Mathlib has no Bezout's theorem and no count of the conditions of multiple points, which this bound needs"}
Let $F$ be an irreducible curve of degree $d$, in any characteristic, and write $m_p = m_p(F)$. Then
$$ \sum_{p \in V(F)} \tfrac{1}{2}m_p(m_p - 1) \;\le\; \tfrac{1}{2}(d - 1)(d - 2) . $$
:::

::: proof
For $d = 1$ both sides are $0$. Let $d \ge 2$ and let $N$ be the left side, a finite sum by @prop:pcrv-finite-singular. We cut $F$ with two curves of degree $d - 1$. The first gives a rough bound for $N$, and this bound lets us choose the second.

*A derivative.* At least one of the three first derivatives of $F$ is not $0$. Otherwise the characteristic $c$ of $k$ is positive, and all exponents in $F$ are divisible by $c$. Then $F$ is a $c$-th power, because each coefficient has a $c$-th root in $k$. So $F$ is not irreducible. Let $F' \ne 0$ be a first derivative. It has degree $d - 1$, so the irreducible $F$ does not divide it, and they have no common factor. At each point $p$ we have $m_p(F') \ge m_p - 1$. For $p = [a : b : 1]$ this holds for $\partial F/\partial x$ and $\partial F/\partial y$ by the Taylor expansion of $f$ at $p$. For $\partial F/\partial z$ it follows from Euler's identity at $z = 1$. By @thm:bzt-bezout and @prop:bzt-multiplicities
$$ d(d - 1) = \sum_p i_p(F, F') \ge \sum_p m_p(m_p - 1) = 2N . $$

*A better curve.* Put $n = \frac{1}{2}(d - 1)(d + 2) - N$. Then $n \ge \frac{1}{2}(d - 1)(d + 2) - \frac{1}{2}d(d - 1) = d - 1 \ge 1$. Choose $n$ smooth points $q_1, \dots, q_n$ of $F$. This is possible because $V(F)$ is infinite and has finitely many singular points. Consider the forms $G$ of degree $d - 1$ with
$$ m_p(G) \ge m_p - 1 \ \text{ at the singular points } p \text{ of } F , \qquad G(q_1) = \dots = G(q_n) = 0 . $$
By @prop:pcrv-conditions these are at most $N + n = \frac{1}{2}(d - 1)(d + 2)$ linear conditions, and $\dim S_{d - 1} = \frac{1}{2}d(d + 1) = N + n + 1$. So there is such a form $G \ne 0$. Its degree is less than $d$, so again it has no common factor with $F$. Now
$$ d(d - 1) = \sum_p i_p(F, G) \ge \sum_p m_p(m_p - 1) + n = 2N + n = N + \tfrac{1}{2}(d - 1)(d + 2) . $$
Hence $N \le d(d - 1) - \frac{1}{2}(d - 1)(d + 2) = \frac{1}{2}(d - 1)(d - 2)$.
:::

The proof uses twice that $F$ is irreducible: a curve of smaller degree cannot contain a part of $F$. In general the bound is false. Three lines that meet in pairs at three different points have $N = 3$ and $\frac{1}{2}(d - 1)(d - 2) = 1$. @exr:bzt-reducible-bound finds the right bound for such curves. For irreducible curves equality occurs, for example for a point of multiplicity $d - 1$ (@prop:pcrv-monoid). In Chapter 9 the difference of the two sides will be the genus of a curve with ordinary multiple points.

## Counting flexes

By Chapter 6 the flexes are common points of a curve and its Hessian. So we can count them.

::: corollary cor:bzt-flexes (The number of flexes) {lean="none: Mathlib has no Bezout's theorem and no intersection numbers of a curve with its Hessian, so the count of flexes has no statement there"}
Let $\operatorname{char} k = 0$, and let $F$ be a smooth curve of degree $d \ge 2$. For $p \in V(F)$ let $T_p$ be the tangent line. Then $i_p(F, h_F) = i_p(F, T_p) - 2$ for each $p \in V(F)$, and
$$ \sum_{p \in V(F)} \bigl(i_p(F, T_p) - 2\bigr) = 3d(d - 2) . $$
So $F$ has $3d(d - 2)$ flexes, if a flex $p$ counts $i_p(F, T_p) - 2$ times.
:::

For $d = 1$ the formula would give $-3$, and every point of a line is a flex by definition.

::: proof
By @cor:bzt-smooth-irreducible $F$ is irreducible, so $T_p$ is not a component and $n = i_p(F, T_p)$ is finite. By @eq:pcrv-hessian-change we may choose coordinates with $p = [0 : 0 : 1]$ and $T_p : y = 0$. Put $f = F(x, y, 1)$, and write $f_x$, $f_{xy}$ and so on for its derivatives.

*The Hessian on the curve.* Take $H(F)$ at $z = 1$. Add $x$ times the first row and $y$ times the second row to the third row, and then do the same with the columns. By Euler's identities for $F$ and its first derivatives this gives
$$ h_F(x, y, 1) = \det \begin{pmatrix} f_{xx} & f_{xy} & (d - 1)f_x \\ f_{xy} & f_{yy} & (d - 1)f_y \\ (d - 1)f_x & (d - 1)f_y & d(d - 1)f \end{pmatrix} . $$
So on the curve, where $f = 0$,
$$ h_F(x, y, 1) = -(d - 1)^2\bigl(f_{xx}f_y^2 - 2f_{xy}f_xf_y + f_{yy}f_x^2\bigr) . $$ {#eq:bzt-hessian-affine}

*The order.* The line $x = 0$ is not the tangent, so $x$ is a uniformizer at $p$. By @prop:tspc-power-series the local ring $\mathcal{O}_{V(F), p}$ embeds in $k[[x]]$. Let $\varphi \in k[[x]]$ be the image of $y$. The embedding keeps orders, so $\varphi$ has the order $n$. Now differentiate $f(x, \varphi(x)) = 0$ twice:
$$ f_x + f_y\varphi' = 0 , \qquad f_{xx} + 2f_{xy}\varphi' + f_{yy}\varphi'^2 + f_y\varphi'' = 0 . $$
We multiply the second equation by $f_y^2$ and use the first one. The bracket in @eq:bzt-hessian-affine becomes $-f_y^3\varphi''$, so $h_F(x, \varphi, 1) = (d - 1)^2f_y^3\varphi''$. Here $f_y(0, 0) \ne 0$ because $p$ is smooth with the tangent $y = 0$. In characteristic $0$ the order of $\varphi''$ is $n - 2$. So $\operatorname{ord}_p(h_F) = n - 2$, and this is $i_p(F, h_F)$ by @prop:bzt-order.

*The sum.* In particular $h_F$ is not $0$ on $V(F)$. For $d = 2$ it is a nonzero constant, and both sides of the formula are $0$. For $d \ge 3$ it is a form of degree $3(d - 2)$ that $F$ does not divide, and @thm:bzt-bezout gives the sum $3d(d - 2)$.
:::

A cubic meets its tangent with $i_p(F, T_p) \le 3$. So a smooth cubic in characteristic $0$ has exactly nine different flexes, as the curve of @ex:pcrv-fermat. A smooth quartic has $24$ flexes with multiplicity. For $x^4 + y^4 + z^4$ the Hessian is a constant times $x^2y^2z^2$. It meets the quartic in $12$ points, and each counts twice. The quartic of @fig:bzt-flexes has $24$ different flexes.

::: figure fig:bzt-flexes {fig=g7-bzt-flexes width=0.95}
Left the real points of the quartic $(x^2 + 4y^2 - 4z^2)(4x^2 + y^2 - 4z^2) = -\frac{1}{2}z^4$ in the part $z = 1$, with its $8$ real flexes. Right the six values of $x^2$ at the $24$ flexes, each for four flexes $[\pm x : \pm y : 1]$. The four open values are not real, so the left picture leaves out $16$ flexes.
:::

::: check chk:bzt-consequences
1. An irreducible quintic has a triple point. How many double points can it have at most?
2. Where does the proof of @cor:bzt-flexes use characteristic $0$? Look at $yz^3 = x^2z^2 + x^4$ in characteristic $3$.
3. How many flexes with multiplicity has a smooth quintic over $\mathbb{C}$?
:::
