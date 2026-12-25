---
title: Two applications
---

## A prime plus a squarefree number

Is every number a prime plus a number that no square $d^2 > 1$ divides? Take $n = 20$ and subtract the primes. This gives $18, 17, 15, 13, 9, 7, 3, 1$, and only $18$ and $9$ are divisible by such a square. So there are $6$ ways. How many should we expect for a large $n$?

Let $\ell$ be a prime. The number $n - p$ is divisible by $\ell^2$ if $p \equiv n \pmod{\ell^2}$. If $\ell$ does not divide $n$, this is one of the $\ell(\ell - 1)$ classes that contain infinitely many primes. So a part $\frac{1}{\ell(\ell - 1)}$ of the primes is lost. If $\ell$ divides $n$, then $\ell^2 \mid n - p$ is possible only for $p = \ell$, and nothing is lost.

::: theorem thm:ansg-prime-squarefree (A prime plus a squarefree number)
Let $R(n)$ be the number of primes $p < n$ for which $n - p$ is squarefree. For every $A > 0$ and all $n \ge 3$
$$ R(n) = S(n) \operatorname{li}(n) + O_A\Big( \frac{n}{(\log n)^A} \Big) , \qquad S(n) = \prod_{p \nmid n} \Big( 1 - \frac{1}{p(p - 1)} \Big) \ge 0.3739 . $$ {#eq:ansg-prime-squarefree}
So every sufficiently large $n$ is the sum of a prime and a squarefree number.
:::

::: proof
We may assume that $A \ge 1$ and that $n$ is large. As in the proof of @cor:ands-squarefree, the number $\mu(m)^2$ is the sum of $\mu(d)$ over all $d$ with $d^2 \mid m$. So
$$ R(n) = \sum_{p < n} \mu(n - p)^2 = \sum_{d < \sqrt n} \mu(d) \; \# \{ p < n : p \equiv n \; (\operatorname{mod} d^2) \} . $$

*Primes that divide $n$.* There are at most $\frac{\log n}{\log 2}$ of them. We leave them out on the left side, with an error $O(\log n)$. For the other $p$, a common prime factor of $d$ and $n$ would divide $p$, which is not possible. So only the $d$ with $\gcd(d, n) = 1$ are left. Let $N(d)$ be the number of $p < n$ with $p \nmid n$ and $p \equiv n \pmod{d^2}$.

*Large $d$.* Let $y = (\log n)^{2A}$. There are at most $\frac{n}{d^2}$ numbers $m < n$ with $d^2 \mid m$, so $N(d) \le \frac{n}{d^2}$. These $d$ add at most $n \sum_{d > y} d^{-2} \le \frac{2n}{y}$.

*Small $d$.* For $d \le y$ the modulus $d^2$ is at most $(\log n)^{4A}$. So @thm:ansg-siegel-walfisz applies with the exponent $4A$, and $N(d) = \frac{\operatorname{li}(n)}{\varphi(d^2)} + O_A\big( n e^{-\kappa \sqrt{\log n}} + \log n \big)$. The $y$ errors add to $O_A\big( \frac{n}{(\log n)^A} \big)$. The main terms give $\operatorname{li}(n)$ times the sum of $\frac{\mu(d)}{\varphi(d^2)}$ over $d \le y$ with $\gcd(d, n) = 1$.

*The complete sum.* We have $\varphi(d^2) = d \varphi(d)$. For squarefree $d$ moreover $\varphi(d) \ge \sqrt{d/2}$, because $p - 1 \ge \sqrt p$ for $p \ge 3$. So the terms with $d > y$ add at most $\sqrt 2 \sum_{d > y} d^{-3/2} = O(y^{-1/2}) = O\big( (\log n)^{-A} \big)$. By @thm:ands-euler-product the complete sum is the product $S(n)$. This proves the formula.

*The factor.* The product $S(n)$ is at least the product over all primes, which is $0.373956\dots$ Now $\operatorname{li}(n) \sim \frac{n}{\log n}$, and with $A = 2$ the main term wins for large $n$.
:::

The factor of $p = 2$ is $\frac12$. So an even number has about twice as many ways as an odd one, before the other primes count. All powers of $10$ have the factor $S(10) = 0.787275$. The number $10^6 + 3$ is a prime, and its factor is $0.373956$. @fig:ansg-prime-squarefree shows all $n \le 1200$.

| $n$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ | $10^6 + 3$ |
|---|---|---|---|---|---|
| ways $R(n)$ | $138$ | $973$ | $7580$ | $61842$ | $29304$ |
| $S(n) \operatorname{li}(n)$ | $139.0$ | $980.2$ | $7580.5$ | $61900.7$ | $29402.9$ |

::: figure fig:ansg-prime-squarefree {fig=t3-ansg-prime-squarefree width=0.95}
The number of ways to write $n \le 1200$ as a prime plus a squarefree number (points), and the main term $S(n) \operatorname{li}(n)$ (crosses, for every 17th $n$). The two large bands are the even and the odd numbers. The factors of $3$ and $5$ split them further.
:::

The proof gives no $n_0$ from which on $R(n) > 0$, because it uses @thm:ansg-siegel-walfisz with the exponent $4A$. The computer finds $R(n) > 0$ for all $n$ from $3$ to $2000$.

The proof needs the classes modulo $d^2$ only for $d$ up to a power of $\log n$. For larger $d$ a bound without primes was enough. Many applications of the theorem have this form (@exr:ansg-totient-mean, @exr:ansg-shifted-squarefree).

## The least prime in a class

By Dirichlet's theorem each class $a$ with $\gcd(a, q) = 1$ contains a prime. How long must one wait for the first one?

::: corollary cor:ansg-least-prime (The least prime in a class)
For every $\varepsilon > 0$ there is a number $K(\varepsilon)$ such that for all $q \ge 1$ and $\gcd(a, q) = 1$ the least prime $p \equiv a \pmod q$ satisfies
$$ p \le K(\varepsilon) \, \exp(q^\varepsilon) . $$ {#eq:ansg-least-prime}
For $\varepsilon \le \frac12$ this proof gives no way to compute $K(\varepsilon)$.
:::

::: proof
Let $A = \frac1\varepsilon$ and $x = \exp(q^\varepsilon)$, so that $q = (\log x)^A$. If $q$ is so large that $x \ge 3$, then @thm:ansg-siegel-walfisz gives a constant $K_1$ that depends only on $\varepsilon$, with
$$ \theta(x; q, a) \ge \frac{x}{\varphi(q)} - K_1 x e^{-\kappa \sqrt{\log x}} \ge \frac xq \Big( 1 - K_1 q \, e^{-\kappa q^{\varepsilon/2}} \Big) . $$
The last bracket tends to $1$ for $q \to \infty$. So there is a $q_0(\varepsilon)$ such that $\theta(x; q, a) > 0$ for all $q \ge q_0(\varepsilon)$, and the class contains a prime $p \le x$. For the finitely many classes with $q < q_0(\varepsilon)$ we use @thm:anpr-dirichlet and take $K(\varepsilon)$ large enough.
:::

This is far from the truth. For $q = 100$ there are $40$ classes, and the largest of their least primes is $487$. For $q = 163$ it is $4451$, a little more than $q \log^2 q = 4229.2$. @fig:ansg-least-prime shows this for all $q \le 300$.

::: figure fig:ansg-least-prime {fig=t3-ansg-least-prime width=0.95}
For each $q$ from $3$ to $300$: the largest of the least primes in the classes prime to $q$ (points), and the function $q \log^2 q$ (dashed). $18$ of the $298$ points lie above the curve.
:::

The generalized Riemann hypothesis gives for $q \ge 2$ the bound $O(q^2 \log^4 q)$ with a computable constant (@cor:anxf-grh-progressions). Yu. V. Linnik proved without any hypothesis that the least prime is at most a constant times a fixed power of $q$ [@linnik1944].

::: check chk:ansg-applications
1. Write $n = 30$ in all ways as a prime plus a squarefree number. Compare with $S(30) \operatorname{li}(30)$, where $S(30) = 0.944731$ and $\operatorname{li}(30) = 11.98$.
2. Why could we not use @thm:ansg-siegel-walfisz for all $d < \sqrt n$ in the first proof?
3. Why can one compute a constant $K(\varepsilon)$ for @cor:ansg-least-prime if $\varepsilon > \frac12$? Use a remark of Section 8.6.
:::
