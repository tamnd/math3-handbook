---
title: Zeros and poles
---

The examples of this section are functions and differentials from Chapters 1 to 3. For each we list the points where the order is not $0$, with the orders as coefficients. When a point of $\mathbb{P}^1$ or of a torus is given by a number $a$, we write it $[a]$ in such a list, so that $[1] - [0]$ is a formal difference of two points and not a number. The point $\infty$ needs no brackets.

## Rational functions

On $\mathbb{P}^1$ the function $z$ has a simple zero at $0$ and a simple pole at $\infty$. We write
$$ \operatorname{div} z = [0] - \infty . $$
A rational function $f = c \, (z - a_1) \cdots (z - a_m)/((z - b_1) \cdots (z - b_n))$ in lowest terms, with $c \neq 0$, has the zeros $a_j$, the poles $b_k$ and the order $n - m$ at $\infty$ (@prop:rsurf-sphere-functions). So
$$ \operatorname{div} f = [a_1] + \dots + [a_m] - [b_1] - \dots - [b_n] + (n - m) \, \infty . $$ {#eq:divl-rational-divisor}
The coefficients add up to $0$. The list determines $f$ up to the factor $c$. Conversely, each list of points with integer coefficients of sum $0$ comes from a rational function: multiply powers of $z - a$ for the finite points $a$ of the list, and the coefficient at $\infty$ is then right too.

## Elliptic functions

On a torus $\mathbb{C}/\Lambda$ the function $\wp$ has a double pole at $[0]$ and no other pole. For $c \in \mathbb{C}$ the function $\wp - c$ has two zeros by @thm:ell-zeros-poles, and since $\wp$ is even, they are $[a]$ and $[-a]$ for some $a$. So
$$ \operatorname{div}(\wp - \wp(a)) = [a] + [-a] - 2 [0] , \qquad a \notin \Lambda . $$ {#eq:divl-wp}
If $2a \in \Lambda$, the two zeros are the same point, a double zero (@fig:divl-wp-divisor). There are three such points, the half periods. They are the zeros of $\wp'$, so $\operatorname{div} \wp' = [\frac{\omega_1}{2}] + [\frac{\omega_2}{2}] + [\frac{\omega_1 + \omega_2}{2}] - 3 [0]$.

::: figure fig:divl-wp-divisor {fig=g6-divl-wp-divisor width=0.9}
The divisor of $\wp - e$ in a parallelogram of $\Lambda$ with $0$ at its centre. The pole at $0$ is a square, marked $-2$, and the zeros are dots. (a) For most values $e$ there are two simple zeros $a$ and $-a$. (b) For $e = \wp(\frac{\omega_1}{2})$ the half period $\frac{\omega_1}{2}$ is a double zero. The points $\frac{\omega_1}{2}$ and $-\frac{\omega_1}{2}$ on opposite sides are the same point of the torus.
:::

Here the coefficients add up to $0$ again, but this is not enough for a function. No elliptic function has one simple zero and one simple pole (@cor:ell-no-order-one). In @eq:divl-wp the zeros $a$ and $-a$ also have the sum $0$ in $\mathbb{C}/\Lambda$. By Abel's relation (@thm:ell-abel) this holds for every nonconstant elliptic function: the sum of the zeros minus the sum of the poles is $0$ in $\mathbb{C}/\Lambda$.

## A surface of genus 2

Let $X$ be the compact surface $y^2 = x^5 - 1$, with the one point $\infty$ over $x = \infty$. Let $P_\pm = (0, \pm i)$ and $Q_k = (\zeta^k, 0)$ for $k = 0, \dots, 4$, where $\zeta = e^{2 \pi i/5}$. At $P_\pm$ the function $x$ is a chart. At $Q_k$ the function $y$ is a chart, and $x - \zeta^k$ has a double zero there. At $\infty$ the function $v$ of @eq:rsurf-second-chart is a chart, and $u = 1/x$ has a double zero since $v^2 = u - u^6$. So $x = 1/u$ has order $-2$ and $y = v/u^3$ has order $1 - 6 = -5$. This gives the divisors of @fig:divl-opening:
$$ \operatorname{div} x = P_+ + P_- - 2 \infty , \qquad \operatorname{div} y = Q_0 + Q_1 + Q_2 + Q_3 + Q_4 - 5 \infty . $$ {#eq:divl-xy}
In both the coefficients add up to $0$, as @thm:brc-degree demands: a nonconstant function takes the values $0$ and $\infty$ equally often.

Differentials have divisors too. The differential $dx$ is $2y \, dy/(5 x^4)$ near $Q_k$, with a simple zero. By @eq:sdf-order-df it has order $-3$ at $\infty$, and it has no other zeros or poles. So
$$ \operatorname{div}(dx) = Q_0 + Q_1 + Q_2 + Q_3 + Q_4 - 3 \infty , \qquad \operatorname{div} \Big( \frac{dx}{y} \Big) = 2 \infty . $$ {#eq:divl-dx}
Both have the degree $2 = 2g - 2$ of @thm:sdf-degree, and their difference is $\operatorname{div} y$.

## The two questions

On $\mathbb{P}^1$ a list of points with coefficients of sum $0$ always comes from a function. On a torus one more condition appears. On $X$ the list $P_+ - \infty$ comes from no function, since a function with one simple pole would make $X$ biholomorphic to $\mathbb{P}^1$ (@cor:brc-simple-pole). So the first question is which lists are the divisors of functions. The second question is how large the space of the functions with at most given poles is. For example, on $\mathbb{P}^1$ the functions with at most a pole of order $2$ at $\infty$ are the polynomials of degree at most $2$, a space of dimension $3$. On $X$ they are the $a + b x$, a space of dimension $2$, as Section 5.3 shows. This chapter sets up the language for both questions and answers them for the sphere and the torus. For all compact surfaces, Chapter 6 answers the second question up to a second term, and Chapter 7 answers the first.

::: check chk:divl-examples
1. Write the divisor of $z^2/(z - 1)$ on $\mathbb{P}^1$, and find a function with the divisor $2 [i] - [0] - \infty$.
2. Find the divisor of $1/x$ and of $x^2/y$ on $y^2 = x^5 - 1$.
3. Find the divisor of $x \, dx/y$ on $y^2 = x^5 - 1$.
:::
