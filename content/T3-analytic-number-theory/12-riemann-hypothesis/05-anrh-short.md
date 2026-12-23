---
title: Primes in short intervals
---

How long must an interval after $x$ be, so that we can count its primes? The prime number theorem with an error $O(x e^{-c\sqrt{\log x}})$ needs a length of nearly $x$ (@cor:anpt-short-intervals). Under the Riemann hypothesis a length slightly above $\sqrt x$ is enough: by @thm:anxf-rh-error we have $\psi(x + h) - \psi(x) \sim h$ if $\frac{h}{\sqrt x \log^2 x} \to \infty$.

In 1930 Hoheisel found that a power of $x$ less than 1 can be proved [@hoheisel1930]. His proof combines a zero-free region with a density estimate. There may be zeros off the line, but only a few of them, and none is very close to $\sigma = 1$.

::: theorem thm:anrh-hoheisel (Hoheisel)
Let $c$ be the constant in Littlewood's region @eq:anex-littlewood, and let $\theta < 1$ be a number with
$$ \theta > 1 - \frac{c}{6 + 4c} . $$ {#eq:anrh-hoheisel-exponent}
As $x \to \infty$ we have, uniformly for $x^\theta \le h \le x$,
$$ \psi(x + h) - \psi(x) \sim h , \qquad \pi(x + h) - \pi(x) \sim \frac{h}{\log x} . $$ {#eq:anrh-hoheisel}
:::

::: proof
*Step 1: the explicit formula.* Choose $a$ with $1 - \theta < a < \frac{c}{6 + 4c}$, and let $T = x^a$. Note that $a < \frac14$. The formula @eq:anxf-short for $x + h$ and for $x$ gives
$$ \psi(x + h) - \psi(x) = h - \sum_{|\gamma_\rho| \le T} \frac{(x + h)^\rho - x^\rho}{\rho} + O\Big( \frac{x \log^2 x}{T} \Big) . $$
The error is $O(x^{1 - a} \log^2 x) = o(h)$, because $1 - a < \theta$. Each quotient in the sum is $\int_x^{x+h} u^{\rho - 1} \, du$, so its absolute value is at most $h x^{\beta_\rho - 1}$. It remains to show that $\sum_{|\gamma_\rho| \le T} x^{\beta_\rho - 1} \to 0$.

*Step 2: the density of the zeros.* The zeros with $\beta_\rho \le \frac12$ contribute $O(T \log T \cdot x^{-1/2}) = o(1)$. For the others write $x^{\beta - 1} = x^{-1/2} + \log x \int_{1/2}^\beta x^{u - 1} \, du$. By @eq:anex-littlewood all $\beta_\rho$ are less than $1 - \eta$ with $\eta = c \, \frac{\log\log T}{\log T}$. Hence
$$ \sum_{|\gamma_\rho| \le T, \ \beta_\rho > 1/2} x^{\beta_\rho - 1} \le 2 N(\tfrac12, T) \, x^{-1/2} + 2 \log x \int_{1/2}^{1 - \eta} N(u, T) \, x^{u - 1} \, du . $$
The first term is $o(1)$. In the integral use @thm:anrh-density with $4u(1 - u) \le 4(1 - u)$:
$$ N(u, T) \, x^{u - 1} = O\big( x^{-(1 - 4a)(1 - u)} \log^6 T \big) . $$

*Step 3: the zero-free region.* The second term is therefore
$$ O\Big( \frac{\log^6 T}{1 - 4a} \, x^{-(1 - 4a)\eta} \Big) = O_a\big( (\log T)^{6 - (1 - 4a) c/a} \big) , $$ {#eq:anrh-hoheisel-balance}
because $x^{\eta} = T^{\eta/a} = (\log T)^{c/a}$. The exponent is negative: $6a + 4ac < c$ is our choice of $a$. This proves the first part of @eq:anrh-hoheisel.

*Step 4: from $\psi$ to $\pi$.* The prime powers $p^k$ with $k \ge 2$ contribute $O(\sqrt x) = o(h)$ to $\psi(x + h) - \psi(x)$. For the primes in the interval $\log p = \log x + O(1)$. Division by $\log x$ gives the second part.
:::

The factor $\log\log T$ in Littlewood's region is necessary here. With $\eta = \frac{c}{\log T}$ the power of $x$ in @eq:anrh-hoheisel-balance is only a constant, and it cannot remove $\log^6 T$. Our proofs give no number for $c$, but every admissible $c$ gives a $\theta$ by @eq:anrh-hoheisel-exponent. Hoheisel had $\theta > 1 - \frac{1}{33\,000}$.

If the region is wider, the logarithms do no harm, and only the density counts.

::: corollary cor:anrh-three-quarters (The exponent 3/4)
Assume the zero-free region @eq:anzr-vinogradov-korobov of Vinogradov and Korobov, which this volume states without proof. Then @eq:anrh-hoheisel holds for every fixed $\theta$ with $\frac34 < \theta < 1$. In particular, for consecutive primes $p_n < p_{n+1}$ we have $p_{n+1} - p_n = O_\theta(p_n^\theta)$.
:::

::: proof
Choose $a$ with $1 - \theta < a < \frac14$. Steps 1 and 2 do not change. Now $\eta \ge c' (\log T)^{-2/3} (\log\log T)^{-1/3}$ with a constant $c' > 0$, so $x^{-(1 - 4a)\eta}$ is at most $\exp(-c'' (\log T)^{1/3} (\log\log T)^{-1/3})$ with $c'' > 0$. This is smaller than each power of $\frac{1}{\log T}$. For the gaps take $x = p_n$ and $h = p_n^\theta$: the interval contains a prime if $n$ is large.
:::

The number $\frac34$ is $1 - \frac1A$ with $A = 4$ from Carlson's exponent. In general a bound $N(\sigma, T) = O(T^{A(1 - \sigma)} \log^B T)$ gives every $\theta > 1 - \frac1A$ (@exr:anrh-density-exponent). The density hypothesis would give $\theta > \frac12$, as the Riemann hypothesis does. @fig:anrh-short and the table show the history.

::: figure fig:anrh-short {fig=t3-anrh-short width=0.9}
The exponents $\theta$ in the asymptotic formula for $\pi(x + x^\theta) - \pi(x)$ and their years. The dashed line at $\frac12$ is what the Riemann hypothesis gives.
:::

| Year | $\theta$ larger than | Source | $h = \lfloor x^\theta \rfloor$ | Primes | Quotient |
| --- | --- | --- | --- | --- | --- |
| 1936 | $\frac34$ | Tchudakoff [@tchudakoff1936] | 1 000 000 | 54 208 | 0.9985 |
| 1937 | $\frac58$ | Ingham [@ingham1937] | 100 000 | 5 411 | 0.9967 |
| 1972 | $\frac{7}{12}$ | Huxley [@huxley1972] | 46 415 | 2 531 | 1.0045 |
| 2026 | $\frac{17}{30}$ | Guth and Maynard [@guthmaynard2026] | 34 145 | 1 854 | 1.0002 |
|  | $\frac12$ | from the Riemann hypothesis | 10 000 | 551 | 1.0150 |

The last three columns are for $x = 10^8$ and $h$ at the exponent itself. The last one is the number of primes in $(x, x + h]$ times $\frac{\log x}{h}$. The formula works there at all these lengths, also where no proof exists.

If we ask only for one prime instead of an asymptotic formula, sieve methods help. Baker, Harman and Pintz proved in 2001 that there are primes in $[x - x^{0.525}, x]$ for all large $x$ [@bakerharmanpintz2001]. Computed gaps are much smaller: up to $10^6$ the largest one is 114, after the prime $492\,113$.

::: check chk:anrh-short
1. Where does the proof use a zero-free region, and why is the density estimate not enough?
2. Which $\theta$ do we get from $A = \frac{12}{5}$ and from $A = \frac{30}{13}$?
3. Suppose that $c = \frac1{10}$ is admissible in @eq:anex-littlewood. Which $\theta$ does @thm:anrh-hoheisel give?
:::
