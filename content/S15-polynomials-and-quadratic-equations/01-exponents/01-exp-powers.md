---
title: Powers
---

A square with sides of 5 cm has the area $5 \times 5 = 25$ cm². A cube with edges of 5 cm has the volume $5 \times 5 \times 5 = 125$ cm³. In both cases we multiply a number by itself again and again. Products like these come up so often that they have a short name and a short notation.

::: definition def:exp-power (Power)
Let $a$ be a number and let $n$ be a whole number with $n \ge 1$. The $n$-th **power** of $a$ is the product of $n$ factors, each equal to $a$:
$$ a^n = \underbrace{a \cdot a \cdot \ldots \cdot a}_{n \text{ factors}}. $$
The number $a$ is the **base** of the power, and the number $n$ is its **exponent**.
:::

So $5^3 = 5 \cdot 5 \cdot 5 = 125$, with the base 5 and the exponent 3. The first power is the number itself: $a^1 = a$, a product with one factor. We read $a^n$ as "$a$ to the power $n$" or "$a$ to the $n$-th". The second power $a^2$ is the square of $a$, and the third power $a^3$ is the cube of $a$. These names come from the area of a square and the volume of a cube (@fig:exp-square-cube).

::: figure fig:exp-square-cube {fig=s15-exp-square-cube width=0.9}
(a) A square of side 3 holds $3^2 = 9$ unit squares. (b) A cube of edge 3 holds $3^3 = 27$ unit cubes: 3 layers of 9.
:::

The exponent counts factors, not terms. The sum $a + a + a$ is $3a$, but the product $a \cdot a \cdot a$ is $a^3$.

::: example ex:exp-compute
Compute the powers.

(a) $2^6 = 2 \cdot 2 \cdot 2 \cdot 2 \cdot 2 \cdot 2 = 64$.

(b) $10^4 = 10 \cdot 10 \cdot 10 \cdot 10 = 10\,000$. A power of 10 with the exponent $n$ is 1 followed by $n$ zeros.

(c) $\left(\frac{2}{3}\right)^3 = \frac{2}{3} \cdot \frac{2}{3} \cdot \frac{2}{3} = \frac{8}{27}$.

(d) $(0.1)^3 = 0.1 \cdot 0.1 \cdot 0.1 = 0.001$.

(e) $1^{50} = 1$ and $0^{7} = 0$, since each factor is 1, or each factor is 0.
:::

::: example ex:exp-not-power
The expression $2 \cdot 3 \cdot 3$ is not a power of one number in the sense of @def:exp-power, because its factors are not all equal. We can write it as $2 \cdot 3^2 = 18$. Also $3^4$ and $4^3$ are different numbers: $3^4 = 81$ and $4^3 = 64$. The base and the exponent cannot change places.
:::

## Powers of negative numbers

The base can be negative. Then the sign of the power depends on the exponent.

::: example ex:exp-negative-base
(a) $(-2)^2 = (-2)(-2) = 4$.

(b) $(-2)^3 = (-2)(-2)(-2) = 4 \cdot (-2) = -8$.

(c) $(-2)^4 = (-8)(-2) = 16$ and $(-2)^5 = 16 \cdot (-2) = -32$.
:::

The signs in @ex:exp-negative-base alternate: plus, minus, plus, minus (@fig:exp-signs). The next statement says that this always happens.

::: figure fig:exp-signs {fig=s15-exp-signs width=0.85}
The points $(n, (-2)^n)$ for $n = 1$ to $5$. The even exponents give points above the axis, and the odd exponents give points below it. The size doubles at each step.
:::

::: proposition prop:exp-sign (The sign of a power)
Let $a > 0$ and let $n \ge 1$ be a whole number. Then $(-a)^n = a^n$ when $n$ is even, and $(-a)^n = -a^n$ when $n$ is odd. In particular, the power of a negative number is positive for an even exponent and negative for an odd exponent.
:::

::: proof
The power $(-a)^n$ is a product of $n$ factors $-a$. Each factor is $(-1) \cdot a$. We reorder the factors, which is allowed by the commutative and associative laws:
$$ (-a)^n = \underbrace{(-1) \cdot \ldots \cdot (-1)}_{n \text{ factors}} \cdot \underbrace{a \cdot \ldots \cdot a}_{n \text{ factors}} = (-1)^n a^n. $$
Now we find $(-1)^n$. Group the factors $-1$ in pairs. Each pair gives $(-1)(-1) = 1$. If $n$ is even, all factors are in pairs, so $(-1)^n = 1$. If $n$ is odd, one factor $-1$ is left over, so $(-1)^n = 1 \cdot (-1) = -1$. Hence $(-a)^n = a^n$ for even $n$ and $(-a)^n = -a^n$ for odd $n$. Since $a^n > 0$ as a product of positive numbers, the last sentence follows.
:::

The proof also shows that the square of any number is never negative. If $a > 0$, then $a^2 > 0$; if $a < 0$, then $a^2 = (-a)^2 > 0$; and $0^2 = 0$. So $x^2 \ge 0$ for every number $x$, and $x^2 = 0$ only for $x = 0$. We use this fact many times in this book.

## Powers and the order of operations

In an expression, we compute powers before products and sums. The exponent belongs only to the symbol directly before it, unless brackets say otherwise. So $2 \cdot 3^2 = 2 \cdot 9 = 18$, but $(2 \cdot 3)^2 = 6^2 = 36$.

::: pitfall pit:exp-minus-square (Is $-3^2$ equal to 9?)
No. In $-3^2$ the exponent belongs to the 3 only. First square, then take the opposite: $-3^2 = -(3^2) = -9$. With brackets, $(-3)^2 = (-3)(-3) = 9$. In the same way, $-x^2$ means $-(x^2)$. For $x = -3$ it has the value $-(-3)^2 = -9$, not 9. When you put a negative number in place of a letter, write it in brackets.
:::

::: example ex:exp-order
Find the value of each expression for $x = -2$.

(a) $x^2 + 3x = (-2)^2 + 3(-2) = 4 - 6 = -2$.

(b) $-x^3 = -\left((-2)^3\right) = -(-8) = 8$.

(c) $(3x)^2 = (-6)^2 = 36$, but $3x^2 = 3 \cdot 4 = 12$.

(d) $2x^4 - x = 2 \cdot 16 - (-2) = 34$.
:::

## Comparing powers

For a base greater than 1, the powers grow when the exponent grows: $2 < 4 < 8 < 16$. For a base between 0 and 1, they become smaller: $\frac{1}{2} > \frac{1}{4} > \frac{1}{8}$. The reason is that $a^{n+1} = a^n \cdot a$. If $a > 1$, then the positive number $a^n$ is multiplied by a number larger than 1, so it becomes larger. If $0 < a < 1$, it is multiplied by a number smaller than 1, so it becomes smaller.

Powers with the same exponent follow the order of their bases: if $0 \le x < y$, then $x^n < y^n$ for each whole number $n \ge 1$. We prove this for $n = 2$ here, and you prove the general case in @exr:exp-compare-powers. If $0 \le x < y$, then $x \cdot x \le x \cdot y < y \cdot y$. The first step holds because $x \le y$ and $x \ge 0$, and the second step holds because $x < y$ and $y > 0$. So $x^2 < y^2$.

::: example ex:exp-compare
Which is larger, $2^{10}$ or $10^3$? We have $2^{10} = 1024$ and $10^3 = 1000$, so $2^{10}$ is a little larger. This is why a kilobyte of computer memory was once 1024 bytes and not 1000: 1024 is a power of 2 that is close to 1000.
:::

::: check chk:exp-powers
1. Compute $3^5$, $(-1)^{9}$, $\left(-\frac{1}{2}\right)^4$ and $(0.2)^3$.
2. Find the value of $-x^2 + x^3$ for $x = -1$ and for $x = 2$.
3. Is $(-5)^{6}$ positive or negative? And $-5^{6}$? Give a reason.
4. Which is larger, $3^4$ or $4^3$?
:::
