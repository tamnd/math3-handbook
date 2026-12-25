---
title: Consequences
---

Which numbers does the theorem reach? The question is always the same: can we write the number as an exponential sum with algebraic coefficients and algebraic exponents?

::: proposition prop:dlwt-decide (Which exponential sums are algebraic) {lean="none: it rests on the theorem of this chapter"}
Let $A$ be a formal sum with algebraic coefficients and exponents. Then $\operatorname{ev}(A)$ is algebraic if and only if $A = \beta[0]$ for some $\beta \in \overline{\mathbb{Q}}$.
:::

::: proof
If $A = \beta[0]$, then $\operatorname{ev}(A) = \beta$. Now let $\gamma = \operatorname{ev}(A)$ be algebraic. The formal sum $A - \gamma[0]$ has algebraic coefficients and exponents, and its value is $0$. By @thm:dlwt-linear it is zero, so $A = \gamma[0]$.
:::

To decide whether such a number is transcendental, collect equal exponents and see whether a nonzero exponent is left. For example, $e^{\sqrt2} + e^{\sqrt3}$, $e^{\sqrt2}\cos1$ and $3 + ie^{1/7}$ are transcendental. There is nothing to compute.

## The elementary functions

::: corollary cor:dlwt-functions (Values at algebraic points) {lean="none: it rests on the theorem of this chapter"}
Let $\alpha$ be an algebraic number.

1. If $\alpha \neq 0$, then $e^\alpha$, $\sin\alpha$ and $\cos\alpha$ are transcendental. Moreover $\cos\alpha \neq 0$, and $\tan\alpha$ is transcendental.
2. If $\alpha \neq 0$, then every complex number $w \neq 0$ with $e^w = \alpha$ is transcendental. So for $\alpha \neq 0, 1$ each value of $\log\alpha$ is transcendental.
:::

::: proof
(1) The numbers $e^\alpha$, $\sin\alpha$ and $\cos\alpha$ are the values of
$$ [\alpha], \qquad \frac{1}{2i}\bigl([i\alpha] - [-i\alpha]\bigr), \qquad \frac12\bigl([i\alpha] + [-i\alpha]\bigr) . $$
The exponents are algebraic and not $0$. For $\alpha \neq 0$ we have $i\alpha \neq -i\alpha$, so nothing cancels. Now use @prop:dlwt-decide. In particular $\cos\alpha$ is not $0$, so $\tan\alpha$ is defined.

Suppose that $\beta = \tan\alpha$ is algebraic. Then $\sin\alpha = \beta\cos\alpha$. Multiply by $2i$ and write both sides with exponentials: $(1 - i\beta)e^{i\alpha} - (1 + i\beta)e^{-i\alpha} = 0$. The sum of $1 - i\beta$ and $1 + i\beta$ is $2$, so the coefficients are not both zero. This contradicts @thm:dlwt-linear.

(2) If $w \neq 0$ is algebraic, then $e^w$ is transcendental by part 1, so it is not $\alpha$. For $\alpha \neq 1$ the equation $e^w = \alpha$ implies $w \neq 0$.
:::

For $\alpha = 1$ the values of the logarithm are $2\pi ik$ with $k \in \mathbb{Z}$. One of them is $0$, and the others are transcendental. For $\alpha = -1$ we get $i\pi$ again. The numbers $\log2$, $\log3$ and $\log\sqrt{10}$ are transcendental.

The corollary also reads from right to left. If $\sin\theta$ is algebraic and $\theta \neq 0$, then $\theta$ is transcendental. So $\arcsin\frac13$ is transcendental, and so is every angle $\theta \neq 0$ in radians that has an algebraic cosine. The angles in a right triangle with the sides $3$, $4$, $5$ are of this type.

::: pitfall pit:dlwt-exponent (The exponent must be algebraic)
The number $2^{\sqrt2} = e^{\sqrt2\log2}$ is a power with algebraic base and exponent. But the theorem needs an algebraic number in the exponent of $e$, and $\sqrt2\log2$ is transcendental by the corollary. So the theorem says nothing about $2^{\sqrt2}$. The same is true for $e^\pi$. Both numbers are transcendental by the theorem of Chapter 5.
:::

## Arcs and chords

Lindemann's theorem says that a circle with an algebraic radius has a transcendental length. What about a part of the circle?

::: proposition prop:dlwt-arcs (Arc and chord) {lean="none: it rests on the theorem of this chapter"}
On a circle with algebraic radius $r > 0$ take an arc of length $s$ with $0 < s < 2\pi r$, and let $h$ be the length of its chord. Then $s$ and $h$ are not both algebraic.
:::

::: proof
The arc belongs to an angle $s/r$ at the center, so $h = 2r\sin\frac{s}{2r}$. If $s$ is algebraic, then $\frac{s}{2r}$ is algebraic and not $0$. By @cor:dlwt-functions its sine is transcendental, and so is $h$.
:::

So if a circle has an algebraic radius and the end points of an arc on it have algebraic coordinates, then the arc has a transcendental length. The sector over the arc has the area $\frac{rs}{2}$, and this area is transcendental in the same case. No sector whose corners have algebraic coordinates can be changed into a square with ruler and compasses.

## The graph of the exponential function

::: proposition prop:dlwt-graph (One algebraic point) {lean="none: it rests on the theorem of this chapter"}
The only point $(x, y) \in \mathbb{C}^2$ with $y = e^x$ and with both coordinates algebraic is $(0, 1)$.
:::

::: proof
The point $(0, 1)$ is on the graph. If $x \neq 0$ is algebraic, then $y = e^x$ is transcendental.
:::

A line or a parabola with rational coefficients contains infinitely many points with rational coordinates. The graph in @fig:dlwt-curve passes near many such points and meets one of them.

::: figure fig:dlwt-curve {fig=t8-dlwt-curve width=0.7}
The graph of $y = e^x$ and the points of the grid with the step $\frac18$. The graph contains one point with algebraic coordinates, the point $(0, 1)$. The point $(\frac34, \frac{17}{8})$ is at a vertical distance of $0.008$ from it, and it is not on the graph.
:::

The proposition is about both coordinates. There are many points with one algebraic coordinate: for each algebraic $x$ there is a point above it, and for each algebraic $y \neq 0$ there are points at each value of $\log y$.

::: example ex:dlwt-fixed-point (The fixed point of the cosine)
The equation $\cos x = x$ has one real solution, $x = 0.73908\ldots$ It is not $0$. If it is algebraic, then $\cos x$ is transcendental and not equal to $x$. So the solution is transcendental. We did not need any formula for it. The same argument works for each equation $P(x, e^x) = 0$ or $P(x, e^{ix}) = 0$ with algebraic coefficients, if each algebraic $x \neq 0$ leaves a nonzero polynomial in the exponential.
:::

::: check chk:dlwt-consequences
1. Which of these numbers are transcendental by the theorem: $e^{1/2} - e^{-1/2}$, $\ \sin^21 + \cos^21$, $\ e^{\log3}$, $\ \sin1\cos1$?
2. Is $\sin(\pi^2)$ covered by the corollary?
3. An arc on the unit circle has a chord of length $1$. What is its length $s$, and why is $s$ transcendental?
:::
