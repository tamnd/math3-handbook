---
title: When a formal series is a function
---

So far $x$ was a symbol, and no theorem of this chapter needed a value for it. Many generating functions are also functions of a real variable, and calculus then gives more: the formulas of N1 for known functions, and estimates of the size of the coefficients. This section is a Link to N1 Chapter 15. Nothing else in the book depends on it.

## Formal series with a radius {#sec:gf-convergence-link link=N1}

Let $A(x) = \sum a_n x^n$ be a formal power series whose [[radius-of-convergence|radius of convergence]] $R$ is positive (@def:radius-of-convergence). Then the [[power-series|power series]] defines a function $f_A(x) = \sum a_n x^n$ for $\lvert x \rvert < R$. Three results of N1 Chapter 15 say that the formal operations of this chapter agree with the operations on these functions:

- if $A$ and $B$ have positive radii, then the formal product $AB$ has a positive radius and $f_{AB} = f_A f_B$ near 0, by the product of power series (@prop:ps-product); the same holds for sums;
- the formal derivative $A'$ has the same radius, and $f_{A'} = (f_A)'$ (@thm:power-series-differentiable);
- two series that define the same function near 0 have the same coefficients (@cor:ps-uniqueness).

So an identity between functions near 0 gives an identity between formal series, and the converse holds when all series in the identity have positive radii. For example $f_E(x) = e^x$ for all $x$, by the series of the [[exponential-function|exponential function]] (@ex:ps-exp-sin-cos), and @prop:gf-exp-add becomes the rule $e^{ax} e^{bx} = e^{(a+b)x}$. The formal series $\frac{1}{1 - cx}$ is the sum of a [[geometric-series|geometric series]] for $\lvert x \rvert < 1/\lvert c \rvert$.

## The radius tells the growth {#sec:gf-radius-growth link=N1}

By the ratio formula (@prop:ps-ratio-radius), if $\lvert a_{n+1}/a_n \rvert$ tends to a limit $L > 0$, then $R = 1/L$. So the radius measures how fast the coefficients grow.

- For the Fibonacci numbers, $F_{n+1}/F_n$ tends to $\phi$, so the series @eq:gf-fibonacci has the radius $1/\phi = \phi - 1 \approx 0.618$. This is the root of $1 - x - x^2$ nearest to 0, where the function $\frac{x}{1 - x - x^2}$ is not defined. N1 treats this series in @ex:ps-fibonacci.
- For the Catalan numbers, by @eq:gf-catalan-ratio, $C_{n+1}/C_n = \frac{4n + 2}{n + 2}$ tends to 4, so $R = \frac14$.
- For the partition numbers, since $p(n) \ge 1$, the radius of @eq:gf-euler-product is at most 1. @exr:gf-partition-radius shows that it is exactly 1: $p(n)$ grows more slowly than $c^n$ for each $c > 1$.
- For the factorials, the ordinary series $\sum n! \, x^n$ has the radius 0. It defines no function, and yet the formal method of Section 6 worked with it. The exponential series of the derangements, $\frac{E(-x)}{1 - x}$, has the radius 1, and it is the function $\frac{e^{-x}}{1 - x}$. Its coefficients $D_n/n!$ tend to $e^{-1}$, as Chapter 5 showed (@prop:ie-derangement-limit).

## The Catalan series as a function {#sec:gf-catalan-function link=N1}

The proof of @thm:catalan-formula used the series $D(x) = 1 - 2x C(x)$ with $D(x)^2 = 1 - 4x$ and the constant term 1. Only one formal series has these two properties. Indeed, if $G^2 = H^2$ and both $G$ and $H$ have the constant term 1, then $(G - H)(G + H) = 0$. The series $G + H$ has the constant term 2, so it has an inverse (@prop:gf-inverse), and $G = H$. By the binomial series (@thm:binomial-series) with $\alpha = \frac12$, the function $\sqrt{1 - 4x}$ is a power series for $\lvert x \rvert < \frac14$, with the constant term 1, whose square is $1 - 4x$. By uniqueness its coefficients are those of $D$:
$$ D(x) = \sum_{n \ge 0} \binom{1/2}{n} (-4)^n x^n , \qquad C_n = -\frac12 \, d_{n+1} = -\frac12 \binom{1/2}{n+1} (-4)^{n+1} . $$
The coefficient $\binom{1/2}{n+1}$ of N1 (@def:ps-binomial-series) brings back $\frac{1}{n+1}\binom{2n}{n}$, as @exr:gf-catalan-binomial asks you to check. As functions,
$$ C(x) = \frac{1 - \sqrt{1 - 4x}}{2x} \qquad \text{for } 0 < \lvert x \rvert < \tfrac14 , $$
which is the solution of @eq:gf-catalan-equation that the quadratic formula gives, with the sign chosen so that $C(0) = 1$.

::: check chk:gf-convergence
1. What is the radius of convergence of the exponential generating function $\sum n! \, x^n/n!$ of the permutations?
2. What is the radius of $\frac{1}{(1 - 2x)(1 - 3x)}$?
3. Compute $\binom{1/2}{2}$ and check that $-\frac12 \binom{1/2}{2} (-4)^2 = C_1$.
:::
