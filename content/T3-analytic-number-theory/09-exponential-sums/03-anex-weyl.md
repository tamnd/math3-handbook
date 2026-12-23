---
title: Weyl's method
---

The phase $n^2\alpha$ does not change slowly. From $n$ to $n + 1$ it changes by $(2n + 1)\alpha$, and this runs through all values modulo 1. Weyl's idea is to look at $|S|^2$ instead of $S$. In the square we find products of two terms, and their phase is a difference.

## The square of a sum

For $S = \sum_{n = 1}^N e(n^2\alpha)$ write the second factor of $S \bar S$ with the variable $n$ and the first with $n + h$. Then
$$ |S|^2 = \sum_{|h| < N} \ \sum_{\substack{1 \le n \le N \\ 1 \le n + h \le N}} e\big( (n + h)^2 \alpha - n^2 \alpha \big) , \qquad (n + h)^2 \alpha - n^2 \alpha = 2hn\alpha + h^2\alpha . $$
For a fixed $h$ the inner sum is geometric. @fig:anex-differencing shows the pairs. The diagonals of the square are the values of $h$.

::: figure fig:anex-differencing {fig=t3-anex-differencing width=0.6}
The pairs $(n, n + h)$ in a square with $N = 9$. Each diagonal has one value of $h$, and on it the phase is linear in $n$. The dots of the diagonal $h = 3$ are black. The main diagonal $h = 0$ gives the $N$ terms with the value 1.
:::

This step is **Weyl differencing**: the square of the sum is a sum over $h$ of sums whose phase $f(n + h) - f(n)$ is simpler than $f(n)$. If $f$ is a polynomial of degree $k$, then the difference has degree $k - 1$. After $k - 1$ steps the phase is linear.

::: lemma lem:anex-differencing (Repeated differencing)
Let $k \ge 1$, $K = 2^{k - 1}$ and $N \ge 1$. Let $f$ be a real polynomial of degree at most $k$, let $\alpha$ be its coefficient at $x^k$, and let $I$ be an interval with at most $N$ integers. For all integers $h_1, \dots, h_{k - 1}$ with $|h_i| < N$ there are intervals $I(h)$, possibly empty, each a part of $I$, such that
$$ \Big| \sum_{n \in I} e(f(n)) \Big|^K \le (2N)^{K - k} \sum_{|h_1| < N} \dots \sum_{|h_{k - 1}| < N} \Big| \sum_{n \in I(h)} e(k! \, h_1 \cdots h_{k - 1} \, n\alpha) \Big| . $$ {#eq:anex-differencing}
:::

::: proof
We use induction on $k$. For $k = 1$ the polynomial is $\alpha x + \beta$, and $e(\beta)$ has absolute value 1. Both sides are $\big| \sum_{n \in I} e(n\alpha) \big|$.

Let $k \ge 2$. For $|h| < N$ let $I_h$ be the interval of the $n \in I$ with $n + h \in I$, and let $S_h = \sum_{n \in I_h} e(f(n + h) - f(n))$. As above, $|S|^2 = \sum_{|h| < N} S_h$. There are at most $2N$ values of $h$. The inequality between the mean and the mean of powers, with the exponent $\frac K2 \ge 1$, gives
$$ |S|^K \le \Big( \sum_{|h| < N} |S_h| \Big)^{K/2} \le (2N)^{K/2 - 1} \sum_{|h| < N} |S_h|^{K/2} . $$
The polynomial $f(x + h) - f(x)$ has degree at most $k - 1$, and its coefficient at $x^{k - 1}$ is $kh\alpha$. This is also true for $h = 0$, where the polynomial is 0. Apply the lemma for $k - 1$ to each $S_h$. The phase becomes $(k - 1)! \, h_2 \cdots h_{k - 1} \cdot kh \, n\alpha$, up to a constant. The power of $2N$ is $\frac K2 - 1 + \frac K2 - (k - 1) = K - k$.
:::

## How many ways to write a product

The products $k! \, h_1 \cdots h_{k - 1}$ repeat. To count how often, we need a bound for the number of divisors.

::: lemma lem:anex-divisor-bound (Divisor bound)
For each $\varepsilon > 0$ there is a constant $C_\varepsilon$ with $\tau(n) \le C_\varepsilon n^\varepsilon$ for all $n \ge 1$.
:::

::: proof
For $n = \prod p^a$ we have $\frac{\tau(n)}{n^\varepsilon} = \prod \frac{a + 1}{p^{a\varepsilon}}$. If $p^\varepsilon \ge 2$, then $p^{a\varepsilon} \ge 2^a \ge a + 1$, and the factor is at most 1. There are only finitely many primes with $p^\varepsilon < 2$. For each of them $\frac{a + 1}{p^{a\varepsilon}}$ tends to 0 for $a \to \infty$, so it is bounded. The product of these bounds is $C_\varepsilon$.
:::

## Weyl's inequality

::: theorem thm:anex-weyl (Weyl)
Let $k \ge 2$ and $N \ge 1$ be integers. Let $f(x) = \alpha x^k + \alpha_1 x^{k - 1} + \dots + \alpha_k$ with real coefficients, and let $|\alpha - \frac aq| \le \frac{1}{q^2}$ with integers $a$ and $q \ge 1$ and $\gcd(a, q) = 1$. Then for each $\varepsilon > 0$
$$ \sum_{n \le N} e(f(n)) = O_{k, \varepsilon}\Big( N^{1 + \varepsilon} \Big( \frac1q + \frac1N + \frac{q}{N^k} \Big)^{2^{1 - k}} \Big) . $$ {#eq:anex-weyl}
The constant does not depend on the coefficients or on $q$.
:::

::: proof
Let $K = 2^{k - 1}$. If $q > N^k$, the bracket is larger than 1, and the trivial bound is enough. So let $q \le N^k$.

*Step 1: linear sums.* By @lem:anex-differencing and @lem:anex-geometric
$$ |S|^K \le (2N)^{K - k} \sum_{h_1, \dots, h_{k - 1}} \min\Big( N, \frac{1}{2 \lVert k! \, h_1 \cdots h_{k - 1} \alpha \rVert} \Big) . $$

*Step 2: one variable.* If the product of the $h_i$ is 0, then one of them is 0. There are at most $(k - 1) (2N)^{k - 2}$ such choices, and each gives $N$. In the other terms put $m = k! \, |h_1 \cdots h_{k - 1}|$, so $1 \le m \le k! \, N^{k - 1}$. A given $m$ comes from at most $2^{k - 1} \tau(m)^{k - 1}$ choices, since each $|h_i|$ divides $m$. By @lem:anex-divisor-bound this is $O_{k, \varepsilon}(N^\varepsilon)$. Hence
$$ |S|^K = O_{k, \varepsilon}\Big( N^{K - k + \varepsilon} \Big( N^{k - 1} + \sum_{m \le k! N^{k - 1}} \min\Big( N, \frac{1}{2 \lVert m\alpha \rVert} \Big) \Big) \Big) . $$

*Step 3: the sum of the minima.* By @lem:anex-sum-minima (a) the sum over $m$ is at most
$$ \Big( \frac{k! \, N^{k - 1}}{q} + 1 \Big) (3N + q \log 8q) = O_{k, \varepsilon}\Big( N^\varepsilon \Big( \frac{N^k}{q} + N^{k - 1} + N + q \Big) \Big) , $$
because $\log 8q = O_{k, \varepsilon}(N^\varepsilon)$ for $q \le N^k$ and $N \ge 2$. (For $N = 1$ the theorem says nothing.) Since $k \ge 2$, the term $N$ is at most $N^{k - 1}$. Together
$$ |S|^K = O_{k, \varepsilon}\Big( N^{K + 2\varepsilon} \Big( \frac1q + \frac1N + \frac{q}{N^k} \Big) \Big) . $$
Take the root of order $K$. The exponent of $N$ becomes $1 + \frac{2\varepsilon}{K} \le 1 + \varepsilon$.
:::

This is **Weyl's inequality for exponential sums**. Only the first coefficient has a condition. The other coefficients are free, since differencing removes them.

The bound is good if $q$ lies between $N$ and $N^{k - 1}$. Then the bracket is at most $\frac3N$, and the sum is $O(N^{1 - 2^{1 - k} + \varepsilon})$. For $k = 2$ this is $N^{1/2 + \varepsilon}$, which is the usual size. For $k = 3$ it is $N^{3/4 + \varepsilon}$.

::: example ex:anex-golden-squares (The second walk)
The convergents of $\alpha = \frac{\sqrt 5 - 1}{2}$ are $\frac{F_{j - 1}}{F_j}$ with the Fibonacci numbers $F_j$. For each $N \ge 1$ there is a Fibonacci number $q$ with $N \le q < 2N$. With this $q$ and $k = 2$ the bracket in @eq:anex-weyl is less than $\frac4N$. So $\sum_{n \le N} e(n^2\alpha) = O_\varepsilon(N^{1/2 + \varepsilon})$ for every $N$. The table in @sec:anex-opening agrees with this.
:::

::: pitfall pit:anex-weyl-small
For small $q$ the bound is weak, and the sum is really large. For $\alpha = \frac13$ we found $|S| \approx 0.577 N$. If $\alpha$ is irrational, the sum is $o(N)$, but the speed depends on $\alpha$. A number $\alpha$ that is extremely close to fractions with small denominators has sums that are nearly as large as $N$ for some $N$.
:::

@fig:anex-weyl shows $|S|$ for $k = 2$ and $N = 60$ as a function of $\alpha$. The peaks stand at the fractions with small denominators. At $\frac aq$ the sum has about $\frac Nq$ equal blocks of length $q$. For an odd prime $q$ a block is a quadratic Gauss sum with the size $\sqrt q$, so the height is about $\frac{N}{\sqrt q}$.

::: figure fig:anex-weyl {fig=t3-anex-weyl width=0.9}
The size of $\sum_{n \le 60} e(n^2\alpha)$ for $0 \le \alpha \le 1$. The dashed line is $\sqrt{60} = 7.75$. The highest peaks are at $0$ and $1$, at $\frac14$ and $\frac34$, and at $\frac13$ and $\frac23$. At $\frac12$ the terms are $(-1)^n$, and the sum is 0.
:::

## Longer sums of powers

The exponent $2^{1 - k}$ gets bad for large $k$. Vinogradov found another method, which looks at a mean over all coefficients at the same time. Let $J_{s, k}(N)$ be the number of solutions of the $k$ equations
$$ x_1^i + \dots + x_s^i = x_{s + 1}^i + \dots + x_{2s}^i \qquad (1 \le i \le k) , \quad 1 \le x_1, \dots, x_{2s} \le N . $$
As in @prop:anex-mean-square, it is the mean of $\big| \sum_{n \le N} e(\alpha_1 n + \dots + \alpha_k n^k) \big|^{2s}$ over the coefficients. Bourgain, Demeter and Guth proved [@bourgaindemeterguth2016] for $s \ge 1$ and $k \ge 2$
$$ J_{s, k}(N) = O_{s, k, \varepsilon}\big( N^{s + \varepsilon} + N^{2s - k(k + 1)/2 + \varepsilon} \big) . $$ {#eq:anex-bdg}
We state this without proof. It is the best possible exponent, and it gives $2^{1 - k}$ replaced by about $\frac{1}{k(k - 1)}$ in results such as @thm:anex-weyl. For $k \ge 6$ this is better than Weyl's exponent.

::: check chk:anex-weyl
1. What does @thm:anex-weyl give for $k = 2$, $\alpha = \sqrt 2$ and $N = 985$, if we take $q = 985$ and ignore $\varepsilon$ and the constant?
2. Why does @lem:anex-differencing allow polynomials of degree less than $k$?
3. For which $q$ is the bound of @thm:anex-weyl trivial?
:::
