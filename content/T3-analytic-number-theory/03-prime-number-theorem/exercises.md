---
title: Exercises
---

::: exercise exr:anpt-prime-sum {level=1}
Show that $\sum_{p \le x} p \sim \frac{x^2}{2 \log x}$.
:::

::: exercise exr:anpt-log-square {level=1}
Show that $\int_2^x \frac{dt}{\log^2 t} = \frac{x}{\log^2 x} + O\big( \frac{x}{\log^3 x} \big)$ for $x \ge 2$.
:::

::: exercise exr:anpt-doubling {level=1}
Show that $\pi(2x) - \pi(x) \sim \pi(x)$.
:::

::: exercise exr:anpt-powers-of-two {level=1}
Is there a power of 2 between $p_n$ and $p_{n + 1}$ for all large $n$?
:::

::: exercise exr:anpt-transfer-log {level=2}
Let $\psi(x) = x + O\big( \frac{x}{\log^2 x} \big)$ for $x \ge 2$. Show that $\pi(x) = \operatorname{li}(x) + O\big( \frac{x}{\log^3 x} \big)$.
:::

::: exercise exr:anpt-minus-one {level=2}
Chapter 7 shows more than $\pi(x) = \operatorname{li}(x) + O\big( \frac{x}{\log^3 x} \big)$. Suppose this here, and let $a$ be a real number.

1. Show that $\pi(x) - \frac{x}{\log x - a} = (1 - a) \frac{x}{\log^2 x} + O_a\big( \frac{x}{\log^3 x} \big)$ for large $x$. Which $a$ is the best?
2. Compare $a = 1$ with Legendre's value $a = 1.08366$ for $x = 10^6$ and $10^{12}$.
:::

::: exercise exr:anpt-dense {level=2}
Show that the fractions $\frac pq$ with primes $p$ and $q$ are dense in the positive real numbers.
:::

::: exercise exr:anpt-reciprocal-log {level=2}
1. Show that $\sum_p \frac{1}{p \log p}$ converges.
2. Show that the part with $p > x$ is $\sim \frac{1}{\log x}$. The sum up to $10^7$ is $1.5746$. Estimate the whole sum.
:::

::: exercise exr:anpt-mobius-to-psi {level=2}
Suppose that $M(x) = o(x)$. Prove $\psi(x) \sim x$ with @eq:anpt-mobius-bridge and @lem:ands-hyperbola. Hint: first take $b \le z$ with a fixed $z$.
:::

::: exercise exr:anpt-k-primes {level=2}
Let $k \ge 1$ be fixed, and let $\pi_k(x)$ be the number of $n \le x$ that are a product of $k$ primes, where equal primes are allowed. Show that $\pi_k(x) \sim \frac{x\, (\log \log x)^{k - 1}}{(k - 1)!\, \log x}$.

Hint: write $n = mq$ with the largest prime $q$, and show that $\frac xm \ge x^{1/k}$.
:::

::: exercise exr:anpt-newman-power {level=3}
Let $a_n \to 0$, and let $f(w) = \sum_{n = 0}^\infty a_n w^n$ for $\lvert w \rvert < 1$. Suppose that $f$ extends to a holomorphic function on an open set that contains the open unit disc and the point 1. Show that $\sum a_n$ converges to $f(1)$.

Hint: use a small circle $\lvert w - 1 \rvert = R$ and the factor $w^{-N} \frac{(w - w_+)(w - w_-)}{R^2}$, where $w_+$ and $w_-$ are the points of this circle with $\lvert w \rvert = 1$.
:::

::: exercise exr:anpt-liouville {level=3}
Let $\lambda(n) = (-1)^{\Omega(n)}$ as in @exr:ands-squarefree-series, and $L(x) = \sum_{n \le x} \lambda(n)$. Show $L(x) = o(x)$ in two ways: with @thm:anpt-tauberian, and with $\lambda(n) = \sum_{d^2 \mid n} \mu(\frac{n}{d^2})$ and $M(x) = o(x)$.
:::

::: exercise exr:anpt-one-sided {level=3}
Let $a_n$, $F$ and $c$ satisfy the hypotheses of @thm:anpt-tauberian, without the condition of part (b).

1. Show that $\frac{A(x)}{x} \to c$ if all $a_n$ are real and $a_n \ge -1$.
2. Show the same for complex $a_n$ with $\lvert a_n \rvert \le K$ for all $n$.
3. Which condition does @ex:anpt-signs break?
:::

::: exercise exr:anpt-ordered-products {level=3}
Let $h(n)$ be the number of ordered products from @sec:anpt-wiener-ikehara, and $F(s) = \sum h(n) n^{-s}$.

1. Show that $\zeta(\rho) = 2$ for exactly one real $\rho > 1$, and that $F(s) = \frac{1}{2 - \zeta(s)}$ for $\sigma > \rho$.
2. Show that $\zeta(\rho + it) \ne 2$ for real $t \ne 0$. Hint: look at $n = 2$ and $n = 3$.
3. Conclude that $\sum_{n \le x} h(n) \sim C x^\rho$, and find $C$.
:::

::: exercise exr:anpt-elementary {level=4 source=selberg1949}
Finish the elementary proof. Let $R(x) = \psi(x) - x$ and $V(u) = e^{-u} R(e^u)$.

1. Show $\lvert R(x) \rvert \log^2 x \le \sum_{n \le x} \Lambda_2(n)\, \lvert R(\frac xn) \rvert + O(x \log x)$. Use @eq:anpt-selberg-lambda at $x$ and at all $\frac xm$.
2. Replace $\Lambda_2(n)$ by $2 \log n$ and the sum by an integral: $\xi^2 \lvert V(\xi) \rvert \le 2 \int_0^\xi (\xi - u)\, \lvert V(u) \rvert\, du + O(\xi)$ for $\xi \ge 1$.
3. Show that $\big\lvert \int_a^b V(u)\, du \big\rvert$ is bounded for $0 \le a < b$. Show for $0 \le v \le \log 2$ and $u \ge 1$ that $\lvert V(u + v) \rvert \le \lvert V(u) \rvert + v + O(\frac1u)$.
4. Let $\alpha = \limsup \lvert V(u) \rvert$. Show that $\alpha > 0$ gives a contradiction.
5. Read the source and [@erdos1949]. Where does each of your steps appear?
:::

::: exercise exr:anpt-zagier {level=4 source=zagier1997}
1. The source has six steps and one analytic theorem. Find each of them in this book.
2. The source uses $\sum_p \frac{\log p}{p^s}$ in place of $-\frac{\zeta'(s)}{\zeta(s)}$. Show that the difference is holomorphic for $\sigma > \frac12$.
3. The source shows $\zeta(1 + it) \ne 0$ with a fourth power. Write this out, and compare it with $3 + 4 \cos \alpha + \cos 2\alpha \ge 0$.
4. How does the source treat the part of the contour near $\pm iR$? Add the missing detail.
:::

::: exercise exr:anpt-count-program {level=2 compute=true}
Write @alg:anpt-prime-count as a program, test it with the table of @sec:anpt-opening, and compute $\pi(10^{10})$. Count the subtractions for $x = 10^8$ and $x = 10^{10}$.
:::

::: exercise exr:anpt-lean {level=2 lean=true}
Mathlib has the prime number theorem as `Chebyshev.isEquivalent_theta_id`, and a bound for $\psi(x) - \theta(x)$ as `Chebyshev.abs_psi_sub_theta_le_sqrt_mul_log`. Prove in Lean that $\theta(x) \sim x$ gives $\psi(x) \sim x$.
:::

## Talk about it

- Explain to a friend how the primes can be irregular one by one and regular in the mean.
- You have ten minutes for the proof in a seminar. Which step do you show in full, and which steps do you only state?
- Project: take the primes of the form $4n + 1$, or the pairs of primes $p, p + 2$. Guess a density as Gauss did, and test it with a program. Which of your guesses can the methods of this chapter prove?
