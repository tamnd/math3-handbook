---
title: Adding and subtracting
---

A frame for a photo is cut from a board. The outer edge of the frame is a rectangle $x + 6$ cm by $x + 4$ cm, and the hole for the photo is $x$ cm by $x - 2$ cm. Later we find that the areas are $x^2 + 10x + 24$ and $x^2 - 2x$ cm². The area of the wood is the difference
$$ \left(x^2 + 10x + 24\right) - \left(x^2 - 2x\right) = 12x + 24. $$
The two areas are quadratic, but their difference is linear: the $x^2$ terms cancel. In this section we learn to add and subtract polynomials, and we see when the degree falls.

## The sum of two polynomials

To add two polynomials, we write all their terms in one sum, and we collect like terms.

::: example ex:poly-add
Let $p = 2x^2 + 3x + 1$ and $q = x^2 - 5x + 4$. Then
$$ p + q = 2x^2 + 3x + 1 + x^2 - 5x + 4 = (2 + 1)x^2 + (3 - 5)x + (1 + 4) = 3x^2 - 2x + 5. $$
:::

It helps to write the polynomials in columns, with one column for each power of $x$, as we write numbers in columns to add them. A missing power gets the coefficient 0.

$$ \begin{array}{rrrrr} & 3x^3 & +\,0x^2 & -\,4x & +\,7 \\ + & x^3 & +\,2x^2 & +\,4x & -\,1 \\ \hline & 4x^3 & +\,2x^2 & +\,0x & +\,6 \end{array} $$

So $\left(3x^3 - 4x + 7\right) + \left(x^3 + 2x^2 + 4x - 1\right) = 4x^3 + 2x^2 + 6$. The $x$ terms cancel, and the standard form has no $x$ term.

In the column form, a polynomial is a list of coefficients, and we add the lists place by place. @fig:poly-degree-drop shows this as a table, with the columns for $x^3$, $x^2$, $x$ and 1.

::: figure fig:poly-degree-drop {fig=s15-poly-degree-drop width=0.9}
Coefficient tables for two sums. (a) $p = 2x^3 + x - 3$ and $q = x^2 - x + 5$ have the degrees 3 and 2. The sum keeps the leading coefficient 2 of $p$, so its degree is 3. (b) $p = 2x^3 + x - 3$ and $r = -2x^3 + 4x^2 + 1$ have the same degree 3, and their leading coefficients add up to 0. The shaded column of the sum is 0, and the degree falls to 2.
:::

## The opposite and the difference

The *opposite* of a polynomial $q$ is the polynomial $-q$, whose coefficients are the opposites of the coefficients of $q$. For example $-\left(x^2 - 5x + 4\right) = -x^2 + 5x - 4$. The sum $q + (-q)$ is 0, because each pair of coefficients adds up to 0.

To subtract $q$ from $p$, we add the opposite: $p - q = p + (-q)$. So we change the sign of every term of $q$ and then add. The brackets around $q$ are important: the minus sign acts on all of $q$.

::: example ex:poly-subtract
(a) $\left(3x^2 + 2x - 1\right) - \left(x^2 - 4x + 5\right) = 3x^2 + 2x - 1 - x^2 + 4x - 5 = 2x^2 + 6x - 6$.

(b) The area of the frame of the opening: $\left(x^2 + 10x + 24\right) - \left(x^2 - 2x\right) = x^2 + 10x + 24 - x^2 + 2x = 12x + 24$.

(c) $\left(x^3 - 1\right) - \left(x^3 - x\right) = x - 1$.
:::

::: pitfall pit:poly-subtract
The most common error with polynomials is a lost sign in a subtraction. The minus sign in front of a bracket changes the sign of every term in the bracket, not only of the first term.

| Wrong | Right |
| --- | --- |
| $(5x + 3) - (2x + 1) = 3x + 4$ | $(5x + 3) - (2x + 1) = 5x + 3 - 2x - 1 = 3x + 2$ |
| $x^2 - (x - 4) = x^2 - x - 4$ | $x^2 - (x - 4) = x^2 - x + 4$ |
:::

## The degree of a sum

In @fig:poly-degree-drop, the sum of a polynomial of degree 3 and one of degree 2 has the degree 3. The sum of two polynomials of degree 3 can have the degree 2. Here is the general rule.

::: proposition prop:poly-degree-sum (The degree of a sum)
Let $p$ and $q$ be polynomials that are not 0, with the degrees $m$ and $n$.

1. If $p + q \ne 0$, then the degree of $p + q$ is at most the larger of $m$ and $n$.
2. If $m \ne n$, then the degree of $p + q$ is the larger of $m$ and $n$.
3. If $m = n$, then the degree of $p + q$ is less than $n$ exactly when the leading coefficients of $p$ and $q$ add up to 0.
:::

::: proof
Say that $m \ge n$. The other case is the same with $p$ and $q$ in the other order. Write $p$ and $q$ in standard form, and add a term with the coefficient 0 for each missing power. Then
$$ p = a_mx^m + \cdots + a_1x + a_0, \qquad q = b_mx^m + \cdots + b_1x + b_0, $$
where $a_m \ne 0$. If $n < m$, then the coefficients $b_k$ of $q$ for $k > n$ are 0; if $n = m$, then $b_m \ne 0$. We collect like terms in $p + q$:
$$ p + q = \left(a_m + b_m\right)x^m + \cdots + \left(a_1 + b_1\right)x + \left(a_0 + b_0\right). $$
This sum has no power of $x$ higher than $x^m$. So if $p + q \ne 0$, its degree is at most $m$. This proves statement 1.

If $m > n$, then $b_m = 0$, and the coefficient of $x^m$ in $p + q$ is $a_m + 0 = a_m \ne 0$. So the degree of $p + q$ is $m$. This proves statement 2.

If $m = n$, then the coefficient of $x^m$ in $p + q$ is $a_m + b_m$. When $a_m + b_m \ne 0$, the degree of $p + q$ is $m$. When $a_m + b_m = 0$, the term with $x^m$ is gone, and the degree is less than $m$, or $p + q = 0$. This proves statement 3.
:::

The same holds for a difference, since $p - q = p + (-q)$, and $-q$ has the same degree as $q$. In a difference of two polynomials of the same degree, the degree falls exactly when the leading coefficients are equal. The frame of the opening is an example: both areas have the leading coefficient 1, so the degree of the difference is less than 2.

::: example ex:poly-degree-sum
(a) $\left(x^4 + 3x\right) + \left(2x^2 - 1\right)$ has the degree 4, by statement 2.

(b) $\left(3x^2 + x\right) + \left(-3x^2 + 5\right) = x + 5$ has the degree 1. The degree fell by 1.

(c) $\left(x^2 + x\right) - \left(x^2 + x - 7\right) = 7$ has the degree 0. The degree fell by 2.

(d) $\left(2x - 1\right) + \left(1 - 2x\right) = 0$. Here the sum has no degree.
:::

::: pitfall pit:poly-degree-sum-add
Do not add the degrees for a sum. The sum $\left(x^2 + 1\right) + \left(x^3 + 1\right) = x^3 + x^2 + 2$ has the degree 3, not 5. The degrees add for a product, as we see in Section 4.
:::

## Tiles with signs

Tiles can show subtraction too. We use light tiles for positive terms and dark tiles for negative terms. A light tile and a dark tile of the same kind make a zero pair: together they stand for 0, and we may remove them. @fig:poly-tiles-sum shows the sum $\left(2x^2 + x - 3\right) + \left(-x^2 + 2x + 1\right)$.

::: figure fig:poly-tiles-sum {fig=s15-poly-tiles-sum width=0.9}
The sum $\left(2x^2 + x - 3\right) + \left(-x^2 + 2x + 1\right)$ with tiles. Light tiles are positive and dark tiles are negative. The rings mark the zero pairs: one pair of $x^2$ tiles and one pair of small squares. The tiles that stay show $x^2 + 3x - 2$.
:::

Since we add coefficients, and coefficients are numbers, the sum of polynomials has the rules of the sum of numbers: $p + q = q + p$, $(p + q) + r = p + (q + r)$, $p + 0 = p$ and $p + (-p) = 0$.

::: check chk:poly-adding
1. Compute $\left(4x^3 - x + 2\right) + \left(x^2 + x - 5\right)$ and $\left(4x^3 - x + 2\right) - \left(x^2 + x - 5\right)$.
2. Find the error: $\left(x^2 - 3x\right) - \left(2x^2 - x + 1\right) = -x^2 - 4x + 1$.
3. The polynomials $p$ and $q$ have the degree 5. What can the degree of $p + q$ be?
4. Find a polynomial $q$ such that $\left(3x^2 - x\right) + q = x + 4$.
:::
