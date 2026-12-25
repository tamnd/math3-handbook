---
title: Polynomials by values
---

Toom's method of @sec:dac-karatsuba multiplies polynomials through their values. This section makes the idea general. A polynomial of degree less than $n$ has two natural forms: its $n$ coefficients and its values at $n$ points. Products are cheap in the second form, and the next section converts between the two forms fast.

## Two forms of a polynomial

The coefficient form of $A(x) = \sum_{j<n} a_j x^j$ is the vector $(a_0, \dots, a_{n-1})$. In this form a sum of two polynomials takes $n$ additions. The product $C = AB$ has the coefficients
$$
c_k = \sum_{j=0}^{k} a_j b_{k-j} , \qquad 0 \le k \le 2n - 2 ,
$$
where $a_j = b_j = 0$ for $j \ge n$. The vector $c$ is the convolution of $a$ and $b$, and this formula needs $n^2$ products. The value of $A$ at one point $x_0$ takes $n - 1$ multiplications and $n - 1$ additions by Horner's rule:
$$
A(x_0) = a_0 + x_0 \bigl( a_1 + x_0 ( a_2 + \dots + x_0 (a_{n-2} + x_0 a_{n-1}) \dots ) \bigr) .
$$

Let $x_0, \dots, x_{m-1}$ be distinct numbers. The list of pairs $(x_0, A(x_0)), \dots, (x_{m-1}, A(x_{m-1}))$ is a **point-value representation** of $A$. Two polynomials given by their values at the same points are added and multiplied point by point: $C(x_i) = A(x_i) B(x_i)$. So the product takes only $m$ multiplications. The product $C$ has degree up to $2n - 2$, so we need $m \ge 2n - 1$ points, and $A$ and $B$ must be given at all of them.

@fig:dac-point-value shows two polynomials of degree 2 and their product of degree 4 at five points.

::: figure fig:dac-point-value {fig=d12-dac-point-value width=0.9}
(a) The polynomials $A(x) = 1 + x/2 - x^2/4$ and $B(x) = 1 - x/2 + x^2/4$ at the five points $x = -2, -1, 0, 1, 2$. (b) The products of the values, $-3, \frac{7}{16}, 1, \frac{15}{16}, 1$, and the only polynomial of degree at most 4 through them, $C(x) = 1 - x^2/4 + x^3/4 - x^4/16$.
:::

## A polynomial is fixed by its values

The form by values is a full description, as the next proposition shows. Its proof works for coefficients in any field, for example the rational, the real or the complex numbers, or the integers modulo a prime.

::: proposition prop:dac-interpolation (Interpolation)
Let $x_0, \dots, x_{n-1}$ be distinct and $y_0, \dots, y_{n-1}$ be any numbers. There is exactly one polynomial $A$ of degree less than $n$ with $A(x_i) = y_i$ for each $i$.
:::

::: proof
Existence: Lagrange's formula
$$
A(x) = \sum_{i=0}^{n-1} y_i \prod_{j \ne i} \frac{x - x_j}{x_i - x_j}
$$
has degree at most $n - 1$. The product for $i$ is 1 at $x_i$ and 0 at each other point $x_j$, so $A(x_i) = y_i$. Uniqueness: if $A$ and $A'$ both qualify, then $A - A'$ has degree less than $n$ and the $n$ roots $x_0, \dots, x_{n-1}$. A nonzero polynomial of degree $d$ has at most $d$ roots, so $A - A' = 0$.
:::

::: lean prop:dac-interpolation
:::

To find the coefficients from the values is to interpolate. So a product by values has three steps: evaluate $A$ and $B$ at $2n - 1$ points, multiply the values, and interpolate $C$. The middle step takes $O(n)$ operations. With Horner's rule at each point and Lagrange's formula, the first and the last step take $\Theta(n^2)$ operations, no better than the convolution formula. The gain must come from a choice of the points that makes evaluation and interpolation fast. The points $\pm x$ help: $A(x) = A_e(x^2) + x A_o(x^2)$, where $A_e$ and $A_o$ have the even and the odd coefficients of $A$. So the values at $x$ and $-x$ share the work of $A_e$ and $A_o$ at $x^2$. To repeat this split at each level, the squares must again come in pairs $\pm x^2$. The roots of unity have this property.

::: check chk:dac-point-value
1. Evaluate $2 + 3x - x^2 + 4x^3$ at $x = 2$ by Horner's rule, and count the operations.
2. Find the polynomial of degree at most 2 with the values 1, 0, 3 at the points $0, 1, 2$.
3. For $A$ and $B$ of degree 3, how many points do we need for the product by values?
:::
