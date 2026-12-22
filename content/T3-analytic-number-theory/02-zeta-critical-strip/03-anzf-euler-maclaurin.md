---
title: Summation by Euler and Maclaurin
---

Let us find $\zeta(2)$ with a pencil, from very little. Take only the first term of the series, which is $1$. The terms from $n = 2$ on are near the integral $\int_2^\infty x^{-2} \, dx = 0.5$. That gives $1.5$. Now add half of the term at $n = 2$, which is $0.125$, and then $\frac{2}{12} \cdot 2^{-3} = 0.0208333$:
$$ 1 + 0.5 + 0.125 + 0.0208333 = 1.6458333 . $$ {#eq:anzf-by-hand}
The true value is $\frac{\pi^2}{6} = 1.6449341$. The error is $0.0009$. To get this error from the series alone in the usual way, we would add more than one thousand terms. Where do the two corrections come from, and how does one know the error without the true value? The answer also works for complex $s$, also to the left of $\sigma = 1$, and it is the way to compute $\zeta$ in this chapter.

## The periodic Bernoulli functions

The corrections come from integration by parts. We need a function whose derivative is $1$ and whose mean value is $0$, then one whose derivative is two times that function, and so on. The Bernoulli numbers $B_j$ of @prop:laur-bernoulli give them. For $k \ge 0$ let
$$ B_k(x) = \sum_{j = 0}^{k} \binom kj B_j \, x^{k - j} . $$
The first ones are $B_1(x) = x - \frac12$, $B_2(x) = x^2 - x + \frac16$ and $B_3(x) = x^3 - \frac32 x^2 + \frac12 x$. We use three facts.

1. $B_k'(x) = k B_{k - 1}(x)$, since $(k - j) \binom kj = k \binom{k - 1}{j}$.
2. $B_k(0) = B_k(1) = B_k$ for $k \ge 2$. The value at $1$ is $\sum_{j \le k} \binom kj B_j$, and the sum over $j \le k - 1$ is $0$ by @prop:laur-bernoulli.
3. $\int_0^1 B_k(x) \, dx = 0$ for $k \ge 1$, by the first two facts for $k + 1$.

::: definition def:anzf-periodic-bernoulli (Periodic Bernoulli function)
For $k \ge 1$ the **periodic Bernoulli function** of index $k$ is $\tilde B_k(x) = B_k(\{x\})$ for real $x$.
:::

So $\tilde B_1(x) = \{x\} - \frac12$, which jumps at the integers. For $k \ge 2$ the second fact makes $\tilde B_k$ continuous, as in @fig:anzf-bernoulli.

::: figure fig:anzf-bernoulli {fig=t3-anzf-bernoulli width=0.95}
The first four periodic Bernoulli functions on $[-1, 2]$. The first one jumps at the integers. The others are continuous, and the second and the fourth have their largest absolute value at the integers. Each picture has its own vertical scale.
:::

::: lemma lem:anzf-bernoulli-fourier (The waves in a Bernoulli function)
For $k \ge 2$ and all real $x$,
$$ \tilde B_k(x) = - \frac{k!}{(2\pi i)^k} \sum_{n \neq 0} \frac{e(nx)}{n^k} . $$
So for $m \ge 1$
$$ \tilde B_{2m}(x) = (-1)^{m + 1} \, \frac{2 \, (2m)!}{(2\pi)^{2m}} \sum_{n = 1}^\infty \frac{\cos 2\pi n x}{n^{2m}} . $$ {#eq:anzf-bernoulli-cos}
In particular $B_{2m}$ has the sign $(-1)^{m + 1}$, and $|\tilde B_{2m}(x)| \le |B_{2m}|$ for all $x$.
:::

::: proof
The coefficient $c_0$ of $\tilde B_k$ is $0$ by the third fact. Let $n \neq 0$ and $k \ge 2$. Integrate by parts. The boundary terms cancel by the second fact, so $\int_0^1 B_k(x) e(-nx) \, dx = \frac{k}{2\pi i n} \int_0^1 B_{k - 1}(x) e(-nx) \, dx$. For $k = 1$ the boundary terms give $\int_0^1 (x - \frac12) e(-nx) \, dx = -\frac{1}{2\pi i n}$. By induction the coefficient of $\tilde B_k$ is $-\frac{k!}{(2\pi i n)^k}$. For $k \ge 2$ the sum of these numbers converges absolutely, and @lem:anzf-fourier-sum gives the first formula. For $k = 2m$ the terms for $n$ and $-n$ add to a cosine, and $(2\pi i)^{2m} = (-1)^m (2\pi)^{2m}$. The sum in @eq:anzf-bernoulli-cos is largest in absolute value at $x = 0$, where all cosines are $1$.
:::

## The formula

::: theorem thm:anzf-euler-maclaurin (Euler-Maclaurin formula)
Let $M < N$ be integers, let $m \ge 1$, and let $f$ be of class $C^m$ on $[M, N]$. Then
$$ \sum_{n = M + 1}^{N} f(n) = \int_M^N f(x) \, dx + \sum_{k = 1}^{m} \frac{(-1)^k B_k}{k!} \big( f^{(k - 1)}(N) - f^{(k - 1)}(M) \big) + \frac{(-1)^{m + 1}}{m!} \int_M^N \tilde B_m(x) \, f^{(m)}(x) \, dx . $$ {#eq:anzf-euler-maclaurin}
:::

::: proof
First let $m = 1$. On $[n - 1, n]$ integrate by parts with $\tilde B_1(x) = x - n + \frac12$:
$$ \int_{n - 1}^{n} \tilde B_1(x) \, f'(x) \, dx = \tfrac12 \big( f(n) + f(n - 1) \big) - \int_{n - 1}^n f(x) \, dx . $$
Add this over $n = M + 1, \dots, N$. The sum of the first terms on the right is $\sum_{n = M + 1}^N f(n) - \frac12 (f(N) - f(M))$, and $-B_1 = \frac12$. This is the formula for $m = 1$.

Suppose that the formula holds for $m$ and that $f$ is of class $C^{m + 1}$. On each interval between two integers, $\frac{1}{m + 1} \tilde B_{m + 1}$ has the derivative $\tilde B_m$. It is continuous, and its value at each integer is $\frac{B_{m + 1}}{m + 1}$. So integration by parts gives
$$ \int_M^N \tilde B_m \, f^{(m)} = \frac{B_{m + 1}}{m + 1} \big( f^{(m)}(N) - f^{(m)}(M) \big) - \frac{1}{m + 1} \int_M^N \tilde B_{m + 1} \, f^{(m + 1)} . $$
Multiply by $\frac{(-1)^{m + 1}}{m!}$ and put this into the formula for $m$. The result is the formula for $m + 1$.
:::

The case $m = 1$ is partial summation (@thm:ands-partial-summation) with coefficients $1$. Since $B_3 = B_5 = \cdots = 0$, only $B_1$ and the numbers $B_2, B_4, \dots$ appear. The sum over $k$ does not converge as $m \to \infty$ for most functions, because $|B_{2k}|$ grows like $(2k)!/(2\pi)^{2k}$. The formula is useful because the last integral can be bounded for each $m$. C1 treats this formula for general functions, as a way to correct the trapezoidal rule.

## Zeta as a finite sum

For $f(x) = x^{-s}$ all derivatives are known: $f^{(j)}(x) = (-1)^j s (s + 1) \cdots (s + j - 1) \, x^{-s - j}$. For $k \ge 1$ put
$$ T_k = T_k(s, N) = \frac{B_{2k}}{(2k)!} \, s (s + 1) \cdots (s + 2k - 2) \, N^{1 - s - 2k} . $$ {#eq:anzf-em-term}

::: theorem thm:anzf-zeta-em (Zeta by the Euler-Maclaurin formula)
Let $K \ge 0$ and $N \ge 1$ be integers, and let $\sigma > -2K - 1$, $s \neq 1$. Then
$$ \zeta(s) = \sum_{n = 1}^{N - 1} \frac{1}{n^s} + \frac{N^{1 - s}}{s - 1} + \frac{N^{-s}}{2} + \sum_{k = 1}^{K} T_k(s, N) + R_K , $$ {#eq:anzf-zeta-em}
$$ R_K = \frac{s (s + 1) \cdots (s + 2K + 1)}{(2K + 2)!} \int_N^\infty \big( B_{2K + 2} - \tilde B_{2K + 2}(x) \big) \, x^{-s - 2K - 2} \, dx , $$ {#eq:anzf-em-remainder}
$$ |R_K| \le \frac{|s + 2K + 1|}{\sigma + 2K + 1} \, |T_{K + 1}(s, N)| . $$ {#eq:anzf-em-bound}
The right side of @eq:anzf-zeta-em is meromorphic for $\sigma > -2K - 1$ with its only pole at $1$. So the formula continues $\zeta$ to the whole plane, without the functional equation.
:::

For real $s > -2K - 1$ the fraction in @eq:anzf-em-bound is $1$: the error is at most the first term that we leave out. In @eq:anzf-by-hand this is $T_2 = -\frac{1}{720} \cdot 2 \cdot 3 \cdot 4 \cdot 2^{-5} = -0.00104$, against the true error $0.0009$.

::: proof
The plan: prove the formula for $\sigma > 1$ from the last theorem, extend it by the identity theorem, and then bound the integral with @eq:anzf-bernoulli-cos.

*Step 1: $\sigma > 1$.* Use @eq:anzf-euler-maclaurin for $f(x) = x^{-s}$ on $[N, M]$ with $m = 2K + 2$, and let $M \to \infty$. All values at $M$ tend to $0$. The derivative of order $2K + 2$ is at most a constant times $x^{-\sigma - 2K - 2}$, so the last integral converges. Add $N^{-s}$ to both sides. The value of the integral of $f$ is $\frac{N^{1 - s}}{s - 1}$, and the term with $k = 1$ and the new term $N^{-s}$ add to $\frac12 N^{-s}$. The other odd $k$ give $0$. For $k = 2j$ the term is $-\frac{B_{2j}}{(2j)!} f^{(2j - 1)}(N) = T_j$. So @eq:anzf-zeta-em holds with
$$ R_K = T_{K + 1} - \frac{s (s + 1) \cdots (s + 2K + 1)}{(2K + 2)!} \int_N^\infty \tilde B_{2K + 2}(x) \, x^{-s - 2K - 2} \, dx . $$
Since $\int_N^\infty x^{-s - 2K - 2} \, dx = \frac{N^{-s - 2K - 1}}{s + 2K + 1}$, the term $T_{K + 1}$ goes under the integral and gives @eq:anzf-em-remainder.

*Step 2: continuation.* The integral in @eq:anzf-em-remainder over $[N, M]$ is holomorphic in $s$ by @prop:cif-integral-holomorphic. As $M \to \infty$ the integrals converge uniformly on each half-plane $\sigma \ge -2K - 1 + \delta$, since the integrand is at most $2|B_{2K + 2}| \, x^{-1 - \delta}$ there. By @thm:cif-weierstrass, $R_K$ is holomorphic for $\sigma > -2K - 1$. So the right side of @eq:anzf-zeta-em is meromorphic there, and it equals $\zeta(s)$ for $\sigma > 1$. By @thm:cif-identity it equals $\zeta(s)$ in the whole half-plane, and $K$ is arbitrary.

*Step 3: a sign.* Let $g(x) = x^{-\sigma - 2K - 2}$. We claim that $\int_N^\infty \tilde B_{2K + 2}(x) \, g(x) \, dx$ is $0$ or has the sign of $B_{2K + 2}$. The series @eq:anzf-bernoulli-cos converges uniformly and $g$ is integrable, so we may integrate term by term. It is enough that $\int_N^\infty \cos(2\pi n x) \, g(x) \, dx \ge 0$ for $n \ge 1$. Integrate by parts:
$$ \int_N^\infty \cos(2\pi nx) \, g(x) \, dx = \frac{1}{2\pi n} \int_N^\infty \sin(2\pi nx) \, \big( -g'(x) \big) \, dx . $$
Here $-g'$ is positive and decreasing. Over each period, the positive half of the sine comes first, where $-g'$ is larger. So each period gives a number $\ge 0$.

*Step 4: the bound.* By @lem:anzf-bernoulli-fourier the difference $B_{2K + 2} - \tilde B_{2K + 2}(x)$ always has the sign of $B_{2K + 2}$ or is $0$. So with Step 3
$$ \int_N^\infty \big| B_{2K + 2} - \tilde B_{2K + 2}(x) \big| \, g(x) \, dx \le |B_{2K + 2}| \int_N^\infty g(x) \, dx = |B_{2K + 2}| \, \frac{N^{-\sigma - 2K - 1}}{\sigma + 2K + 1} . $$
Multiply by $\frac{|s (s + 1) \cdots (s + 2K + 1)|}{(2K + 2)!}$ and compare with $|T_{K + 1}|$, which has one factor $|s + 2K + 1|$ less.
:::

::: example ex:anzf-zero-value (Values without error)
Let $K = 0$ and $N = 1$. Then $T_1 = \frac{s}{12}$ and
$$ \zeta(s) = \frac{1}{s - 1} + \frac12 + \frac{s (s + 1)}{2} \int_1^\infty \big( \{x\} - \{x\}^2 \big) \, x^{-s - 2} \, dx \qquad (\sigma > -1) , $$ {#eq:anzf-zeta-first}
because $B_2 - B_2(x) = x - x^2$. At $s = 0$ the last term is $0$, and $\zeta(0) = -1 + \frac12 = -\frac12$. The same happens at $s = -1$ with $K = 1$: the factor $s + 1$ makes $R_1 = 0$, and $\zeta(-1) = -\frac12 + \frac12 + \frac{1}{12} \cdot (-1) = -\frac{1}{12}$.
:::

::: example ex:anzf-zeta-hundred (Zeta at height 100)
The following table has the true error of the finite sum at $s = \frac12 + 100i$ and the bound @eq:anzf-em-bound.

| $N$ | $K = 1$: error | bound | $K = 5$: error | bound | $K = 10$: error | bound |
|---|---|---|---|---|---|---|
| $20$ | $0.0944$ | $1.11$ | $0.0135$ | $0.0516$ | $0.00133$ | $0.00325$ |
| $40$ | $0.00404$ | $0.0981$ | $2.4 \cdot 10^{-6}$ | $1.8 \cdot 10^{-5}$ | $2.7 \cdot 10^{-10}$ | $1.1 \cdot 10^{-9}$ |
| $60$ | $0.00089$ | $0.0237$ | $2.1 \cdot 10^{-8}$ | $1.7 \cdot 10^{-7}$ | $7 \cdot 10^{-14}$ | $1.8 \cdot 10^{-13}$ |

With $N = 40$ and $K = 10$ we get $\zeta(\frac12 + 100i) = 2.6926199 - 0.0203860i$, and $|\zeta(\frac12 + 100i)| = 2.692697$ to six places. The bound proves these digits. The true errors in the table come from a second computation with $N = 62$ and $K = 20$, whose bound is below $10^{-18}$.
:::

@fig:anzf-em-error shows the errors for all $N$ up to $100$. For small $N$ a larger $K$ makes the result worse. The factor from $T_k$ to $T_{k + 1}$ is about $\big( \frac{|s| + 2k}{2\pi N} \big)^2$, so the terms fall only when $2\pi N$ is larger than $|s| + 2K$. Section 2.9 uses this to choose $N$ and $K$.

::: figure fig:anzf-em-error {fig=t3-anzf-em-error width=0.85}
The error of the finite sum for $\zeta(\frac12 + 100i)$ against $N$, for $K = 1$ (solid), $K = 5$ (dashed) and $K = 10$ (dotted), on a logarithmic scale. The three curves fall only to the right of $N = 100/2\pi = 15.9$, the thin vertical line.
:::

The same formula gives a first bound for the growth of $\zeta$.

::: corollary cor:anzf-polynomial-growth (Polynomial growth)
For every real $a$ there are constants $A$ and $C$ that depend only on $a$ with $|\zeta(s)| \le C |t|^A$ for $\sigma \ge a$ and $|t| \ge 1$.
:::

::: proof
Choose $K \ge 0$ with $a > -2K - 1$, and put $N = 1$ in @eq:anzf-zeta-em. For $\sigma \ge a$ and $\sigma \le 2$ the terms are polynomials in $s$, a term $\frac{1}{s - 1}$ of size at most $1$, and $R_K$. By @eq:anzf-em-bound the last one is at most a constant times $|s + 2K + 1|^{2K + 2}$. All this is $O(|t|^{2K + 2})$. For $\sigma \ge 2$ we have $|\zeta(s)| \le \zeta(2)$.
:::

## A sum of length |t|

The next lemma drops all corrections. The price is a sum with about $|t|$ terms, and the profit is a formula with a short error that is uniform in $s$. Here it is in numbers at $s = \frac12 + 100i$, where $A(x)$ is the sum of $n^{-s}$ for $n \le x$ plus $\frac{x^{1 - s}}{s - 1}$.

| $x$ | $50$ | $100$ | $400$ | $1600$ |
|---|---|---|---|---|
| $\lvert \zeta(s) - A(x) \rvert$ | $0.0749$ | $0.0507$ | $0.0250$ | $0.0125$ |
| the same times $\sqrt x$ | $0.530$ | $0.507$ | $0.500$ | $0.500$ |

Without the term $\frac{x^{1 - s}}{s - 1}$ the error at $x = 1600$ would be $0.40$, since this term has the size $40/100$.

::: lemma lem:anzf-approximation (Zeta by a sum of length |t|)
Let $\sigma_1 > 0$. For $0 < \sigma \le \sigma_1$, $s \neq 1$, $x \ge 1$ and $|t| \le 2x$,
$$ \zeta(s) = \sum_{n \le x} \frac{1}{n^s} + \frac{x^{1 - s}}{s - 1} + O(x^{-\sigma}) , $$ {#eq:anzf-approximation}
with a constant that depends only on $\sigma_1$.
:::

::: proof
*A first case.* Let $x = N$ be an integer, and suppose only that $|t| \le 4N$. By @eq:anzf-zeta-em with $K = 0$ the error is $-\frac12 N^{-s} + R_0$, and by Step 1 of the last proof
$$ R_0 = \frac{s}{12} \, N^{-s - 1} - \frac{s (s + 1)}{2} \int_N^\infty \tilde B_2(u) \, u^{-s - 2} \, du . $$
Since $|s| \le \sigma_1 + 4N$, the first term is $O(N^{-\sigma})$. In the second term, @eq:anzf-bernoulli-cos gives $\tilde B_2(u) = \sum_{n \ge 1} \frac{\cos 2\pi nu}{\pi^2 n^2}$. The series converges uniformly, so we need a bound for
$$ I = \int_N^\infty u^{-\sigma - 2} \, e^{i\phi(u)} \, du , \qquad \phi(u) = \pm 2\pi n u - t \log u . $$
The derivative of the phase is $\phi'(u) = \pm 2\pi n - \frac tu$. It does not vanish, because $2\pi n > 4 \ge \frac{|t|}{u}$. Put $h(u) = \frac{u^{-\sigma - 2}}{\phi'(u)} = \frac{u^{-\sigma - 1}}{\pm 2\pi nu - t}$. The absolute value of the denominator increases with $u$, so $|h|$ decreases to $0$ and $h$ keeps its sign. Integrate $h \cdot \phi' e^{i\phi}$ by parts:
$$ |I| = \Big| \int_N^\infty h(u) \, \phi'(u) \, e^{i\phi(u)} \, du \Big| \le |h(N)| + \int_N^\infty |h'(u)| \, du = 2 |h(N)| \le \frac{2 N^{-\sigma - 1}}{2\pi nN - 4N} \le \frac{N^{-\sigma - 2}}{n} , $$
since $2\pi n - 4 \ge 2n$. The sum over $n$ and both signs, with the weights $\frac{1}{2\pi^2 n^2}$, is $O(N^{-\sigma - 2})$. The factor $\frac{|s (s + 1)|}{2}$ is $O(N^2)$. So $R_0 = O(N^{-\sigma})$.

*The general case.* Let $N = \lfloor x \rfloor \ge \frac x2$. Then $|t| \le 2x \le 4N$, and the first case applies at $N$. The sums over $n \le x$ and $n \le N$ are the same, and
$$ \Big| \frac{N^{1 - s}}{s - 1} - \frac{x^{1 - s}}{s - 1} \Big| = \Big| \int_N^x u^{-s} \, du \Big| \le N^{-\sigma} \le 2^{\sigma_1} x^{-\sigma} . $$
:::

::: check chk:anzf-euler-maclaurin
1. Find $\zeta(3)$ from @eq:anzf-zeta-em with $N = 2$ and $K = 1$, and the bound for the error.
2. Let $s \to 1$ in @eq:anzf-zeta-first. Which formula for Euler's constant do you get, if $\zeta(s) - \frac{1}{s - 1} \to \gamma$?
3. Let $f$ be a polynomial of degree $3$. Which $m$ makes the last integral in @eq:anzf-euler-maclaurin equal to $0$?
:::
