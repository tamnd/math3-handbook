---
title: Dirichlet's theorem
---

Add $\frac{\log p}{p}$ over the primes of the two classes modulo 4. By Mertens the sum over all primes $p \le x$ is $\log x + O(1)$. So we compare each class with $\frac12 \log x$.

| $x$ | class 1 | class 3 | class 1, minus $\frac12 \log x$ | class 3, minus $\frac12 \log x$ |
| --- | --- | --- | --- | --- |
| $10^2$ | $1.2888$ | $1.7341$ | $-1.0138$ | $-0.5685$ |
| $10^3$ | $2.3679$ | $2.8950$ | $-1.0860$ | $-0.5589$ |
| $10^4$ | $3.5061$ | $4.0382$ | $-1.0991$ | $-0.5670$ |
| $10^5$ | $4.6482$ | $5.1896$ | $-1.1083$ | $-0.5669$ |
| $10^6$ | $5.7957$ | $6.3413$ | $-1.1120$ | $-0.5665$ |

The last two columns stay bounded. So each class gets half of $\log x$, and the classes differ only by a constant. In @fig:anpr-mertens the two sums are two parallel lines. The theorem says that this holds for every modulus.

::: figure fig:anpr-mertens {fig=t3-anpr-mertens width=0.85}
The sum of $\frac{\log p}{p}$ over the primes $p \le x$ in the class 1 (solid) and in the class 3 (dashed) modulo 4, with a logarithmic axis for $x$. The dotted lines have the slope $\frac12$ in $\log x$.
:::

::: theorem thm:anpr-dirichlet (Dirichlet's theorem with a rate)
Let $q \ge 1$ and $\gcd(a, q) = 1$. Then for $x \ge 2$
$$ \sum_{\substack{p \le x \\ p \equiv a \, (q)}} \frac{\log p}{p} = \frac{\log x}{\varphi(q)} + O_q(1) . $$ {#eq:anpr-dirichlet}
In particular, the class $a$ modulo $q$ contains infinitely many primes.
:::

::: proof
*Step 1: a sum with $\chi$ and $\log$.* Let $\chi \ne \chi_0$. By @prop:anch-l-basic the series $L(s, \chi)$ converges for $\sigma > 0$, and by @thm:ands-convergence we may differentiate it term by term. So $\sum \frac{\chi(n) \log n}{n}$ converges, and its partial sums are $O_q(1)$.

*Step 2: the factor $L(1, \chi)$ appears.* We have $\log n = \sum_{d \mid n} \Lambda(d)$ (@ex:arf-mangoldt-inversion). Write $n = dm$ and use $\chi(dm) = \chi(d) \chi(m)$:
$$ \sum_{n \le x} \frac{\chi(n) \log n}{n} = \sum_{d \le x} \frac{\chi(d) \Lambda(d)}{d} \sum_{m \le x/d} \frac{\chi(m)}{m} . $$
By @eq:anch-l-tail with $s = 1$, the inner sum is $L(1, \chi)$ with an error of at most $\frac{q d}{x}$. The errors add to at most $\frac qx \sum_{d \le x} \Lambda(d) = \frac{q\, \psi(x)}{x} \le 4q$, by @eq:anpt-psi-bound. So
$$ L(1, \chi) \sum_{d \le x} \frac{\chi(d) \Lambda(d)}{d} = O_q(1) . $$ {#eq:anpr-times-l}

*Step 3: division.* By @thm:anpr-nonvanishing, $L(1, \chi) \ne 0$. This is the only place that needs it. We divide, and for each $\chi \ne \chi_0$
$$ \sum_{d \le x} \frac{\chi(d) \Lambda(d)}{d} = O_q(1) . $$ {#eq:anpr-chi-lambda}

*Step 4: the principal character.* The sum of $\frac{\Lambda(n)}{n}$ over all $n \le x$ is $\log x + O(1)$, by Mertens (@eq:ands-mertens-first). The $n$ with $\gcd(n, q) > 1$ and $\Lambda(n) \ne 0$ are the powers of the primes $p \mid q$. They contribute at most $\sum_{p \mid q} \frac{\log p}{p - 1} = O_q(1)$. So $\sum_{n \le x} \frac{\chi_0(n) \Lambda(n)}{n} = \log x + O_q(1)$.

*Step 5: one class.* The orthogonality relation @eq:anch-class-sum gives
$$ \sum_{\substack{n \le x \\ n \equiv a \, (q)}} \frac{\Lambda(n)}{n} = \frac{1}{\varphi(q)} \sum_\chi \overline{\chi(a)} \sum_{n \le x} \frac{\chi(n) \Lambda(n)}{n} = \frac{\log x}{\varphi(q)} + O_q(1) . $$
The powers $p^k$ with $k \ge 2$ contribute at most $\sum_p \frac{\log p}{p(p - 1)}$, which is a finite constant. Without them we have @eq:anpr-dirichlet. The right side is not bounded, so the class has infinitely many primes.
:::

For $q = 4$ all steps are so explicit that they give numbers.

::: example ex:anpr-four (The proof for q = 4 in one page)
Let $\chi = \chi_{-4}$, so $\chi(n) = 1, -1$ for $n \equiv 1, 3 \pmod 4$ and $\chi(n) = 0$ for even $n$.

The series $\sum \frac{\chi(m)}{m} = 1 - \frac13 + \frac15 - \cdots$ alternates, and its terms decrease. So its sum $L$ is at least $1 - \frac13 = \frac23$. The part with $m > y$ is at most the first term that is left out, so it is at most $\frac1y$.

The series $\sum \frac{\chi(n) \log n}{n} = -\frac{\log 3}{3} + \frac{\log 5}{5} - \cdots$ alternates too. Its terms decrease, because $\frac{\log t}{t}$ decreases for $t \ge e$. So all partial sums lie between $-\frac{\log 3}{3}$ and 0.

Write $\log n = \sum_{d \mid n} \Lambda(d)$ and $T(x) = \sum_{d \le x} \frac{\chi(d) \Lambda(d)}{d}$. As in Step 2,
$$ -\frac{\log 3}{3} \le \sum_{n \le x} \frac{\chi(n) \log n}{n} = L \, T(x) + R , \qquad |R| \le \sum_{d \le x} \frac{\Lambda(d)}{d} \cdot \frac dx = \frac{\psi(x)}{x} \le 4 . $$
So $|L\, T(x)| \le 4 + \frac{\log 3}{3} < 4.4$, and $|T(x)| \le \frac32 \cdot 4.4 = 6.6$ for every $x \ge 1$.

Let $U(x)$ be the sum of $\frac{\Lambda(n)}{n}$ over the odd $n \le x$. It is $\log x + O(1)$, since the powers of 2 give at most $\log 2$. The sums over the classes 1 and 3 are $\frac12 (U(x) + T(x))$ and $\frac12 (U(x) - T(x))$. Both are $\frac12 \log x + O(1)$, and both tend to infinity. The powers $p^k$ with $k \ge 2$ have a finite sum, so both classes contain infinitely many primes.
:::

## The sum of 1/p

::: corollary cor:anpr-mertens (Mertens's second theorem for a class)
Let $q \ge 1$ and $\gcd(a, q) = 1$. There is a real constant $B(q, a)$ such that for $x \ge 2$
$$ \sum_{\substack{p \le x \\ p \equiv a \, (q)}} \frac1p = \frac{\log\log x}{\varphi(q)} + B(q, a) + O_q\Big( \frac{1}{\log x} \Big) . $$ {#eq:anpr-mertens}
:::

::: proof
Let $S(t)$ be the sum in @eq:anpr-dirichlet up to $t$, and write $S(t) = \frac{\log t}{\varphi(q)} + \rho(t)$ with $\rho(t) = O_q(1)$ for $t \ge 2$. By partial summation (@thm:ands-partial-summation) with the function $\frac{1}{\log t}$
$$ \sum_{\substack{p \le x \\ p \equiv a \, (q)}} \frac1p = \frac{S(x)}{\log x} + \int_2^x \frac{S(t)}{t \log^2 t} \, dt = \frac{1}{\varphi(q)} + \frac{\rho(x)}{\log x} + \frac{\log\log x - \log\log 2}{\varphi(q)} + \int_2^x \frac{\rho(t)}{t \log^2 t} \, dt . $$
The last integral converges for $x \to \infty$, and the part above $x$ is $O_q\big( \frac{1}{\log x} \big)$. So @eq:anpr-mertens holds with $B(q, a) = \frac{1 - \log\log 2}{\varphi(q)} + \int_2^\infty \frac{\rho(t)}{t \log^2 t}\, dt$.
:::

For $q = 4$ the constants are $B(4, 1) = -0.286742\ldots$ and $B(4, 3) = 0.048239\ldots$ (@sec:anpr-computing). The class 3 starts with $\frac13 + \frac17 + \frac1{11}$ and the class 1 with $\frac15 + \frac1{13} + \frac1{17}$, and most of the difference $0.334981\ldots$ comes from these first primes. The sum of all $B(q, a)$ is $B - \sum_{p \mid q} \frac1p$ with the constant $B = 0.261497\ldots$ of Mertens.

::: pitfall pit:anpr-rate
The equation @eq:anpr-dirichlet does not show that the classes have equal shares of the primes up to $x$. A sum over $\frac{\log p}{p}$ gives every range from $y$ to $y^2$ the same weight, and an error $O_q(1)$ can hide a large part of the primes between $\frac x{10}$ and $x$. The next section needs more than the point $s = 1$.
:::

::: check chk:anpr-dirichlet
1. Which part of the proof of @thm:anpr-dirichlet fails if $L(1, \chi) = 0$ for one $\chi$? Which equations stay true?
2. Deduce from @cor:anpr-mertens that $\sum_{p \le x} \frac{\chi_{-4}(p)}{p}$ has a limit. What is it?
3. Why is $\gcd(a, q) = 1$ necessary in @thm:anpr-dirichlet?
:::
