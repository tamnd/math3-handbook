---
title: Sums and products of roots of unity
---

Draw the five fifth roots of unity as arrows from $0$, and add them as vectors, head to tail. The walk ends at its start (@fig:unity-sum-zero). So the sum of the five numbers is $0$. The same is true for each $n \ge 2$.

::: figure fig:unity-sum-zero {fig=s23-unity-sum-zero width=0.75}
(a) The fifth roots of unity as arrows from $0$. (b) The same arrows head to tail. Each arrow is the one before it turned by $72^\circ$, the path is a regular pentagon, and it closes at $0$.
:::

::: theorem thm:uni-sum-zero (The roots of unity add up to zero)
Let $n \ge 2$, and let $\omega$ be as in @eq:uni-omega. Then
$$ 1 + \omega + \omega^2 + \dots + \omega^{n - 1} = 0. $$ {#eq:uni-sum-zero}
:::

::: proof
Let $S$ be the sum. Multiply it by $\omega$:
$$ \omega S = \omega + \omega^2 + \dots + \omega^{n - 1} + \omega^n = \omega + \omega^2 + \dots + \omega^{n - 1} + 1 = S, $$
because $\omega^n = 1$. So $(\omega - 1)\,S = 0$. The angle of $\omega$ is $\frac{2\pi}{n}$, which lies strictly between $0$ and $2\pi$ for $n \ge 2$, so $\omega \ne 1$. A product of two complex numbers is $0$ only when one of them is $0$, because $|uv| = |u|\,|v|$. Thus $S = 0$.
:::

::: lean thm:uni-sum-zero
:::

The proof has a picture. Multiplication by $\omega$ turns the whole set of roots onto itself, so it turns the sum $S$ onto itself. A turn about $0$ by an angle strictly between $0$ and $2\pi$ moves every point except $0$. So $S = 0$.

The real and the imaginary parts of @eq:uni-sum-zero give two sums of cosines and sines:
$$ \sum_{k = 0}^{n - 1} \cos\frac{2\pi k}{n} = 0, \qquad \sum_{k = 0}^{n - 1} \sin\frac{2\pi k}{n} = 0 \qquad (n \ge 2). $$
For $n = 3$ the first one reads $1 - \frac{1}{2} - \frac{1}{2} = 0$.

The same proof works for sums of powers of $\omega$ with a fixed step.

::: proposition prop:uni-power-sums (Sums of powers)
Let $n \ge 1$ and let $m$ be a whole number. Then
$$ 1 + \omega^m + \omega^{2m} + \dots + \omega^{(n - 1)m} = \begin{cases} n & \text{if } n \text{ divides } m, \\ 0 & \text{otherwise.} \end{cases} $$
:::

::: proof
Let $\zeta = \omega^m$. If $n$ divides $m$, then $\zeta = 1$ by @prop:uni-powers, and each of the $n$ terms is $1$. Otherwise $\zeta \ne 1$ and $\zeta^n = (\omega^n)^m = 1$. As in the proof of @thm:uni-sum-zero, the sum $S$ satisfies $\zeta S = S$, so $S = 0$.
:::

::: lean prop:uni-power-sums
:::

::: example ex:uni-cos72
Compute $\cos 72^\circ$ exactly.

Take $n = 5$, so $\omega = \cos 72^\circ + i\sin 72^\circ$. Pair each root with its conjugate, $\overline{\omega} = \omega^4$ and $\overline{\omega^2} = \omega^3$, and let
$$ a = \omega + \omega^4 = 2\cos 72^\circ, \qquad b = \omega^2 + \omega^3 = 2\cos 144^\circ. $$
By @thm:uni-sum-zero, $1 + a + b = 0$, so $a + b = -1$. Multiply out, and use $\omega^5 = 1$:
$$ ab = \omega^3 + \omega^4 + \omega^6 + \omega^7 = \omega^3 + \omega^4 + \omega + \omega^2 = -1. $$
So $a$ and $b$ are the two roots of $t^2 + t - 1 = 0$, which are $\frac{-1 \pm \sqrt{5}}{2}$. Since $72^\circ < 90^\circ$, $a > 0$ (@fig:unity-cos72). Thus $a = \frac{\sqrt{5} - 1}{2}$, and
$$ \cos 72^\circ = \frac{\sqrt{5} - 1}{4} \approx 0.309. $$ {#eq:uni-cos72}
:::

::: figure fig:unity-cos72 {fig=s23-unity-cos72 width=0.55}
The sums $a = \omega + \omega^4$ and $b = \omega^2 + \omega^3$ of conjugate fifth roots of unity lie on the real axis. With $a + b = -1$ and $ab = -1$ they are the roots of $t^2 + t - 1 = 0$, so $a \approx 0.618$ and $b \approx -1.618$.
:::

## The product of the roots

::: proposition prop:uni-product (The product of the n-th roots of unity)
Let $n \ge 1$. The product of the $n$ different $n$-th roots of unity is $(-1)^{n - 1}$.
:::

::: proof
By @thm:uni-roots-of-unity the product is $\omega^0\,\omega^1 \cdots \omega^{n - 1} = \omega^{0 + 1 + \dots + (n - 1)} = \omega^{n(n - 1)/2}$. If $n$ is odd, $\frac{n - 1}{2}$ is a whole number and $\omega^{n(n - 1)/2} = (\omega^n)^{(n - 1)/2} = 1 = (-1)^{n - 1}$. If $n$ is even, $\omega^{n/2} = \cos\pi + i\sin\pi = -1$, and $\omega^{n(n - 1)/2} = (\omega^{n/2})^{n - 1} = (-1)^{n - 1}$.
:::

::: lean prop:uni-product
:::

For $n = 4$: $1 \cdot i \cdot (-1) \cdot (-i) = i^2 = -1 = (-1)^3$. A second proof pairs each root $z$ that is not real with its conjugate: $z\,\overline{z} = |z|^2 = 1$. What remains is the product of the real roots, $1$ for odd $n$ and $1 \cdot (-1) = -1$ for even $n$.

## Primitive roots of unity

The fourth roots of unity are $1, i, -1, -i$. The powers of $i$ are $i, -1, -i, 1$: all four of them. The powers of $-1$ are only $-1$ and $1$. So some roots of unity give all the others as powers, and some do not.

::: definition def:uni-primitive (Primitive root of unity)
Let $n \ge 1$. An $n$-th root of unity $\zeta$ is **primitive** if $\zeta^m \ne 1$ for $m = 1, 2, \dots, n - 1$. So $n$ is the smallest positive power of $\zeta$ that gives $1$.
:::

::: lean def:uni-primitive
:::

The number $i$ is a primitive fourth root of unity, and $-1$ is not, because $(-1)^2 = 1$. The number $\omega$ of @eq:uni-omega is a primitive $n$-th root of unity, because its powers $\omega, \omega^2, \dots, \omega^{n - 1}$ have the angles $\frac{2\pi}{n}, \dots, \frac{2\pi(n - 1)}{n}$, and none of them is $1$.

::: proposition prop:uni-primitive (Primitive roots)
Let $n \ge 1$.

1. If $\zeta$ is a primitive $n$-th root of unity, then $1, \zeta, \zeta^2, \dots, \zeta^{n - 1}$ are all the $n$-th roots of unity, each one once.
2. For $0 \le k \le n - 1$, the root $\omega^k$ is primitive exactly when $k$ and $n$ have no common factor greater than $1$.
:::

::: proof
1. Each power $\zeta^j$ is an $n$-th root of unity, because $(\zeta^j)^n = (\zeta^n)^j = 1$. Suppose $\zeta^j = \zeta^l$ with $0 \le j < l \le n - 1$. Then $\zeta^{l - j} = 1$ with $0 < l - j < n$, which is not possible for a primitive root. So the $n$ powers are different. There are only $n$ roots of unity (@thm:uni-roots-of-unity), so the powers are all of them.

2. By @prop:uni-powers, $(\omega^k)^m = \omega^{km}$ is $1$ exactly when $n$ divides $km$. Let $d$ be the greatest common factor of $k$ and $n$. If $d > 1$, take $m = \frac{n}{d}$. Then $1 \le m < n$ and $km = \frac{k}{d}\,n$ is a multiple of $n$, so $\omega^k$ is not primitive. If $d = 1$ and $n$ divides $km$, then $n$ divides $m$. This is a fact from the arithmetic of whole numbers: a number that divides a product and has no common factor with one factor divides the other factor. So the smallest $m \ge 1$ with $(\omega^k)^m = 1$ is $m = n$, and $\omega^k$ is primitive. @fig:unity-primitive shows both cases for $n = 12$.
:::

::: lean prop:uni-primitive
:::

::: figure fig:unity-primitive {fig=s23-unity-primitive width=1.0}
The twelfth roots of unity. (a) The primitive ones are $\omega$, $\omega^5$, $\omega^7$ and $\omega^{11}$, since $1$, $5$, $7$ and $11$ have no common factor with $12$. (b) The powers of $\omega^5$ visit all twelve points. (c) The powers of $\omega^4$ visit only three, because $(\omega^4)^3 = 1$.
:::

In @fig:unity-primitive (c), $\omega^4$ is a twelfth root of unity, but it is also a primitive cube root of unity. Each $n$-th root of unity is a primitive $d$-th root of unity for exactly one number $d$, and $d$ divides $n$ (@exr:uni-order-divides).

::: check chk:uni-sums
1. Compute $1 + i + i^2 + \dots + i^{99}$.
2. List the primitive eighth roots of unity in the form $a + bi$.
3. Compute the product of the three cube roots of unity in two ways.
:::
