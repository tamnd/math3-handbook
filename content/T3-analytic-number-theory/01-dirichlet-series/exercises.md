---
title: Exercises
---

::: exercise exr:ands-abscissas {level=1}
Find $\sigma_c$ and $\sigma_a$ for the series with $a_n = (-1)^n$, with $a_n = \log n$ and with $a_n = 2^{-n}$.
:::

::: exercise exr:ands-squarefree-series {level=1}
Let $\lambda(n) = (-1)^{\Omega(n)}$, where $\Omega(n)$ counts the prime factors with their multiplicity. Find the series of $\mu(n)^2$ and $\lambda(n)$ from their Euler products. Which product do the two series have, and what does this say about $\mu^2 * \lambda$?
:::

::: exercise exr:ands-sqrt-sum {level=1}
Show that $\sum_{n \le x} \sqrt n = \frac23 x^{3/2} + O(\sqrt x)$ for $x \ge 1$. Compare both sides for $x = 100$.
:::

::: exercise exr:ands-loglog {level=1}
Show that $\sum_{2 \le n \le x} \frac{1}{n \log n} = \log \log x + c + O\big( \frac{1}{x \log x} \big)$ for $x \ge 2$ with a constant $c$. Use @eq:ands-harmonic and $f(t) = \frac{1}{\log t}$.
:::

::: exercise exr:ands-gap {level=2}
For each $\delta$ with $0 \le \delta \le 1$ find a Dirichlet series with $\sigma_a - \sigma_c = \delta$. Hint: add two series that you know.
:::

::: exercise exr:ands-growth {level=2}
Suppose that $\sum a_n$ diverges, so that $\sigma_c \ge 0$. Let $A(x) = \sum_{n \le x} a_n$. Show that $\sigma_c = \limsup_{x \to \infty} \frac{\log \lvert A(x) \rvert}{\log x}$, with $\log 0 = -\infty$. Why is the formula false for $a_n = 2^{-n}$?
:::

::: exercise exr:ands-phi-mean {level=2}
1. Show that the mean value of $\frac{\varphi(n)}{n}$ is $\frac{6}{\pi^2}$, with an error $O(\frac{\log x}{x})$ for the mean up to $x \ge 2$.
2. Use partial summation to find $\sum_{n \le x} \varphi(n)$ with an error $O(x \log x)$.
:::

::: exercise exr:ands-two-omega-sum {level=2}
1. Show that $2^{\omega(n)} = \sum_{d^2 \mid n} \mu(d)\, \tau(\frac{n}{d^2})$.
2. Show that $\sum_{n \le x} 2^{\omega(n)} = \frac{6}{\pi^2}\, x \log x + O(x)$ for $x \ge 2$.
3. Find the next term, with an error $O(\sqrt x \log x)$.
:::

::: exercise exr:ands-circle {level=2}
Prove @prop:ands-circle with the squares of @fig:ands-circle. Give a constant for the error.
:::

::: exercise exr:ands-omega-mean {level=2}
Show that the average of $\omega(n)$ over $n \le x$ is $\log \log x + B + O(\frac{1}{\log x})$ for $x \ge 2$.
:::

::: exercise exr:ands-turan {level=3}
Prove Turán's theorem: for almost all $n \le x$ the number $\omega(n)$ differs from $L = \log \log x$ by at most $L^{3/4}$. The number of exceptions, divided by $x$, tends to 0.

1. Show that $\sum_{n \le x} \omega(n)^2 \le x (P^2 + P)$ with $P = \sum_{p \le x} \frac1p$.
2. Show that $\sum_{n \le x} (\omega(n) - L)^2 = O(xL)$ for $x \ge 16$.
3. Count the $n \le x$ with $\lvert \omega(n) - L \rvert > L^{3/4}$.
:::

::: exercise exr:ands-lcm {level=3}
By T1 (@exr:cheb-lcm) $\log \operatorname{lcm}(1, 2, \dots, n) = \psi(n)$. Use only the first formula of @eq:ands-mertens-first to find constants $0 < c < C$ with $cn \le \psi(n) \le Cn$ for all large $n$. Hint: look at the integers between $\frac nK$ and $n$.
:::

::: exercise exr:ands-tau-size {level=3}
1. Let $0 < \delta < 1$. Show that $\tau(n) \le n^\delta \big( 1 + \frac{1}{\delta \log 2} \big)^{2^{1/\delta}}$. Hint: $\frac{\tau(n)}{n^\delta}$ is a product over the primes, and the factors with $p^\delta \ge 2$ are at most 1.
2. Show that $\log \tau(n) \le (1 + o(1))\, \log 2 \cdot \frac{\log n}{\log \log n}$ for $n \to \infty$.
3. Show that the products of the first primes reach this size.
:::

::: exercise exr:ands-zeros {level=3}
1. Let $F(s) = \sum a_n n^{-s}$ converge somewhere. Suppose that $F(s_k) = 0$ for infinitely many $s_k$ with real parts $\sigma_k > \sigma_a + 1$ and $\sigma_k \to \infty$. Show that all $a_n$ are 0.
2. Show with $1 - 2^{-s}$ that infinitely many zeros in a half-plane are not enough.
:::

::: exercise exr:ands-dirichlet-paper {level=4 source=dirichlet1849}
Read how the source finds the mean value of $\tau(n)$ and of $\varphi(n)$. Write a report with these parts.

1. Compare its proof for $\tau$ with ours. Where does each step of @lem:ands-hyperbola appear?
2. Divide $n$ by $1, 2, \dots, n$. For which part of the divisors $d$ is the remainder smaller than $\frac d2$? Show with $D(2n)$ and $D(n)$ that it tends to $2 - 2 \log 2 = 0.6137$, and give an error term.
:::

::: exercise exr:ands-mertens-paper {level=4 source=mertens1874}
Mertens did not use our two weighted means. His way starts with the series $\sum_p p^{-1-\delta}$ and its part with $p > x$.

1. Show with @eq:ands-mertens-first that for fixed $x \ge 2$ and $\delta \to 0$ we have $\sum_{p > x} \frac{1}{p^{1 + \delta}} = \int_x^\infty \frac{dt}{t^{1 + \delta} \log t} + O(\frac{1}{\log x})$.
2. Show that the integral is $-\log \delta - \log \log x - \gamma + o(1)$. Use @eq:ands-mean-h.
3. Conclude @lem:ands-mertens-constant.
4. Read the source, and say how it finds Euler's constant and which bound it has for the error.
:::

::: exercise exr:ands-circle-error {level=2 compute=true}
Let $E(x)$ be the number of lattice points with $a^2 + b^2 \le x$ minus $\pi x$. Compute $E(x)$ for all integers $x \le 10^6$. Print the largest values of $\lvert E(x) \rvert\, x^{-1/2}$ and $\lvert E(x) \rvert\, x^{-1/4}$, and the root of the mean of $E^2$ up to $10^k$. Which power of $x$ do you see?
:::

::: exercise exr:ands-lean {level=2 lean=true}
Prove in Lean that $\sum_{d \mid n} \Lambda(d) = \log n$ for $n \ge 1$ (look for this in Mathlib). Then prove the first step of the first theorem of Mertens: $\sum_{n \le N} \log n = \sum_{d \le N} \Lambda(d) \lfloor \frac Nd \rfloor$.
:::

## Talk about it

- Explain to a friend why the average of $\tau(n)$ grows, although every second number is odd and has few divisors.
- You teach partial summation to a class that knows integration by parts. Which picture do you draw, and which sum do you compute first?
- Project: choose an arithmetic function that is not in our table, for example the number of ways to write $n$ as a product of three factors. Find its series, guess its average, and test the guess with a program.
