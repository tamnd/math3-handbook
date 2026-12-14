---
title: A number whose square is -1
---

In 1572 Rafael Bombelli published a book on algebra with a strange computation in it. He took the equation $x^3 = 15x + 4$. It has the solution $x = 4$, because $64 = 60 + 4$, and its graph crosses the $x$-axis three times (@fig:cx-opening). But the formula for cubic equations, known since 1545, gives this solution as a sum of two cube roots of numbers with $\sqrt{-121}$ in them. No real number has a negative square, so $\sqrt{-121}$ seemed to mean nothing. Bombelli computed with it anyway, by rules that he made up, and he got the answer 4.

::: figure fig:cx-opening {fig=s23-cx-opening width=0.6}
The graph of $y = x^3 - 15x - 4$. It crosses the $x$-axis at $4$ and at $-2 \pm \sqrt{3}$, so the equation $x^3 = 15x + 4$ has three real solutions. The formula for cubics reaches them only through $\sqrt{-121}$.
:::

This chapter makes his rules exact. We add to the real numbers one new number $i$ with $i^2 = -1$, and we compute with expressions $a + bi$ by the usual rules of algebra. The result is a set of numbers in which every negative number has a square root, and every quadratic equation has a solution.

## Goals

After this chapter you can:

1. explain how the formula for cubic equations led to square roots of negative numbers;
2. write a complex number in the form $a + bi$, name its real and imaginary parts, and test two complex numbers for equality;
3. add, subtract and multiply complex numbers, and compute the powers of $i$;
4. use the conjugate to divide one complex number by another;
5. solve each quadratic equation with real coefficients, and find the square roots of a complex number.

## What you need

You need algebra with brackets, such as $(a + b)^2 = a^2 + 2ab + b^2$ and $(a + b)(a - b) = a^2 - b^2$, and the expansion $(a + b)^3 = a^3 + 3a^2 b + 3ab^2 + b^3$. You need the quadratic formula and the discriminant from earlier volumes, and the rule $\sqrt{a}\sqrt{b} = \sqrt{ab}$ for $a, b \ge 0$. The vectors of Chapters 1 to 5 are not used here. They come back in Chapter 7.

::: note {for=teachers}
The chapter starts from the cubic and not from $x^2 = -1$. Students who start from $x^2 = -1$ often ask why we should not say "no solution" and stop, and that answer is correct for quadratics. The cubic of Bombelli shows a real answer that the formula reaches only through square roots of negatives. Section 1 is the motivation and can be told as a story; only the check of $(2 + i)^3$ in Section 3 depends on it. The usual errors are $\operatorname{Im}(3 + 4i) = 4i$ (@pit:cx-imaginary-part), division part by part (@pit:cx-divide-parts), and the false rule $\sqrt{-4}\sqrt{-9} = \sqrt{36}$ (@pit:cx-root-product). The picture of complex numbers as points waits until Chapter 7, so that the algebra stands on its own first.
:::
