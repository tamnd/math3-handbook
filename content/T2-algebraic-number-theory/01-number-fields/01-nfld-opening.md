---
title: An equation that needs new integers
---

We look for all integers $x$ and $y$ with
$$ y^2 + 26 = x^3 . $$ {#eq:nfld-opening}
A program that tries every $x \leq 100000$ finds two solutions with $y \geq 0$, namely $(3, 1)$ and $(35, 207)$. T1 solved the equation $y^2 + 2 = x^3$ in the ring $\mathbb{Z}[\sqrt{-2}]$ (T1, @prop:dio-mordell-minus-two). We try the same steps here.

## One solution explained

In $\mathbb{Z}[\sqrt{-26}]$ the left side of @eq:nfld-opening factors as $(y + \sqrt{-26})(y - \sqrt{-26})$. Suppose that the two factors have no common factor, and that this forces each of them to be a cube, as it would in $\mathbb{Z}$. Then for some integers $a$ and $b$
$$ y + \sqrt{-26} = (a + b\sqrt{-26})^3 = a(a^2 - 78b^2) + b(3a^2 - 26b^2)\sqrt{-26} . $$
The coefficients of $\sqrt{-26}$ give $b(3a^2 - 26b^2) = 1$, so $b = \pm 1$. For $b = -1$ we get $3a^2 = 25$, which is impossible. For $b = 1$ we get $3a^2 = 27$, so $a = \pm 3$ and $y = \pm 3(9 - 78) = \mp 207$. For example
$$ (-3 + \sqrt{-26})^3 = 207 + \sqrt{-26} . $$
The [[ring-norm|norm]] $a^2 + 26b^2$ of $-3 + \sqrt{-26}$ is $35$, and this is $x$. So the second solution is a cube in the larger ring.

## The other solution

The argument finds only $y = \pm 207$, but $y = \pm 1$ is a solution too. So one of its steps is false. For $y = 1$ the equation reads
$$ 3 \cdot 3 \cdot 3 = 27 = (1 + \sqrt{-26})(1 - \sqrt{-26}) . $$ {#eq:nfld-27}

::: example ex:nfld-27 (Two factorizations of 27)
In $\mathbb{Z}[\sqrt{-26}]$ the four numbers $3$, $1 + \sqrt{-26}$, $1 - \sqrt{-26}$ and $-1$ have the norms $9$, $27$, $27$ and $1$. The norm $a^2 + 26b^2$ is multiplicative, and it is never $3$. It is $1$ only for $\pm 1$, which are units. A factorization of $3$ into two factors that are not units needs the norm $3$ twice, and one of $1 \pm \sqrt{-26}$ needs the norms $3$ and $9$. So all three numbers are irreducible. Then @eq:nfld-27 shows two factorizations of $27$ into irreducible elements, one with three factors and one with two.
:::

So unique factorization fails in $\mathbb{Z}[\sqrt{-26}]$, and with it the step from "the product is a cube" to "each factor is a cube". The numbers $1 + \sqrt{-26}$ and $1 - \sqrt{-26}$ are not cubes, though their product is one.

Two questions come out of this.

1. Is $\mathbb{Z}[\sqrt{-26}]$ the right ring? Perhaps $\mathbb{Q}(\sqrt{-26})$ has more numbers that behave like integers, and $27$ factors further there. This happened in A7 with $\mathbb{Z}[\sqrt{-3}]$, where the larger ring $\mathbb{Z}[(1 + \sqrt{-3})/2]$ has unique factorization and the smaller one does not (A7, @sec:intx-opening).
2. If the ring is right and factorization still fails, what replaces it?

This chapter answers the first question for every field: @sec:nfld-integers defines the integers of a number field. For $\sqrt{-26}$ it finds nothing new, so the ring was right. Chapter 3 answers the second question. It factors ideals in place of numbers, and it explains the solution $27 = 1 + 26$ with them. It also states, with a source, that there is no third solution.

::: check chk:nfld-opening
1. Expand $(3 + \sqrt{-26})^3$. Which solution of @eq:nfld-opening does it give?
2. Show that $35$ has two factorizations into irreducible elements in $\mathbb{Z}[\sqrt{-26}]$.
3. For which integers $c$ with $1 \leq c \leq 10$ is $3$ the norm of an element of $\mathbb{Z}[\sqrt{-c}]$?
:::
