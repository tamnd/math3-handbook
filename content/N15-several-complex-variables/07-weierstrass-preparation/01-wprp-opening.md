---
title: A function near a zero
---

Let $f$ be holomorphic near $0$ in the plane, not identically $0$, with $f(0) = 0$. Then $f(z) = z^k u(z)$ with a number $k \ge 1$ and a holomorphic function $u$ with $u(0) \ne 0$. For all questions on zeros and on division we can forget $u$. Each function is as good as a power of $z$.

What is the same statement for two variables? Take

$$ f(z, w) = e^w - 1 - w + z = z + \frac{w^2}{2} + \frac{w^3}{6} + \frac{w^4}{24} + \cdots . $$ {#eq:wprp-opening}

The set $f = 0$ is the graph $z = 1 + w - e^w$ over the $w$-line. We look at it from the other side: for a given small $z$, which $w$ belong to it? On the circle $|w| = 1$ we have

$$ |e^w - 1 - w| \ge \frac{1}{2} - \sum_{m \ge 3} \frac{1}{m!} = \frac12 - \left(e - \frac52\right) = 3 - e > 0.28 . $$

So for $|z| < 0.28$ the number $z$ is smaller there than $e^w - 1 - w$. By Rouché's theorem $f(z, \cdot)$ has as many zeros in the disc $|w| < 1$ as $f(0, \cdot)$, and these are two, with their orders. For $z \ne 0$ the two zeros are different, since $\partial f/\partial w = e^w - 1$ is $0$ in this disc only for $w = 0$, and $f(z, 0) = z$.

For $z = 0.1$ the zeros are $0.0332 \pm 0.4447i$, rounded. Neither of them is a holomorphic function of $z$ near $0$: if $z$ goes once around the circle in @fig:wprp-zeros, the two zeros change places. But the sum and the product of the two do not see this exchange. For $z = 0.1$ they are $0.0664$ and $0.1989$. If $w_1(z)$ and $w_2(z)$ are the zeros, then

$$ W(z, w) = (w - w_1(z))(w - w_2(z)) = w^2 + a_1(z) \, w + a_2(z) $$ {#eq:wprp-two-roots}

has the same zeros as $f$ in the disc, for each small $z$. If the coefficients $a_1 = -(w_1 + w_2)$ and $a_2 = w_1w_2$ are holomorphic, we have the polynomial that we looked for. We shall see in @sec:wprp-preparation that they are, and that

$$ a_1(z) = -\frac{2}{3}z + \frac{4}{135}z^2 + \frac{8}{8505}z^3 + \cdots, \qquad a_2(z) = 2z - \frac{1}{9}z^2 + 0 \cdot z^3 + \cdots . $$ {#eq:wprp-coefficients}

Not each function has finitely many zeros $w$ over each $z$. The function $zw$ vanishes on the whole $w$-line over $z = 0$. Here the coordinates are to blame, and the next section changes them.

::: check chk:wprp-opening
For $z = 0.1$, put $z$ into the terms of @eq:wprp-coefficients and compare with the sum and the product of the zeros. Why must $a_1(0) = a_2(0) = 0$ hold?
:::
