---
title: Two applications
---

## A prime plus a squarefree number

Is every number a prime plus a number that no square $d^2 > 1$ divides? Take $n = 20$ and subtract the primes:
$$ 18, \quad 17, \quad 15, \quad 13, \quad 9, \quad 7, \quad 3, \quad 1 . $$
Only $18$ and $9$ are divisible by a square. So $20$ is a prime plus a squarefree number in $6$ ways. How many ways should we expect for a large $n$?

Let $\ell$ be a prime. The number $n - p$ is divisible by $\ell^2$ if $p \equiv n \pmod{\ell^2}$. If $\ell$ does not divide $n$, this is one of the $\ell(\ell - 1)$ classes that contain infinitely many primes. So a part $\frac{1}{\ell(\ell - 1)}$ of the primes is lost. If $\ell$ divides $n$, then $\ell^2 \mid n - p$ is possible only for $p = \ell$, and nothing is lost. The product of what is left is the expected factor.

::: theorem thm:ansg-prime-squarefree (A prime plus a squarefree number)
Let $R(n)$ be the number of primes $p < n$ for which $n - p$ is squarefree. For every $A > 0$ and all $n \ge 3$
$$ R(n) = S(n) \operatorname{li}(n) + O_A\Big( \frac{n}{(\log n)^A} \Big) , \qquad S(n) = \prod_{p \nmid n} \Big( 1 - \frac{1}{p(p - 1)} \Big) \ge 0.3739 . $$ {#eq:ansg-prime-squarefree}
So every sufficiently large $n$ is the sum of a prime and a squarefree number.
:::

::: proof
We may assume that $A \ge 1$ and that $n$ is large. As in the proof of @cor:ands-squarefree, the number $\mu(m)^2$ is the sum of $\mu(d)$ over all $d$ with $d^2 \mid m$. So
$$ R(n) = \sum_{p < n} \mu(n - p)^2 = \sum_{d < \sqrt n} \mu(d) \; \# \{ p < n : p \equiv n \; (\operatorname{mod} d^2) \} . $$ {#eq:ansg-count-by-d}

*Primes that divide $n$.* There are at most $\frac{\log n}{\log 2}$ of them. We leave them out on the left side. For the other $p$, a common prime factor of $d$ and $n$ would divide $p$, which is not possible. So
$$ R(n) = \sum_{\substack{d < \sqrt n \\ \gcd(d, n) = 1}} \mu(d) \, N(d) + O(\log n) , $$ {#eq:ansg-coprime-d}
where $N(d)$ is the number of $p < n$ with $p \nmid n$ and $p \equiv n \pmod{d^2}$.

*Large $d$.* Let $y = (\log n)^{2A}$. For $d > y$ we forget that $p$ is a prime. There are at most $\frac{n}{d^2}$ numbers $m < n$ with $d^2 \mid m$, so $N(d) \le \frac{n}{d^2}$. These $d$ add at most $n \sum_{d > y} d^{-2} \le \frac{2n}{y}$.

*Small $d$.* For $d \le y$ the modulus $d^2$ is at most $(\log n)^{4A}$. So @thm:ansg-siegel-walfisz applies with the exponent $4A$, and $N(d) = \frac{\operatorname{li}(n)}{\varphi(d^2)} + O_A\big( n e^{-\kappa \sqrt{\log n}} + \log n \big)$. The $y$ errors add to $O_A\big( \frac{n}{(\log n)^A} \big)$. The main terms give $\operatorname{li}(n)$ times the sum of $\frac{\mu(d)}{\varphi(d^2)}$ over $d \le y$ with $\gcd(d, n) = 1$.

*The complete sum.* We have $\varphi(d^2) = d \varphi(d)$. For squarefree $d$ moreover $\varphi(d) \ge \sqrt{d/2}$, because $p - 1 \ge \sqrt p$ for $p \ge 3$. So the terms with $d > y$ add at most $\sqrt 2 \sum_{d > y} d^{-3/2} = O(y^{-1/2}) = O\big( (\log n)^{-A} \big)$. The complete sum converges absolutely, its terms are multiplicative, and it is zero at higher prime powers. By @thm:ands-euler-product it is the product $S(n)$. This proves the formula.

*The factor.* Each factor of $S(n)$ is less than $1$, except that primes $p \mid n$ give none. So $S(n)$ is at least the product over all primes, which is $0.373956\dots$ Now $\operatorname{li}(n) \sim \frac{n}{\log n}$, and with $A = 2$ the main term wins for large $n$.
:::

The factor of $p = 2$ is $\frac12$. So an even number has about twice as many ways as an odd one, before the other primes count. All powers of $10$ have the factor $S(10) = 0.787275$.

| $n$ | $S(n)$ | ways $R(n)$ | $S(n) \operatorname{li}(n)$ |
|---|---|---|---|
| $10^3$ | $0.787275$ | $138$ | $139.0$ |
| $10^4$ | $0.787275$ | $973$ | $980.2$ |
| $10^5$ | $0.787275$ | $7580$ | $7580.5$ |
| $10^6$ | $0.787275$ | $61842$ | $61900.7$ |
| $10^6 + 3$ | $0.373956$ | $29304$ | $29402.9$ |

The number $10^6 + 3$ is a prime. So it has the smallest possible factor, up to the last digit shown.

::: figure fig:ansg-prime-squarefree {fig=t3-ansg-prime-squarefree width=0.95}
The number of ways to write $n \le 2000$ as a prime plus a squarefree number (points), and the main term $S(n) \operatorname{li}(n)$ (crosses). The two large bands are the even and the odd numbers. The factors of $3$ and $5$ split them further.
:::

The proof gives no $n_0$ from which on $R(n) > 0$, because it uses @thm:ansg-siegel-walfisz with the exponent $4A$. The computer finds $R(n) > 0$ for all $n$ from $3$ to $2000$.

Look at the proof once more. The classes modulo $d^2$ are needed only for $d$ up to a power of $\log n$. For larger $d$ a bound without primes was enough, because $\sum d^{-2}$ converges. Many applications of the theorem have this form (@exr:ansg-totient-mean, @exr:ansg-shifted-squarefree).

## The least prime in a class

By Dirichlet's theorem each class $a$ with $\gcd(a, q) = 1$ contains a prime. How long must one wait for the first one?

::: corollary cor:ansg-least-prime (The least prime in a class)
For every $\varepsilon > 0$ there is a number $K(\varepsilon)$ such that for all $q \ge 1$ and $\gcd(a, q) = 1$ the least prime $p \equiv a \pmod q$ satisfies
$$ p \le K(\varepsilon) \, \exp(q^\varepsilon) . $$ {#eq:ansg-least-prime}
For $\varepsilon \le \frac12$ this proof gives no way to compute $K(\varepsilon)$.
:::

::: proof
Let $A = \frac1\varepsilon$ and $x = \exp(q^\varepsilon)$, so that $q = (\log x)^A$. If $q$ is so large that $x \ge 3$, then @thm:ansg-siegel-walfisz gives a constant $K_1$ that depends only on $\varepsilon$, with
$$ \theta(x; q, a) \ge \frac{x}{\varphi(q)} - K_1 x e^{-\kappa \sqrt{\log x}} \ge \frac xq \Big( 1 - K_1 q \, e^{-\kappa q^{\varepsilon/2}} \Big) . $$ {#eq:ansg-theta-positive}
The last bracket tends to $1$ for $q \to \infty$. So there is a $q_0(\varepsilon)$ such that $\theta(x; q, a) > 0$ for all $q \ge q_0(\varepsilon)$, and the class contains a prime $p \le x$. For the finitely many classes with $q < q_0(\varepsilon)$ we use @thm:anpr-dirichlet and take $K(\varepsilon)$ large enough.
:::

This is far from the truth. The table shows the largest of the $\varphi(q)$ least primes for some $q$, and @fig:ansg-least-prime shows it for all $q \le 300$.

| $q$ | $10$ | $100$ | $163$ | $300$ |
|---|---|---|---|---|
| largest least prime | $19$ | $487$ | $4451$ | $1489$ |
| $q \log^2 q$ | $53.0$ | $2120.8$ | $4229.2$ | $9759.9$ |

::: figure fig:ansg-least-prime {fig=t3-ansg-least-prime width=0.95}
For each $q$ from $3$ to $300$: the largest of the least primes in the classes prime to $q$ (points), and the function $q \log^2 q$ (dashed). Only a few points lie above the curve.
:::

The generalized Riemann hypothesis gives the bound $O(q^2 \log^4 q)$ with a computable constant: by @cor:anxf-grh-progressions the main term $\frac{x}{\varphi(q)}$ is then larger than the error. Yu. V. Linnik proved without any hypothesis that the least prime is at most a constant times a fixed power of $q$ [@linnik1944]. His proof needs more facts about the zeros.

::: check chk:ansg-applications
1. Write $n = 30$ in all ways as a prime plus a squarefree number. Compare with $S(30) \operatorname{li}(30)$, where $S(30) = 0.944731$ and $\operatorname{li}(30) = 11.98$.
2. Why could we not use @thm:ansg-siegel-walfisz for all $d < \sqrt n$ in the first proof?
3. Why can one compute a constant $K(\varepsilon)$ for @cor:ansg-least-prime if $\varepsilon > \frac12$? Use a remark of Section 8.6.
:::
