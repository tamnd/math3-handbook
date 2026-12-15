---
title: Long division
---

To divide 2857 by 13 with pen and paper, we work from the left. First, 13 goes into 28 twice. We write the digit 2, subtract $2 \cdot 13 = 26$ from 28, and bring down the next digit: this gives 25. Next, 13 goes into 25 once, and $25 - 13 = 12$; with the next digit this gives 127. Last, 13 goes into 127 nine times, and $127 - 117 = 10$. So
$$ 2857 = 13 \cdot 219 + 10. $$
Each step finds one digit of the quotient, multiplies, and subtracts. The number that we still must divide gets smaller at each step, and we stop when it is less than 13. In this section we do the same with polynomials.

## A first long division

Let us divide $p(x) = 2x^3 + 3x^2 - x + 5$ by $d(x) = x + 2$. For polynomials, the leading term takes the place of the first digits.

Step 1. Divide the leading term of $p$ by the leading term of $d$: $2x^3 \div x = 2x^2$. This is the first term of the quotient. Multiply it by the divisor, $2x^2(x + 2) = 2x^3 + 4x^2$, and subtract the product:
$$ \left(2x^3 + 3x^2 - x + 5\right) - \left(2x^3 + 4x^2\right) = -x^2 - x + 5. $$

Step 2. Do the same with $-x^2 - x + 5$. Its leading term divided by $x$ is $-x$. The product is $-x(x + 2) = -x^2 - 2x$, and
$$ \left(-x^2 - x + 5\right) - \left(-x^2 - 2x\right) = x + 5. $$

Step 3. The leading term $x$ divided by $x$ is 1. The product is $1 \cdot (x + 2) = x + 2$, and $(x + 5) - (x + 2) = 3$.

The number 3 has the degree 0, less than the degree 1 of $x + 2$, so we stop. The quotient is the sum of the three new terms, $2x^2 - x + 1$, and 3 is left over:
$$ 2x^3 + 3x^2 - x + 5 = (x + 2)\left(2x^2 - x + 1\right) + 3. $$
We check this by multiplication: $(x + 2)\left(2x^2 - x + 1\right) = 2x^3 - x^2 + x + 4x^2 - 2x + 2 = 2x^3 + 3x^2 - x + 2$, and $2 + 3 = 5$ gives the constant term of $p$.

On paper we write the steps in columns, one column for each power of $x$, as in @fig:pdiv-opening. Here is the same work without the quotient on top. Each line with a minus sign in front is a product that we subtract, and each line under a rule is the result of the subtraction:
$$ \begin{array}{rrrrr} & 2x^3 & +\,3x^2 & -\,x & +\,5 \\ - & 2x^3 & +\,4x^2 & & \\ \hline & & -x^2 & -\,x & +\,5 \\ - & & -x^2 & -\,2x & \\ \hline & & & x & +\,5 \\ - & & & x & +\,2 \\ \hline & & & & 3 \end{array} $$

The polynomial under each rule is the part of $p$ that we still must divide. We call it the *running remainder*. @fig:pdiv-steps shows its coefficients after each step. At each step, the leading coefficient becomes 0, and the degree falls.

::: figure fig:pdiv-steps {fig=s17-pdiv-steps width=1}
The coefficients of the running remainder in the division of $2x^3 + 3x^2 - x + 5$ by $x + 2$, as bars over the powers $x^3$, $x^2$, $x$ and 1. The marked bar is the leading coefficient. Each step makes it 0.
:::

## The method

::: definition def:pdiv-long (Long division of polynomials)
Let $p$ and $d$ be polynomials, with $d \ne 0$. The **long division of polynomials** of $p$ by $d$ is this method. Start with the quotient $q = 0$ and the running remainder $r = p$. While $r \ne 0$ and the degree of $r$ is at least the degree of $d$, do these three steps:

1. Divide the leading term of $r$ by the leading term of $d$. Call the result $m$.
2. Add $m$ to the quotient: replace $q$ by $q + m$.
3. Subtract $m$ times the divisor: replace $r$ by $r - m\,d$.

When the method stops, $q$ is the result of the division and $r$ is what is left over.
:::

In step 1, let $ax^k$ and $bx^n$ be the leading terms of $r$ and $d$. Since $k \ge n$, the result $m = \frac{a}{b}x^{k - n}$ is a monomial.

::: example ex:pdiv-long-examples
(a) Divide $x^3 - 1$ by $x - 1$. We write $x^3 - 1 = x^3 + 0x^2 + 0x - 1$, so that each power has its column. First $x^3 \div x = x^2$, and $\left(x^3 + 0x^2 + 0x - 1\right) - \left(x^3 - x^2\right) = x^2 + 0x - 1$. Then $x^2 \div x = x$, and $\left(x^2 + 0x - 1\right) - \left(x^2 - x\right) = x - 1$. Last, $x \div x = 1$, and $(x - 1) - (x - 1) = 0$. So $x^3 - 1 = (x - 1)\left(x^2 + x + 1\right)$.

(b) Divide $2x^3 - 3x^2 + 4$ by $x^2 + 1$. First $2x^3 \div x^2 = 2x$, and $\left(2x^3 - 3x^2 + 0x + 4\right) - \left(2x^3 + 2x\right) = -3x^2 - 2x + 4$. Then $-3x^2 \div x^2 = -3$, and $\left(-3x^2 - 2x + 4\right) - \left(-3x^2 - 3\right) = -2x + 7$. The degree of $-2x + 7$ is 1, less than 2, so we stop:
$$ 2x^3 - 3x^2 + 4 = \left(x^2 + 1\right)(2x - 3) + (7 - 2x). $$
Here the part that is left over is not a number. It is a polynomial of degree 1.

(c) Divide $x^2 + 1$ by $2x + 1$. First $x^2 \div 2x = \frac{1}{2}x$, and $\left(x^2 + 0x + 1\right) - \left(x^2 + \frac{1}{2}x\right) = -\frac{1}{2}x + 1$. Then $-\frac{1}{2}x \div 2x = -\frac{1}{4}$, and $\left(-\frac{1}{2}x + 1\right) - \left(-\frac{1}{2}x - \frac{1}{4}\right) = \frac{5}{4}$. So
$$ x^2 + 1 = (2x + 1)\left(\tfrac{1}{2}x - \tfrac{1}{4}\right) + \tfrac{5}{4}. $$
The coefficients of the quotient are fractions, although $x^2 + 1$ and $2x + 1$ have whole number coefficients. Section 2 shows when this cannot happen.
:::

Not every true equation of the form "dividend = divisor times something, plus something" is the end of a long division.

::: example ex:pdiv-not-finished
The equation
$$ 2x^3 + 3x^2 - x + 5 = (x + 2) \cdot 2x^2 + \left(-x^2 - x + 5\right) $$
is true for every $x$. But it is not the result of the long division of $2x^3 + 3x^2 - x + 5$ by $x + 2$. The part $-x^2 - x + 5$ has the degree 2, which is not less than the degree 1 of $x + 2$, so the method does not stop here. It is the state after step 1.
:::

## Why the method stops

Each step keeps an equation true and lowers the degree of the running remainder. So the method always stops with an answer of the right form.

::: proposition prop:pdiv-stops (Long division stops)
Let $p$ and $d$ be polynomials, with $d \ne 0$. Apply long division of $p$ by $d$.

1. Before and after each step, $p = d\,q + r$.
2. Each step makes $r$ equal to 0, or it makes the degree of $r$ smaller.
3. The method stops. At the end, $p = d\,q + r$, and $r = 0$ or the degree of $r$ is less than the degree of $d$.
:::

::: proof
1. At the start, $q = 0$ and $r = p$, so $d\,q + r = 0 + p = p$. Now suppose that $p = d\,q + r$ before a step. The step replaces $q$ by $q + m$ and $r$ by $r - m\,d$. After the step,
$$ d\,(q + m) + (r - m\,d) = d\,q + d\,m + r - m\,d = d\,q + r = p. $$
So the equation is true after the step too. Since it is true at the start and each step keeps it true, it is true after every step.

2. Before a step, let $r$ have the degree $k$ and the leading term $ax^k$. Let $d$ have the degree $n$ and the leading term $bx^n$. Here $k \ge n$, and $m = \frac{a}{b}x^{k - n}$. By @prop:poly-degree-product, the product $m\,d$ has the degree $(k - n) + n = k$ and the leading term $\frac{a}{b} \cdot b\,x^k = ax^k$. So $r$ and $m\,d$ have the same degree $k$ and the same leading term, and all their other terms have degrees less than $k$. In the difference $r - m\,d$, the two terms $ax^k$ cancel. So $r - m\,d$ has no term of degree $k$ or more. It is 0, or its degree is less than $k$.

3. While the method runs, the degree of $r$ is a whole number at least $n$. By part 2, each step makes $r$ equal to 0 or lowers this degree by 1 or more. So after at most $(\text{degree of } p) - n + 1$ steps, $r = 0$ or the degree of $r$ is less than $n$, and the method stops. By part 1, $p = d\,q + r$ at the end.
:::

::: pitfall pit:pdiv-zero-terms
Before you divide, write the dividend with a 0 for each missing power. For $x^3 - 8$, write $x^3 + 0x^2 + 0x - 8$. Without the zeros, the $-8$ easily comes into the column of $x$ or $x^2$. The second danger is the sign. Subtract the whole product: $\left(-x^2 - x + 5\right) - \left(-x^2 - 2x\right) = -x + 2x + 5 = x + 5$, not $-3x + 5$.
:::

::: check chk:pdiv-long
1. Divide $x^2 + 7x + 10$ by $x + 5$.
2. Divide $x^3 + 2x^2 - x + 3$ by $x - 1$. Check your result by multiplication.
3. Before we divide $x^3 - 8$ by $x - 2$, why do we write $x^3 + 0x^2 + 0x - 8$?
4. A student writes $x^3 + 2x^2 = (x + 1) \cdot x^2 + x^2$ and says that the long division is finished. Is it?
:::
