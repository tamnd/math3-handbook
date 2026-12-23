---
title: Weyl's method
---

The phase $n^2\alpha$ changes from $n$ to $n + 1$ by $(2n + 1)\alpha$, and this runs through all values modulo 1. Weyl's idea is to look at $|S|^2$ instead of $S$. In the square we find products of two terms, and their phase is a difference.

## The square of a sum

Let $S = \sum_{n \le N} e(n^2\alpha)$. In $|S|^2 = S \bar S$ write $n + h$ for the variable of $S$ and $n$ for that of $\bar S$. The phase of a product is $(n + h)^2 \alpha - n^2 \alpha = 2hn\alpha + h^2\alpha$. For a fixed $h$ this is linear in $n$, and the sum over $n$ is geometric. @fig:anex-differencing shows the pairs.

::: figure fig:anex-differencing {fig=t3-anex-differencing width=0.6}
The pairs $(n, n + h)$ in a square with $N = 9$. Each diagonal has one value of $h$, and on it the phase is linear in $n$. The dots of the diagonal $h = 3$ are black.
:::

This step is **Weyl differencing**: the square of the sum is a sum over $h$ of sums whose phase $f(n + h) - f(n)$ is simpler than $f(n)$. If $f$ is a polynomial of degree $k$, then the difference has degree $k - 1$. After $k - 1$ steps the phase is linear.

::: lemma lem:anex-differencing (Repeated differencing)
Let $k \ge 1$, $K = 2^{k - 1}$ and $N \ge 1$. Let $f$ be a real polynomial of degree at most $k$, let $\alpha$ be its coefficient at $x^k$, and let $I$ be an interval with at most $N$ integers. For all integers $h_1, \dots, h_{k - 1}$ with $|h_i| < N$ there are intervals $I(h)$, possibly empty, each a part of $I$, such that
$$ \Big|\sum_{n \in I} e(f(n)) \Big|^K \le (2N)^{K - k} \sum_{|h_1| < N} \dots \sum_{|h_{k - 1}| < N} \Big|\sum_{n \in I(h)} e(k! \, h_1 \cdots h_{k - 1} \, n\alpha) \Big| . $$ {#eq:anex-differencing}
:::

::: proof
We use induction on $k$. For $k = 1$ the polynomial is $\alpha x + \beta$, and $e(\beta)$ has absolute value 1. Both sides are $|\sum_{n \in I} e(n\alpha) |$.

Let $k \ge 2$. For $|h| < N$ let $I_h$ be the interval of the $n \in I$ with $n + h \in I$, and let $S_h = \sum_{n \in I_h} e(f(n + h) - f(n))$. Then $|S|^2 = \sum_{|h| < N} S_h$. There are at most $2N$ values of $h$. The inequality between the mean and the mean of powers, with the exponent $\frac K2 \ge 1$, gives
$$ |S|^K \le \Big( \sum_{|h| < N} |S_h| \Big)^{K/2} \le (2N)^{K/2 - 1} \sum_{|h| < N} |S_h|^{K/2} . $$
The polynomial $f(x + h) - f(x)$ has degree at most $k - 1$, and its coefficient at $x^{k - 1}$ is $kh\alpha$. This is also true for $h = 0$, where the polynomial is 0. Apply the lemma for $k - 1$ to each $S_h$. The phase becomes $(k - 1)! \, h_2 \cdots h_{k - 1} \cdot kh \, n\alpha$, up to a constant. The power of $2N$ is $\frac K2 - 1 + \frac K2 - (k - 1) = K - k$.
:::

## Weyl's inequality

::: theorem thm:anex-weyl (Weyl)
Let $k \ge 2$ and $N \ge 1$ be integers. Let $f(x) = \alpha x^k + \alpha_1 x^{k - 1} + \dots + \alpha_k$ with real coefficients, and let $|\alpha - \frac aq| \le \frac{1}{q^2}$ with integers $a$ and $q \ge 1$ and $\gcd(a, q) = 1$. Then for each $\varepsilon > 0$
$$ \sum_{n \le N} e(f(n)) = O_{k, \varepsilon}\Big( N^{1 + \varepsilon} \Big( \frac1q + \frac1N + \frac{q}{N^k} \Big)^{2^{1 - k}} \Big) . $$ {#eq:anex-weyl}
The constant does not depend on the coefficients or on $q$.
:::

::: proof
Let $K = 2^{k - 1}$. If $q > N^k$, the bracket is larger than 1, and the trivial bound is enough. So let $q \le N^k$.

*Step 1: linear sums.* By @lem:anex-differencing and @lem:anex-geometric $|S|^K$ is at most $(2N)^{K - k}$ times the sum of $\min(N, \frac12 \lVert k! \, h_1 \cdots h_{k - 1} \alpha \rVert^{-1})$ over the $h_i$.

*Step 2: one variable.* If the product of the $h_i$ is 0, then one of them is 0. There are at most $(k - 1) (2N)^{k - 2}$ such choices, and each gives $N$. In the other terms put $m = k! \, |h_1 \cdots h_{k - 1}|$, so $1 \le m \le k! \, N^{k - 1}$. A given $m$ comes from at most $2^{k - 1} \tau(m)^{k - 1}$ choices, since each $|h_i|$ divides $m$. This is $O_{k, \varepsilon}(N^\varepsilon)$ by the *divisor bound* $\tau(m) = O_\varepsilon(m^\varepsilon)$ for each $\varepsilon > 0$. (Proof: $\tau(m) m^{-\varepsilon}$ is the product of the numbers $\frac{j + 1}{p^{j\varepsilon}}$ over the prime powers $p^j$ in $m$. If $p^\varepsilon \ge 2$, such a number is at most $\frac{j + 1}{2^j} \le 1$. For each of the finitely many other primes it is bounded.) Hence
$$ |S|^K = O_{k, \varepsilon}\Big( N^{K - k + \varepsilon} \Big( N^{k - 1} + \sum_{m \le k! N^{k - 1}} \min\Big( N, \frac{1}{2 \lVert m\alpha \rVert} \Big) \Big) \Big) . $$

*Step 3: the sum of the minima.* By @lem:anex-sum-minima (a) the sum over $m$ is at most
$$ \Big( \frac{k! \, N^{k - 1}}{q} + 1 \Big) (3N + q \log 8q) = O_{k, \varepsilon}\Big( N^\varepsilon \Big( \frac{N^k}{q} + N^{k - 1} + N + q \Big) \Big) , $$
because $\log 8q = O_{k, \varepsilon}(N^\varepsilon)$ for $q \le N^k$ and $N \ge 2$. (For $N = 1$ the theorem says nothing.) Since $k \ge 2$, the term $N$ is at most $N^{k - 1}$. Together
$$ |S|^K = O_{k, \varepsilon}\Big( N^{K + 2\varepsilon} \Big( \frac1q + \frac1N + \frac{q}{N^k} \Big) \Big) . $$
Take the root of order $K$. The exponent of $N$ becomes $1 + \frac{2\varepsilon}{K} \le 1 + \varepsilon$.
:::

This is **Weyl's inequality for exponential sums**. Only the first coefficient has a condition, since differencing removes the others.

If $q$ lies between $N$ and $N^{k - 1}$, the bracket is at most $\frac3N$, and the sum is $O(N^{1 - 2^{1 - k} + \varepsilon})$. For $k = 2$ this is $N^{1/2 + \varepsilon}$, the usual size.

::: example ex:anex-golden-squares (The second walk)
The convergents of $\alpha = \frac{\sqrt 5 - 1}{2}$ are $\frac{F_{j - 1}}{F_j}$ with the Fibonacci numbers $F_j$. For each $N \ge 1$ there is a Fibonacci number $q$ with $N \le q < 2N$. With this $q$ and $k = 2$ the bracket in @eq:anex-weyl is less than $\frac4N$. So $\sum_{n \le N} e(n^2\alpha) = O_\varepsilon(N^{1/2 + \varepsilon})$ for every $N$.
:::

::: pitfall pit:anex-weyl-small
For small $q$ the bound is weak, and the sum is really large. For $\alpha = \frac13$ we found $|S| \approx 0.577 N$. An irrational $\alpha$ that is extremely close to fractions with small denominators has sums nearly as large as this for some $N$.
:::

@fig:anex-weyl shows $|S|$ for $k = 2$ and $N = 60$ as a function of $\alpha$. The peaks stand at the fractions with small denominators. At $\frac aq$ the sum has about $\frac Nq$ equal blocks of length $q$. For an odd prime $q$ a block is a quadratic Gauss sum with the size $\sqrt q$, so the height is about $\frac{N}{\sqrt q}$.

::: figure fig:anex-weyl {fig=t3-anex-weyl width=0.9}
The size of $\sum_{n \le 60} e(n^2\alpha)$ for $0 \le \alpha \le 1$. The dashed line is $\sqrt{60} = 7.75$. The highest peaks are at $0$, $\frac14$, $\frac13$, $\frac23$, $\frac34$ and $1$. At $\frac12$ the terms are $(-1)^n$, and the sum is 0.
:::

## Longer sums of powers

For large $k$ Vinogradov's method is better. It uses the number $J_{s, k}(N)$ of solutions of the $k$ equations $x_1^i + \dots + x_s^i = x_{s + 1}^i + \dots + x_{2s}^i$ with $1 \le i \le k$ and all $x_j \le N$. As in @prop:anex-mean-square, this is the mean of $|\sum_{n \le N} e(\alpha_1 n + \dots + \alpha_k n^k)|^{2s}$ over all coefficients. Bourgain, Demeter and Guth proved [@bourgaindemeterguth2016] for $s \ge 1$ and $k \ge 2$ that $J_{s, k}(N) = O_{s, k, \varepsilon}(N^{s + \varepsilon} + N^{2s - k(k + 1)/2 + \varepsilon})$.
We state this without proof. In results such as @thm:anex-weyl it replaces $2^{1 - k}$ by about $\frac{1}{k(k - 1)}$, which is better for $k \ge 6$.

::: check chk:anex-weyl
1. What does @thm:anex-weyl give for $k = 2$, $\alpha = \sqrt 2$ and $N = 985$, if we take $q = 985$ and ignore $\varepsilon$ and the constant?
2. For which $q$ is the bound of @thm:anex-weyl trivial?
:::
