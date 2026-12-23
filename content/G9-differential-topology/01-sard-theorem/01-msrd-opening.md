---
title: Can a function climb with its derivative zero?
---

Let $f \colon M \to N$ be a map of class $C^1$ between smooth manifolds. As in G4, a point $p \in M$ is critical if the differential $df_p$ is not onto, and the image of a critical point is a [[critical-value-smooth-map|critical value]] (@def:sie-critical-point, @def:sie-regular-value). For a real function, critical means $df_p = 0$.

## One variable

::: example ex:msrd-circle (A circle of critical points)
Let $f(x, y) = (x^2 + y^2 - 1)^2$. Then $df = 4(x^2 + y^2 - 1)(x \, dx + y \, dy)$. The critical points are the origin and all points of the unit circle. There are only two critical values: $f = 1$ at the origin and $f = 0$ on the circle.
:::

So we must count values and not points. Take a function $f \colon [a, b] \to \mathbb{R}$ of class $C^1$, and let $\varepsilon > 0$. The derivative is uniformly continuous. So there is a $\delta > 0$ such that $|f'| \leq \varepsilon$ on each interval of length at most $\delta$ that contains a critical point. Cut $[a, b]$ into $s$ intervals of length $(b - a)/s \leq \delta$. An interval with a critical point has an image of length at most $\varepsilon(b - a)/s$. So these images have the total length at most
$$ s \cdot \varepsilon \, \frac{b - a}{s} = \varepsilon(b - a) . $$ {#eq:msrd-line}
So the critical values have measure zero. They need not be countable.

::: example ex:msrd-uncountable (Uncountably many critical values)
Let $K$ be the middle thirds Cantor set. By @prop:pou-zero-set there is a smooth function $w \colon \mathbb{R} \to [0, 1]$ that is $0$ exactly on $K$. Let $W(x) = \int_0^x w(t) \, dt$. The critical points of the smooth function $W$ are the points of $K$. If $x < y$, then the interval $(x, y)$ contains a point outside $K$, since $K$ contains no interval. So $w$ is positive on some subinterval, and $W(x) < W(y)$. Hence $W$ is injective, and its critical values are uncountably many (@thm:cpt-cantor-set).
:::

## Two variables

Try the same count for a function of class $C^1$ on the unit square, with $s^2$ squares of side $1/s$. The image of a square with a critical point has length at most $\varepsilon\sqrt{2}/s$ if $s$ is large. The sum over all squares is $\varepsilon\sqrt{2} \, s$, and $s$ goes to infinity.

With two derivatives the count is better. Let $f$ be of class $C^2$ and $df_p = 0$. By Taylor's formula (@thm:taylor-higher-order-rn) there is a constant $c$ with $|f(q) - f(p)| \leq c|q - p|^2$ near $p$. So a square with a critical point has an image of length at most $4c/s^2$, and the sum is at most $4c$. This is still not zero. But we need only the values at critical points. Let $q = p + v$ be critical too. The first derivatives of $f$ are $0$ at $p$ and at $q$. With the matrix $D^2f(p)$ of the second derivatives, Taylor's formula for $\nabla f$ and for $f$ gives
$$ 0 = \nabla f(q) = D^2f(p)v + o(|v|) , \qquad f(q) - f(p) = \tfrac12 v \cdot D^2f(p)v + o(|v|^2) = o(|v|^2) . $$
The error terms are uniform on the unit square, because the second derivatives are uniformly continuous. So if $s$ is large, the critical points in one small square have values in an interval of length $\varepsilon/s^2$. The sum is at most $\varepsilon$, and the critical values of a function of class $C^2$ on the plane have measure zero.

## Three variables

The difficulty starts with the third order. In space there are $s^3$ cubes, and we would like to have
$$ |f(q) - f(p)| \leq \varepsilon |q - p|^3 \qquad \text{for critical points } p \text{ and } q \text{ near each other.} $$ {#eq:msrd-wish}
But three derivatives do not give this estimate.

::: example ex:msrd-third-order (Pairs of critical points)
Let $b(y) = y^8\bigl(2 + \sin\frac1y\bigr)$ and $b(0) = 0$. This function is of class $C^3$, and so is $f(x, y, z) = x^3 - 3b(y)x$. We have $b'(y) = y^6\bigl(8y(2 + \sin\frac1y) - \cos\frac1y\bigr)$. The bracket changes its sign infinitely often as $y \to 0$, so there are points $y_n \to 0$ with $y_n > 0$ and $b'(y_n) = 0$. Let $a_n = \sqrt{b(y_n)}$. Then the points $(a_n, y_n, 0)$ and $(-a_n, y_n, 0)$ are critical, and their values are $-2a_n^3$ and $2a_n^3$. The distance is $2a_n$, and the values differ by $4a_n^3 = \frac12(2a_n)^3$. So @eq:msrd-wish is false near the origin for $\varepsilon < \frac12$.
:::

So for three or more variables we cannot treat the critical points as one set. @sec:msrd-flat cuts such a set into countably many pieces, and along each piece we get the estimate that we need.

In general, a map from $\mathbb{R}^m$ to $\mathbb{R}^n$ has $s^m$ cubes of side $1/s$. If the images of the bad cubes have a diameter near $s^{-k}$, then their volumes are near $s^{-kn}$. The sum stays bounded if $kn \geq m$. For a function, $n = 1$, we expect to need $m$ derivatives.

## What this chapter adds to G4

Sard's theorem (@thm:pou-sard) says that the critical values of a smooth map have measure zero. Its proof in G4 uses up a derivative at each change of coordinates, so it needs more derivatives than the theorem does. In this chapter $k \geq m - n + 1$ derivatives are enough if $m \geq n$, and one derivative is enough if $m < n$ (@thm:msrd-morse-sard). @sec:msrd-sharp shows that one derivative fewer is not enough.

::: check chk:msrd-opening
1. Find the critical points and the critical values of $f(x, y) = x^2(y - 1)$.
2. The Cantor function (N3, Chapter 12) is constant on each gap of $K$ and maps $K$ onto $[0, 1]$. Why does this not contradict the count @eq:msrd-line?
3. Let $f \colon \mathbb{R}^2 \to \mathbb{R}$ be of class $C^1$ with finitely many critical values. Can its critical points form an open set that is not empty?
:::
