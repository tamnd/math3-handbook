---
title: Division that depends on the order
---

Throughout this chapter $k$ is a field and $P = k[x_1, \dots, x_n]$ with $n \ge 1$. In examples the variables are $x, y, z$, and we write $x > y > z$ for their order. We follow A4, Chapter 11: a *monomial* is a product $x^\alpha = x_1^{\alpha_1} \cdots x_n^{\alpha_n}$ with $\alpha \in \mathbb{N}^n$, with coefficient $1$. A *term* is $c x^\alpha$ with $c \in k$ nonzero. An example with coefficients other than $0$ and $\pm 1$ is over $\mathbb{Q}$, unless the text says something else.

## One variable

In $k[x]$ every ideal has one generator $g$. If $g \ne 0$, division gives $f = qg + r$ with $r = 0$ or $\deg r < \deg g$. The remainder $r$ is unique, and $f \in (g)$ exactly when $r = 0$. Each step of the division removes the leading term of what is left of $f$.

## Two variables

Let $f = x^2y + xy^2 + y^2$, and divide it by $f_1 = xy - 1$ and $f_2 = y^2 - 1$ in $k[x, y]$. We compare degrees first, and then the power of $x$. So $xy$ is the leading term of $f_1$, and $y^2$ is the leading term of $f_2$. As in @fig:grob-opening, we use $f_1$ whenever its leading term divides the leading term of what is left, and $f_2$ otherwise. If neither divides, the leading term moves to the remainder. Three subtractions give
$$ f = (x + y)(xy - 1) + 1 \cdot (y^2 - 1) + (x + y + 1) . $$ {#eq:grob-first}
With $f_2$ first, the term $xy^2$ goes to $f_2$, and the result is
$$ f = (x + 1)(y^2 - 1) + x(xy - 1) + (2x + 1) . $$ {#eq:grob-second}
Both remainders contain no multiple of $xy$ or of $y^2$, so neither division can go on.

What went wrong? Subtract the two equations. The difference of the remainders is $y - x$, and it lies in $I = (xy - 1, y^2 - 1)$. In fact
$$ x - y = y(xy - 1) - x(y^2 - 1) . $$ {#eq:grob-hidden}
The leading term $x$ of this element is not divisible by $xy$ or by $y^2$. So the division does not see that $x - y$ lies in $I$, and its remainder is $x - y$ itself.

The cure is to add $x - y$ to the list. With $x - y$ and $y^2 - 1$ the remainder of $f$ is $2y + 1$, in both orders of the two divisors. This chapter shows why, and how to find the missing elements for any ideal.

::: check chk:grob-opening
1. Check @eq:grob-second by multiplying out.
2. Divide $f = x^2y + xy^2 + y^2$ by $x - y$ and $y^2 - 1$, and find the remainder $2y + 1$.
3. Is $2x + 1$ in the ideal $(xy - 1, y^2 - 1)$ of $\mathbb{Q}[x, y]$? Use the points where both generators are $0$.
:::
