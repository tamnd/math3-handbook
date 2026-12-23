---
title: How far is a group element from 1?
---

In the integers with the steps $\pm 1$, the number $n$ is $|n|$ steps from $0$. With the steps $\pm 2$ and $\pm 3$ you can go faster, but how much faster?

::: example ex:wmet-two-three (Steps of size 2 and 3)
Let $\ell(n)$ be the least number of steps $\pm 2$, $\pm 3$ from $0$ to $n$. Then $\ell(0) = 0$, $\ell(1) = 2$, $\ell(-n) = \ell(n)$ and
$$ \ell(n) = \left\lceil \frac{n}{3} \right\rceil \quad \text{for } n \ge 2 . $$ {#eq:wmet-two-three}
A sum of $k$ steps is at most $3k$, so $\ell(n) \ge k$ for $k = \lceil n/3 \rceil$. For the other direction, $n$ is $3k$, $3k - 1$ or $3k - 2$. Take $k$ steps $3$, and replace none, one or two of them by steps $2$. This needs $k \ge 2$ in the last case, which holds since $n \ge 2$. For $n = 1$ one step is not enough, and $1 = 3 - 2$.
:::

So for all $n$ the two distances from $0$ satisfy $\frac13 |n| \le \ell(n) \le 2 |n|$. The generators change the distance only up to a constant factor. @prop:wmet-change-generators proves this for each group.

## Two ways to grow

How many group elements can you reach in $n$ steps? For $\mathbb{Z}$ with the step $1$ there are $2n + 1$, and with the steps $2$ and $3$ there are $6n + 1$ for $n \ge 2$. For two generators the answer depends on the group (@fig:wmet-balls).

::: figure fig:wmet-balls {fig=g17-wmet-balls width=0.95}
The balls of radius $3$ about $1$ in two Cayley graphs, with edges from $g$ to $gs$. (a) $\mathbb{Z}^2$ with the generators $(1, 0)$, to the right, and $(0, 1)$, up: $25$ elements. (b) The free group $F_2$ with the generators $a$, to the right, and $b$, up: $53$ elements. The large dot is $1$, and the shade of a dot shows its distance from $1$.
:::

::: example ex:wmet-first-balls (The balls of the plane and of the free group)
In $\mathbb{Z}^2$ with the generators $(1, 0)$ and $(0, 1)$, the point $(p, q)$ is $|p| + |q|$ steps from $0$. For $k \ge 1$ there are $4k$ points with $|p| + |q| = k$. So at most $n$ steps from $0$ there are $1 + 4(1 + 2 + \dots + n) = 2n^2 + 2n + 1$ points.

In $F_2$ the elements at $k$ steps from $1$ are the reduced words of length $k$. There are $4 \cdot 3^{k-1}$ of them for $k \ge 1$, since the first letter has $4$ choices and each later letter has $3$. So at most $n$ steps from $1$ there are $1 + 4(1 + 3 + \dots + 3^{n-1}) = 2 \cdot 3^n - 1$ elements.
:::

For $n = 10$ the two numbers are $221$ and $118\,097$. Can other generators of $\mathbb{Z}^2$ turn the polynomial into an exponential function? They cannot, again by @prop:wmet-change-generators. Chapter 3 studies the growth of balls, and Chapter 2 asks which other facts survive when you look from far away.

::: check chk:wmet-opening
1. Find a shortest walk from $0$ to $10$ with steps $\pm 2$ and $\pm 3$.
2. How many elements of $F_2$ are exactly $4$ steps from $1$?
3. With the steps $\pm 1$ and $\pm 5$, how many steps do you need from $0$ to $13$?
:::
