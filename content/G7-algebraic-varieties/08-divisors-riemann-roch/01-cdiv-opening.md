---
title: Zeros and poles
---

## Functions on the line

Let $t$ be the coordinate of $\mathbb{A}^1 \subseteq \mathbb{P}^1$, and let $f \in k(t)$ be a nonzero [[rational-function|rational function]]. Over the algebraically closed field $k$ it is a constant times a product of factors $(t - a)^{n_a}$ with integers $n_a$. We call $n_a$ the order of $f$ at the point $a$. If $n_a > 0$, then $f$ has a zero of order $n_a$ at $a$. If $n_a < 0$, it has a pole of order $-n_a$. At the point $\infty = [1 : 0]$ we use the coordinate $u = 1/t$. Since $t - a = u^{-1}(1 - au)$, the order of $f$ at $\infty$ is $-\sum_a n_a$.

So the orders at all points of $\mathbb{P}^1$ have the sum $0$: a rational function has as many zeros as poles, when each is counted with its order. In the function of @fig:cdiv-opening the point $\infty$ is needed for the balance.

Nothing else restricts the orders. Choose finitely many points of $\mathbb{P}^1$, and choose integers for them with the sum $0$. Then the product of the $(t - a)^{n_a}$ over the chosen points $a \ne \infty$ has these orders, also at $\infty$. Two functions with the same orders have a quotient of order $0$ everywhere. This quotient is a constant.

| Function | Zeros | Poles | Sum of the orders |
| --- | --- | --- | --- |
| $t$ | $0$ | $\infty$ | $1 - 1$ |
| $1/(t^2 - t)$ | $\infty$ twice | $0$ and $1$ | $2 - 1 - 1$ |
| $t^2(t - 2)/(t - 1)$ | $0$ twice, $2$ | $1$, $\infty$ twice | $2 + 1 - 1 - 2$ |

## Functions on a cubic

Now let $\operatorname{char} k \ne 2$, and let $C \subseteq \mathbb{P}^2$ be the projective closure of the curve $y^2 = x^3 - x$. Its equation is $y^2z = x^3 - xz^2$. It has exactly one point with $z = 0$, namely $O = [0 : 1 : 0]$. The other points form the affine curve $U = C \setminus \{ O \}$. We look for a function on $C$ that has one pole, at $O$, of order $1$.

*Orders at $O$.* In the affine piece $y = 1$ the curve has the equation $z = x^3 - xz^2$. To avoid confusion we write $w$ for $x/y$ and $v$ for $z/y$. Then
$$ v \, (1 + wv) = w^3 . $$ {#eq:cdiv-cubic-infinity}
The point $O$ is $w = v = 0$, and $1 + wv$ is not $0$ there. So $v$ is $w^3$ times a function without zero or pole at $O$. The function $w$ is a coordinate of the curve near $O$, as $u$ was on the line near $\infty$. Hence $v$ has a zero of order $3$, and the functions
$$ x = \frac{w}{v} , \qquad y = \frac{1}{v} $$ {#eq:cdiv-cubic-orders}
have poles of order $2$ and $3$ at $O$.

*All functions with poles only at $O$.* A function that is regular on $U$ lies in the coordinate ring $k[U] = k[x, y]/(y^2 - x^3 + x)$ (@thm:mrat-affine-regular). There we can replace $y^2$ by $x^3 - x$. So each such function is $P(x) + yQ(x)$ with polynomials $P$ and $Q$. If $P$ has degree $a$, then $P(x)$ has a pole of the even order $2a$ at $O$. If $Q$ has degree $b$, then $yQ(x)$ has a pole of the odd order $2b + 3$. The two orders are different, so the terms cannot cancel. The function has a pole of the larger one of the two orders. It is never $1$.

So no function on $C$ has a pole of order $1$ at $O$ and no other pole. The orders of the zeros and poles would balance, for example a zero at one point and a pole at another, and still there is no such function. In Section 8.3 the same follows for every other point of $C$.

## What decides?

::: figure fig:cdiv-gaps {fig=g7-cdiv-gaps width=0.95}
The orders of the poles at the point at infinity that functions without other poles have. On the line $n = 0, 1, 2, \dots$ all occur. On $y^2 = x^3 - x$ the order $1$ is missing. On $y^2 = x^5 - 1$ the orders $1$ and $3$ are missing, if $\operatorname{char} k \ne 2, 5$.
:::

@fig:cdiv-gaps compares three curves. On $y^2 = x^5 - 1$ the functions $x$ and $y$ have poles of order $2$ and $5$ at the one point at infinity, and the argument above gives the missing orders $1$ and $3$. We shall see that the *number* of missing orders does not depend on the point. It is a number that belongs to the curve, and we call it the genus. It is $0$ for the line, $1$ for the cubic, and $2$ for the third curve. The points of $C$ and the functions on $C$ are objects over any field $k$, and no picture of a surface with handles is needed.

A word about pictures. The real points of $y^2 = x^3 - x$ form an oval and a branch. This picture shows tangents and secants well. But it shows only a few of the points over $\mathbb{C}$, and nothing at all over $\overline{\mathbb{F}}_p$. When we count zeros of a function, we count points with coordinates in $k$.

::: check chk:cdiv-opening
1. Find the order of $(t^3 - 1)/t^5$ at every point of $\mathbb{P}^1$ for $k = \mathbb{C}$, and for a field $k$ of characteristic $3$.
2. Which function has zeros of order $1$ at $0$ and $1$ and a pole of order $2$ at $2$, and no other zero or pole on $\mathbb{P}^1$?
3. Which orders do $x^2$, $xy$ and $x^3 - y^2$ have at the point $O$ of $y^2 = x^3 - x$?
:::
