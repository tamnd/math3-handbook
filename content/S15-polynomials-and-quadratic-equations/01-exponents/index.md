---
title: "From $2^3$ to $2^0$ and $2^{-3}$: the laws of exponents"
---

Take a sheet of paper 0.1 mm thick and fold it in half. Now it has 2 layers. Fold it again, and it has 4 layers. After 3 folds it has $2 \times 2 \times 2 = 8$ layers, and after 5 folds it has 32 (@fig:exp-opening). Each fold doubles the thickness and halves the area of the top face. We write $2^5$ for $2 \times 2 \times 2 \times 2 \times 2$, so after $n$ folds the paper has $2^n$ layers.

::: figure fig:exp-opening {fig=s15-exp-opening width=1}
A sheet folded in half again and again. (a) The number of layers after 0 to 5 folds: each bar is twice as high as the bar before it. (b) The top face of the folded sheet: each fold halves it. After 3 folds it is $\frac{1}{8}$ of the sheet.
:::

Now go backwards. Unfold the paper once, and the number of layers is halved: from 8 to 4, then to 2, then to 1. Before the first fold there is 1 layer. So if the rule "$2^n$ layers after $n$ folds" is to hold for $n = 0$ too, then $2^0$ must be 1, not 0. The area of the top face tells a similar story in the other direction. After 3 folds it is $\frac{1}{8}$ of the sheet, so it is natural to write $\frac{1}{8}$ as $2^{-3}$.

This chapter makes these ideas exact. We start with powers whose exponent is a positive whole number, and we prove the laws of exponents for them. Then we choose the meaning of $a^0$ and $a^{-n}$ so that the same laws stay true. At the end, powers of ten give us a short way to write large numbers and small numbers near 0.

::: note {for=teachers}
The chapter defines $a^n$ for a whole number $n \ge 1$ as a product of $n$ factors, proves the five laws by counting factors, and then defines $a^0 = 1$ and $a^{-n} = \frac{1}{a^n}$. Section 3 shows that these definitions are not arbitrary: they are the only ones that keep the product law (@thm:exp-laws-integers). The proof of the laws for all integer exponents is by cases, and it is the first long proof of the volume. Students can read the cases with two or three of them worked in class. The usual errors are $-3^2 = 9$ (@pit:exp-minus-square), $2^3 \cdot 2^4 = 4^7$ (@pit:exp-multiply-bases), $(a + b)^2 = a^2 + b^2$ (@pit:exp-sum-power) and $2^{-3} = -8$ (@pit:exp-negative-sign). The first and the third come back often in the rest of the book.
:::

## Goals

After this chapter you can:

1. read and compute powers $a^n$, and tell the base and the exponent apart;
2. find the sign of a power of a negative number, and tell $(-3)^2$ from $-3^2$;
3. state and prove the five laws of exponents for positive whole exponents;
4. explain why $a^0 = 1$ and $a^{-n} = \frac{1}{a^n}$ for $a \ne 0$, and use the laws for all integer exponents;
5. write large numbers and small numbers near 0 in scientific notation, and multiply and divide them.

## What you need

You need the rules for signs: $(-a)(-b) = ab$ and $(-a)b = -ab$ (S10, Chapter 5). You need fractions and their products and quotients (S10, Chapter 9), and the order of operations, with powers before products (S10, Chapter 10). Powers with small whole exponents, such as $2^3 = 8$ and $10^2 = 100$, are known from S10, Chapter 10. We also use the laws of arithmetic: the commutative and associative laws for multiplication, and the distributive law.
