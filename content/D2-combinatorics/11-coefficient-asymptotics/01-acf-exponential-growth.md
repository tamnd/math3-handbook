---
title: Exponential growth
---

D1 compared sequences with the big O notation (@def:big-o). This chapter wants more: a formula $b_n$ with $a_n / b_n \to 1$. We write $a_n \sim b_n$ in this case, and say that $a_n$ is [asymptotic]{.idx} to $b_n$. For example, the Fibonacci numbers satisfy $F_n \sim \varphi^n / \sqrt5$ with $\varphi = (1 + \sqrt5)/2$, and the Catalan numbers satisfy $C_n \sim 4^n / (\sqrt\pi \, n^{3/2})$. Most formulas of this chapter have the shape
$$ a_n \sim C \, K^n n^{\beta} , $$ {#eq:acf-shape}
with three parts of different size. The exponential factor $K^n$ is the largest, the factor $n^\beta$ grows more slowly, and the constant $C$ comes last. This section finds $K$.

## The growth rate

::: definition def:acf-growth-rate (Exponential growth rate) {lean="none: this library has it only for real sequences and a finite growth rate"}
A sequence $(a_n)$ of real or complex numbers has the **exponential growth rate** $K \ge 0$ when for each $\varepsilon > 0$:

1. $\lvert a_n \rvert \le (K + \varepsilon)^n$ for all large $n$, and
2. $\lvert a_n \rvert \ge (K - \varepsilon)^n$ for infinitely many $n$.

If the numbers $\lvert a_n \rvert^{1/n}$ are unbounded, the growth rate is $\infty$.
:::

Each sequence has exactly one growth rate: it is the largest limit of a subsequence of $\lvert a_n \rvert^{1/n}$, the limit superior of N1. When $\lvert a_n \rvert^{1/n}$ has a limit, the growth rate is this limit. A factor that changes the growth rate by less than any $(1 + \varepsilon)^n$ is lost: $n^3 2^n$ and $2^n / n$ both have the growth rate 2, since $n^{3/n} \to 1$. So the growth rate sees $K$ in @eq:acf-shape and nothing more.

::: example ex:acf-catalan-growth (The Catalan numbers)
The central binomial coefficient $\binom{2n}{n}$ is the largest of the $2n + 1$ numbers $\binom{2n}{k}$, whose sum is $4^n$. So $4^n / (2n + 1) \le \binom{2n}{n} \le 4^n$. With $C_n = \binom{2n}{n} / (n + 1)$,
$$ \frac{4^n}{(n + 1)(2n + 1)} \le C_n \le 4^n , $$
and both sides have the $n$th root tending to 4. So the Catalan numbers have the growth rate 4. The factorials have the growth rate $\infty$, since $n! \ge (n/2)^{n/2}$. The Bell numbers grow faster than any $K^n$ as well, and the numbers $B_n / n!$ have the growth rate 0, as @sec:acf-saddle-bound shows. For counts of labelled objects the exponential generating function is the natural one to study.
:::

## Ratios

The quotients $a_{n+1} / a_n$ are easy to compute, and they often find the growth rate.

::: lemma lem:acf-ratio (The ratio test for growth)
Let $a_n > 0$, and suppose that $a_{n+1} / a_n \to K$. Then $a_n^{1/n} \to K$.
:::

::: proof
Let $\varepsilon > 0$, and choose $N$ with $K - \varepsilon \le a_{m+1}/a_m \le K + \varepsilon$ for $m \ge N$. Multiply these bounds for $m = N, \dots, n - 1$:
$$ a_N (K - \varepsilon)^{n - N} \le a_n \le a_N (K + \varepsilon)^{n - N} . $$
Take the $n$th roots. Since $c^{1/n} \to 1$ for each constant $c > 0$, the $n$th roots of the two sides tend to $K - \varepsilon$ and $K + \varepsilon$. So $K - 2\varepsilon \le a_n^{1/n} \le K + 2\varepsilon$ for all large $n$.
:::

::: lean lem:acf-ratio
:::

The converse fails. The sequence with $a_n = 2^n$ for even $n$ and $a_n = 2^{n+1}$ for odd $n$ has $a_n^{1/n} \to 2$, but its ratios are alternately 4 and 1. @fig:acf-ratio shows the ratios of three sequences of this book. Those of the Fibonacci numbers reach $\varphi$ fast. Those of the Catalan numbers are $C_{n+1}/C_n = 2(2n + 1)/(n + 2) = 4 - 6/(n + 2)$, and they approach 4 only like $1/n$.

::: figure fig:acf-ratio {fig=d2-acf-ratio width=0.9}
The ratios $a_{n+1}/a_n$ for the Catalan numbers, the Motzkin numbers and the Fibonacci numbers, for $n$ up to 40, with the coloured dashed lines at their growth rates 4, 3 and $\varphi \approx 1.618$. The Fibonacci ratios agree with $\varphi$ to three digits from $n = 8$. The other two approach their limits from below like $1/n$.
:::

The slow approach has a meaning. If $a_n \sim C K^n n^\beta$ and the ratios have an expansion in $1/n$, then
$$ \frac{a_{n+1}}{a_n} = K \Bigl( 1 + \frac{1}{n} \Bigr)^{\beta} \bigl( 1 + o(1/n) \bigr) = K \Bigl( 1 + \frac{\beta}{n} + o(1/n) \Bigr) . $$
For the Catalan numbers $4 - 6/(n + 2) = 4 (1 - \frac{3}{2n} + \dots)$, so the ratios predict $\beta = -3/2$. The ratios of the Fibonacci numbers tend to $\varphi$ geometrically fast, and the predicted $\beta$ is 0. The ratios are a quick experiment to guess @eq:acf-shape, and the rest of the chapter proves such guesses from the generating function.

## Rational generating functions

Chapter 6 found the growth of a sequence with a rational generating function from the root of the denominator with the smallest absolute value (@eq:tfm-dominant). The next proposition is the general form of this rule for the growth rate.

::: proposition prop:acf-rational-growth (The growth rate of a rational function) {lean="none: needs partial fractions over `ℂ`"}
Let $A(x) = P(x)/Q(x)$, where the polynomials $P$ and $Q$ have no common root, $Q(0) \ne 0$, and $Q$ has a root. Let $\rho$ be the smallest absolute value of a complex root of $Q$. Then the coefficients $a_n$ of $A$ have the exponential growth rate $1/\rho$.
:::

::: proof
By partial fractions (@rem:gf-partial-fractions), for $n$ larger than $\deg P$,
$$ a_n = \sum_{i} q_i(n) \, \lambda_i^n , $$
where the $1/\lambda_i$ are the different roots of $Q$ and $q_i$ is a polynomial whose degree is one less than the multiplicity of the root. No $q_i$ is 0, since $P$ and $Q$ have no common root. The upper bound of @def:acf-growth-rate is clear from this sum: $\lvert a_n \rvert \le c \, n^{d} \rho^{-n}$ with constants $c$ and $d$.

For the lower bound, let $d$ be the largest degree of the $q_i$ with $\lvert \lambda_i \rvert = 1/\rho$, and let $c_i$ be the coefficient of $n^d$ in these $q_i$. It is 0 for some of them, and not 0 for at least one. Write $\lambda_i = \omega_i / \rho$ with $\lvert \omega_i \rvert = 1$. Then
$$ \frac{a_n \rho^n}{n^d} = S(n) + o(1), \qquad S(n) = \sum_i c_i \, \omega_i^n . $$
The mean of $\lvert S(n) \rvert^2$ over $n = 0, \dots, N - 1$ is
$$ \sum_i \lvert c_i \rvert^2 + \sum_{i \ne j} c_i \bar c_j \, \frac1N \sum_{n=0}^{N-1} (\omega_i / \omega_j)^n . $$
Each inner sum is a geometric sum with ratio $\omega_i/\omega_j \ne 1$ on the unit circle, so it is bounded and the second part tends to 0. So the mean tends to $\sum \lvert c_i \rvert^2 > 0$, and $\lvert S(n) \rvert \ge \delta$ for some $\delta > 0$ and infinitely many $n$. For these $n$ and large, $\lvert a_n \rvert \ge \tfrac{\delta}{2} n^d \rho^{-n}$, which is at least $(1/\rho - \varepsilon)^n$.
:::

The roots of $Q$ must be complex. The function $1/(1 + x^2)$ is defined and smooth on the whole real line, but its coefficients are $1, 0, -1, 0, 1, \dots$, with the growth rate 1. The reason is the pair of roots $\pm i$ of $1 + x^2$. This is the first principle of the chapter: the points of the complex plane where the generating function stops being defined, its [singularities]{.idx}, give the growth rate, and the nearest ones count. The next section, a Link section on N1, makes this precise for all power series, and @sec:acf-poles adds the factor $n^\beta$ for rational functions.

::: check chk:acf-exponential-growth
1. Find the growth rates of $n^2 3^n$, of $\binom{3n}{n}$, and of the sequence that is $5^n$ for even $n$ and 0 for odd $n$.
2. The ratios of a positive sequence are $a_{n+1}/a_n = 3 - 15/(2n) + O(1/n^2)$. Which $K$ and $\beta$ in @eq:acf-shape do they suggest?
3. Find the growth rate of the coefficients of $1/(1 - x - 2x^2)$ and of $1/(4 + x^2)$.
:::
