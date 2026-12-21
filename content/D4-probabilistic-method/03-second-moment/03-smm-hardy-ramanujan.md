---
title: The number of prime factors
---

The second moment method also works in number theory. Choose an integer $n$ uniformly from $[N] = \{1, \dots, N\}$. For distinct [[prime|primes]] $p$, the events $p \mid n$ are close to independent.

## Two counts of prime factors

In this section $\omega(n)$ is the number of distinct primes that divide $n$, and $\Omega(n)$ is the number of prime factors of $n$ counted with their multiplicity. If $n = p_1^{a_1} \cdots p_r^{a_r}$ is the [[prime-factorization|prime factorization]] of $n$, then $\omega(n) = r$ and $\Omega(n) = a_1 + \dots + a_r$. For example, $720 = 2^4 \cdot 3^2 \cdot 5$ has $\omega(720) = 3$ and $\Omega(720) = 7$, and $\omega(1) = \Omega(1) = 0$. Elsewhere in the chapter, $\omega(G)$ is the clique number of a graph $G$.

@fig:smm-prime-factors shows the counts for $N = 10^6$. They gather near $\ln \ln N \approx 2.63$.

::: figure fig:smm-prime-factors {fig=d4-smm-prime-factors width=1}
The fraction of the integers $n \le 10^6$ with $\Omega(n) = k$ (bars) and with $\omega(n) = k$ (dots), for $k = 0, \dots, 12$. The dashed line marks $\ln \ln 10^6 = 2.63$. The mean of $\Omega(n)$ is $3.627$ and the mean of $\omega(n)$ is $2.854$.
:::

We need one estimate from number theory. F. Mertens proved in 1874 [@mertens1874] that, for $x \ge 2$,
$$ \sum_{p \le x} \frac{1}{p} = \ln \ln x + M + O\Bigl(\frac{1}{\ln x}\Bigr) , $$ {#eq:smm-mertens}
where the sum is over the primes $p \le x$ and $M \approx 0.2615$ is a constant [@hardy2008]. We use it without proof, in the weaker form $\sum_{p \le x} 1/p = \ln \ln x + O(1)$ for $x \ge 3$.

## Turán's proof

::: theorem thm:smm-hardy-ramanujan (Hardy and Ramanujan)
Let $g(N) \to \infty$ as $N \to \infty$, and let $n$ be uniform in $[N]$. Then
$$ \mathbb{P}\Bigl( \lvert \omega(n) - \ln \ln N \rvert > g(N) \sqrt{\ln \ln N} \Bigr) \to 0 , $$
and the same holds for $\Omega(n)$ in place of $\omega(n)$.
:::

::: proof
Let $L = \ln \ln N$ and $K = N^{1/10}$. For a prime $p$, let $X_p$ be the indicator of the event $p \mid n$, and let $X = \sum_{p \le K} X_p$ count the prime factors of $n$ up to $K$.

First we compare $X$ with $\omega(n)$. The number $X$ counts some of the distinct prime factors of $n$, so $X \le \omega(n)$. A product of 10 primes larger than $K$ is larger than $K^{10} = N \ge n$. So $n$ has at most 9 distinct prime factors larger than $K$, and $\omega(n) - 9 \le X \le \omega(n)$.

Next the mean. Exactly $\lfloor N/p \rfloor$ integers in $[N]$ are multiples of $p$, so
$$ \frac{1}{p} - \frac{1}{N} \le \mathbb{E} X_p = \frac{\lfloor N/p \rfloor}{N} \le \frac{1}{p} . $$
There are at most $K$ primes up to $K$, and $K/N \le 1$. By @eq:smm-mertens, with $\ln \ln K = L - \ln 10$,
$$ \mathbb{E} X = \sum_{p \le K} \frac{1}{p} + O(1) = L + O(1) . $$
Then the variance. Each $\operatorname{Var} X_p \le \mathbb{E} X_p \le 1/p$. For distinct primes $p$ and $q$, both divide $n$ exactly when $pq \mid n$, so $\mathbb{E}[X_p X_q] = \lfloor N/(pq) \rfloor / N \le 1/(pq)$. With the lower bound on the means,
$$ \operatorname{Cov}(X_p, X_q) \le \frac{1}{pq} - \Bigl(\frac{1}{p} - \frac{1}{N}\Bigr)\Bigl(\frac{1}{q} - \frac{1}{N}\Bigr) \le \frac{1}{N} \Bigl(\frac{1}{p} + \frac{1}{q}\Bigr) \le \frac{2}{N} . $$
There are at most $K^2$ ordered pairs $(p, q)$, so the covariances add up to at most $2K^2/N = 2N^{-4/5}$. By @thm:variance-of-sum,
$$ \operatorname{Var} X \le \sum_{p \le K} \frac{1}{p} + 2 N^{-4/5} = L + O(1) . $$
Choose a constant $C$ with $\lvert \mathbb{E} X - L \rvert \le C$ for all large $N$. If $\lvert \omega(n) - L \rvert > g \sqrt{L}$, with $g = g(N)$, then
$$ \lvert X - \mathbb{E} X \rvert \ge \lvert \omega(n) - L \rvert - 9 - C > g \sqrt{L} - 9 - C \ge \tfrac12 g \sqrt{L} $$
for all large $N$. Chebyshev's inequality bounds the probability of this event by
$$ \frac{\operatorname{Var} X}{g^2 L / 4} \le \frac{4 (L + O(1))}{g^2 L} \to 0 . $$
For $\Omega(n)$, note that $\Omega(n) - \omega(n) = \sum_p \sum_{a \ge 2} \mathbf{1}[p^a \mid n]$, and $\mathbb{P}(p^a \mid n) \le p^{-a}$. So
$$ \mathbb{E}[\Omega(n) - \omega(n)] \le \sum_p \sum_{a \ge 2} p^{-a} = \sum_p \frac{1}{p (p - 1)} \le \sum_{m \ge 2} \frac{1}{m (m - 1)} = 1 . $$
By Markov's inequality (@thm:markov-inequality), $\mathbb{P}(\Omega(n) - \omega(n) > \frac12 g \sqrt{L}) \le 2/(g \sqrt{L}) \to 0$. Together with the claim for $\omega(n)$, with $g/2$ in place of $g$, this proves the claim for $\Omega(n)$.
:::

G. H. Hardy and S. Ramanujan proved this theorem in 1917 [@hardyramanujan1917], and P. Turán gave the proof above in 1934 [@turan1934]. One says that $\ln \ln n$ is the normal order of $\omega(n)$ and of $\Omega(n)$.

## The normal law

The law of $\omega(n)$ has the shape of the [[normal-distribution|normal law]], with the mean and the variance $\ln \ln N$.

::: proposition prop:smm-erdos-kac (Erdős and Kac)
Let $n$ be uniform in $[N]$. For each real $x$,
$$ \mathbb{P}\Bigl( \frac{\omega(n) - \ln \ln N}{\sqrt{\ln \ln N}} \le x \Bigr) \to \Phi(x) = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^{x} e^{-t^2/2} \, dt \quad \text{as } N \to \infty . $$
The same holds for $\Omega(n)$.
:::

P. Erdős and M. Kac proved it in 1940 [@erdoskac1940], and we do not prove it. The events $p \mid n$ behave like independent events with the probabilities $1/p$, and the central limit theorem holds for sums of such indicators.

The convergence is slow. For $N = 10^6$, the variance of $\omega(n)$ is $0.981$, against $\ln \ln N = 2.63$. Only 0.23 percent of the $n \le 10^6$ have $\lvert \omega(n) - \ln \ln N \rvert > 2 \sqrt{\ln \ln N}$.

## A sieve for the counts

The figure comes from a sieve that counts the prime factors of all $n \le N$ at once.

::: algorithm alg:smm-prime-factors (Prime factors by a sieve)
1. set $\Omega(m) = \omega(m) = 0$ for $m = 0, \dots, N$
2. for $p = 2, \dots, N$: if $\omega(p) = 0$, then $p$ is prime; add 1 to $\omega(m)$ for each multiple $m \le N$ of $p$, and add 1 to $\Omega(m)$ for each multiple $m \le N$ of each power $p^a \le N$
3. return the tables $\Omega$ and $\omega$
:::

A number $p \ge 2$ with $\omega(p) = 0$ when the loop reaches it has no prime factor less than $p$, so it is prime. The number $m$ gets 1 from $p^a$ for each $a$ with $p^a \mid m$, so it gets $\Omega(m)$ in all.

```go file=examples/D4/secondmoment/secondmoment.go region=prime-factors
for p := 2; p <= N; p++ {
    if small[p] != 0 {
        continue
    }
    for m := p; m <= N; m += p {
        small[m]++
    }
    for q := p; q <= N; q *= p {
        for m := q; m <= N; m += q {
            big[m]++
        }
        if q > N/p {
            break
        }
    }
}
```

The function `PrimeFactors` returns the two tables. The work is about $N \sum_{p \le N} 1/p \approx N \ln \ln N$ steps. The test checks $\Omega(720) = 7$ and $\omega(720) = 3$, and that the mean of $\Omega(n)$ for $n \le 10^6$ lies within 0.1 of $\ln \ln 10^6 + 1.03$. The constant $1.03$ is $M + \sum_p 1/(p(p - 1)) \approx 1.035$.

::: check chk:smm-hardy-ramanujan
1. Compute $\omega(n)$ and $\Omega(n)$ for $n = 360$ and for $n = 1024$.
2. In the proof of @thm:smm-hardy-ramanujan, why is the sum over the primes up to $N^{1/10}$ and not up to $N$?
3. Why does the covariance of $X_p$ and $X_q$ not vanish, while the events $p \mid n$ and $q \mid n$ seem independent?
:::
