---
title: The radius of convergence
---

## Growth rate and radius {#sec:acf-radius-link link=N1}

This section links the chapter to the [[power-series|power series]] of N1, and the elementary sections of the chapter use only its statements. A formal power series $A(x) = \sum a_n x^n$ of D1 has no value at a point. If its coefficients do not grow too fast, the series converges for small complex $z$, and $A(z)$ is a function. N1 found where it converges with the [[radius-of-convergence|radius of convergence]] and the [[limit-superior|limit superior]]. In the words of @def:acf-growth-rate, the growth rate $K$ of $(a_n)$ is $\limsup \lvert a_n \rvert^{1/n}$, and @thm:cauchy-hadamard of N1 reads as follows.

::: theorem thm:acf-growth-radius (Growth rate and radius) {lean="none: this library has it only for real sequences and a finite growth rate"}
Let $(a_n)$ have the exponential growth rate $K$. Then the series $\sum a_n z^n$ converges absolutely for the complex numbers $z$ with $\lvert z \rvert < 1/K$, and it diverges for $\lvert z \rvert > 1/K$, with $1/0 = \infty$ and $1/\infty = 0$. So its radius of convergence is $R = 1/K$.
:::

::: proof
The proof of @thm:cauchy-hadamard works for complex $z$ without change. Let $\lvert z \rvert < 1/K$ and choose $q$ with $K \lvert z \rvert < q < 1$. Then $\varepsilon = q/\lvert z \rvert - K > 0$, and condition 1 of @def:acf-growth-rate gives $\lvert a_n z^n \rvert \le q^n$ for large $n$, so the series converges absolutely by comparison with $\sum q^n$. Let $\lvert z \rvert > 1/K$. Then condition 2 gives $\lvert a_n z^n \rvert \ge 1$ for infinitely many $n$, the terms do not tend to 0, and the series diverges.
:::

So the growth rate and the radius are the same information: $K = 1/R$. A count with $R > 0$ grows at most exponentially, and its generating function is a function on the open disc $\lvert z \rvert < R$. Inside the disc the operations on formal series of D1 agree with the operations on functions. The sum, the product, the quotient by a series with $A(0) \ne 0$ and the composition $A(B(z))$ with $B(0) = 0$ are computed coefficient by coefficient on both sides, and the series converge absolutely where both factors do. For example, the formal series $1/(2 - e^x)$ of Chapter 8 is the function $1/(2 - e^z)$ near 0.

## The nearest singularity

The radius is the distance from 0 to the nearest singularity. The precise statement needs the analytic functions of complex analysis, which volume N5 develops. A function $f$ of a complex variable is analytic on an open set $U$ when it has a complex derivative at each point of $U$. Sums, products, quotients with a nonzero denominator and compositions of analytic functions are analytic, and so are $e^z$, $\sin z$ and the polynomials. We use two facts from N5 without proof.

1. A power series with radius $R > 0$ is analytic on the disc $\lvert z \rvert < R$.
2. If $f$ is analytic on a disc $\lvert z \rvert < \rho$, then its Taylor series at 0 converges to $f$ on the whole disc, so it has radius at least $\rho$.

The second fact is the surprise. The Taylor series of $1/(1 + x^2)$ at 0 has radius 1, although the function is smooth on the real line, and the reason is the pair of points $\pm i$ where it is not defined. For real functions no such rule holds. For analytic functions the disc of convergence grows until it meets a point where $f$ cannot be defined as an analytic function. So if $A(z)$ is analytic for $\lvert z \rvert < \rho$ and cannot be extended to an analytic function on any larger disc, then $R = \rho$, and the growth rate of the coefficients is $1/\rho$. The function $1/(2 - e^z)$ is analytic except where $e^z = 2$, at the points $\log 2 + 2\pi i k$ of @fig:acf-opening, and the nearest is $\log 2$. So the ordered set partitions have the growth rate $1/\log 2 \approx 1.4427$ for $a_n / n!$.

For a series with nonnegative coefficients, the real axis is enough to locate one nearest singularity.

::: theorem thm:acf-pringsheim (Vivanti and Pringsheim) {lean="none: not in Mathlib; needs the Taylor expansion of the sum at an inner point"}
Let $a_n \ge 0$ for all $n$, and let $\sum a_n z^n$ have the radius $R$ with $0 < R < \infty$. Then the function $A(z)$ cannot be extended to an analytic function on any disc around the point $z = R$.
:::

We state the theorem without proof. G. Vivanti and A. Pringsheim found it in the 1890s, and [@flajolet2009, Section IV.3] has a proof. The idea is that $\lvert A(z) \rvert \le A(\lvert z \rvert)$ for nonnegative coefficients, so the positive real point is the worst point of each circle. For a count, the theorem says that one looks on the positive real axis first: if $A(r)$ is finite for $0 < r < \rho$ and tends to $\infty$ as $r \to \rho$, then $R = \rho$. The Catalan series $(1 - \sqrt{1 - 4z})/(2z)$ has the value 2 at $r = 1/4$, which is finite, but the square root cannot be extended past $1/4$ as an analytic function, and $R = 1/4$.

The theorem does not exclude other singularities on the circle $\lvert z \rvert = R$. The series $1/(1 - z^2)$ has two of them, at $1$ and $-1$, and its coefficients $1, 0, 1, 0, \dots$ show the effect: the singularities on the circle interfere, and the coefficients oscillate. This is why the following sections need the complex plane even for counts with positive coefficients.

::: check chk:acf-radius-link
1. Find the radius of $\sum C_n z^n$ and of $\sum z^n / n!$ from the growth rates of the coefficients.
2. Where is $1/(1 - z - z^2)$ not analytic? Find its radius and check it with the growth rate of the Fibonacci numbers.
3. Find the radius of the series of $\exp\bigl(z/(1 - z)\bigr)$ by @thm:acf-pringsheim.
:::
