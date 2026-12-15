---
title: "Roots and fractional exponents"
---

In S12, Chapter 7, you found the edge of a cube tank that holds $2 \text{ m}^3$. It is the cube root of 2, written $\sqrt[3]{2}$, about 1.26 m. In S15 you learned the powers $2^3$, $2^0$ and $2^{-3}$, with whole exponents. @fig:rtx-opening shows the tank and these powers of 2.

::: figure fig:rtx-opening {fig=s18-rtx-opening width=1}
(a) A cube of volume $2 \text{ m}^3$ next to a cube of volume $1 \text{ m}^3$. Its edge is $\sqrt[3]{2} \approx 1.26$ m. (b) The points $\left(n, 2^n\right)$ for whole exponents $n$ from $-2$ to 2. The hollow point at $x = \frac{1}{3}$ has the height $\sqrt[3]{2}$. Is it a power of 2?
:::

Is there a power of 2 that gives $\sqrt[3]{2}$? The law $\left(a^m\right)^n = a^{mn}$ gives a hint. If $2^{1/3}$ has a meaning, then $\left(2^{1/3}\right)^3 = 2^{1} = 2$. So $2^{1/3}$ must be the edge of the tank.

In this chapter we define roots of every order: square roots, cube roots, fourth roots and more. We prove the rules for roots. Then we give a meaning to the powers $a^{1/n}$ and $a^{m/n}$ for a positive base $a$, and we prove that the laws of exponents stay true. At the end we see why a negative base must wait.

::: note {for=teachers}
The cube root of S12, Chapter 7, is the model. Section 1 defines the $n$-th root and counts the solutions of $x^n = c$ for even and odd $n$. Section 2 proves the rules for roots from one fact: a positive $n$-th root is unique. Section 3 shows that the laws of exponents force $a^{1/n} = \sqrt[n]{a}$, and Section 4 defines $a^{m/n}$ and proves the laws for rational exponents. The existence of roots is taken from the real number line, as S15 did for square roots; every other statement has a proof. The pitfall with $(-8)^{1/3}$ and $(-8)^{2/6}$ in Section 4 is the reason that the book keeps rational exponents for positive bases. Spend time on it.
:::

## Goals

After this chapter you can:

1. find cube roots and $n$-th roots, also of negative numbers when $n$ is odd;
2. solve equations such as $x^4 = 81$ and $x^5 = -32$, and say how many real solutions $x^n = c$ has;
3. multiply, divide and simplify roots, such as $\sqrt[3]{54} = 3\sqrt[3]{2}$;
4. compute powers with rational exponents, such as $8^{2/3} = 4$ and $27^{-1/3} = \frac{1}{3}$;
5. use the laws of exponents for rational exponents, and explain why the base must be positive.

## What you need

From S12, Chapter 7, you need the cube root (@def:sqr-cube-root). From S15, Chapter 1, you need the powers with integer exponents and their laws (@thm:exp-laws-integers). From S15, Chapter 2, you need the square root, its rules (@prop:surd-product and @prop:surd-quotient) and the simplest surd form. From S17, Chapter 6, you need the idea of a one-to-one function.
