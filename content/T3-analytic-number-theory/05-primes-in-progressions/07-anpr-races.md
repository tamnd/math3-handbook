---
title: Races
---

Let the primes run in two teams, the class 1 and the class 3 modulo 4. By @thm:anpr-prime-number the ratio of the two counts tends to 1. But who is ahead?

| $x$ | $\pi(x; 4, 1)$ | $\pi(x; 4, 3)$ | difference |
| --- | --- | --- | --- |
| $10^3$ | 80 | 87 | 7 |
| $10^4$ | 609 | 619 | 10 |
| $10^5$ | 4 783 | 4 808 | 25 |
| $10^6$ | 39 175 | 39 322 | 147 |

The comparison of the counts $\pi(x; q, a)$ for several classes is a [[prime-number-race|**prime number race**]]. @fig:anpr-race shows this one. The class 3 begins with 3, and it is ahead or level up to $x = 26\,860$.

::: figure fig:anpr-race {fig=t3-anpr-race width=0.95}
The difference $\pi(x; 4, 3) - \pi(x; 4, 1)$ for $x \le 10^6$. Above the axis the class 3 is ahead. The two marks show the first two ranges in which the class 1 leads, at $26\,861$ and from $616\,841$.
:::

::: example ex:anpr-race (239 primes)
We need an exact rule for "ahead". After each odd prime $p \le 10^6$ compare $\pi(p; 4, 1)$ and $\pi(p; 4, 3)$. The class with the greater count is ahead at $p$, and equal counts are a tie. The prime 2 is in no team. There are $78\,497$ odd primes up to $10^6$. The class 3 is ahead at $78\,147$ of them, there are $111$ ties, and the class 1 is ahead at only $239$ primes.

The class 1 leads for the first time at $p = 26\,861$, with $1\,473$ primes against $1\,472$. The next prime $26\,863$ is its twin, in the class 3, so this lead lasts for one prime. The next time is at $616\,841$.
:::

Chebyshev noticed the advantage of the class 3 in 1853, and it has the name Chebyshev's bias. Other moduli show it too. Modulo 3 the class 2 is ahead at every prime from 2 to $10^6$. Modulo 8 the class 1 is never ahead alone up to $10^6$, and it is the last class at the end. Modulo 5 the classes 2 and 3 share all the leads. The classes that lose are 1 modulo 3, 1 modulo 4, 1 modulo 8, and 1 and 4 modulo 5. These are the classes that contain squares.

## The squares of primes

The functions $L(s, \chi)$ do not count primes. By @eq:anpr-log-l they count prime powers, and $p^k$ has the weight $\frac1k$. Let
$$ \Pi(x; q, a) = \sum_{\substack{p^k \le x \\ p^k \equiv a \, (q)}} \frac1k , \qquad N_q(a) = \text{the number of classes } b \text{ modulo } q \text{ with } b^2 \equiv a . $$ {#eq:anpr-weighted}

::: proposition prop:anpr-squares (Where the squares of primes are)
Let $\gcd(a, q) = 1$. For $x \to \infty$
$$ \Pi(x; q, a) - \pi(x; q, a) = \frac{N_q(a)}{\varphi(q)} \cdot \frac{\sqrt x}{\log x} + o_q\Big( \frac{\sqrt x}{\log x} \Big) . $$ {#eq:anpr-squares}
:::

::: proof
The left side is the sum of $\frac1k$ over the powers $p^k \le x$ with $k \ge 2$ and $p^k \equiv a$. For $k = 2$ these are the primes $p \le \sqrt x$ with $p^2 \equiv a$, that is, the primes in the $N_q(a)$ classes $b$ with $b^2 \equiv a$. Each such $b$ is prime to $q$. By @thm:anpr-prime-number they contribute
$$ \frac12 \sum_{b^2 \equiv a} \pi(\sqrt x; q, b) = \frac{N_q(a)}{2 \varphi(q)} \cdot \frac{\sqrt x}{\log \sqrt x} \, (1 + o_q(1)) , $$
and $\log \sqrt x = \frac12 \log x$. For a fixed $k \ge 3$ there are at most $x^{1/k} \le x^{1/3}$ powers, and only the $k \le \frac{\log x}{\log 2}$ occur. So these terms add at most $\frac{x^{1/3} \log x}{\log 2}$, which is $o\big( \frac{\sqrt x}{\log x} \big)$.
:::

Modulo 4 we have $N_4(1) = 2$ and $N_4(3) = 0$. So the squares of primes put $\frac{\sqrt x}{\log x}$ more into the class 1, and nothing into the class 3. In general the sum of $N_q(a)$ over the classes is $\varphi(q)$, so the mean is 1. A class of squares has $N_q(a) \ge 2$ for $q \ge 3$, and the other classes have 0.

Why is this a reason for the bias? The formulas of Chapter 7 will write $\Pi(x; q, a)$ with the zeros of the functions $L(s, \chi)$. In these formulas the class 1 and the class 3 play equal parts, apart from terms that change their signs. So one expects that the counts $\Pi(x; 4, 1)$ and $\Pi(x; 4, 3)$ lead in turns. Then $\pi = \Pi - (\text{squares}) - \cdots$ is behind in the class 1 by about $\frac{\sqrt x}{\log x}$. The table compares.

| $x$ | $\pi(x; 4, 3) - \pi(x; 4, 1)$ | $\frac{\sqrt x}{\log x}$ | $\Pi(x; 4, 3) - \Pi(x; 4, 1)$ |
| --- | --- | --- | --- |
| $10^3$ | 7 | $4.6$ | $1.9$ |
| $10^4$ | 10 | $10.9$ | $-2.6$ |
| $10^5$ | 25 | $27.5$ | $-8.4$ |
| $10^6$ | 147 | $72.4$ | $61.3$ |

With the prime powers the difference has both signs. In @fig:anpr-bias the scaled difference of the primes moves around the height 1, and not around 0.

::: figure fig:anpr-bias {fig=t3-anpr-bias width=0.95}
The difference $\pi(x; 4, 3) - \pi(x; 4, 1)$ divided by $\frac{\sqrt x}{\log x}$, with a logarithmic axis for $x$. The dashed line at the height 1 is the part of the squares in @prop:anpr-squares.
:::

::: pitfall pit:anpr-bias
@prop:anpr-squares is a theorem about the squares of primes. It does not prove that the class 3 is ahead most of the time. The terms from the zeros can have the size $\frac{\sqrt x}{\log x}$ too, and nothing in this chapter controls them.
:::

## What is known

We state three theorems without proof. The first two are about the race modulo 4.

*Both lead infinitely often.* Littlewood proved in 1914 that the difference $\pi(x; 4, 3) - \pi(x; 4, 1)$ changes its sign infinitely often [@littlewood1914; @granvillemartin2006].

*The bias.* The theorem of Rubinstein and Sarnak [@rubinsteinsarnak1994] has two hypotheses, and both are open. First, the generalized Riemann hypothesis: all zeros of the functions $L(s, \chi)$ with $0 < \sigma < 1$ have $\sigma = \frac12$. Second, the numbers $\gamma \ge 0$ for which some $L(\frac12 + i\gamma, \chi) = 0$ with a primitive $\chi$ are linearly independent over $\mathbb{Q}$. Under both hypotheses the set $E$ of all $x$ with $\pi(x; 4, 3) > \pi(x; 4, 1)$ has the logarithmic density
$$ \lim_{X \to \infty} \frac{1}{\log X} \int_{\substack{1 \le x \le X \\ x \in E}} \frac{dx}{x} = 0.9959\ldots $$
So the class 1 is ahead for a positive share of the time, but this share is small. [@granvillemartin2006] is a survey of such races.

*The first prime.* How long must we wait for the first runner of a class? Let $p(q, a)$ be the least prime in the class $a$ modulo $q$, and let $P(q)$ be the greatest $p(q, a)$ with $\gcd(a, q) = 1$.

| $q$ | $\varphi(q)$ | $P(q)$ | $\frac{\log P(q)}{\log q}$ |
| --- | --- | --- | --- |
| $10$ | 4 | 19 | $1.28$ |
| $100$ | 40 | 487 | $1.34$ |
| $1000$ | 400 | 13 921 | $1.38$ |
| $10^4$ | 4 000 | 477 461 | $1.42$ |

Linnik proved in 1944 that $P(q) \le C q^A$ for all $q$, with two absolute constants $A$ and $C$ [@linnik1944]. One can take $A = 5.5$ [@heathbrown1992], and also $A = 5.2$ [@xylouris2009]. The table suggests that the truth is much smaller. Theorem @thm:anpr-prime-number gives no bound of this kind, since it does not say from which $x$ on it is useful for a given $q$.

::: check chk:anpr-races
1. Which classes modulo 12 contain squares of primes above 3? Which class do you expect to be the last one in the race modulo 12?
2. In the race modulo 4, can the class 1 take the lead at a prime $p \equiv 3 \pmod 4$?
3. Compute $\Pi(30; 4, 1)$ and $\Pi(30; 4, 3)$.
:::
