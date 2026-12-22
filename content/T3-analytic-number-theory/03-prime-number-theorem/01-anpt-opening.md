---
title: The table that Gauss made
---

How dense are the primes near $10^5$? Count them in the interval $(100\,000, 110\,000]$: there are 861. So about one number in $11.6$ is a prime there, and $\log 10^5 = 11.51$. Near $10^6$ the interval $(1\,000\,000, 1\,100\,000]$ has 7216 primes, one in $13.86$, and $\log 10^6 = 13.82$. Gauss made such counts from tables of primes. He took $\frac{1}{\log t}$ as the density of the primes at $t$, and added the density up.

::: definition def:anpt-li (Logarithmic integral)
For $x \ge 2$ the **logarithmic integral** is
$$ \operatorname{li}(x) = \int_2^x \frac{dt}{\log t} . $$ {#eq:anpt-li}
:::

::: pitfall pit:anpt-two-li
Some books and many programs start the integral at 0. The integrand is not bounded at $t = 1$, and they leave out an interval $(1 - \varepsilon, 1 + \varepsilon)$ and let $\varepsilon \to 0$. Their value is larger than ours by the constant $1.0452$ for every $x \ge 2$. This changes no limit, but it changes a table.
:::

## The table

| $x$ | $\pi(x)$ | $\frac{x}{\log x}$ | $\operatorname{li}(x)$ | $\pi(x) - \frac{x}{\log x}$ | $\pi(x) - \operatorname{li}(x)$ |
| --- | --- | --- | --- | --- | --- |
| $10$ | 4 | 4.3 | 5.1 | $-0.3$ | $-1.1$ |
| $10^2$ | 25 | 21.7 | 29.1 | 3.3 | $-4.1$ |
| $10^3$ | 168 | 144.8 | 176.6 | 23.2 | $-8.6$ |
| $10^4$ | 1 229 | 1 085.7 | 1 245.1 | 143.3 | $-16.1$ |
| $10^5$ | 9 592 | 8 685.9 | 9 628.8 | 906.1 | $-36.8$ |
| $10^6$ | 78 498 | 72 382.4 | 78 626.5 | 6 115.6 | $-128.5$ |

The simple value $\frac{x}{\log x}$ is wrong by 6116 at $10^6$, and the integral by 129. The reason is easy to see. In $\frac{x}{\log x}$ every $t \le x$ gets the density $\frac{1}{\log x}$ of the right end, but smaller $t$ have a larger density.

The first error grows from line to line, and it is about 8 percent of $\pi(x)$ at $10^6$. Is it still true that $\pi(x) \sim \frac{x}{\log x}$? Look at the quotients in @fig:anpt-ratio.

::: figure fig:anpt-ratio {fig=t3-anpt-ratio width=0.95}
The quotients $\frac{\pi(x) \log x}{x}$ (solid) and $\frac{\pi(x)}{\operatorname{li}(x)}$ (dashed) for $10 \le x \le 10^6$. The horizontal axis is logarithmic.
:::

The first quotient has its maximum $1.2551$ at $x = 113$ and is still $1.0845$ at $10^6$. The second is $0.9984$ there. Both can tend to 1, the first one slowly. A table does not prove a limit, and here the slow quotient would make a reader doubt.

## What has to be proved

The bounds of Chebyshev give the order of size. By @thm:cheb-bounds there are constants $0 < c < C$ with $c \le \frac{\pi(x) \log x}{x} \le C$ for $x \ge 2$. Chebyshev had constants near 1: for large $x$, $0.92129 < \frac{\psi(x)}{x} < 1.10555$ (@rem:cheb-chebyshev-constants). Can one improve the constants step by step until they meet at 1? No one has done it with this method, and bounds do not say that there is a limit. The function $A(x) = x + \frac{x}{10} \sin(\log x)$ increases, and $\frac{A(x)}{x}$ lies between $0.9$ and $1.1$. But the quotient swings for ever.

One thing is easy: the limit can only be 1.

::: example ex:anpt-limit-one (If there is a limit, it is 1)
Suppose that $\psi(x) \sim cx$ for a constant $c$. Since $\log n = \sum_{d \mid n} \Lambda(d)$, we have $\log \lfloor x \rfloor ! = \sum_{m \le x} \psi(\frac xm)$. The left side is $x \log x + O(x)$ by @eq:ands-log-factorial.

Now let $\varepsilon > 0$ and choose $X$ with $\lvert \psi(y) - cy \rvert \le \varepsilon y$ for $y \ge X$. The terms with $m \le \frac xX$ give $cx \log x$ with an error of at most $\varepsilon x \log x + O_\varepsilon(x)$. For the other terms $\psi(\frac xm) \le \psi(X)$, and there are at most $x$ of them. So the right side is $(c + O(\varepsilon))\, x \log x + O_\varepsilon(x)$. Divide by $x \log x$. We get $1 = c + O(\varepsilon)$ for every $\varepsilon > 0$, so $c = 1$.
:::

So we must show that $\frac{\psi(x)}{x}$ does not swing. A swing of the form $\frac{x}{10} \sin(\log x)$ would come from a term $x^{1 + i}$. In Section 3.3 we see that such a term belongs to a zero of $\zeta(s)$ on the line $\sigma = 1$, and there is no such zero.

::: check chk:anpt-opening
1. Use the density $\frac{1}{\log t}$ to guess the number of primes between $10^8$ and $10^8 + 1000$.
2. Which of the two approximations of $\pi(x)$ is better at $x = 10$? At which line of the table does the order change?
3. A friend says that $\pi(x) \log x / x$ is above 1 at each power of 10 from 100 to $10^6$, so its limit is above 1. What is wrong?
:::
