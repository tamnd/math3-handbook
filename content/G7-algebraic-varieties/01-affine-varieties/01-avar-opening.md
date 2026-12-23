---
title: A curve and its functions
---

In this book $k$ is an algebraically closed field, of any characteristic, unless the text says otherwise. In this section
$$ C = V(y^2 - x^3 - x^2) \subseteq k^2 $$
is the curve of @fig:avar-opening. It is called the nodal cubic, and it comes back in most chapters.

## The points of the curve

A line $y = tx$ through the origin meets $C$ where $t^2x^2 = x^3 + x^2$, that is, where $x = 0$ or $x = t^2 - 1$. So each slope $t$ gives one point
$$ \varphi(t) = (t^2 - 1, \; t(t^2 - 1)) = (t^2 - 1, \; t^3 - t) . $$ {#eq:avar-node-map}
For $t = 2$ this is $(3, 6)$, and $36 = 27 + 9$.

::: proposition prop:avar-node-points (The points of the nodal cubic)
The map $\varphi$ sends $k$ onto $C$. A point $(a, b) \in C$ with $a \neq 0$ comes from the one value $t = b/a$. The only point with $a = 0$ is the origin, and it comes from $t = 1$ and $t = -1$.
:::

::: proof
The point $\varphi(t)$ lies on $C$, since $(t^3 - t)^2 = t^2(t^2 - 1)^2$ and $x^3 + x^2 = x^2(x + 1) = (t^2 - 1)^2t^2$ at $x = t^2 - 1$. Let $(a, b) \in C$ with $a \neq 0$, and put $t = b/a$. Dividing $b^2 = a^3 + a^2$ by $a^2$ gives $t^2 = a + 1$. So $a = t^2 - 1$ and $b = ta = t^3 - t$, which is $\varphi(t) = (a, b)$. Conversely, $\varphi(s) = (a, b)$ with $a \neq 0$ gives $s = b/a$. If $a = 0$, then $b^2 = 0$, so $b = 0$, and $\varphi(t) = (0, 0)$ exactly when $t^2 = 1$.
:::

::: lean prop:avar-node-points
:::

If the characteristic of $k$ is not $2$, then $1 \neq -1$, and the curve passes through the origin twice. In characteristic $2$ we have $1 = -1$, and $\varphi$ is a bijection. Then the equation reads $(y + x)^2 = x^3$, so the coordinates $x$ and $y + x$ turn $C$ into the cuspidal cubic of @sec:avar-maps. A statement about "the node" needs characteristic different from $2$.

Over $\mathbb{C}$ the value $t = i$ gives the point $(-2, -2i)$, which the real picture does not show.

## The functions on the curve

A polynomial $f \in k[x, y]$ gives a function $C \to k$. Which polynomials give the function $0$? The multiples of $F = y^2 - x^3 - x^2$ do. We show that there are no others, and we find the ring of all these functions.

::: proposition prop:avar-node-ring (The functions on the nodal cubic) {lean="none: the ideal of the nodal cubic and the image ring k[t^2 - 1, t^3 - t] need a computation with polynomial ideals and subrings that Mathlib does not give as a short proof"}
1. The ideal of all polynomials that vanish on $C$ is $(F)$.
2. The map $f \mapsto f(t^2 - 1, t^3 - t)$ induces an isomorphism from $k[x, y]/(F)$ to the subring $R = k[t^2 - 1, \, t^3 - t]$ of $k[t]$.
3. $R$ consists of the polynomials $u(t^2) + t\,w(t^2)$ with $u, w \in k[z]$ and $w(1) = 0$.
:::

::: proof
Let $\alpha : k[x, y] \to k[t]$ be the substitution $f \mapsto f(t^2 - 1, t^3 - t)$. As a polynomial in $y$, $F$ is monic of degree $2$. Division with remainder gives $f = qF + r_0(x) + r_1(x)y$, so
$$ \alpha(f) = r_0(t^2 - 1) + t\,(t^2 - 1)\,r_1(t^2 - 1) . $$ {#eq:avar-node-image}
The first term has only even powers of $t$, and the second has only odd powers. So $\alpha(f) = 0$ holds only for $r_0 = r_1 = 0$, that is, for $f \in (F)$. Hence the kernel of $\alpha$ is $(F)$, which proves part 2. In @eq:avar-node-image, $r_0(z - 1)$ is any polynomial $u(z)$, and $(z - 1)r_1(z - 1)$ is any polynomial $w(z)$ with $w(1) = 0$. This is part 3.

By @prop:avar-node-points, $f$ vanishes on $C$ exactly when the polynomial $\alpha(f)$ in $t$ has the value $0$ at every element of $k$. An algebraically closed field is infinite, so this means $\alpha(f) = 0$ (A4, @thm:pring-roots). This proves part 1.
:::

The function $t$ is missing from $R$, since here $w = 1$ and $w(1) \neq 0$.

What does $R$ know about the crossing? For $g = u(t^2) + t\,w(t^2)$ we have $g(1) - g(-1) = 2w(1)$. So in characteristic different from $2$
$$ R = \{ g \in k[t] : g(1) = g(-1) \} . $$ {#eq:avar-node-condition}
A polynomial in $t$ is a function on the curve exactly when it cannot tell the two values of $t$ at the node apart. In characteristic $2$ this condition is empty.

::: example ex:avar-node-maximal (Points as maximal ideals)
Let $p = (a, b)$ be a point of $C$. The functions $g \in R$ with the value $0$ at $p$ form an ideal $\mathfrak{m}_p$, the kernel of a surjective homomorphism $R \to k$. So $\mathfrak{m}_p$ is a maximal ideal. In the larger ring $k[t]$ the maximal ideals $(t - 1)$ and $(t + 1)$ are different when the characteristic is not $2$. But $(t - 1) \cap R = (t + 1) \cap R = \mathfrak{m}_{(0, 0)}$ by @eq:avar-node-condition. So two maximal ideals of $k[t]$ lie over one of $R$, and this records that two points of the line are glued. The ring $k[t]$ is integral over $R$, since $t$ is a root of $z^2 - t^2$ with $t^2 \in R$, so this is a case of lying over (A7, @thm:intx-lying-over).
:::

@sec:avar-dictionary proves that every maximal ideal of such a ring is $\mathfrak{m}_p$ for one point $p$.

::: check chk:avar-opening
1. Let $k = \mathbb{C}$. Find the values of $t$ for the points $(8, -24)$ and $(-1, 0)$ of $C$.
2. Which of $t^3$, $t^3 - t$, $t^4 + 5$ and $t^5 - t^3$ lie in $R$?
3. Which lines through the origin meet $C$ only in the origin?
:::
