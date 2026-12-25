---
title: Pictures from Mars
---

Mariner 6 and Mariner 7 sent pictures of Mars in 1969. A picture was a list of numbers of 6 bits, one for the brightness of each point. An encoder turned each number into a word of 32 bits [@rice2024]. Mariner 9 used the same code in 1971, as one part of a longer code.

The code is linear. Its generator matrix has six rows: the word $11 \dots 1$ and the five words marked in @fig:rmc-opening. In these five words the letter at position $x$ is one binary digit of the number $x = 0, 1, \dots, 31$. To explain the pattern, we read a word as a function and a position as a point.

## Words are functions

Let $m \ge 0$. The points of $\mathbb{F}_2^m$ are the vectors $x = (x_1, \dots, x_m)$ of bits. We give the point $x$ the number
$$ x_1 + 2 x_2 + 4 x_3 + \dots + 2^{m-1} x_m , $$ {#eq:rmc-order}
with the bits read as integers. This puts the $2^m$ points in an order. For $m = 3$ the order is $000, 100, 010, 110, 001, 101, 011, 111$, so the points with $x_m = 0$ come first.

A word $c$ of length $2^m$ has one letter for each point. So it is a function $c \colon \mathbb{F}_2^m \to \mathbb{F}_2$, and we write $c(x)$ for the letter at the point $x$. Logic calls these functions Boolean functions.

For a set $S \subseteq \{1, \dots, m\}$ let
$$ x_S = \prod_{i \in S} x_i , $$ {#eq:rmc-monomial}
with $x_{\varnothing} = 1$. This monomial has degree $|S|$. We do not need the higher powers, since $x_i^2 = x_i$ for $x_i \in \mathbb{F}_2$. The function $x_S$ has the value 1 exactly at the points with $x_i = 1$ for all $i \in S$. These points form a subcube with $2^{m - |S|}$ points (@fig:rmc-cube): some coordinates are fixed, and the others are free.

::: figure fig:rmc-cube {fig=d5-rmc-cube width=0.95}
The seven monomials of degree at most 2 in three variables. The filled points of each cube are those where the monomial has the value 1. A monomial of degree $s$ gives a subcube of dimension $3 - s$: the whole cube, a face or an edge.
:::

## Every function is a polynomial

::: proposition prop:rmc-polynomials (Functions on $\mathbb{F}_2^m$ are polynomials)
Let $m \ge 0$. For every function $c \colon \mathbb{F}_2^m \to \mathbb{F}_2$ there are unique coefficients $a_S \in \mathbb{F}_2$, one for each $S \subseteq \{1, \dots, m\}$, with
$$ c(x) = \sum_{S} a_S x_S \quad \text{for all } x \in \mathbb{F}_2^m . $$ {#eq:rmc-polynomial}
:::

::: proof
Let $b \in \mathbb{F}_2^m$. The product $\prod_{i=1}^{m} (x_i + b_i + 1)$ is 1 at $x = b$ and 0 at every other point. Multiply it out: it is a sum of monomials $x_S$. Every $c$ is the sum of these products over the points $b$ with $c(b) = 1$, so every $c$ has the form @eq:rmc-polynomial.

There are $2^m$ sets $S$, so there are $2^{2^m}$ choices of the coefficients. There are also $2^{2^m}$ functions. Each function comes from at least one choice, so it comes from exactly one.
:::

::: lean prop:rmc-polynomials
:::

The right side of @eq:rmc-polynomial is a [[multivariate-polynomial-ring|polynomial in $m$ variables]] of degree at most 1 in each variable. In this chapter we call such a polynomial reduced. So a word of length $2^m$ has a degree, the degree of its reduced polynomial. For example, the word $00011110$ is $x_3 + x_1 x_2$, of degree 2.

The 64 words of @fig:rmc-opening are the words of degree at most 1 for $m = 5$.

::: check chk:rmc-opening
1. Write the word $0110$ of length 4 as a reduced polynomial in $x_1$ and $x_2$.
2. How many functions $\mathbb{F}_2^5 \to \mathbb{F}_2$ are there, and how many of them are words of @fig:rmc-opening?
3. At how many points of $\mathbb{F}_2^5$ is $x_1 x_3 x_4$ equal to 1?
:::
