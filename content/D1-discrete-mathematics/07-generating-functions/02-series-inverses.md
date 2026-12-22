---
title: The geometric series and its relatives
---

Most generating functions in this chapter are fractions such as $\frac{1}{1 - 2x}$ or $\frac{x}{1 - x - x^2}$. This section says what a fraction of formal power series means, and it gives the series of the simplest fractions. They come from one identity.

## The geometric series

::: theorem thm:geometric-series-formal (The formal geometric series)
For each number $c$,
$$ (1 - cx) \sum_{n \ge 0} c^n x^n = 1 . $$
In particular $(1 - x)(1 + x + x^2 + \dots) = 1$.
:::

::: proof
By @eq:gf-convolution with $a_0 = 1$, $a_1 = -c$ and $a_k = 0$ for $k \ge 2$, the coefficient of $x^n$ in the product is $c^n - c \cdot c^{n-1} = 0$ for $n \ge 1$, and $1$ for $n = 0$.
:::

::: lean thm:geometric-series-formal
:::

With finite sums this is the school formula $(1 - c)(1 + c + \dots + c^{n-1}) = 1 - c^n$. In the formal world the term $c^n x^n$ moves to higher and higher powers of $x$ and does not appear in any fixed coefficient, so the right side is exactly 1.

## Inverses

A series $B(x)$ with $A(x) B(x) = 1$ is an inverse of $A(x)$. By @thm:geometric-series-formal, $\sum c^n x^n$ is an inverse of $1 - cx$. The series $x$ has no inverse, because the constant term of $x B(x)$ is 0 for each $B(x)$.

::: proposition prop:gf-inverse (Which series have an inverse)
A formal power series $A(x) = \sum a_n x^n$ has an inverse exactly when $a_0 \ne 0$. The inverse is then unique. Its coefficients are $b_0 = 1/a_0$ and, for $n \ge 1$,
$$ b_n = -\frac{1}{a_0} \sum_{k=1}^{n} a_k b_{n-k} . $$ {#eq:gf-inverse}
:::

::: proof
The constant term of $A(x) B(x)$ is $a_0 b_0$, so an inverse needs $a_0 b_0 = 1$, and $a_0 \ne 0$. Let $a_0 \ne 0$. The equation $A(x) B(x) = 1$ says $a_0 b_0 = 1$ and $\sum_{k=0}^{n} a_k b_{n-k} = 0$ for $n \ge 1$. The second equation is $a_0 b_n = -\sum_{k=1}^n a_k b_{n-k}$. So the equations fix $b_0, b_1, b_2, \dots$ one after the other, as in @eq:gf-inverse, and the series made from these numbers is an inverse. If $B$ and $B^*$ are two inverses, then $B = B (A B^*) = (B A) B^* = B^*$ by @prop:convolution-product.
:::

::: lean prop:gf-inverse
:::

We write the inverse as $\frac{1}{A(x)}$, and $\frac{B(x)}{A(x)}$ for $B(x) \cdot \frac{1}{A(x)}$. With this notation the fractions of formal power series follow the rules of fractions of numbers, as long as each denominator has a nonzero constant term. For example $\frac{1}{A(x) B(x)} = \frac{1}{A(x)} \cdot \frac{1}{B(x)}$, because the product of the right side with $A(x) B(x)$ is 1. The geometric series now reads
$$ \frac{1}{1 - cx} = \sum_{n \ge 0} c^n x^n . $$ {#eq:gf-geometric}

## Two substitutions

Let $A(x) = \sum a_n x^n$. For a number $c$, the series $A(cx) = \sum a_n c^n x^n$ multiplies the coefficient of $x^n$ by $c^n$. For an integer $m \ge 1$, the series $A(x^m) = \sum a_n x^{mn}$ moves the coefficient of $x^n$ to $x^{mn}$ and has zeros in between. Both substitutions respect sums and products: for $x \mapsto cx$ the coefficient of $x^n$ in $A(cx) B(cx)$ is $\sum_k a_k c^k b_{n-k} c^{n-k} = c^n \sum_k a_k b_{n-k}$, and for $x \mapsto x^m$ the products of terms keep their exponents in step. So they also respect inverses. From $\frac{1}{1 - x} = \sum x^n$ we get
$$ \frac{1}{1 + x} = \sum_{n \ge 0} (-1)^n x^n , \qquad \frac{1}{1 - x^m} = \sum_{n \ge 0} x^{mn} = 1 + x^m + x^{2m} + \dots . $$

::: pitfall pit:gf-substitute
Not every substitution makes sense. The expression $\sum_{n \ge 0} (1 + x)^n$ is not a formal power series: its constant term would be $1 + 1 + 1 + \dots$, a sum of infinitely many terms. A series $B(x)$ can be put in for $x$ in $\sum a_n x^n$ only when $B$ has the constant term 0. Then $B(x)^n$ has no terms below $x^n$, and each coefficient of $\sum a_n B(x)^n$ is a finite sum.
:::

## Powers of the geometric series

The product of $k$ geometric series counts the ways to choose $k$ numbers $e_1, \dots, e_k \ge 0$ with a given sum.

::: proposition prop:gf-negative-powers (Powers of $1/(1 - x)$)
For each integer $k \ge 1$ and each number $c$,
$$ \frac{1}{(1 - cx)^k} = \sum_{n \ge 0} \binom{n + k - 1}{k - 1} c^n x^n . $$ {#eq:gf-negative-powers}
:::

::: proof
Take $c = 1$ first. By @prop:convolution-product, the coefficient of $x^n$ in the product of $k$ copies of $\sum_{e \ge 0} x^e$ is the number of tuples $(e_1, \dots, e_k)$ of integers $e_i \ge 0$ with $e_1 + \dots + e_k = n$. By stars and bars (@thm:stars-and-bars) this number is $\binom{n + k - 1}{k - 1}$. For a general $c$, substitute $cx$ for $x$.
:::

::: lean prop:gf-negative-powers
:::

For $k = 2$ the formula reads $\frac{1}{(1 - x)^2} = \sum (n + 1) x^n$. The derivative gives the same result: by @prop:gf-derivative the derivative of $(1 - x) \cdot \frac{1}{1 - x} = 1$ is $-\frac{1}{1 - x} + (1 - x) \bigl( \frac{1}{1 - x} \bigr)' = 0$, so $\bigl( \frac{1}{1 - x} \bigr)' = \frac{1}{(1 - x)^2}$, and the derivative of $\sum x^n$ is $\sum (n + 1) x^n$.

## A table of series

The geometric series, the substitutions, the shift by $x^m$ and the derivative give the series of many fractions. Some of them come up again and again.

| Sequence $a_n$ | Generating function $\sum a_n x^n$ |
| --- | --- |
| $1$ | $\frac{1}{1 - x}$ |
| $c^n$ | $\frac{1}{1 - cx}$ |
| $1$ if $m$ divides $n$, else $0$ | $\frac{1}{1 - x^m}$ |
| $n + 1$ | $\frac{1}{(1 - x)^2}$ |
| $n$ | $\frac{x}{(1 - x)^2}$ |
| $\binom{n + k - 1}{k - 1}$ | $\frac{1}{(1 - x)^k}$ |
| $\binom{m}{n}$ | $(1 + x)^m$ |
| $a_0 + a_1 + \dots + a_n$ | $\frac{A(x)}{1 - x}$ |

The last line holds because the coefficient of $x^n$ in $A(x) \cdot \sum x^j$ is $\sum_{k \le n} a_k \cdot 1$. It turns sums into products, as in the next example.

::: example ex:gf-sum-integers (The sum $1 + 2 + \dots + n$)
The sequence $a_n = n$ has the generating function $\frac{x}{(1 - x)^2}$. So the partial sums $s_n = 0 + 1 + \dots + n$ have the generating function $\frac{x}{(1 - x)^3}$. By @eq:gf-negative-powers with $k = 3$, its coefficient of $x^n$ is the coefficient of $x^{n-1}$ in $\frac{1}{(1 - x)^3}$, that is, $\binom{n + 1}{2} = \frac{n(n + 1)}{2}$. @fig:gf-convolution shows the same sums once more, with the index shifted by one.
:::

::: check chk:gf-inverses
1. Find the first four coefficients of the inverse of $1 - x - x^2$ by @eq:gf-inverse.
2. Write the coefficient of $x^n$ in $\frac{1}{(1 + 2x)^2}$.
3. Which of $2 + x$, $x + x^2$ and $-1$ have an inverse?
:::
