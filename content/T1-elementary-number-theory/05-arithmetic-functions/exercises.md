---
title: Exercises
---

::: exercise exr:arf-compute {level=1}
Compute $\tau(n)$, $\sigma(n)$, $\varphi(n)$ and $\mu(n)$ for $n = 210$, $1024$ and $2025$.
:::

::: exercise exr:arf-sigma-odd {level=1}
Prove that $\sigma(n)$ is odd if and only if $n$ is a square or twice a square. Look at $\sigma(p^a)$ for odd $p$ and for $p = 2$.
:::

::: exercise exr:arf-convolution-12 {level=2}
Compute $(\mu * \tau)(12)$ and $(\varphi * \sigma)(12)$ from the definition. Then explain the first value with @ex:arf-convolution-examples, and check the second with the values at 4 and 3.
:::

::: exercise exr:arf-amicable {level=2}
Thābit ibn Qurra, in the ninth century, gave this rule. Let $k \geq 2$, and let $p = 3 \cdot 2^{k-1} - 1$, $q = 3 \cdot 2^k - 1$ and $r = 9 \cdot 2^{2k-1} - 1$ all be prime. Prove that $2^k p q$ and $2^k r$ form an amicable pair. Find the pairs for $k = 2$ and $k = 4$, and show that the rule fails for $k = 3$.
:::

::: exercise exr:arf-inverse-completely {level=2}
Let $f$ be multiplicative. Prove that $f$ is completely multiplicative if and only if $f^{-1} = \mu f$, the pointwise product. Deduce that the inverse of $\lambda$ is $\mu^2$.
:::

::: exercise exr:arf-liouville-sum {level=2}
Prove that $\sum_{d \mid n} \lambda(d)$ is 1 when $n$ is a square and 0 otherwise.
:::

::: exercise exr:arf-tau-bound {level=2}
Prove that $\tau(n) < 2\sqrt{n}$ for every $n \geq 1$. Then prove that $\tau(n) \leq 4 n^{1/3}$ by a bound on $(a + 1)/p^{a/3}$ for each prime $p$. Deduce that $\tau(n) > \sqrt{n}$ holds only for finitely many $n$. A computer search shows that the largest of them is 1260.
:::

::: exercise exr:arf-even-perfect-digits {level=3}
Let $n$ be an even perfect number.

1. Prove that the last digit of $n$ is 6 or 8.
2. Prove that $n \equiv 1 \pmod 9$ for $n \neq 6$. Use that $p$ is odd and $2^6 \equiv 1 \pmod 9$.
:::

::: exercise exr:arf-mu-floor {level=3}
Prove that $\sum_{n \leq x} \mu(n) \lfloor x/n \rfloor = 1$ for every real $x \geq 1$. Count the pairs $(n, m)$ with $nm \leq x$ by their product. Deduce that $\big| \sum_{n \leq x} \mu(n)/n \big| \leq 1$.
:::

::: exercise exr:arf-irreducible {level=3}
Let $N_p(n)$ be the number of monic irreducible polynomials of degree $n$ modulo $p$, as in @sec:arf-mobius.

1. Compute $N_2(n)$ for $n \leq 6$ and $N_3(2)$. List the irreducible polynomials of degree 2 modulo 3.
2. Prove that $n N_p(n) > p^n - 2 p^{n/2}$, and deduce that there is an irreducible polynomial of every degree modulo $p$.
3. Show that $n N_p(n)/p^n$ tends to 1, so about one monic polynomial of degree $n$ in $n$ is irreducible.
:::

::: exercise exr:arf-odd-perfect {level=3}
Let $n$ be an odd perfect number.

1. Prove that $\sigma(p^a)/p^a < p/(p - 1)$ for every prime power, and that $\sigma(n)/n < \prod_{p \mid n} p/(p - 1)$.
2. Deduce that $n$ has at least three distinct prime factors.
3. Suppose that $n$ has exactly three distinct prime factors $p < q < r$. Prove that $p = 3$, $q = 5$ and $r$ is 7, 11 or 13.
:::

::: exercise exr:arf-lambert {level=4 source=mobius1832}
This exercise follows Möbius's paper on the inversion of series. Work with formal power series, or with real $x$ in $(0, 1)$ and absolutely convergent sums. Let $f(x) = \sum_{n \geq 1} a_n x^n$ and
$$
F(x) = \sum_{m \geq 1} f(x^m) .
$$

1. Prove that $F(x) = \sum_{N \geq 1} b_N x^N$ with $b = a * \mathbf{1}$.
2. Prove that $f(x) = \sum_{m \geq 1} \mu(m) \, F(x^m)$.
3. Show that $\sum_{m \geq 1} x^m/(1 - x^m) = \sum_N \tau(N) x^N$ and $\sum_{m \geq 1} \varphi(m) x^m/(1 - x^m) = x/(1 - x)^2$.
4. Prove that $\sum_{m \geq 1} \mu(m) x^m/(1 - x^m) = x$.
:::

::: exercise exr:arf-dirichlet-divisor {level=4 source=hardy2008}
Use the fact from N1 that $H(m) = \log m + \gamma + \delta(m)$ with $|\delta(m)| \leq 1/m$ for integers $m \geq 1$.

1. With @prop:arf-hyperbola and $s = \lfloor \sqrt{x} \rfloor$, show that $D(x) = 2x H(s) - s^2 + E_1$ with $|E_1| \leq 2s$.
2. Write $s = \sqrt{x} - t$ with $0 \leq t < 1$. Show that $2x \log s = x \log x - 2t\sqrt{x} + E_2$ with $|E_2| \leq 2t^2$ for $x \geq 4$, using $|\log(1 - u) + u| \leq u^2$ for $0 \leq u \leq 1/2$.
3. Conclude that $|D(x) - x \log x - (2\gamma - 1)x| \leq C\sqrt{x}$ for $x \geq 4$, with an explicit $C$.
:::

::: exercise exr:arf-abundant-compute {level=2 compute=true}
Write a program that lists the abundant numbers below $10^5$ with a sieve for $\sigma$, as in @alg:arf-sieve. Check that there are 24794 of them, that the least odd one is 945, and that 210 of them are odd. Then print the proportion of abundant numbers below $10^k$ for $k = 2, \dots, 5$.
:::
