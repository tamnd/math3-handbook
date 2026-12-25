---
title: Exercises
---

::: exercise exr:acf-growth-small {level=1}
Find the exponential growth rate of each sequence, by @def:acf-growth-rate or by @lem:acf-ratio.

1. $a_n = n^5 2^n + 3^n / n$.
2. $a_n = \binom{4n}{n}$.
3. $a_n = 2^n \cos(n\pi/3)$.
4. $a_n = n!/(2n)!$ and $a_n = (n!)^2/(2n)!$.
:::

::: exercise exr:acf-dominant-pole {level=1}
Find the dominant singularities of each function and the asymptotic form of its coefficients by @thm:acf-rational-asymptotics.

1. $\dfrac{1}{1 - 3x + 2x^2}$.
2. $\dfrac{1 + x}{(1 - 2x)^3 (1 + 3x)}$.
3. $\dfrac{1}{(1 - x)(1 - x^2)}$, the partitions into parts 1 and 2. Compare with the exact count $\lfloor n/2 \rfloor + 1$.
:::

::: exercise exr:acf-factorial-bound {level=1}
1. Use @thm:acf-saddle-bound with $A(r) = e^{r}$ and $r = n/2$, $r = n$ and $r = 2n$ to bound $1/n!$, and compare the three bounds for $n = 10$.
2. Use $A(r) = e^{2r}$ to bound $2^n/n!$, and find the best $r$.
3. Show that $\binom{m}{n} \le (em/n)^n$ with $A(r) = (1 + r)^m \le e^{mr}$.
:::

::: exercise exr:acf-fibonacci-error {level=2 compute=true}
1. Find the exact form of the coefficients of $1/(1 - x - x^2)$ by partial fractions, and show that $F_{n+1} - \varphi^{n+1}/\sqrt5$ is $\pm \varphi^{-n-1}/\sqrt5$.
2. The tribonacci numbers have the series $x/(1 - x - x^2 - x^3)$. Find the dominant root of $1 - x - x^2 - x^3$ to six digits with Newton's method, and the constant in @eq:acf-rational.
3. Compare your formula with the exact tribonacci numbers $0, 1, 1, 2, 4, 7, 13, 24, \dots$ for $n \le 30$. Is the nearest integer always right?
:::

::: exercise exr:acf-surjections {level=2 compute=true}
1. For fixed $k$, the surjections $[n] \to [k]$ number $k! \, S(n, k)$. Show from inclusion and exclusion that $k! \, S(n, k) \sim k^n$ as $n \to \infty$.
2. The ordered set partitions of $[n]$ into blocks of size at least 2 have the exponential generating function $1/(2 + z - e^z)$. Show that its dominant singularity is the positive root $\rho \approx 1.14619$ of $e^\rho = 2 + \rho$, and that the count is asymptotic to $n!/\bigl((1 + \rho)\rho^{n+1}\bigr)$.
3. The counts are $1, 0, 1, 1, 7, 21, 141, 743, 5699, \dots$. Compare them with the formula for $n = 5$, $10$ and $20$.
:::

::: exercise exr:acf-no-short-cycles {level=2}
1. Show that the permutations of $[n]$ with no cycle of length 1 or 2 have the exponential generating function $e^{-z - z^2/2}/(1 - z)$.
2. Let $a_n$ be their number. Show that $a_n / n! = e^{-3/2} + O(r^{-n})$ for every $r > 1$, so that $a_n \sim n! \, e^{-3/2}$. Is $a_n$ the nearest integer to $n! \, e^{-3/2}$, as for the derangements of @prop:acf-derangements? Try $n = 5$ and $n = 10$.
3. Generalize to the permutations with no cycle of length at most $m$.
:::

::: exercise exr:acf-bell-bound {level=2}
1. Use @prop:acf-bell-bound with $r = \log n$ in place of the saddle point to show $B_n \le n! \, e^{n - 1}/(\log n)^n$ for $n \ge 2$.
2. With $\log n! \le \log n + n \log n - n + 1$ from the proof of @prop:acf-partition-lower, deduce $B_n \le n \, (n/\log n)^n$.
3. Compare this bound with $B_{10} = 115975$ and with the bound at the saddle point.
:::

::: exercise exr:acf-motzkin-growth {level=2}
1. Show that $M_n \le 3^n$, since a Motzkin path is a word in three letters.
2. Use $M_n = \sum_k \binom{n}{2k} C_k$ of @eq:smb-motzkin, the lower bound of @ex:acf-catalan-growth and $\sum_k \binom{n}{2k} 4^k = \bigl(3^n + (-1)^n\bigr)/2$ to show $M_n \ge (3^n - 1)/\bigl(2(n + 1)^2\bigr)$.
3. Conclude that the growth rate is 3, and compare with @ex:acf-motzkin.
:::

::: exercise exr:acf-saddle-variance {level=3}
Let $a_n \ge 0$, with at least two nonzero coefficients, and let $A(r)$ converge for $0 < r < R$.

1. Prove @eq:acf-saddle-variance, and deduce that $a(r)$ increases.
2. Let $R = \infty$ and let $A$ not be a polynomial. Show that $a(r) \to \infty$ as $r \to \infty$, so the saddle point exists for each $n$.
3. For complex coefficients show $\lvert a_n \rvert \le \max_{\lvert z \rvert = r} \lvert A(z) \rvert / r^n$ from @eq:acf-cauchy.
:::

::: exercise exr:acf-central-binomial {level=3}
Apply the saddle point method to $\binom{2n}{n} = [z^n] (1 + z)^{2n}$, where the function depends on $n$.

1. Show that the saddle point is $r = 1$, with $b(1) = n/2$, and that @eq:acf-saddle-estimate gives $4^n/\sqrt{\pi n}$.
2. Write $\lvert (1 + e^{i\theta})/2 \rvert^{2n} = \cos^{2n}(\theta/2)$, and prove the estimate as in the proof of @cor:acf-stirling.
3. Do the same for $\binom{3n}{n} = [z^n](1 + z)^{3n}$.
:::

::: exercise exr:acf-involutions {level=3 compute=true}
Let $t_n$ be the number of involutions of $[n]$, and $r$ the positive root of $r + r^2 = n$.

1. Show $r = \sqrt n - \tfrac12 + \tfrac{1}{8\sqrt n} + O(1/n)$.
2. Put this $r$ into @eq:acf-saddle-estimate and use Stirling's formula to show $t_n \sim (n/e)^{n/2} e^{\sqrt n}/(\sqrt2 \, e^{1/4})$.
3. Compute the ratio of this form to $t_n$ for $n = 10, 100, 1000$, and compare with the ratio for @eq:acf-saddle-estimate.
:::

::: exercise exr:acf-schroeder {level=3}
1. Write $1 - 6x + x^2 = (1 - x/\rho)(1 - \rho x)$ with $\rho = 3 - 2\sqrt2$.
2. Use @thm:acf-transfer on @eq:smb-schroeder to show that the Schröder numbers $1, 2, 6, 22, 90, \dots$ are asymptotic to $c \, (3 + 2\sqrt2)^n n^{-3/2}$ with $c = \sqrt{1 - \rho^2}/(4\rho\sqrt\pi) \approx 0.8099$.
3. The little Schröder numbers are half of these for $n \ge 1$. What is their form?
:::

::: exercise exr:acf-fubini-poles {level=3 compute=true}
The ordered set partitions of @prop:acf-surjections have more terms.

1. Show that each pole $z_k = \log 2 + 2\pi i k$ of $1/(2 - e^z)$ is simple, with $(1 - z/z_k) A(z) \to 1/(2 z_k)$.
2. Deduce that the poles $z_{\pm 1}$ contribute $\mathrm{Re}\bigl(z_1^{-n-1}\bigr)$ to $a_n/n!$, and compare this with the error of @prop:acf-surjections for $n \le 10$.
3. Explain the signs of the error with $\arg z_1 \approx 1.461$.
:::

::: exercise exr:acf-distinct-parts {level=3 compute=true}
Let $q(n)$ be the number of partitions of $n$ into distinct parts, with the series $Q(r) = \prod_m (1 + r^m)$.

1. Since $\log(1 + e^{-xt})$ decreases in $x$, show $\log Q(e^{-t}) \le \int_0^\infty \log(1 + e^{-xt}) \, dx = \pi^2/(12t)$, using $\sum_{k \ge 1} (-1)^{k+1}/k^2 = \pi^2/12$.
2. Deduce $q(n) \le e^{\pi\sqrt{n/3}}$.
3. The asymptotic form is $q(n) \sim e^{\pi\sqrt{n/3}}/(4 \cdot 3^{1/4} n^{3/4})$. Compare it with $q(100) = 444793$.
:::

::: exercise exr:acf-flajolet-odlyzko {level=4 source=flajoletodlyzko1990}
Flajolet and Odlyzko proved the transfer theorem for all powers $(1 - z)^{-\alpha}$ and for $\log$ factors.

1. Read their statement for $A(z) = O\bigl((1 - z)^{-\alpha}\bigr)$ in a Delta domain, and explain why a disc would not suffice for the conclusion $a_n = O(n^{\alpha - 1})$.
2. Apply the theorem to $-\log(1 - z)/\sqrt{1 - z}$, with the expansion of its coefficients.
3. Find an example in their paper where the singularity is not algebraic, and state its result.
:::

::: exercise exr:acf-hayman {level=4 source=hayman1956}
Hayman's paper extends Stirling's formula to a class of functions.

1. Write out the three conditions of @thm:acf-saddle-point for $e^{z + z^2/2}$, with $\delta(r) = r^{-4/5}$, and check them.
2. Show that $1/(1 - z)$ is not admissible, and explain the failure with @eq:acf-saddle-variance.
3. Hayman also proved that the coefficients of an admissible function, suitably normalized, follow a normal law. State this result and connect it with the central limit theorem of P1.
:::

::: exercise exr:acf-erdos {level=4 source=erdos1942}
Erdős gave an elementary proof of @thm:acf-partition-log.

1. Prove $n \, p(n) = \sum_{k=1}^n \sigma(k) \, p(n - k)$ by taking the logarithmic derivative of the product for $P(x)$.
2. Follow his induction to prove $p(n) \ge e^{(c - \varepsilon)\sqrt n}$ for large $n$, with $c = \pi \sqrt{2/3}$.
3. Erdős also proved $p(n) \sim a \, e^{c\sqrt n}/n$ with an unknown constant $a$. Which constant did Hardy and Ramanujan find?
:::

::: exercise exr:acf-hardy-ramanujan {level=4 source=hardyramanujan1918}
Hardy and Ramanujan gave an asymptotic series for $p(n)$, and checked it against the values of P. A. MacMahon.

1. Write the first term of their series, with $\frac{d}{dn} e^{C\lambda_n}/\lambda_n$ where $\lambda_n = \sqrt{n - 1/24}$, and show that it implies @eq:acf-hardy-ramanujan.
2. Compute the first term for $n = 100$ and $n = 200$, and compare it with $p(100)$ and $p(200)$.
3. How many terms of their series give $p(200)$ exactly, by their report?
:::
