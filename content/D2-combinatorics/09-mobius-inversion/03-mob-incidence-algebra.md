---
title: The incidence algebra
---

A function of two variables on a finite poset, with the value 0 when the first variable is not below the second, is a square matrix with many zeros. If the elements are listed so that each one comes after the elements below it, the matrix is upper triangular. The product of two such matrices is again of this form, and the sums in the product run over intervals. This section turns these remarks into an algebra.

## Functions on intervals

::: definition def:mob-incidence-algebra (Incidence algebra)
Let $P$ be a locally finite poset. The **incidence algebra** $I(P)$ is the set of the functions $f$ that give a rational number $f(s, t)$ to each pair $s \le t$ in $P$. Two functions are added value by value, and their convolution is
$$ (f g)(s, t) = \sum_{s \le u \le t} f(s, u) \, g(u, t) . $$ {#eq:mob-convolution}
:::

::: lean def:mob-incidence-algebra
:::

The sum in @eq:mob-convolution runs over the interval $[s, t]$, which is finite, so $f g$ is again in $I(P)$. Convolution is associative: both $(f g) h$ and $f (g h)$ give at $(s, t)$ the sum of $f(s, u) g(u, v) h(v, t)$ over the pairs $s \le u \le v \le t$. It distributes over the sum, and it is not commutative in general. The function
$$ \delta(s, t) = \begin{cases} 1 & \text{if } s = t, \\ 0 & \text{if } s < t \end{cases} $$
satisfies $\delta f = f \delta = f$ for each $f$, so it is the identity of $I(P)$.

For a finite poset, list the elements as $s_1, \dots, s_N$ so that $s_i < s_j$ implies $i < j$. Such a list exists: put first a minimal element, then a minimal element of the rest, and so on. A function $f \in I(P)$ is then the $N \times N$ matrix with the entry $f(s_i, s_j)$ when $s_i \le s_j$ and 0 otherwise. This matrix is upper triangular, and by @eq:mob-convolution the convolution is the [[matrix-product|matrix product]] of A1. So $I(P)$ is an algebra of upper triangular matrices with a fixed pattern of zeros.

## The zeta function

::: definition def:mob-zeta (Zeta function)
The **zeta function** of a locally finite poset $P$ is the function $\zeta \in I(P)$ with $\zeta(s, t) = 1$ for all $s \le t$.
:::

::: lean def:mob-zeta
:::

The matrix of $\zeta$ has a 1 wherever the order allows one. Its powers count chains. A multichain from $s$ to $t$ of length $k$ is a sequence $s = u_0 \le u_1 \le \dots \le u_k = t$, in which repetitions are allowed.

::: proposition prop:mob-zeta-powers (Powers of the zeta function) {lean="none: this library has only the square of the zeta function, not the general powers"}
Let $s \le t$ in a locally finite poset, and let $k \ge 1$.

1. $\zeta^k(s, t)$ is the number of multichains $s = u_0 \le u_1 \le \dots \le u_k = t$. In particular $\zeta^2(s, t)$ is the number of elements of $[s, t]$.
2. $(\zeta - \delta)^k(s, t)$ is the number of chains $s = u_0 < u_1 < \dots < u_k = t$.
:::

::: proof
By @eq:mob-convolution and induction on $k$, $f^k(s, t)$ is the sum of $f(u_0, u_1) f(u_1, u_2) \cdots f(u_{k-1}, u_k)$ over the multichains of length $k$ from $s$ to $t$. For $f = \zeta$ each term is 1. For $f = \zeta - \delta$ each term is 1 when all the steps are strict and 0 otherwise. A multichain $s \le u \le t$ of length 2 is a choice of $u \in [s, t]$.
:::

## Invertible functions

::: theorem thm:mob-incidence-inverse (Invertible functions) {lean="none: this library has only the inverse of the zeta function, not the criterion for a general function"}
Let $P$ be a locally finite poset and $f \in I(P)$. Then $f$ has an inverse in $I(P)$ if and only if $f(s, s) \ne 0$ for each $s \in P$. The inverse $g$ is unique, with $f g = g f = \delta$, and its values follow from $g(s, s) = 1/f(s, s)$ and
$$ g(s, t) = -\frac{1}{f(s, s)} \sum_{s < u \le t} f(s, u) \, g(u, t) \quad \text{for } s < t . $$ {#eq:mob-inverse}
:::

::: proof
If $f g = \delta$, then $f(s, s) g(s, s) = (f g)(s, s) = 1$, so $f(s, s) \ne 0$.

Now let $f(s, s) \ne 0$ for all $s$. Define $g(s, t)$ by @eq:mob-inverse, by induction on the number of elements of $[s, t]$. The right side uses only $g(u, t)$ with $[u, t] \subset [s, t]$, which are already defined. The equation @eq:mob-inverse says $(f g)(s, t) = 0$ for $s < t$, and $g(s, s) = 1/f(s, s)$ says $(f g)(s, s) = 1$. So $f g = \delta$. In the same way, a recursion on the left side gives an $h$ with $h f = \delta$. Then $h = h (f g) = (h f) g = g$, so $g$ is a two-sided inverse. If $g'$ is another inverse, then $g' = g' (f g) = (g' f) g = g$.
:::

For a finite poset the theorem is a fact of A1 seen anew: an upper triangular matrix is invertible exactly when its diagonal has no zero, and the inverse is again upper triangular. The new point is that the inverse has the same pattern of zeros, so it lies in $I(P)$, and that the formula works for infinite posets.

::: example ex:mob-zeta-d12 (The zeta matrix of the divisors of 12)
List the divisors of 12 as $1, 2, 3, 4, 6, 12$. Then $\zeta$ is the left matrix of @fig:mob-incidence-matrix. Its inverse, the right matrix, follows row by row from @eq:mob-inverse with $f = \zeta$. The next section names it.
:::

::: figure fig:mob-incidence-matrix {fig=d2-mob-incidence-matrix width=1.0}
The zeta function and its inverse on the divisors of 12, as $6 \times 6$ matrices with the rows and columns in the order $1, 2, 3, 4, 6, 12$. The entries outside the intervals are 0 and are left blank. The coloured entries of the inverse are the values $\mu(1, d)$, the classical Möbius numbers $1, -1, -1, 0, 1, 0$.
:::

::: check chk:mob-incidence
1. Compute $\zeta^2(1, 12)$ and $(\zeta - \delta)^2(1, 12)$ in $D_{12}$, and list the chains that the second number counts.
2. Let $P$ be the chain $C_n$. What is $\zeta^k(0, n)$?
3. On the chain $C_n$, let $f(i, i) = 1$, $f(i, i + 1) = -1$ and $f(i, j) = 0$ for $j \ge i + 2$. Check that $\zeta f = \delta$.
:::
