---
title: Methods
---

::: definition def:dio-diophantine (Diophantine equation)
A **Diophantine equation** is an equation $f(x_1, \dots, x_n) = 0$, where $f$ is a polynomial with integer coefficients, together with the demand that the unknowns be integers. Sometimes the unknowns are asked to be rational numbers instead, and the text then says so.
:::

::: lean def:dio-diophantine
:::

The questions are always the same. Is there a solution? Are there finitely many or infinitely many? Can we list them all? A Diophantine equation over the integers can be hard even with two unknowns and degree 3, and in general no algorithm decides whether a solution exists. So we collect methods that work often.

## Linear equations

The linear equation $ax + by = c$ was solved in F1. It has a solution exactly when $g = \gcd(a, b)$ divides $c$ (@prop:div-linear-solvable), and the extended Euclidean algorithm finds one solution $(x_0, y_0)$. If $(x, y)$ is another, then $a(x - x_0) = -b(y - y_0)$, so $(b/g)$ divides $x - x_0$. So all solutions are
$$
x = x_0 + \frac{b}{g} t, \qquad y = y_0 - \frac{a}{g} t, \qquad t \in \mathbb{Z} .
$$
For $6x + 10y = 14$ we have $g = 2$ and $(x_0, y_0) = (-1, 2)$, so the solutions are $(-1 + 5t, 2 - 3t)$.

## Factoring

If one side factors, the factors must divide the other side, and a number has finitely many divisors. Take $x^2 - y^2 = n$ with $n > 0$. Then $(x - y)(x + y) = n$, and the two factors have the same parity. So each factorization $n = de$ with $d \leq e$ and $d \equiv e \pmod 2$ gives one solution $x = (d + e)/2$, $y = (e - d)/2$ in nonnegative integers. For $n = 15$ the factorizations $1 \cdot 15$ and $3 \cdot 5$ give $(8, 7)$ and $(4, 1)$. If $n \equiv 2 \pmod 4$, then $d$ and $e$ cannot have the same parity, and there is no solution.

A product can often be made to appear. The equation $xy = x + y$ becomes $(x - 1)(y - 1) = 1$ after we add 1 to both sides. So $x - 1 = y - 1 = \pm 1$, and the solutions are $(2, 2)$ and $(0, 0)$. In the same way $xy = ax + by$ becomes $(x - b)(y - a) = ab$.

## Congruences

A solution in integers is a solution modulo every $m$. So if the equation has no solution modulo some $m$, it has no integer solution. The squares modulo 4 are 0 and 1, so a sum of two squares is 0, 1 or 2 modulo 4. Hence
$$
x^2 + y^2 = 4n + 3
$$
has no solution. The cubes modulo 9 are 0, 1 and 8, since $(3k \pm 1)^3 \equiv \pm 1 \pmod 9$. A sum of two cubes is then 0, 1, 2, 7 or 8 modulo 9. So $x^3 + y^3 = 9n + 4$ has no solution. The method has limits: $x^2 + y^2 = 3z^2$ has the solution $(0, 0, 0)$ modulo every $m$, and a congruence must be combined with another idea (@sec:dio-conics).

## Size

An inequality can reduce an equation to finitely many cases. Find all positive integers with
$$
\frac1x + \frac1y + \frac1z = 1 .
$$
We may assume $x \leq y \leq z$. Then $1 \leq 3/x$, so $x \leq 3$, and $x = 1$ is impossible. If $x = 2$, then $1/y + 1/z = 1/2$ and $y \leq 4$, which gives $(2, 3, 6)$ and $(2, 4, 4)$. If $x = 3$, then $y = z = 3$. So the solutions are $(2, 3, 6)$, $(2, 4, 4)$, $(3, 3, 3)$ and their orders.

The fourth method, descent, is the subject of @sec:dio-descent. Most proofs in this chapter use two or more of these methods together.

::: check chk:dio-methods
1. Find all solutions of $9x + 15y = 21$.
2. Find all solutions of $x^2 - y^2 = 24$ in nonnegative integers.
3. Show that $x^2 - 3y^2 = 2$ has no integer solution by working modulo 3.
:::
