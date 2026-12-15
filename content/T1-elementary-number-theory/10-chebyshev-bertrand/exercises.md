---
title: Exercises
---

::: exercise exr:cheb-small-values {level=1}
Compute $\pi(30)$, $\theta(30)$ and $\psi(30)$, giving $\theta$ and $\psi$ as logarithms of integers. Check that $e^{\psi(30)}$ is the least common multiple of $1, 2, \dots, 30$.
:::

::: exercise exr:cheb-legendre-guess {level=1}
Compare $\pi(x)$ with $x/\log x$ and with Legendre's $x/(\log x - 1.08366)$ for $x = 10^3$, $10^6$ and $10^9$, using the values of @sec:cheb-counting. Which is closer, and what are the relative errors at $10^9$?
:::

::: exercise exr:cheb-factorial-zeros {level=1}
In how many zeros does $1000!$ end? Compute $v_7(1000!)$ by both forms of @thm:cheb-legendre-formula.
:::

::: exercise exr:cheb-legendre-digits {level=2}
Show that $v_2(n!) = n - s_2(n)$. Deduce that $2^n \nmid n!$ for $n \geq 1$, and that $v_2(n!) = n - 1$ exactly when $n$ is a power of 2.
:::

::: exercise exr:cheb-kummer-rows {level=2}
Use @prop:cheb-kummer to show that row $n$ of Pascal's triangle has exactly $2^{s_2(n)}$ odd entries. Which rows have only odd entries? Check the counts for rows 30 and 31 in @fig:cheb-kummer.
:::

::: exercise exr:cheb-central-lower {level=2}
Prove by induction that $\binom{2n}{n} \geq 4^n/(2\sqrt n)$ for $n \geq 1$. Compare with @prop:cheb-central-bounds.
:::

::: exercise exr:cheb-lcm {level=2}
Show that $\psi(n) = \log \operatorname{lcm}(1, 2, \dots, n)$ for $n \geq 1$. Then use @prop:cheb-central-primes to show that $\binom{2n}{n}$ divides $\operatorname{lcm}(1, \dots, 2n)$, and deduce $\psi(2n) \geq n \log 4 - \log 2n$.
:::

::: exercise exr:cheb-theta-pi {level=3}
Show that the three statements $\pi(x) \log x / x \to 1$, $\theta(x)/x \to 1$ and $\psi(x)/x \to 1$ are equivalent. Hint: for $0 < \varepsilon < 1$, the primes in $(x^{1 - \varepsilon}, x]$ give $\theta(x) \geq (1 - \varepsilon) \log x \, \bigl(\pi(x) - x^{1 - \varepsilon}\bigr)$.
:::

::: exercise exr:cheb-nth-prime {level=3}
Let $p_k$ be the $k$th prime. Use @thm:cheb-bounds to show that there are constants $a, b > 0$ with $a\, k \log k \leq p_k \leq b\, k \log k$ for all $k \geq 2$.
:::

::: exercise exr:cheb-factorial-square {level=2}
Use @thm:cheb-bertrand to show that $n!$ is not a perfect square for $n \geq 2$.
:::

::: exercise exr:cheb-harmonic-integer {level=2}
Show that $1 + \frac12 + \cdots + \frac1n$ is not an integer for $n \geq 2$. Hint: take a prime $p$ with $n/2 < p \leq n$, and multiply by $\operatorname{lcm}(1, \dots, n)$.
:::

::: exercise exr:cheb-erdos-reciprocals {level=3}
This is Erdős's proof that $\sum 1/p$ diverges [@erdos1938]. Suppose it converges, and choose $k$ with $\sum_{i > k} 1/p_i < 1/2$. Show that fewer than $N/2$ numbers $n \leq N$ have a prime factor $p_i$ with $i > k$. Show that at most $2^k \sqrt N$ numbers $n \leq N$ have all their prime factors among $p_1, \dots, p_k$, by writing $n = r s^2$ with $r$ squarefree. Reach a contradiction with $N = 4^{k + 1}$.
:::

::: exercise exr:cheb-cyclotomic-compute {level=1}
Compute $\Phi_8$, $\Phi_9$, $\Phi_{10}$ and $\Phi_{12}$. Check that $\Phi_9(x) = \Phi_3(x^3)$ and $\Phi_{10}(x) = \Phi_5(-x)$.
:::

::: exercise exr:cheb-run-proof {level=1}
Run the proof of @thm:cheb-primes-one-mod-n for $n = 4$, starting from the empty list, for two steps with $k = 1$. Then run one step for $n = 3$ and for $n = 5$.
:::

::: exercise exr:cheb-five-mod-six {level=2}
Show that there are infinitely many primes $p \equiv 5 \pmod 6$. Hint: consider $6 p_1 \cdots p_r - 1$. Why does this argument fail for the class $1 \pmod 6$?
:::

::: exercise exr:cheb-chebyshev-source {level=4 source=chebyshev1852}
Chebyshev worked with $T(x) = \log \lfloor x \rfloor !$ and with $U(x) = T(x) + T(x/30) - T(x/2) - T(x/3) - T(x/5)$. Show that $T(x) = \sum_{n \leq x} \psi(x/n)$. Explain why $\psi(x) - \psi(x/6) \leq U(x) \leq \psi(x)$. Show how the estimate $U(x) = Ax + O(\log x)$, with $A = \log\bigl(2^{1/2} 3^{1/3} 5^{1/5} 30^{-1/30}\bigr)$, gives the constants of @rem:cheb-chebyshev-constants.
:::

::: exercise exr:cheb-gaps-compute {level=2 compute=true}
Use the Go function `Pi` to compute $\pi(10^9)$. Then find the longest gap between consecutive primes below $10^6$. For each $n$ with $1000 \leq n \leq 10^6$ let $p$ be the least prime with $p > n$. Find the largest value of $(p - n)/n$, and compare it with the bound $p \leq 2n$ of Bertrand's postulate.
:::
