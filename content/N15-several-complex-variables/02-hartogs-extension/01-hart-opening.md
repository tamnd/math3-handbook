---
title: A hole that closes itself
---

Let $\Omega \ne \mathbb{C}$ be a domain in the plane, and let $a$ be a point of its boundary. Then $\frac{1}{z - a}$ is holomorphic on $\Omega$ and has no extension to $a$. So a function of one variable can stop at any point.

## Three attempts

For two variables let us look for a function on the unit ball $B_2$ that is bad only at the origin.

*A quotient.* If $g(0, 0) = 0$, then $\frac1g$ is bad at the origin. But $g$ has other zeros close by. For $g = z^2 + w^3$, for example, each small $w$ gives two zeros $z = \pm \sqrt{-w^3}$. @exr:hsev-hurwitz shows that this always happens: for $n \ge 2$ the zero of a holomorphic function is never isolated.

*An essential singularity.* The function $e^{1/z}$ is worse than a pole, but it is bad on the same line $z = 0$.

*A series.* The sum $\sum_{k \ge 1} 2^{-k} \frac{1}{z - k w}$ has infinitely many lines of poles, and all of them go through the origin.

These functions are quotients, or are built from quotients. Could another construction give a function with one bad point?

## What the slices say

Suppose that $f$ is holomorphic on $B_2$ without the origin. Fix $z$ and look at the function $w \mapsto f(z, w)$ of one variable. For $z \ne 0$ the line of this $z$ does not meet the origin. So $f(z, \cdot)$ is holomorphic on the whole disc $\lvert w \rvert^2 < 1 - \lvert z \rvert^2$, and has a power series
$$ f(z, w) = \sum_{k \ge 0} a_k(z) w^k , \qquad a_k(z) = \frac{1}{2\pi i} \int_{\lvert \zeta \rvert = 1/2} \frac{f(z, \zeta)}{\zeta^{k+1}} \, d\zeta , \qquad 0 < \lvert z \rvert < \tfrac12 . $$ {#eq:hart-slices}
Only the line $z = 0$ meets the bad point.

Now look at the integral. The circle $\lvert \zeta \rvert = \frac12$ stays away from the origin. So the integral makes sense also for $z = 0$, and it depends on $z$ holomorphically for all $\lvert z \rvert < \frac12$. The good lines carry the coefficients $a_k$ over to the bad line.

For $\frac1z$ on the plane nothing like this is possible. There is only one line, and it contains the bad point.

This is the proof in short. It asks for one thing only: a circle in the bad line that can be moved to good lines, inside the set where $f$ is given. The next section makes a theorem from it, for sets that are much larger than a point.

::: check chk:hart-opening
1. Where in the ball $B_2$ is the function $\frac{1}{z^2 - w^2}$ not defined?
2. Let $f(z, w) = \frac{\sin z}{z}$ for $z \ne 0$. For which $k$ is the coefficient $a_k(z)$ in @eq:hart-slices not 0? What is its limit for $z \to 0$?
3. Why does the argument with @eq:hart-slices not work for a function on $B_2$ without the line $z = 0$?
:::
