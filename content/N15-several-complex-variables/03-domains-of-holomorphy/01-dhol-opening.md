---
title: Where does a function stop?
---

The function $h$ of @eq:dhol-gap stops at the unit circle. Can we build such a function for each open set? We try it first with one boundary point at a time.

## One point at a time

Let $\Omega \subset \mathbb{C}$ be open and let $p$ be a point of its boundary. Then $\frac{1}{z - p}$ is holomorphic on $\Omega$ and is not bounded near $p$. So it does not extend to $p$. One function serves for one point. The function $h$ serves for all points of the circle at once.

In $\mathbb{C}^n$ the ball $B_n$ is a good first test. Write $\langle z, p \rangle = \sum_j z_j \bar p_j$, and let $\lvert p \rvert = 1$. By the inequality of Cauchy and Schwarz $\lvert \langle z, p \rangle \rvert < 1$ for $z \in B_n$, so
$$ f_p(z) = \frac{1}{1 - \langle z, p \rangle} $$ {#eq:dhol-pole}
is holomorphic on the ball. At $z = tp$ with $t < 1$ its value is $\frac{1}{1 - t}$. So $f_p$ does not extend to $p$. The poles of $f_p$ fill the complex hyperplane $\langle z, p \rangle = 1$. This hyperplane touches the ball at $p$ only: for $\lvert z \rvert \le 1$ the equation $\langle z, p \rangle = 1$ gives equality in the inequality of Cauchy and Schwarz, and so $z = p$.

Two questions stay open. Is there one function on the ball that stops at all points of the sphere? And for which other sets does each boundary point have a function like $f_p$?

## Sets without such a function

The complex hyperplane in @eq:dhol-pole must stay outside $\Omega$, because the poles must stay outside. This is harder for a set that is hollow. Take the shell $\frac12 < \lvert z \rvert < 1$ in $\mathbb{C}^2$ and a point $p$ of the inner sphere. Each complex line through $p$ meets the shell. So no function of the form $\frac{1}{1 - \langle z, q \rangle}$ has its poles at $p$ and is holomorphic on the shell. We know more from @cor:hart-isolated: every function on the shell extends to the ball. No formula can help at $p$.

The Hartogs figure
$$ H = \{ (z, w) \in \Delta^2 : \lvert z \rvert < a \text{ or } \lvert w \rvert > b \} , \qquad 0 < a, b < 1 , $$ {#eq:dhol-figure}
is the second example. By @thm:hart-figure all its functions extend to $\Delta^2$.

These two sets fail in the same way. All functions extend together, and to the same larger set. We could imagine a third kind of set: each single function extends somewhere, but the place depends on the function. The main theorem of this chapter says that this does not happen. Either one function stops at the whole boundary, or all functions extend together near some boundary point.

## What to look for

A test for $\Omega$ should not need all functions on $\Omega$, and not all boundary points either. The proof of @cor:hart-isolated gives a hint. There the values of $f$ on a circle fix the values inside. In particular, by the maximum principle,
$$ \lvert f(z, w) \rvert \le \max_{\lvert \zeta \rvert = c} \lvert f(z, \zeta) \rvert , \qquad \lvert w \rvert < c , $$
for the extended function $f$. The circle lies in $\Omega$, far from the boundary. The points $(z, w)$ inside the circle can come close to the boundary, or leave $\Omega$. A compact set controls the functions on a set that is not compact. We call this larger set the hull. Section 3.3 defines it, Section 3.4 extends functions from it, and Section 3.5 proves that nothing else can go wrong.

::: check chk:dhol-opening
1. Give a function on the bidisc $\Delta^2$ that is not bounded near the boundary point $(1, \frac12)$, and one for the boundary point $(i, -1)$.
2. For which complex lines through the point $p = (1, 0)$ is the intersection with the open ball $B_2$ empty?
3. The function $h(z) + h(w)$ with $h$ from @eq:dhol-gap is holomorphic on $\Delta^2$. Is it bounded near $(1, 0)$?
:::
