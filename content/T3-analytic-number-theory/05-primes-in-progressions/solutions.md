---
title: Solutions
---

## Check yourself

::: answer chk:anpr-opening
1. All numbers in these classes are multiples of 3. The class 3 contains the prime 3 and no other one. The class 6 contains no prime.
2. $N$ is prime to 6, so its prime factors are $\equiv 1$ or $5 \pmod 6$. If all were $\equiv 1$, then $N \equiv 1$. Modulo 12 there are the classes 1, 5, 7 and 11, and $77 = 7 \cdot 11 \equiv 5 \pmod{12}$ has no prime factor in the class 5.
3. The numbers are $1, 6, 11, 16, 21, 26$. Only 11 and $16 = 2^4$ are prime powers, so $\psi(30; 5, 1) = \log 11 + \log 2 = 3.09$.
:::

::: answer chk:anpr-reduction
1. $\frac12 \big( \chi_0(n) + \chi_{-4}(n) \big)$.
2. The proof uses only $|\chi(p)| \le 1$ and the sum over all primes. The primes that divide $q$ give 0, and this makes the sum smaller.
3. In the bound for $\frac{L'(s, \chi)}{L(s, \chi)}$ on $[1, 2]$. If $L(1, \chi) = 0$, then $\log L(s, \chi)$ contains $-\log \frac{1}{s - 1}$, and this can cancel the main term.
:::

::: answer chk:anpr-complex
1. The residue of $L(s, \chi_0)$ at 1 is $\frac45$. The limit is $\frac45 \cdot (0.8648^2 + 0.2042^2) \cdot 0.4304 = 0.2719$. The last row gives $0.001 \cdot 272.44 = 0.2724$.
2. For example $q = 3, 4, 8$: every unit has the square 1. (The complete list is 3, 4, 6, 8, 12, 24.) At most one of the characters $\chi \ne \chi_0$ has a zero at 1. For $q = 3$ and $q = 4$ there is only one such character, and the proposition only says that a zero is simple.
3. Under this hypothesis $P(s) \to \infty$ for $s \to 1$, because of the pole of $L(s, \chi_0)$. With finitely many prime powers $p^k \equiv 1$ the sum in @eq:anpr-product would stay bounded. But $p^{\varphi(q)} \equiv 1$ for every $p \nmid q$, so there are infinitely many of them in any case.
:::

::: answer chk:anpr-real
1. $r(45) = r(9) r(5) = 1 \cdot 2 = 2$, and $45 = 3^2 + 6^2$ gives 8 pairs with signs and order. $r(50) = r(2) r(25) = 1 \cdot 3 = 3$, and $50 = 1^2 + 7^2 = 5^2 + 5^2$ gives $8 + 4 = 12$ pairs.
2. Now $|E(x)| \le E$ with $E = \frac12 \sqrt q \log q$. With $\sqrt x = 4eE$ we get $x L(1, \chi) \ge E$, so $L(1, \chi) \ge \frac{1}{16 e^2 E}$. So $c = \frac{1}{8 e^2}$.
3. In Step 1. For a complex character $r(n)$ is not real in general, and we cannot drop terms. The other steps hold for all $\chi \ne \chi_0$.
:::

::: answer chk:anpr-dirichlet
1. Step 3, the division. The equation @eq:anpr-times-l stays true, but its left side is 0. Steps 1, 2 and 4 stay true, and Step 5 has no input. By @eq:anpr-ghost one then expects $-\log x + O_q(1)$ for the sum with this $\chi$.
2. Subtract @eq:anpr-mertens for the two classes. The terms $\frac12 \log\log x$ cancel, and the limit is $B(4, 1) - B(4, 3) = -0.334981\ldots$
3. If $d = \gcd(a, q) > 1$, then $d$ divides all numbers in the class. So the class contains at most one prime, and the sum stays bounded.
:::

::: answer chk:anpr-asymptotic
1. Then $\chi^2 = \chi_0$, and $L(\sigma, \chi_0)^3 \, |L(\sigma + it, \chi_0)|^4 \, |L(\sigma + 2it, \chi_0)| \ge 1$. This is the inequality for $\zeta(s)$ without the primes that divide $q$, and it proves that $\zeta(1 + it) \ne 0$.
2. The limit is 0. If $\Lambda(n) \ne 0$ in this class, then $n$ is a power of a prime $p \mid q$. So $\psi(x; q, a) \le \sum_{p \mid q} \log x = O_q(\log x)$.
3. One half: two of the four classes modulo 10.
:::

::: answer chk:anpr-races
1. Only the class 1, since $5^2$, $7^2$, $11^2$ and $1$ are all $\equiv 1 \pmod{12}$. We expect it to be the last one. Up to $10^6$ it has $19\,564$ primes, and the others have $19\,611$, $19\,667$ and $19\,654$.
2. No. At such a prime only the count of the class 3 grows. If the class 1 is ahead after it, then it was ahead before.
3. The primes are $5, 13, 17, 29$ and $3, 7, 11, 19, 23$. The powers $9$ and $25$ are $\equiv 1$ with the weight $\frac12$, and $27 \equiv 3$ with the weight $\frac13$. So $\Pi(30; 4, 1) = 5$ and $\Pi(30; 4, 3) = 5\frac13$.
:::

::: answer chk:anpr-uses
1. The symbols of $-1$ and $2$ give $p \equiv 5 \pmod 8$. Then $\big( \frac 3p \big) = \big( \frac p3 \big) = -1$ gives $p \equiv 2 \pmod 3$. So $p \equiv 5 \pmod{24}$, and the least one is $p = 5$.
2. One half. By reciprocity $\big( \frac{-3}{p} \big) = \big( \frac p3 \big)$, so these are the primes $p \equiv 1 \pmod 3$.
3. @thm:anpr-dirichlet gives infinitely many primes of each pattern, and equal shares if each $p$ has the weight $\frac{\log p}{p}$. The number of primes up to $x$ needs the stronger theorem.
:::

::: answer chk:anpr-computing
1. The sieve counts every prime in its class, and $2 \equiv 2 \pmod 4$. The race takes only the classes 1 and 3.
2. $-0.20883445 + 0.39609648 + 0.13865040 - 0.26441522 = 0.06149721$, and $B - \frac15 = 0.06149721$.
3. $\log L(1, \chi_{-4}) = \log \frac\pi4 = -0.2416$, then $-\frac12 \log L(2, \chi_0) = -\frac12 \log \frac{\pi^2}{8} = -0.1050$, and $-\frac13 \log L(3, \chi_{-4}) = -\frac13 \log \frac{\pi^3}{32} = 0.0105$. The sum is $-0.3361$, near $-0.3350$. For odd $k$ the function of $\chi_{-4}$ occurs, and for even $k$ the one of $\chi_0$.
:::

## Exercises

::: solution exr:anpr-six-k-five
Let $p_1, \dots, p_k$ be primes $\equiv 5 \pmod 6$, and let $N = 6 p_1 \cdots p_k - 1$. Then $N \equiv 5 \pmod 6$ and $N \ge 5$. The number $N$ is prime to 6, so its prime factors are $\equiv 1$ or $5$. They are not all $\equiv 1$, because then $N \equiv 1$. So $N$ has a prime factor $p \equiv 5 \pmod 6$. It is not a $p_i$, since $p_i \mid N + 1$. So no finite list is complete. For the list $5, 11$ we get $N = 329 = 7 \cdot 47$, and the new prime is 47.
:::

::: solution exr:anpr-three-square
For $p = 2$ and $p = 3$ it is a square. For $p > 3$ we have $\big( \frac 3p \big) = 1$ exactly if $p \equiv \pm 1 \pmod{12}$ (@prop:rcp-three-five). These are two of the four units modulo 12. By @thm:anpr-prime-number the share tends to $\frac12$. Up to $10^6$ the two classes have $19\,564 + 19\,654 = 39\,218$ primes, and the other two have $39\,278$.
:::

::: solution exr:anpr-last-digits
1. We need primes $p \equiv m \pmod{10^k}$. Since $m$ ends with 1, 3, 7 or 9, it is prime to 10, and so $\gcd(m, 10^k) = 1$. @thm:anpr-dirichlet gives infinitely many. For $m = 1111$ the numbers $1111 = 11 \cdot 101$, $11\,111 = 41 \cdot 271$, $21\,111$, $31\,111$ and so on are the candidates. The first prime among them is $101\,111$.
2. The share is $\frac{1}{\varphi(10^k)} = \frac{1}{4 \cdot 10^{k - 1}}$, by @thm:anpr-prime-number.
:::

::: solution exr:anpr-detector-eight
The characters are $\chi_0$, $\chi_{-4}$, $\chi_8$ and $\chi_{-8}$, with the values

| $n$ | 1 | 3 | 5 | 7 |
| --- | --- | --- | --- | --- |
| $\chi_0$ | $1$ | $1$ | $1$ | $1$ |
| $\chi_{-4}$ | $1$ | $-1$ | $1$ | $-1$ |
| $\chi_8$ | $1$ | $-1$ | $-1$ | $1$ |
| $\chi_{-8}$ | $1$ | $1$ | $-1$ | $-1$ |

The rows added give $4, 0, 0, 0$. So $\frac14 (\chi_0 + \chi_{-4} + \chi_8 + \chi_{-8})$ is the first function. For the class 3 the coefficients are the values at 3, and the function is $\frac14 (\chi_0 - \chi_{-4} - \chi_8 + \chi_{-8})$. By @lem:anpr-log-l
$$ \sum_{p \equiv 1 \, (8)} \frac{1}{p^s} = \frac14 \big( \log L(s, \chi_0) + \log L(s, \chi_{-4}) + \log L(s, \chi_8) + \log L(s, \chi_{-8}) \big) + R , \qquad |R| \le \frac12 . $$
:::

::: solution exr:anpr-cyclotomic
1. The polynomial $X^q - 1$ is the product of the $\Phi_d$ with $d \mid q$. So $m^q \equiv 1 \pmod p$, and the order $d$ of $m$ divides $q$. Suppose that $d < q$. Then $m$ is a root of $X^d - 1$ and of $\Phi_q$ modulo $p$, and $X^q - 1$ is divisible by $(X^d - 1) \Phi_q(X)$. So $m$ is a double root of $X^q - 1$ modulo $p$, and the derivative $q m^{q - 1}$ is $\equiv 0$. This is impossible, since $p \nmid q$ and $p \nmid m$. So $d = q$. The order divides $p - 1$, and $p \equiv 1 \pmod q$.
2. Let $p_1, \dots, p_k$ be primes $\equiv 1 \pmod q$. Take $m = t q p_1 \cdots p_k$ with $t \ge 1$ so large that $\Phi_q(m) > 1$. The constant term of $\Phi_q$ is $\pm 1$, because it divides the constant term $-1$ of $X^q - 1$. So $\Phi_q(m) \equiv \pm 1 \pmod m$. A prime factor $p$ of $\Phi_q(m)$ does not divide $m$. So $p \nmid q$, and $p$ is not one of the $p_i$. By part 1, $p \equiv 1 \pmod q$. So no finite list is complete.
:::

::: solution exr:anpr-s-version
1. We have $1 < s \le 2$. By @eq:anpr-class-series the sum of $\frac{\Lambda(n)}{n^s}$ over $n \equiv a$ is $-\frac{1}{\varphi(q)} \sum_\chi \overline{\chi(a)} \frac{L'(s, \chi)}{L(s, \chi)}$. For $\chi \ne \chi_0$ the quotient is continuous on $[1, 2]$ by @thm:anpr-nonvanishing, so it is $O_q(1)$. For $\chi_0$ the simple pole gives $-\frac{L'(s, \chi_0)}{L(s, \chi_0)} = \frac{1}{s - 1} + O_q(1) = \log x + O_q(1)$. The prime powers with $k \ge 2$ contribute at most $\sum_p \frac{\log p}{p(p - 1)}$. This proves the claim.
2. For $p \le x$ we have $p^{-s} = p^{-1} p^{-1/\log x} \ge \frac{1}{ep}$. All terms are positive, so
$$ \sum_{\substack{p \le x \\ p \equiv a \, (q)}} \frac{\log p}{p} \le e \sum_{p \equiv a \, (q)} \frac{\log p}{p^s} = \frac{e \log x}{\varphi(q)} + O_q(1) . $$
It is worse by the factor $e$. The sum over all $p$ does not see where the primes stop, so the smooth cut at $x$ loses a constant factor.
:::

::: solution exr:anpr-grouping
Modulo 3 the series is $\sum_{k \ge 0} \big( \frac{1}{3k + 1} - \frac{1}{3k + 2} \big)$. All groups are positive, and the first one is $\frac12$. So $L(1, \chi_{-3}) > \frac12$.

Modulo 4 it is $\sum_{k \ge 0} \big( \frac{1}{4k + 1} - \frac{1}{4k + 3} \big)$, and the first group is $\frac23$. So $L(1, \chi_{-4}) > \frac23$.

For $\chi_5$ the groups are $\frac{1}{u} - \frac{1}{u + 1} - \frac{1}{u + 2} + \frac{1}{u + 3}$ with $u = 5k + 1$. The function $\frac1u - \frac{1}{u + 1} = \frac{1}{u(u + 1)}$ decreases, so $\frac1u - \frac1{u + 1} > \frac{1}{u + 2} - \frac{1}{u + 3}$. All groups are positive, and the first one is $1 - \frac12 - \frac13 + \frac14 = \frac{5}{12}$. So $L(1, \chi_5) > \frac{5}{12} = 0.41\ldots$ The true value is $0.430409$.
:::

::: solution exr:anpr-landau-quotient
For $\sigma > 1$ the Euler product of $F$ has for the prime $p$ the factor
$$ \frac{1 - p^{-2s}}{(1 - p^{-s})(1 - \chi(p) p^{-s})} = \frac{1 + p^{-s}}{1 - \chi(p) p^{-s}} . $$
For $\chi(p) = 1$ this is $1 + 2 p^{-s} + 2 p^{-2s} + \cdots$. For $\chi(p) = -1$ it is 1, and for $\chi(p) = 0$ it is $1 + p^{-s}$. So $F(s) = \sum c_n n^{-s}$ with $c_n \ge 0$ and $c_1 = 1$.

Suppose that $L(1, \chi) = 0$. Then $\zeta(s) L(s, \chi)$ is holomorphic for $\sigma > 0$. For $\sigma > \frac12$ we have $\zeta(2s) \ne 0$, and the pole of $\zeta(2s)$ is at $s = \frac12$. So $F$ is holomorphic for $\sigma > \frac12$. By Landau's lemma (@thm:ands-landau) the series converges for all real $s > \frac12$, and there $F(s) \ge c_1 = 1$. But for $s \to \frac12$ from the right $\zeta(2s) \to \infty$, and $\zeta(s) L(s, \chi)$ has a finite limit. So $F(s) \to 0$. This is a contradiction.
:::

::: solution exr:anpr-neighbours
Let $P_1$ be the product of the first $k + 1$ odd primes, and let $P_2$ be the product of the next $k + 1$ primes. By the Chinese remainder theorem there is an integer $a$ with $a \equiv 1 \pmod{P_1}$ and $a \equiv -1 \pmod{P_2}$. It is prime to $P_1 P_2$. By @thm:anpr-dirichlet there are infinitely many primes $p \equiv a \pmod{P_1 P_2}$. For each of them $P_1 \mid p - 1$ and $P_2 \mid p + 1$.

For $k = 2$ a direct search finds the least prime: $p = 131$, with $130 = 2 \cdot 5 \cdot 13$ and $132 = 2^2 \cdot 3 \cdot 11$.
:::

::: solution exr:anpr-chi-sum
1. Let $S(t) = \sum_{p \le t} \frac{\chi(p) \log p}{p}$. By @eq:anpr-chi-lambda, and since the powers $p^k$ with $k \ge 2$ have a bounded sum, $|S(t)| \le C$ with a constant $C$ that depends on $q$. For $2 \le x < y$ partial summation gives
$$ \sum_{x < p \le y} \frac{\chi(p)}{p} = \frac{S(y)}{\log y} - \frac{S(x)}{\log x} + \int_x^y \frac{S(t)}{t \log^2 t} \, dt , $$
and the absolute value is at most $\frac{3C}{\log x}$. So the series converges by the Cauchy criterion, and $y \to \infty$ gives the bound for the rest.
2. The logarithm of the product is $\sum_{p \le x} \sum_k \frac{\chi(p)^k}{k p^k}$. It converges by part 1, since the terms with $k \ge 2$ converge absolutely. Let $\lambda$ be the limit. Consider the Dirichlet series with the coefficient $c_n = \frac{\chi(p)^k}{k}$ at $n = p^k$ and 0 at the other $n$. At $s = 1$ it converges to $\lambda$, because a new order of the absolutely convergent part changes nothing. By @thm:ands-convergence its sum is continuous on $[1, 2]$. For $s > 1$ the sum is $\log L(s, \chi)$. So $e^\lambda = \lim_{s \to 1} L(s, \chi) = L(1, \chi)$.
:::

::: solution exr:anpr-gaps
1. There are infinitely many $p_n$. If all gaps were at most $G$, then the class would contain at least $\frac{x - p_1}{G}$ primes up to $x$. But $\pi(x) = O\big( \frac{x}{\log x} \big)$, and this is a contradiction for large $x$.
2. Suppose that $p_{n + 1} - p_n \le c \log p_n$ for all $n \ge n_0$. Then up to $x$ the class has at least $\frac{x - p_{n_0}}{c \log x} - 1$ primes. So $\pi(x; q, a) \cdot \frac{\log x}{x}$ has a lower limit of at least $\frac1c > \frac{1}{\varphi(q)}$. This contradicts @thm:anpr-prime-number.
:::

::: solution exr:anpr-local-root
1. For $p = 2$ take $X = 0$. For odd $p$ the product of the symbols of $-1$, $2$ and $-2$ is $\big( \frac 4p \big) = 1$. So they are not all $-1$, and one of the three factors has a root. The real roots of $f$ are $\pm \sqrt 2$, and they are not rational. Modulo 8 a square is 0, 1 or 4. For $X^2 \equiv 0, 1, 4$ the values of $f$ are $\equiv 4, 2, 4 \pmod 8$. So $f$ has no root modulo 8.
2. By the Chinese remainder theorem it is enough to find a root modulo each prime power $p^k$. For $p = 2$ we have $17 \equiv 1 \pmod 8$, so 17 is a square modulo $2^k$ (@prop:qres-mod-2k). For $p = 13$ we have $17 \equiv 2^2$, and for $p = 17$ we have $13 \equiv 8^2$. For the other $p$ the product of the symbols of 13, 17 and $221 = 13 \cdot 17$ is 1, so one of the three numbers is a square modulo $p$. For odd $p$ a root modulo $p$ of $X^2 - n$ with $p \nmid n$ lifts to a root modulo $p^k$ (@thm:zn-hensel). None of the three numbers is a square, so $g$ has no rational root.
3. For $X^2 - n$ this is @cor:anpr-squares. Let $n$ and $m$ be integers that are not squares. Write both as in the proof of that corollary, with a common list of primes $\ell_1, \dots, \ell_r$. Then $\big( \frac np \big)$ is the product of the $\varepsilon_i$ with $i$ in a set $I$, and $\big( \frac mp \big)$ is the product with $i$ in a set $J$. Both sets are not empty. We want signs for which both products are $-1$. If there is an $i \in I \cap J$, set $\varepsilon_i = -1$ and all other signs to 1. If not, set $\varepsilon_i = \varepsilon_j = -1$ for one $i \in I$ and one $j \in J$. By @prop:anpr-prescribed-symbols there are infinitely many primes with these signs, and modulo such a $p$ the product $(X^2 - n)(X^2 - m)$ has no root.
:::

::: solution exr:anpr-error-constant
Let $Y = \sqrt q \log q$. By @thm:anch-polya-vinogradov the sums $\sum_{n \le N} \chi(n)$ are at most $2Y$ in absolute value. Partial summation gives $\big| \sum_{m > y} \frac{\chi(m)}{m} \big| \le \frac{4Y}{y}$ for $y \ge 1$. For $1 \le y \le Y$ the sum over $y < m \le Y$ is at most $1 + \log Y$, and so the whole rest is $O(\log q)$.

1. In the sum of $\frac{\chi(n) \log n}{n}$ the terms with $n \le Y$ add to $O(\log^2 q)$. The function $\frac{\log t}{t}$ decreases for $t \ge e$, so by partial summation the others give $O\big( Y \cdot \frac{\log Y}{Y} \big) = O(\log q)$. Now write this sum as in Step 2 of the proof of @thm:anpr-dirichlet. It is $L(1, \chi)\, T_\chi(x)$ minus the sum of $\frac{\chi(d) \Lambda(d)}{d} \sum_{m > x/d} \frac{\chi(m)}{m}$. For $d \le \frac xY$ these terms add to at most $\frac{4Y}{x} \psi\big( \frac xY \big) \le 16$. For $\frac xY < d \le x$ they add to at most $O(\log q) \sum_{x/Y < d \le x} \frac{\Lambda(d)}{d} = O(\log q)(\log Y + O(1)) = O(\log^2 q)$.
2. Divide by $L(1, \chi) \ge \frac{c}{\sqrt q \log q}$.
3. For complex $\chi$ we have $\chi^2 \ne \chi_0$. Let $1 < \sigma \le 2$. By @eq:anpr-three-four-one with $t = 0$, by $L(\sigma, \chi_0) \le \frac{2}{\sigma - 1}$ and by $L(\sigma, \chi^2) = O(\log q)$ we get $|L(\sigma, \chi)| \ge c_1 (\sigma - 1)^{3/4} (\log q)^{-1/4}$. By the bound for $L'$ also $|L(\sigma, \chi) - L(1, \chi)| \le C (\sigma - 1) \log^2 q$. Put $\sigma - 1 = \delta (\log q)^{-9}$. Then
$$ |L(1, \chi)| \ge \big( c_1 \delta^{3/4} - C \delta \big) (\log q)^{-7} , $$
and for a small fixed $\delta > 0$ the bracket is positive.
4. In Step 5 of the proof the error is a mean over the characters. The character $\chi_0$ gives $O(\log q)$, because $\sum_{p \mid q} \frac{\log p}{p - 1} \le \sum_{p \mid q} \log p \le \log q$. Each complex $\chi$ gives $O(\log^2 q \cdot \log^7 q)$. The number of real characters is the number of classes $a$ with $a^2 \equiv 1$. This is at most $2^{\omega(q) + 1} \le 2 \tau(q) \le 4 \sqrt q$. So they give at most $\frac{1}{\varphi(q)} \cdot 4 \sqrt q \cdot O(\sqrt q \log^3 q) = \frac{q}{\varphi(q)} \cdot O(\log^3 q)$. If $q$ has $w$ prime factors, then $\frac{q}{\varphi(q)} = \prod_{p \mid q} \frac{p}{p - 1} \le \prod_{i = 1}^{w} \frac{i + 1}{i} = w + 1 = O(\log q)$. Together the error is $O(\log^9 q)$. The factor $\sqrt q$ belongs only to the few real characters, and the mean has the factor $\frac{1}{\varphi(q)}$.
:::

::: solution exr:anpr-first-digits
1. The primes with the first digit 1 are in the intervals $[10^j, 2 \cdot 10^j)$. By the prime number theorem such an interval contains $\pi(2 \cdot 10^j) - \pi(10^j) \sim \frac{10^j}{j \log 10}$ primes. The sum over $j \le k$ is dominated by the last terms, and $D(2 \cdot 10^k) \sim \frac{10^k}{k \log 10} \big( 1 + \frac{1}{10} + \frac{1}{100} + \cdots \big) = \frac{10}{9} \cdot \frac{10^k}{k \log 10}$. Since $\pi(2 \cdot 10^k) \sim \frac{2 \cdot 10^k}{k \log 10}$, the ratio tends to $\frac59$. Up to $10^{k + 1}$ no new prime of $D$ comes, but $\pi(10^{k + 1}) \sim \frac{10 \cdot 10^k}{k \log 10}$. So the ratio tends to $\frac19$.
2. Let $u = d \cdot 10^k$ and $v = (d + 1) 10^k$. By partial summation and $\pi(t) \sim \frac{t}{\log t}$
$$ \sum_{u \le p < v} \frac1p = \frac{\pi(v)}{v} - \frac{\pi(u)}{u} + \int_u^v \frac{\pi(t)}{t^2} \, dt + O\Big( \frac 1u \Big) = o\Big( \frac1k \Big) + (1 + o(1)) \int_u^v \frac{dt}{t \log t} , $$
because $\frac{\pi(v)}{v}$ and $\frac{\pi(u)}{u}$ are both $\frac{1 + o(1)}{k \log 10}$. In the integral $\log t = k \log 10 + O(1)$. So the sum is $\frac{\log(1 + 1/d)}{k \log 10} + o\big( \frac1k \big)$. Add over $k \le K$ with $10^K \le x < 10^{K + 1}$. We get $\log_{10}\big( 1 + \frac1d \big) \log K + o(\log K)$, and $\log\log x = \log K + O(1)$. One interval that is not complete changes the sum by $O(\frac1K)$.
:::

::: solution exr:anpr-mobius-classes
*First case: $\gcd(a, q) = 1$.* Let $a_n = 1 + \mu(n)$ for $n \equiv a \pmod q$ and $a_n = 0$ for the other $n$. Then $0 \le a_n \le 2$ and $A(x) \le 2x$. For $\sigma > 1$ the series $\sum \chi(n) \mu(n) n^{-s}$ is $\frac{1}{L(s, \chi)}$. By @eq:anch-class-sum
$$ F(s) = \sum_n \frac{a_n}{n^s} = \frac{1}{\varphi(q)} \sum_\chi \overline{\chi(a)} \Big( L(s, \chi) + \frac{1}{L(s, \chi)} \Big) . $$
By @thm:anpr-line all functions $\frac{1}{L(s, \chi)}$ are holomorphic near each point with $\sigma \ge 1$. At $s = 1$ the function $\frac{1}{L(s, \chi_0)}$ has the value 0. The functions $L(s, \chi)$ with $\chi \ne \chi_0$ are holomorphic too, and $L(s, \chi_0)$ has the simple pole at 1 with the residue $\frac{\varphi(q)}{q}$. So $F(s) - \frac{1/q}{s - 1}$ is holomorphic on an open set that contains all $s$ with $\sigma \ge 1$. By @thm:anpt-tauberian, $A(x) \sim \frac xq$. The number of $n \le x$ in the class is $\frac xq + O(1)$. The difference is $M(x; q, a) = o(x)$.

*Second case: $d = \gcd(a, q) > 1$.* Write $n = dm$. Then $n \equiv a \pmod q$ says $m \equiv \frac ad \pmod{\frac qd}$. If $\gcd(m, d) > 1$, then $n$ is not squarefree and $\mu(n) = 0$. If $\gcd(m, d) = 1$, then $\mu(n) = \mu(d) \mu(m)$. Since $\frac ad$ is prime to $\frac qd$, these $m$ are prime to $\frac qd$ and to $d$, so they are prime to $q$. Both conditions depend only on $m$ modulo $q$. So $M(x; q, a)$ is $\mu(d)$ times a sum of at most $q$ functions $M(\frac xd; q, b)$ with $\gcd(b, q) = 1$. Each of them is $o(x)$ by the first case.
:::

::: solution exr:anpr-dirichlet-memoir
Notes for the reading. Let $a$ run through the squares modulo $p$ and $b$ through the nonsquares modulo $p$, both between 0 and $p$.

1. For $p = 4k + 3$ Dirichlet finds $L(1, \chi) = \frac{\pi}{p \sqrt p} \big( \sum b - \sum a \big)$. The sum $\sum a + \sum b = \frac{p(p - 1)}{2}$ is odd. So the difference is odd too, and it is not 0. For $p = 4k + 1$ he finds $L(1, \chi) = \frac{1}{\sqrt p} \log \frac{\prod \sin(\pi b/p)}{\prod \sin(\pi a/p)}$. Now a theorem of Gauss helps. With $\zeta = e^{2\pi i/p}$ there are polynomials $Y$, $Z$ with integer coefficients and $2 \prod (X - \zeta^a) = Y - Z \sqrt p$, $2 \prod (X - \zeta^b) = Y + Z \sqrt p$. At $X = 1$ the product of the two is $g^2 - p h^2 = 4p$, with $g = Y(1)$ and $h = Z(1)$. So $g = pj$ and $h^2 - p j^2 = -4$. If the two products of sines were equal, then $h = 0$ and $p j^2 = 4$. This is impossible for a prime $p = 4k + 1$.
2. For real $s = 1 + \rho$ he adds the logarithms of all L-functions. The sum is not negative, and the principal one gives $\log \frac1\rho$ and a bounded term. If one complex function had a zero at 1, its conjugate would have one too, and the two would give at most $-2 \log \frac1\rho$ and a bounded term. This is the argument of @prop:anpr-complex.
3. He divides the functions into three classes: the principal one, the real ones and the complex ones. For the real ones he says that his first proof was indirect and complicated, and he leaves it out. He refers to a connection with the number of quadratic forms of a given determinant. In this connection $L(1, \chi)$ is a positive multiple of a class number, and a class number is at least 1. His papers of 1839 and 1840 contain this formula, and T2 has its modern form.
:::

::: solution exr:anpr-races
The function `RunRace` in `examples/T3/progressions/race.go` is such a program. The test that prints the races has an option for the end. In the folder `examples` run:

```sh
go test -count=1 -timeout 3h -v -run TestRaces ./T3/progressions -args -upto 100000000
```

1. There are $5\,761\,455$ primes up to $10^8$. For each $q$ one of them divides $q$ and is in no class of the race.

| $q$ | primes at which a class leads | ties | changes |
| --- | --- | --- | --- |
| 3 | class 2: $5\,761\,454$ | 0 | 1 |
| 4 | class 1: $1\,940$, class 3: $5\,759\,230$ | 284 | 125 |
| 5 | class 1: $111\,919$, class 2: $2\,822\,658$, class 3: $2\,799\,305$, class 4: $292$ | $27\,280$ | $5\,791$ |
| 8 | class 3: $1\,702\,523$, class 5: $2\,117\,331$, class 7: $1\,907\,447$ | $34\,153$ | $7\,453$ |

2. Between $10^6$ and $10^8$ the class 1 takes the lead 38 times. All these ranges are between $12\,306\,137$ and $12\,382\,367$. The longest one begins at $12\,361\,513$ and ends at $12\,377\,311$, where the class 3 leads again.
3. No, not up to $10^8$. The classes 1 and 4 modulo 5 are also classes of squares, but they lead at some primes. So a class of squares can lead, and this result proves nothing for all $x$.
:::

::: solution exr:anpr-lean
The condition $\gcd(a, q) = 1$ says that $a$ is a unit modulo $q$, and an infinite set of natural numbers has an element above each $n$. For the second part take $q = 4$ and $a = 1$. Mathlib has the theorem on two squares as `Nat.Prime.sq_add_sq`.

```lean
import Mathlib

theorem prime_in_class {q : ℕ} [NeZero q] {a : ℕ} (ha : a.Coprime q) (n : ℕ) :
    ∃ p > n, p.Prime ∧ p ≡ a [MOD q] := by
  have hu : IsUnit (a : ZMod q) := (ZMod.isUnit_iff_coprime a q).mpr ha
  obtain ⟨p, ⟨hp, hpa⟩, hn⟩ := (Nat.infinite_setOfPred_prime_and_eq_mod hu).exists_gt n
  exact ⟨p, hn, hp, (ZMod.natCast_eq_natCast_iff p a q).mp hpa⟩

theorem prime_sum_of_squares (n : ℕ) : ∃ p > n, p.Prime ∧ ∃ x y : ℕ, x ^ 2 + y ^ 2 = p := by
  obtain ⟨p, hn, hp, h1⟩ := prime_in_class (q := 4) (a := 1) (by decide) n
  have : Fact p.Prime := ⟨hp⟩
  have h3 : p % 4 ≠ 3 := by
    have : p % 4 = 1 % 4 := h1
    omega
  exact ⟨p, hn, hp, Nat.Prime.sq_add_sq h3⟩
```
:::
