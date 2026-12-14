---
title: Complex numbers
---

The square of each real number is 0 or positive. So the equation $x^2 = -1$ has no real solution: the parabola $y = x^2$ never meets the line $y = -1$ (@fig:cx-square-graph). Bombelli computed with a number $\sqrt{-1}$ all the same. We now give this number a name and a symbol, and we make exact rules for it.

::: figure fig:cx-square-graph {fig=s23-cx-square-graph width=0.75}
The real solutions of $x^2 = c$ are the $x$ of the points where the parabola $y = x^2$ meets the line $y = c$. (a) For $c = 4$ there are two points, with $x = -2$ and $x = 2$. (b) For $c = -1$ there is no point, because a square is never negative.
:::

## The imaginary unit

We add to the real numbers one new number, written $i$, with
$$ i^2 = -1. $$ {#eq:cx-i-squared}
The number $i$ is not a real number, and it is not on the number line. We multiply it by real numbers and add real numbers to it, and we compute with the usual rules of algebra. Each time $i^2$ appears, we put $-1$ in its place.

::: definition def:cx-number (Complex number)
A **complex number** is a number in the form
$$ z = a + bi, $$
where $a$ and $b$ are real numbers and $i$ is the **imaginary unit**, with $i^2 = -1$. The real number $a$ is the **real part** of $z$, written $\operatorname{Re} z$. The real number $b$ is the **imaginary part** of $z$, written $\operatorname{Im} z$. Two complex numbers are equal when their real parts are equal and their imaginary parts are equal:
$$ a + bi = c + di \quad \text{exactly when} \quad a = c \text{ and } b = d. $$ {#eq:cx-equal}
The set of all complex numbers is written $\mathbb{C}$.
:::

::: lean def:cx-number
:::

The form $a + bi$ is the [algebraic form]{.idx} of $z$. We write $a - bi$ for $a + (-b)i$, and $a$ for $a + 0i$, and $bi$ for $0 + bi$. So $3 - 2i$ has real part 3 and imaginary part $-2$, and $5$ has imaginary part 0.

Each real number $a$ is the complex number $a + 0i$. So the real numbers are a part of the complex numbers. A complex number with imaginary part 0 is real. A complex number with real part 0 and imaginary part not 0, such as $3i$ or $-i$, is **purely imaginary**. @fig:cx-sets shows how $\mathbb{C}$ holds all the earlier sets of numbers.

::: figure fig:cx-sets {fig=s23-cx-sets width=0.85}
The natural numbers $\mathbb{N}$, the integers $\mathbb{Z}$, the rational numbers $\mathbb{Q}$, the real numbers $\mathbb{R}$ and the complex numbers $\mathbb{C}$. Each set holds the one before it. The numbers in the tinted ring are complex numbers that are not real.
:::

::: example ex:cx-parts
| $z$ | $\operatorname{Re} z$ | $\operatorname{Im} z$ | kind |
| --- | --- | --- | --- |
| $4 + 7i$ | 4 | 7 | neither real nor purely imaginary |
| $-\tfrac{1}{2} - 3i$ | $-\tfrac{1}{2}$ | $-3$ | neither |
| $\sqrt{2}$ | $\sqrt{2}$ | 0 | real |
| $-6i$ | 0 | $-6$ | purely imaginary |
| $i$ | 0 | 1 | purely imaginary |
:::

::: pitfall pit:cx-imaginary-part (The imaginary part is a real number)
The imaginary part of $3 + 4i$ is 4, not $4i$. Both parts of a complex number are real numbers. The number $i$ shows which part is which, and it is not a part of $\operatorname{Im} z$. With this rule, $z = \operatorname{Re} z + (\operatorname{Im} z)\,i$ for each complex number $z$.
:::

Equality @eq:cx-equal says that one equation between complex numbers is two equations between real numbers. This is how we find unknown real numbers from a complex equation.

::: example ex:cx-equal
Find the real numbers $x$ and $y$ with $(x + 2y) + (x - y)i = 5 + 2i$. Compare the real parts and the imaginary parts:
$$ x + 2y = 5, \qquad x - y = 2. $$
Subtract the second equation from the first: $3y = 3$, so $y = 1$ and $x = 3$. Check: $(3 + 2) + (3 - 1)i = 5 + 2i$.
:::

::: remark rem:cx-pairs
A complex number $a + bi$ is fixed by the pair of real numbers $(a, b)$, and two complex numbers are equal exactly when their pairs are equal. Many books, and the Lean library of this book, define a complex number as such a pair. Chapter 7 draws the pair $(a, b)$ as a point of the plane.
:::

Is it right to add a new number to the real numbers at all? We cannot draw $i$ on the number line. But the rules of Section 3 never lead to a contradiction: they are the rules for pairs of real numbers, and these exist. And Chapter 7 gives each complex number a place in the plane.

::: check chk:cx-numbers
1. Give the real part and the imaginary part of $-2 + 5i$, of $7$, of $-i$ and of $\frac{1 - 3i}{2}$.
2. Which of these numbers are real, and which are purely imaginary: $0 + 4i$, $\pi$, $2 - i$, $-\tfrac{1}{3}i$?
3. Find the real numbers $x$ and $y$ with $2x + (x + y)i = 6 + i$.
:::
