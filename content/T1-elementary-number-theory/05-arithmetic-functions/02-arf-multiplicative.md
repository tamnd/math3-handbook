---
title: Multiplicative functions
---

F1 proved that $\varphi(mn) = \varphi(m) \varphi(n)$ when $\gcd(m, n) = 1$ (@prop:pc-phi-multiplicative). Many arithmetic functions share this rule, and it is the reason that they are easy to compute.

::: definition def:arf-multiplicative (Multiplicative function)
An arithmetic function $f$ is multiplicative if $f(1) = 1$ and
$$
f(mn) = f(m) f(n) \quad \text{whenever } \gcd(m, n) = 1 .
$$
It is completely multiplicative if $f(1) = 1$ and $f(mn) = f(m) f(n)$ for all $m$ and $n$.
:::

::: lean def:arf-multiplicative
:::

Such an $f$ is a **multiplicative function**, or a **completely multiplicative function** in the second case. The condition $f(1) = 1$ only excludes the zero function: if $f(mn) = f(m) f(n)$ for coprime $m, n$ and $f(n) \neq 0$ for some $n$, then $f(n) = f(n \cdot 1) = f(n) f(1)$ forces $f(1) = 1$.

Let $f$ be multiplicative and $n = p_1^{a_1} \cdots p_r^{a_r}$ with distinct primes $p_i$. The prime powers $p_i^{a_i}$ are coprime in pairs, so
$$
f(n) = f(p_1^{a_1}) f(p_2^{a_2}) \cdots f(p_r^{a_r}) .
$$
So a multiplicative function is fixed by its values at the prime powers, and any choice of these values gives one. A completely multiplicative function is fixed by its values at the primes, since then $f(p^a) = f(p)^a$.

The examples so far sort as follows.

- Completely multiplicative: $\mathbf{1}$, $\mathrm{id}$, the powers $n^k$, $\varepsilon$ and $\lambda$. For $\lambda$ this holds because $\Omega(mn) = \Omega(m) + \Omega(n)$ for all $m$ and $n$.
- Multiplicative but not completely: $\varphi$ and $\mu$, and the functions $\tau$ and $\sigma_k$ (by @prop:arf-tau-sigma-formulas below). For $\mu$, a product $mn$ of coprime squarefree numbers is squarefree with $\omega(mn) = \omega(m) + \omega(n)$, and if $m$ or $n$ is not squarefree, neither is $mn$.
- Not multiplicative: $\omega$, $\Omega$ and $\Lambda$, which all vanish at 1.

::: pitfall pit:arf-coprime-needed (The rule needs coprime factors)
For a multiplicative function, $f(mn) = f(m) f(n)$ may fail when $m$ and $n$ share a prime. For instance $\tau(4) = 3$, while $\tau(2) \tau(2) = 4$; and $\varphi(4) = 2 \neq \varphi(2)^2$. Always split $n$ into its prime powers before you multiply.
:::

## Sums over divisors

The next theorem makes new multiplicative functions from old ones. It rests on a fact about divisors.

::: lemma lem:arf-divisor-split (Divisors of a product)
Let $\gcd(m, n) = 1$. Each positive divisor $d$ of $mn$ can be written in exactly one way as $d = d_1 d_2$ with $d_1 \mid m$ and $d_2 \mid n$. Moreover $\gcd(d_1, d_2) = 1$.
:::

::: proof
The primes of $m$ and of $n$ are different. By @prop:pc-divisors, a divisor $d$ of $mn$ is a product of powers of these primes, with exponents at most those in $mn$. Let $d_1$ collect the powers of the primes of $m$, and $d_2$ those of the primes of $n$. Then $d_1 \mid m$, $d_2 \mid n$ and $d = d_1 d_2$. Each factorization $d = d_1 d_2$ of this kind must split the primes in this way, so it is unique. The two factors have no prime in common.
:::

::: theorem thm:arf-multiplicative-sum (Sums over divisors stay multiplicative)
If $f$ is multiplicative, then so is the function
$$
F(n) = \sum_{d \mid n} f(d) .
$$
:::

::: proof
First $F(1) = f(1) = 1$. Let $\gcd(m, n) = 1$. By @lem:arf-divisor-split, as $d$ runs over the divisors of $mn$, the pair $(d_1, d_2)$ runs over all pairs of a divisor of $m$ and a divisor of $n$, each pair once. Since $d_1$ and $d_2$ are coprime, $f(d) = f(d_1) f(d_2)$. So
$$
F(mn) = \sum_{d_1 \mid m} \sum_{d_2 \mid n} f(d_1) f(d_2) = \Big( \sum_{d_1 \mid m} f(d_1) \Big) \Big( \sum_{d_2 \mid n} f(d_2) \Big) = F(m) F(n) .
$$
:::

::: lean thm:arf-multiplicative-sum
:::

With $f = \mathbf{1}$ the theorem shows that $\tau$ is multiplicative, and with $f(n) = n^k$ it shows the same for $\sigma_k$. The values at prime powers are easy to find: the divisors of $p^a$ are $1, p, \dots, p^a$.

::: proposition prop:arf-tau-sigma-formulas (Formulas for tau and sigma)
Let $n = p_1^{a_1} \cdots p_r^{a_r}$ with distinct primes $p_i$. Then
$$
\tau(n) = \prod_{i=1}^{r} (a_i + 1), \qquad \sigma(n) = \prod_{i=1}^{r} \frac{p_i^{a_i + 1} - 1}{p_i - 1}, \qquad \sigma_k(n) = \prod_{i=1}^{r} \frac{p_i^{k(a_i + 1)} - 1}{p_i^k - 1} \quad (k \geq 1).
$$
:::

::: proof
By @thm:arf-multiplicative-sum each function is multiplicative, so it is enough to take $n = p^a$. Its divisors are $p^j$ for $0 \leq j \leq a$. There are $a + 1$ of them, and the sum of their $k$-th powers is the geometric sum $1 + p^k + \dots + p^{ka} = (p^{k(a+1)} - 1)/(p^k - 1)$.
:::

::: lean prop:arf-tau-sigma-formulas
:::

@fig:arf-divisor-lattice shows why the sum factors. The divisors of $72 = 2^3 \cdot 3^2$ form a grid, a row for each power of 3. Each row is a power of 3 times the row $1, 2, 4, 8$, so the rows add up to $15$, $45$ and $135$, and $\sigma(72) = 15 \cdot (1 + 3 + 9) = 195$.

::: figure fig:arf-divisor-lattice {fig=t1-arf-divisor-lattice width=0.7}
The 12 divisors of $72 = 2^3 \cdot 3^2$. The divisor $2^i 3^j$ sits in column $i$ and row $j$; a step right multiplies by 2, a step up by 3. The row sums are $15$, $3 \cdot 15$ and $9 \cdot 15$, so $\sigma(72) = 15 \cdot 13 = 195$ and $\tau(72) = 4 \cdot 3 = 12$.
:::

The same argument gives the formula of F1 for $\varphi$, and more. Apply @thm:arf-multiplicative-sum to $\varphi$ itself: the function $n \mapsto \sum_{d \mid n} \varphi(d)$ is multiplicative, and at $p^a$ it is $1 + (p - 1) + (p^2 - p) + \dots + (p^a - p^{a-1}) = p^a$. This is a second proof of @thm:ord-sum-phi.

## Computing a table

The rules above suggest a way to tabulate $\varphi$, $\mu$, $\tau$ and $\sigma$ up to $N$ without factoring. The linear sieve finds the least prime factor $\ell(m)$ of each $m \leq N$. It writes each composite $m$ exactly once, as $m = ip$ with $p = \ell(m)$. When $p$ does not divide $i$, the factors $i$ and $p$ are coprime, and the values multiply. When $p$ divides $i$, only the power of $p$ grows, and the sieve keeps this power for each $m$.

::: algorithm alg:arf-sieve (A linear sieve for arithmetic functions)
1. given $N$; set $\ell(m) = 0$ for $2 \leq m \leq N$, the list of primes empty, and the values at 1 to 1
2. for $i = 2, 3, \dots, N$
3. | if $\ell(i) = 0$, then $i$ is prime: put $\ell(i) = i$, add $i$ to the list, and set the values at $i$
4. | for each prime $p$ of the list with $p \leq \ell(i)$ and $ip \leq N$
5. | | put $\ell(ip) = p$
6. | | if $p = \ell(i)$, compute the values at $ip$ from those at $i$, with the exponent of $p$ one higher
7. | | else multiply each value at $i$ by the value at $p$
:::

In step 6, write $i = p^a r$ with $p \nmid r$. Then $\varphi(ip) = p \varphi(i)$, $\mu(ip) = 0$, $\tau(ip) = \tau(i) (a + 2)/(a + 1)$ and $\sigma(ip) = p \sigma(i) + \sigma(r)$. The last rule holds because $\sigma(p^{a+1}) = p \sigma(p^a) + 1$. Every $m \leq N$ is reached once, so the sieve takes about $N$ steps. The package `arith` implements it; its tests compare the table with direct counts up to 2000.

```go file=examples/T1/arith/sieve.go region=sieve
    for i := 2; i <= n; i++ {
        if t.LP[i] == 0 { // i is prime
            t.LP[i], primes = i, append(primes, i)
            t.Phi[i], t.Mu[i], t.Tau[i], t.Sigma[i] = int64(i-1), -1, 2, int64(i+1)
            exp[i], pw[i] = 1, int64(i)
        }
        for _, p := range primes {
            m := i * p
            if p > t.LP[i] || m > n {
                break
            }
            t.LP[m] = p
            if p == t.LP[i] { // p already divides i
                exp[m], pw[m] = exp[i]+1, pw[i]*int64(p)
                t.Phi[m] = t.Phi[i] * int64(p)
                t.Mu[m] = 0
                t.Tau[m] = t.Tau[i] / int64(exp[i]+1) * int64(exp[i]+2)
                t.Sigma[m] = t.Sigma[i]*int64(p) + t.Sigma[i/int(pw[i])]
            } else { // gcd(i, p) = 1: multiply the values
                exp[m], pw[m] = 1, int64(p)
                t.Phi[m] = t.Phi[i] * int64(p-1)
                t.Mu[m] = -t.Mu[i]
                t.Tau[m] = t.Tau[i] * 2
                t.Sigma[m] = t.Sigma[i] * int64(p+1)
            }
        }
    }
```

::: check chk:arf-multiplicative
1. Compute $\tau(1000)$, $\sigma(1000)$ and $\sigma_2(12)$ with @prop:arf-tau-sigma-formulas.
2. Is $f(n) = 2^{\omega(n)}$ multiplicative? Is it completely multiplicative?
3. Show that $\sum_{d \mid n} \mu(d)^2 = 2^{\omega(n)}$.
:::
