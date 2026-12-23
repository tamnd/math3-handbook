---
title: The sieve
---

We know that many sums $S(\frac aq)$ cannot all be large. Now we show that they are large if the integers $n$ with $a_n \ne 0$ avoid some classes.

## One prime

Suppose that no $n$ with $a_n \ne 0$ is divisible by 3. Let $A_1$ and $A_2$ be the sums of the $a_n$ over the classes 1 and 2 modulo 3. Then $S(0) = A_1 + A_2$, and with $\omega = e(\frac13)$
$$ |S(\tfrac13)|^2 + |S(\tfrac23)|^2 = |\omega A_1 + \omega^2 A_2|^2 + |\omega^2 A_1 + \omega A_2|^2 = 3\big(|A_1|^2 + |A_2|^2\big) - |A_1 + A_2|^2 . $$
Since $|A_1|^2 + |A_2|^2 \ge \frac12 |A_1 + A_2|^2$, this is at least $\frac12 |S(0)|^2$. The general statement has the same proof.

::: lemma lem:anls-classes
Let $q$ be a squarefree integer. For each prime $p \mid q$ let $\nu(p) < p$ be a number such that $a_n = 0$ for all $n$ in at least $\nu(p)$ classes modulo $p$. Then
$$ {\sum_{a \bmod q}}^{\!\!*} \, \Big| S\Big(\frac aq\Big) \Big|^2 \ge h(q) \, |S(0)|^2 , \qquad h(q) = \prod_{p \mid q} \frac{\nu(p)}{p - \nu(p)} . $$ {#eq:anls-classes}
:::

::: proof
We prove the bound with $S(\beta + \frac aq)$ and $S(\beta)$ for every real $\beta$. This is the same statement for the coefficients $a_n e(n\beta)$.

Let $q = p$ be a prime, and let $A_b$ be the sum of $a_n e(n\beta)$ over $n \equiv b \pmod p$. The sum of $e(\frac{a(b - c)}p)$ over all $a$ modulo $p$ is $p$ for $b = c$ and 0 otherwise. So $\sum_{a \bmod p} |S(\beta + \frac ap)|^2 = p \sum_b |A_b|^2$. At most $p - \nu(p)$ of the $A_b$ are not 0, and the inequality of Cauchy and Schwarz gives $|S(\beta)|^2 = |\sum_b A_b|^2 \le (p - \nu(p)) \sum_b |A_b|^2$. So the sum over all $a$ is at least $\frac p{p - \nu(p)} |S(\beta)|^2$. Subtract the term with $a = 0$.

Let $q = q_1 q_2$ with $\gcd(q_1, q_2) = 1$, and let the claim hold for $q_1$ and $q_2$. By the Chinese remainder theorem the sums $\frac{a_1}{q_1} + \frac{a_2}{q_2}$ run modulo 1 through the fractions $\frac aq$ with $\gcd(a, q) = 1$, each one once. We use the claim for $q_2$ at the point $\beta + \frac{a_1}{q_1}$, then the claim for $q_1$ at $\beta$. The result is $h(q_1) h(q_2) |S(\beta)|^2$. So the claim holds for every squarefree $q$. For $q = 1$ it is an equality.
:::

## The theorem

::: theorem thm:anls-sieve (The large sieve as a sieve)
Let $\mathcal Z$ be a set of $Z$ integers in an interval $(M, M + N]$, and let $Q \ge 1$ be an integer. For each prime $p \le Q$ let $\nu(p)$ be an integer with $0 \le \nu(p) < p$ such that $\mathcal Z$ misses at least $\nu(p)$ classes modulo $p$. Then
$$ Z \le \frac{N + Q^2}L , \qquad L = \sum_{q \le Q} \mu(q)^2 \prod_{p \mid q} \frac{\nu(p)}{p - \nu(p)} . $$ {#eq:anls-sieve}
:::

::: proof
Let $a_n = 1$ for $n \in \mathcal Z$ and $a_n = 0$ otherwise. Then $S(0) = Z = \sum |a_n|^2$. Add @eq:anls-classes over the squarefree $q \le Q$, and use @cor:anls-farey:
$$ Z^2 L \le \sum_{q \le Q} {\sum_{a \bmod q}}^{\!\!*} \, \Big| S\Big(\frac aq\Big) \Big|^2 \le (N + Q^2) Z . $$
For $Z > 0$ divide by $ZL$. The term $q = 1$ shows that $L \ge 1$.
:::

The theorem does not ask which classes are missing. Only their number counts. A larger $Q$ makes $L$ larger, but it also makes $Q^2$ larger, and a good choice is a little below $\sqrt N$. @fig:anls-sieve shows a small case. The interval has 105 integers. We remove the class 0 modulo 3, 5 and 7, and 48 integers stay. With $Q = 7$ we have $L = 1 + \frac12 + \frac14 + \frac16 = \frac{23}{12}$, and the bound is $154 \cdot \frac{12}{23} = 80.3$.

::: figure fig:anls-sieve {fig=t3-anls-sieve width=0.9}
The integers from 1 to 105 in rows of 15. A cell with a mark is removed: a line for a multiple of 3, a cross for another multiple of 5, a ring for another multiple of 7. The 48 filled cells stay.
:::

::: example ex:anls-squares (Half of the classes)
Suppose that $\mathcal Z$ misses at least $\frac{p - 1}2$ classes modulo each odd prime $p \le \sqrt N$. The squares have this property. Here $\frac{\nu(p)}{p - \nu(p)} = \frac{p - 1}{p + 1}$ is near 1, so $L$ is about as large as $Q$. In detail, let $f(q)$ be the product of $\frac{p - 1}{p + 1}$ over $p \mid q$ if $q$ is odd and squarefree, and $f(q) = 0$ otherwise. Then $f = 1 * g$ with a multiplicative $g$. For odd $p$ it has $g(p) = -\frac2{p + 1}$, $g(p^2) = -\frac{p - 1}{p + 1}$, and then only zeros. Also $g(2) = -1$ and $g(2^k) = 0$ for $k \ge 2$. So $\sum \frac{|g(n)|}n$ converges, and @thm:ands-mean-value gives $L \sim cQ$ with
$$ c = \frac12 \prod_{p > 2} \Big(1 - \frac1p\Big) \Big(1 + \frac{p - 1}{p(p + 1)}\Big) = 0.307 \dots $$
With $Q = \lfloor \sqrt N \rfloor$ the theorem gives $Z = O(\sqrt N)$. The constant is absolute, and the squares show that the order $\sqrt N$ is right. For the squares up to $10^4$ the best $Q$ is 113, and the bound is 627.6. The true number is 100.
:::

## Primes in an interval

Let $x \ge 0$ and $y > 0$. How many primes can there be in $(x, x + y]$? If $x$ is much larger than $y$, then the prime number theorem says nothing about this interval. The sieve does. A prime $p' > Q$ misses the class 0 modulo each $p \le Q$, so $\nu(p) = 1$, and
$$ L = \sum_{q \le Q} \frac{\mu(q)^2}{\varphi(q)} . $$
For $Q = 7$ this is $1 + 1 + \frac12 + \frac14 + \frac12 + \frac16 = 3.417$. So an interval of length 1000 beyond 7 has at most $\frac{1049}{3.417} = 307$ primes. The next theorem does this in general, and also for the primes in a class. We write $\pi(x; q, a)$ for the number of primes $p \le x$ with $p \equiv a \pmod q$.

::: theorem thm:anls-brun-titchmarsh (Brun-Titchmarsh inequality)
There is an absolute constant $C$ such that for all integers $q \ge 1$ and $a$ with $\gcd(a, q) = 1$, all real $x \ge 0$ and all $y \ge 3q$
$$ \pi(x + y; q, a) - \pi(x; q, a) \le \frac{2y}{\varphi(q) \log(y/q)} \Big(1 + C \, \frac{\log\log(y/q)}{\log(y/q)}\Big) . $$ {#eq:anls-brun-titchmarsh}
For all $y > q$ the left side is $O\big(\frac y{\varphi(q) \log(y/q)}\big)$ with an absolute constant.
:::

This is the **Brun-Titchmarsh inequality**. The factor in brackets is $1 + o(1)$ for $\frac yq \to \infty$, uniformly in $x$, $a$ and $q$.

::: proof
Put $w = \frac yq$. The integers $n \equiv a \pmod q$ in $(x, x + y]$ are the $n = a + qm$ for $m$ in an interval with at most $w + 1$ integers. Let $Q \ge 2$ be an integer, and let $\mathcal Z$ be the set of those $m$ for which $a + qm$ is a prime greater than $Q$. If $p \le Q$ is a prime with $p \nmid q$, then $\mathcal Z$ misses the class of $m$ with $a + qm \equiv 0 \pmod p$. We take $\nu(p) = 1$ for these $p$ and $\nu(p) = 0$ for $p \mid q$. There are at most $Q$ primes up to $Q$, so @thm:anls-sieve gives
$$ \pi(x + y; q, a) - \pi(x; q, a) \le \frac{w + 1 + Q^2}{L_q} + Q , \qquad L_q = \sum_{\substack{k \le Q \\ \gcd(k, q) = 1}} \frac{\mu(k)^2}{\varphi(k)} . $$ {#eq:anls-bt-raw}

*The sum $L_1$.* We have $\frac1{p - 1} = \frac1p + \frac1{p^2} + \cdots$. So for squarefree $k$ the number $\frac1{\varphi(k)}$ is the sum of $\frac1n$ over all $n$ that have the same prime factors as $k$. Each $n \le Q$ belongs to a $k \le Q$, and therefore $L_1 \ge \sum_{n \le Q} \frac1n \ge \log Q$.

*The sum $L_q$.* Write each squarefree $k \le Q$ as $k = dm$ with $d = \gcd(k, q)$. Then $\gcd(m, q) = 1$ and $m \le Q$, so
$$ L_1 \le \sum_{d \mid q} \frac{\mu(d)^2}{\varphi(d)} \, L_q = \prod_{p \mid q} \Big(1 + \frac1{p - 1}\Big) L_q = \frac q{\varphi(q)} L_q . $$
Hence $L_q \ge \frac{\varphi(q)}q \log Q$.

*The choice of $Q$.* For $w$ above an absolute bound put $Q = \lfloor \sqrt{w/\log w} \rfloor \ge 2$. Then $Q^2 \le \frac w{\log w}$ and $\log Q = \frac12 \log w + O(\log\log w)$. The first term of @eq:anls-bt-raw is at most
$$ \frac q{\varphi(q)} \cdot \frac{w + 1 + w/\log w}{\log Q} = \frac q{\varphi(q)} \cdot \frac{2w}{\log w} \Big(1 + O\Big(\frac{\log\log w}{\log w}\Big)\Big) , $$
and $Q \le \sqrt w$ goes into the error term. Since $qw = y$, this is the claim. For $w$ in a bounded range the left side is at most $w + 1 \le 2w$. For $3 \le w$ the claim holds then with a large $C$, because $\varphi(q) \le q$ and $\log\log w \ge \log\log 3 > 0$. For $1 < w \le 3$ we have $\frac y{\varphi(q) \log w} \ge \frac w{\log 3}$, which gives the last statement.
:::

Montgomery and Vaughan removed the error term: the left side is less than $\frac{2y}{\varphi(q) \log(y/q)}$ for all $y > q$ [@montgomeryvaughan1973]. We quote this and do not use it. The range of $q$ is the strength of the theorem. It holds for $q = y^{0.9}$, where the theorems on primes in progressions of earlier chapters say nothing.

The table takes $q = 1$. The second column is the least value of $\frac{y + Q^2}L$ over $Q$, and it bounds the primes in $(x, x + y]$ for all $x \ge Q$. The last column is the largest true number for $10^6 \le x \le 1.1 \cdot 10^6$.

| $y$ | Sieve bound | with $Q$ | $2y/\log y$ | Largest number near $10^6$ |
| --- | --- | --- | --- | --- |
| $10^2$ | 41.8 | 6 | 43.4 | 15 |
| $10^3$ | 295.8 | 15 | 289.5 | 92 |
| $10^4$ | 2281.5 | 35 | 2171.5 | 753 |
| $10^5$ | 18474.5 | 87 | 17371.8 | 7252 |

In the interval $(10^6, 10^6 + 1000]$ there are 75 primes. The bound is four times as large. One factor 2 comes from the size of $x$: near $10^6$ the density is $\frac1{\log 10^6}$ and not $\frac1{\log 1000}$. The other factor 2 is the loss of the sieve. @fig:anls-brun-titchmarsh shows the same comparison for all lengths up to 2000.

::: figure fig:anls-brun-titchmarsh {fig=t3-anls-brun-titchmarsh width=0.85}
Primes in intervals of length $y$. Solid: $2y/\log y$. Dashed: the largest number of primes in $(x, x + y]$ for $10^6 \le x \le 1.1 \cdot 10^6$. Dotted: the number of primes up to $y$, which is the case $x = 0$.
:::

## Twin primes

::: corollary cor:anls-twin (Brun's bound for twin primes)
The number of primes $p \le x$ such that $p + 2$ is prime is $O\big(\frac x{\log^2 x}\big)$ for $x \ge 2$, with an absolute constant.
:::

::: proof
We may assume $x \ge 16$. Let $Q = \lfloor \sqrt x \rfloor$. If $n > Q$ and $n + 2$ are both prime, then $n$ misses the classes 0 and $-2$ modulo each prime $p \le Q$. So $\nu(2) = 1$ and $\nu(p) = 2$ for $p > 2$. The factor of $p > 2$ in $L$ is
$$ \frac2{p - 2} \ge \frac{2p - 1}{(p - 1)^2} = \Big(1 - \frac1p\Big)^{-2} - 1 = \sum_{k \ge 1} \frac{\tau(p^k)}{p^k} , $$
because $2(p - 1)^2 - (2p - 1)(p - 2) = p \ge 0$. As in the last proof, we add over all $n$ with the same prime factors, and get $L \ge \sum \frac{\tau(n)}n$ over the odd $n \le Q$. The even $n$ do not change the order: with $n = 2^j m$ we have
$$ \sum_{n \le Q} \frac{\tau(n)}n \le \sum_{j \ge 0} \frac{j + 1}{2^j} \sum_{\substack{m \le Q \\ m \text{ odd}}} \frac{\tau(m)}m \le 4L . $$
The left side is $\sum_{ab \le Q} \frac1{ab} \ge \big(\sum_{a \le \sqrt Q} \frac1a\big)^2 \ge \frac14 \log^2 Q$. So $L \ge \frac1{16} \log^2 Q$. Since $x \ge 16$, we have $Q \ge \frac12 \sqrt x \ge x^{1/4}$ and $L \ge \frac1{256} \log^2 x$. By @thm:anls-sieve the number of twin primes is at most $\sqrt x + \frac{2x}L = O\big(\frac x{\log^2 x}\big)$.
:::

Partial summation shows that the sum of $\frac1p$ over all $p$ with $p + 2$ prime converges. For all primes the sum diverges. So the twin primes are a thin part of the primes. We do not know if there are infinitely many of them.

The third column of the table is the least value of $\frac{x + Q^2}L + \pi(Q)$, a proved bound up to rounding. The last column is $\frac{2C_2 x}{\log^2 x}$ with $C_2 = \prod_{p > 2} \big(1 - \frac1{(p - 1)^2}\big) = 0.66016$. The conjecture of Hardy and Littlewood says that the true number is asymptotic to it.

| $x$ | Twin primes $p \le x$ | Sieve bound | Conjecture |
| --- | --- | --- | --- |
| $10^4$ | 205 | 790.5 | 155.6 |
| $10^5$ | 1224 | 5662.2 | 996.1 |
| $10^6$ | 8169 | 41868.0 | 6917.5 |

::: check chk:anls-sieve
1. A set of integers in an interval of length $N$ misses one class modulo 2, 3 and 5. What does @thm:anls-sieve give for $Q = 6$?
2. What does @thm:anls-sieve say for $Q = 1$?
3. In the proof of @thm:anls-brun-titchmarsh, why is $\nu(p) = 0$ for $p \mid q$?
:::
