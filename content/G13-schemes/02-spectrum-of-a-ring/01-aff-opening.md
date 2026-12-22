---
title: A number as a function
---

## Values and zeros

Let $f \in \mathbb{C}[t]$ be a polynomial and $a \in \mathbb{C}$. Division by $t - a$ gives $f = (t - a)q + f(a)$. So the value $f(a)$ is the remainder of $f$, or in other words the class of $f$ in the field $\mathbb{C}[t]/(t - a) \cong \mathbb{C}$. We copy this for the ring $\mathbb{Z}$. The prime numbers take the place of the polynomials $t - a$, and the *value* of a number $n$ at the prime $p$ is the class of $n$ in the field $\mathbb{F}_p = \mathbb{Z}/p$. For $n = 90$ we get

| prime $p$ | 2 | 3 | 5 | 7 | 11 | 13 | 17 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| value of $90$ in $\mathbb{F}_p$ | 0 | 0 | 0 | 6 | 2 | 12 | 5 |

Sums and products of numbers give sums and products of values, because $\mathbb{Z} \to \mathbb{F}_p$ is a ring homomorphism. A number $n \ne 0$ has only finitely many zeros, its prime factors, as a polynomial has only finitely many roots. There is one new feature. The values at different points lie in different fields. So it makes no sense to ask whether $90$ has the same value at $7$ and at $11$. But it makes sense to ask at each point whether the value is $0$.

A polynomial $f$ has a zero of order $m$ at $a$ when $(t - a)^m$ divides $f$ and $(t - a)^{m + 1}$ does not. In the same way $90$ has a zero of order $2$ at the prime $3$. The value of $90$ at $3$ cannot show this. The class of $90$ in $\mathbb{Z}/9$ is also $0$, and its class in $\mathbb{Z}/27$ is $9 \ne 0$. So the finer rings $\mathbb{Z}/3^m$ hold what the value forgets, as the ring $k[x]/(x^2)$ did in @sec:lrs-opening.

::: example ex:aff-digits (Digits are Taylor coefficients)
The expansion of a polynomial at $a$ is $f = c_0 + c_1(t - a) + c_2(t - a)^2 + \dots$, where $c_0 = f(a)$ and the classes of $f$ modulo $(t - a)^m$ are the partial sums. For a number $n \ge 0$ and a prime $p$, this is the expansion in base $p$. For $p = 3$,
$$ 90 = 0 + 0 \cdot 3 + 1 \cdot 3^2 + 0 \cdot 3^3 + 1 \cdot 3^4 , $$
and the first digit that is not $0$ belongs to $3^2$, because the order of the zero is $2$. The likeness has a limit. The Taylor coefficients of $f + g$ are the sums of the coefficients. The digits of $m + n$ are not the sums of the digits, because of the carries. The integers modulo $9$ contain no copy of the field $\mathbb{F}_3$, and $k[x]/(x^2)$ contains a copy of $k$.
:::

## Poles

A rational function such as $(t - 7)/(t - 2)^2(t - 3)$ is a function outside its poles $2$ and $3$. The rational number
$$ \frac{7}{12} = \frac{7}{2^2 \cdot 3} $$
has a zero of order $1$ at $7$, a pole of order $2$ at $2$ and a pole of order $1$ at $3$. At each prime $p \ne 2, 3$ the number $12$ is a unit of $\mathbb{F}_p$, so $7/12$ has a value there. At $5$ we have $7 = 2$ and $12 = 2$, so the value is $1$. At $11$ the value is $7/1 = 7$.

Which rational numbers have no pole outside $2$ and $3$? They are the numbers $a/(2^i 3^j)$ with $a \in \mathbb{Z}$, and we can write each of them with a power of $6$ as its denominator. They form the ring $\mathbb{Z}[1/6]$. This is the localization of $\mathbb{Z}$ at the powers of $6$, and also the localization at the powers of $12$, or of $18$. All three numbers have the same zeros, $2$ and $3$. So the ring of functions depends on the open set, and not on the number that we choose to describe it. We have to prove this for each ring.

## What we have to build

There is one more point. The field $\mathbb{Q}$ is a field of values too: the homomorphism $\mathbb{Z} \to \mathbb{Q}$ gives the number $90$ the value $90$. Its kernel is the prime ideal $(0)$. So we take all prime ideals as points, and the space is $\operatorname{Spec}\mathbb{Z}$, which you know from A7. Our plan is as follows.

- *Points and values.* Each point $x$ of $\operatorname{Spec} A$ has a field $\kappa(x)$, and each element of $A$ has a value there (@sec:aff-points).
- *Functions.* The set $D(f)$ of the points where $f$ is not $0$ gets the ring $A_f$. These rings form a sheaf (@sec:aff-structure-sheaf).
- *Maps.* A homomorphism $A \to B$ gives a map $\operatorname{Spec} B \to \operatorname{Spec} A$ that carries functions back, and there are no other maps (@sec:aff-duality).
- *Closed pieces.* The rings $\mathbb{Z}/3$ and $\mathbb{Z}/9$ belong to the same point of $\operatorname{Spec}\mathbb{Z}$ with a different amount of detail (@sec:aff-nilpotents). After a list of examples (@sec:aff-gallery) we find the fibres of maps (@sec:aff-fibres), and a program glues fractions and finds the points of curves over $\mathbb{Z}$ (@sec:aff-computing).

::: check chk:aff-opening
1. Find the zeros of $100$ with their orders, and the values of $100$ at $3$ and at $7$.
2. Find the zeros and the poles of $45/14$, with their orders, and the value at $11$.
3. Two numbers have the same values at $2$, $3$ and $5$. What can you say about them? What can you say if they have the same values at all primes?
4. Find the first three digits of $90$ in base $2$. What do they say about the order of the zero at $2$?
:::
