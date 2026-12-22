---
title: The same digits twice
---

## One rule

T2 opened its chapter on $p$-adic numbers with the equation $x^2 = 2$ in $\mathbb{Q}_7$. The digits of the solution that starts with 3 are
$$ 3, \; 1, \; 2, \; 6, \; 1, \; 2, \; 1, \; 2, \; \ldots $$ {#eq:lcmp-root-two}
How do we find the next digit? Suppose that $x_n$ is an integer with $x_n \equiv 3 \pmod 7$ and $x_n^2 \equiv 2 \pmod{7^n}$. Try $x_{n + 1} = x_n + s \cdot 7^n$ with an unknown digit $s$. Modulo $7^{n + 1}$ its square is $x_n^2 + 2x_ns \cdot 7^n$, and $2x_n \equiv 6 \equiv -1 \pmod 7$. So the condition on $s$ is
$$ s \equiv \frac{x_n^2 - 2}{7^n} \pmod 7 . $$
For $x_1 = 3$ the quotient is $\frac{9 - 2}{7} = 1$. For $x_2 = 3 + 7 = 10$ it is $\frac{98}{49} = 2$. For $x_3 = 10 + 2 \cdot 49 = 108$ it is $\frac{11662}{343} = 34 \equiv 6$. These are the digits 1, 2 and 6 of @eq:lcmp-root-two.

Now take the ring $\mathbb{F}_7[[t]]$ of power series and the equation $y^2 = 1 + t$. Let $y_n$ be a polynomial with constant term 1 and $y_n^2 \equiv 1 + t \pmod{t^n}$. Try $y_{n + 1} = y_n + st^n$. Modulo $t^{n + 1}$ the square is $y_n^2 + 2st^n$, so
$$ 2s = \text{the coefficient of } t^n \text{ in } 1 + t - y_n^2 . $$
For $y_1 = 1$ this gives $2s = 1$ and $s = 4$. For $y_2 = 1 + 4t$ we have $y_2^2 = 1 + 8t + 16t^2 = 1 + t + 2t^2$, so $2s = -2$ and $s = 6$. For $y_3 = 1 + 4t + 6t^2$ the coefficient of $t^3$ in $y_3^2$ is $2 \cdot 4 \cdot 6 = 48 = 6$, so $2s = -6 = 1$ and $s = 4$. The coefficients are $1, 4, 6, 4, \ldots$

The two rules are the same rule. An approximation is right modulo the $n$-th power of one element, which is 7 in the first case and $t$ in the second. The error divided by this power has a class in $\mathbb{F}_7$, and a linear equation in $\mathbb{F}_7$ gives the next digit.

## With carries and without

Now check the results by multiplication, as in @fig:lcmp-opening. Take the digits $a_0, a_1, a_2, a_3$ and compute the sums $c_n = \sum_{i + j = n} a_ia_j$. For $3, 1, 2, 6$ they are $9, 6, 13, 40$. In $\mathbb{Q}_7$ these numbers are not digits. We write $9 = 2 + 1 \cdot 7$, keep 2 and carry 1. Then $6 + 1 = 0 + 1 \cdot 7$, $13 + 1 = 0 + 2 \cdot 7$ and $40 + 2 = 0 + 6 \cdot 7$. The square has the digits $2, 0, 0, 0$. For the series the sums are $1, 8, 28, 56$. We reduce each of them modulo 7 and get $1, 1, 0, 0$, the coefficients of $1 + t$. Nothing is carried.

::: figure fig:lcmp-opening {fig=t5-lcmp-opening width=0.95}
Two squares computed from four digits. (a) In $\mathbb{Q}_7$ the sums of products have carries, which move one place to the right. (b) In $\mathbb{F}_7[[t]]$ each sum is reduced modulo 7 and nothing is carried.
:::

What happens if we put $t = 7$ in the second problem? Then we look for $\sqrt 8$ in $\mathbb{Q}_7$.

::: example ex:lcmp-root-eight (The square root of $1 + 7$)
Start with the digit 1. For $x_1 = 1$ the rule asks for $2s \equiv \frac{8 - 1}{7} = 1$, so $s = 4$ and $x_2 = 29$, as for the series. Next, $29^2 = 841 = 8 + 17 \cdot 49$, so $2s \equiv -17 \equiv 4 \pmod 7$ and $s = 2$. The series has 6 in this place. The reason is a carry: in $(1 + 4 \cdot 7)^2 = 1 + 8 \cdot 7 + 16 \cdot 49$ the coefficient $8 = 1 + 7$ gives one more unit in the place of 49. So 16 becomes 17.

The next approximation is $x_3 = 29 + 2 \cdot 49 = 127$, and $127^2 = 16129 = 8 + 47 \cdot 343$. Now $2s \equiv -47 \equiv 2$, so $s = 1$ and $x_4 = 470$. The digits of $\sqrt 8$ are $1, 4, 2, 1, \ldots$, and those of $\sqrt{1 + t}$ are $1, 4, 6, 4, \ldots$
:::

A carry moves to the higher powers and never back. So the lowest digit of a sum or of a product does not depend on carries. This is why the linear equation for $s$ is the same in both fields.

## What this chapter asks

We used three things. There is a ring with an element $\pi$, here 7 or $t$, and the classes modulo $\pi$ form the field $\mathbb{F}_7$. An infinite sequence of digits has a limit. And the limit solves the equation. The sections below make this precise.

@sec:lcmp-completion completes a field and shows that the group of values and the residue field stay the same. @sec:lcmp-series and @sec:lcmp-expansion turn digits into elements and back. @sec:lcmp-laurent builds the field without carries. @sec:lcmp-local-fields answers a question of topology: in which fields is the number of digits finite, so that every sequence of integers has a convergent subsequence? The last sections describe the multiplicative group, find the fields inside arithmetic and compute with a finite precision.

::: check chk:lcmp-opening
1. Find the fifth coefficient of $\sqrt{1 + t}$ over $\mathbb{F}_7$, the one of $t^4$.
2. Show that $(1 + t)^4$ is a square root of $1 + t$ modulo $t^7$ in $\mathbb{F}_7[[t]]$. Compare with the coefficients above.
3. The rule fails for square roots over $\mathbb{F}_2$. At which step?
:::
