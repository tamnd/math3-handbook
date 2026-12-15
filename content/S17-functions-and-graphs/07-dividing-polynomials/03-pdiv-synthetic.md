---
title: Synthetic division
---

In S15, Chapter 3 we found the value of $p(x) = 2x^3 - 5x^2 + x - 4$ at $x = 3$ with the scheme of Horner (@ex:poly-value). Start with 2, multiply by 3 and add the next coefficient, again and again:
$$ 2, \qquad 2 \cdot 3 - 5 = 1, \qquad 1 \cdot 3 + 1 = 4, \qquad 4 \cdot 3 - 4 = 8. $$
Now divide the same $p(x)$ by $x - 3$ with long division. The quotient is $2x^2 + x + 4$ and the remainder is 8:
$$ 2x^3 - 5x^2 + x - 4 = (x - 3)\left(2x^2 + x + 4\right) + 8. $$
The numbers 2, 1, 4 and 8 of the scheme of Horner are the coefficients of the quotient and the remainder (@fig:pdiv-compare). In this section we see why, and we get a short way to divide by $x - a$.

::: figure fig:pdiv-compare {fig=s17-pdiv-compare width=1}
The division of $2x^3 - 5x^2 + x - 4$ by $x - 3$, twice. (a) Long division: the marked terms are the leading terms of the running remainders, with the coefficients 2, 1, 4, and the remainder 8. (b) Synthetic division keeps only these numbers, in one row.
:::

## One step of long division by $x - a$

Look at one step of long division by $x - a$. Let the running remainder be $c\,x^k + e\,x^{k-1} + (\text{lower terms})$. The new term of the quotient is $c\,x^{k-1}$, and the product is $c\,x^{k-1}(x - a) = c\,x^k - ac\,x^{k-1}$. We subtract it:
$$ \left(c\,x^k + e\,x^{k-1} + \cdots\right) - \left(c\,x^k - ac\,x^{k-1}\right) = (e + ac)\,x^{k-1} + \cdots. $$
The lower terms do not change. So in each step, the new leading coefficient is the old next coefficient plus $a$ times the old leading coefficient. This is the step of the scheme of Horner: multiply by $a$, and add the next coefficient. The rest of long division only copies terms, so we can leave it out.

## The method

::: definition def:pdiv-synthetic (Synthetic division)
Let $p(x) = a_nx^n + a_{n-1}x^{n-1} + \cdots + a_1x + a_0$ be a polynomial of degree $n \ge 1$, and let $a$ be a number. The **synthetic division** of $p$ by $x - a$ computes the numbers $b_{n-1}, b_{n-2}, \ldots, b_0$ and $r$ by the rule
$$ b_{n-1} = a_n, \qquad b_{k-1} = a_k + a\,b_k \ \text{ for } k = n - 1, \ldots, 1, \qquad r = a_0 + a\,b_0. $$
:::

On paper we write the coefficients of $p$ in a row, with $a$ on the left (@fig:pdiv-synthetic). The first number goes down. Then we multiply each number of the bottom row by $a$, write the product under the next coefficient, and add the column.

::: figure fig:pdiv-synthetic {fig=s17-pdiv-synthetic width=0.8}
Synthetic division of $2x^3 - 5x^2 + x - 4$ by $x - 3$. Each number of the bottom row is multiplied by 3 and goes to the next column (the slanted arrows), and each column is added. The bottom row 2, 1, 4 gives the quotient $2x^2 + x + 4$, and the last number, 8, is the remainder.
:::

::: theorem thm:pdiv-synthetic (Synthetic division gives the quotient and the remainder)
Let $b_{n-1}, \ldots, b_0$ and $r$ come from the synthetic division of $p(x) = a_nx^n + \cdots + a_0$ by $x - a$. Then
$$ p(x) = (x - a)\left(b_{n-1}x^{n-1} + \cdots + b_1x + b_0\right) + r. $$
So $q(x) = b_{n-1}x^{n-1} + \cdots + b_0$ is the quotient and the number $r$ is the remainder of $p$ by $x - a$.
:::

::: proof
We multiply out $(x - a)\,q(x)$. The product $x \cdot q(x)$ gives the terms $b_{k-1}x^k$ for $k = 1, \ldots, n$, and $-a \cdot q(x)$ gives the terms $-a\,b_kx^k$ for $k = 0, \ldots, n - 1$. So in $(x - a)\,q(x)$:

- the coefficient of $x^n$ is $b_{n-1} = a_n$;
- for $1 \le k \le n - 1$, the coefficient of $x^k$ is $b_{k-1} - a\,b_k$, and the rule $b_{k-1} = a_k + a\,b_k$ makes it $a_k$;
- the constant term is $-a\,b_0$, and the rule $r = a_0 + a\,b_0$ makes it $a_0 - r$.

So $(x - a)\,q(x) = p(x) - r$, or $p(x) = (x - a)\,q(x) + r$. The remainder $r$ is a number, so it is 0 or has the degree 0, which is less than the degree 1 of $x - a$. By @thm:pdiv-division, $q$ is the quotient and $r$ is the remainder.
:::

::: example ex:pdiv-synthetic-examples
(a) Divide $x^4 - 16$ by $x - 2$. The coefficients are $1, 0, 0, 0, -16$, and $a = 2$. The bottom row is
$$ 1, \quad 0 + 2 \cdot 1 = 2, \quad 0 + 2 \cdot 2 = 4, \quad 0 + 2 \cdot 4 = 8, \quad -16 + 2 \cdot 8 = 0. $$
So $x^4 - 16 = (x - 2)\left(x^3 + 2x^2 + 4x + 8\right)$, and the remainder is 0.

(b) The opening of the chapter. For $x^3 - 2x^2 - 5x + 6$ and $a = 3$, the bottom row is $1, 1, -2, 0$: the quotient is $x^2 + x - 2$ and the remainder is 0. For $a = 2$, the bottom row is $1, 0, -5, -4$: the quotient is $x^2 + 0x - 5 = x^2 - 5$ and the remainder is $-4$.
:::

## Division by $ax - b$

To divide by $2x - 1$, write $2x - 1 = 2\left(x - \frac{1}{2}\right)$. We divide by $x - \frac{1}{2}$ with synthetic division, and then we move the factor 2.

::: proposition prop:pdiv-linear-divisor (Division by a linear polynomial)
Let $a \ne 0$, and let $Q$ and $r$ be the quotient and the remainder of $p$ by $x - \frac{b}{a}$. Then the quotient of $p$ by $ax - b$ is $\frac{1}{a}Q$, and the remainder is the same number $r$.
:::

::: proof
We have $p = \left(x - \frac{b}{a}\right)Q + r$. Since $x - \frac{b}{a} = \frac{1}{a}(ax - b)$, this is $p = (ax - b) \cdot \frac{1}{a}Q + r$. The number $r$ is 0 or has the degree 0, less than the degree 1 of $ax - b$. By @thm:pdiv-division, $\frac{1}{a}Q$ is the quotient and $r$ is the remainder.
:::

::: example ex:pdiv-synthetic-linear
Divide $6x^3 + x^2 - 4x + 1$ by $2x - 1$. Synthetic division by $x - \frac{1}{2}$ gives the bottom row
$$ 6, \quad 1 + \tfrac{1}{2} \cdot 6 = 4, \quad -4 + \tfrac{1}{2} \cdot 4 = -2, \quad 1 + \tfrac{1}{2}(-2) = 0. $$
So $Q = 6x^2 + 4x - 2$ and $r = 0$. The quotient by $2x - 1$ is $\frac{1}{2}Q = 3x^2 + 2x - 1$.
:::

Synthetic division works only for a divisor of the form $x - a$, or $ax - b$ with the step above. For a divisor of degree 2, such as $x^2 + 1$, we use long division.

::: pitfall pit:pdiv-synthetic-sign
For the divisor $x + 2$, the number on the left is $-2$, not 2, because $x + 2 = x - (-2)$. With 2 you divide by $x - 2$. Also write a 0 for each missing power. For $x^4 - 16$, the top row is $1, 0, 0, 0, -16$, not $1, -16$.
:::

The last number of the bottom row is $r = a_0 + a\,b_0$. In the scheme of Horner, this is the value $p(a)$. So the remainder of $p$ by $x - a$ is the value of $p$ at $a$. Chapter 8 starts from this fact.

::: check chk:pdiv-synthetic
1. Divide $x^3 + 4x^2 - 3x - 10$ by $x - 2$ with synthetic division.
2. Which number goes on the left when you divide by $x + 5$?
3. Divide $2x^3 - x + 3$ by $x + 1$ with synthetic division.
4. Divide $3x^2 + 5x - 2$ by $3x - 1$.
:::
