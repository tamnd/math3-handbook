---
title: Van der Corput's method
---

Let now $f$ be a smooth function whose derivative moves over many integers. If $f''$ is small, we cut the interval at the places where $f'$ is near an integer. If $f''$ is not small, we first replace $f$ by a difference $f(x + h) - f(x)$, whose derivatives are smaller.

## The second derivative

::: theorem thm:anex-second-derivative (Second derivative test)
Let $a \le b$ and $N \ge b - a + 1$ be integers, $\lambda > 0$ and $R \ge 1$. Let $f$ be twice differentiable on $[a, b]$, with $\lambda \le f''(x) \le R\lambda$ for all $x$ in $[a, b]$, or $\lambda \le -f''(x) \le R\lambda$ for all $x$. Then
$$ \Big|\sum_{n = a}^b e(f(n)) \Big| \le 3 R N \sqrt\lambda + \frac{6}{\sqrt\lambda} . $$ {#eq:anex-second-derivative}
:::

::: proof
If $\lambda \ge \frac14$, the first term is at least $\frac32 N$, and the trivial bound is enough. Let $\lambda < \frac14$. Going from $f$ to $-f$ changes the sum into its complex conjugate, so let $f'' \ge \lambda$. Then $f'$ is strictly increasing. By the mean value theorem the length $L$ of the interval of its values is at most $R \lambda N$.

Put $\delta = \sqrt{\lambda / \pi}$, so $\delta < \frac12$. For an integer $k$ the points with $|f'(x) - k| < \delta$ form an interval, if there are any. Its length is at most $\frac{2\delta}{\lambda}$, since $f'' \ge \lambda$. So it has at most $\frac{2\delta}{\lambda} + 1$ integers, and we use the trivial bound there. At most $L + 1 + 2\delta \le L + 2$ integers $k$ occur.

The other points lie in at most $L + 2$ intervals, in which $k + \delta \le f'(x) \le k + 1 - \delta$ for some $k$. On each of them @thm:anex-kusmin-landau gives at most $\frac{2}{\pi\delta}$. With our $\delta$ both $\frac{2\delta}{\lambda}$ and $\frac{2}{\pi\delta}$ are equal to $\frac{2}{\sqrt{\pi\lambda}}$. Since $1 < \frac{1}{2\sqrt\lambda}$, the sum is at most
$$ (R \lambda N + 2) \Big( \frac{4}{\sqrt{\pi\lambda}} + 1 \Big) \le (R\lambda N + 2) \, \frac{2.8}{\sqrt\lambda} \le 3 R N \sqrt\lambda + \frac{6}{\sqrt\lambda} . $$
:::

The first term counts the integers $k$ that $f'$ meets, about $\lambda N$ of them. Each gives about $\frac{1}{\sqrt\lambda}$ terms with nearly the same direction.

## Van der Corput's inequality

In the square $|S|^2 = \sum_n \sum_m z_n \bar z_m$ of a sum all differences $h = n - m$ up to $N$ occur. Van der Corput's inequality uses only the small differences $|h| < H$, and we may choose $H$.

::: lemma lem:anex-van-der-corput (Van der Corput's inequality)
Let $1 \le H \le N$ be integers. Let $z_n$ be a complex number for each integer $n$, with $z_n = 0$ outside a set of $N$ consecutive integers. Then
$$ \Big|\sum_n z_n \Big|^2 \le \frac{N + H - 1}{H} \sum_{|h| < H} \Big( 1 - \frac{|h|}{H} \Big) \sum_n z_{n + h} \, \overline{z_n} . $$ {#eq:anex-van-der-corput}
:::

::: proof
Each $z_n$ comes $H$ times in the double sum $\sum_m \sum_{0 \le r < H} z_{m + r}$. So this double sum is $H \sum_n z_n$. The inner sum is not 0 for at most $N + H - 1$ values of $m$. By the Cauchy-Schwarz inequality
$$ H^2 \Big|\sum_n z_n \Big|^2 \le (N + H - 1) \sum_m \Big|\sum_{0 \le r < H} z_{m + r} \Big|^2 = (N + H - 1) \sum_{0 \le r, s < H} \sum_m z_{m + r} \, \overline{z_{m + s}} . $$
The sum over $m$ depends only on $h = r - s$. It is $\sum_n z_{n + h} \overline{z_n}$. There are $H - |h|$ pairs $(r, s)$ with the difference $h$. Divide by $H^2$.
:::

We call this the **van der Corput inequality**. For $z_n = e(f(n))$ on the integers of $[a, b]$ the term $h = 0$ is at most $N$, and $h$ and $-h$ give conjugate values. Since $N + H - 1 \le 2N$, we get
$$ \Big|\sum_{n = a}^b e(f(n)) \Big|^2 \le \frac{2N^2}{H} + \frac{4N}{H} \sum_{h = 1}^{H - 1} \Big|\sum_{n = a}^{b - h} e(f(n + h) - f(n)) \Big| . $$ {#eq:anex-difference-step}
An empty inner sum is 0. The gain is in the second term. The $j$-th derivative of $f(x + h) - f(x)$ is $h f^{(j + 1)}(\xi)$ with some $\xi$ between $x$ and $x + h$. If $f$ is like a power or a logarithm, this is much smaller than $f^{(j)}$.

## Higher derivatives

::: theorem thm:anex-kth-derivative (Derivative test of order k)
Let $k \ge 2$ be an integer and $K = 2^{k - 1}$. Let $a \le b$ and $N \ge b - a + 1$ be integers, $\lambda > 0$ and $R \ge 1$. Let $f$ be $k$ times differentiable on $[a, b]$, with $\lambda \le f^{(k)}(x) \le R\lambda$ for all $x$ in $[a, b]$, or $\lambda \le -f^{(k)}(x) \le R\lambda$ for all $x$. Then
$$ \Big|\sum_{n = a}^b e(f(n)) \Big| \le 6 R^{2/K} N \lambda^{\frac{1}{2K - 2}} + 8 N^{1 - \frac 2K} \lambda^{- \frac{1}{2K - 2}} . $$ {#eq:anex-kth-derivative}
:::

The constants 6 and 8 do not depend on $k$. The next section needs this. For $k = 3$ the constants are a little better.

::: theorem thm:anex-third-derivative (Third derivative test)
Let $k = 3$ in @thm:anex-kth-derivative, so $\lambda \le f''' \le R\lambda$ or $\lambda \le -f''' \le R\lambda$ on $[a, b]$. Then
$$ \Big|\sum_{n = a}^b e(f(n)) \Big| \le 5 \sqrt R \, N \lambda^{1/6} + 7 \sqrt N \, \lambda^{-1/6} . $$ {#eq:anex-third-derivative}
:::

::: proof
We prove both theorems by induction on $k$. For $k = 2$ we have $K = 2$, and @thm:anex-second-derivative gives the bound with the constants $C_1 = 3$ and $C_2 = 6$ in place of 6 and 8.

Let $k \ge 3$, so $K \ge 4$, and suppose that the bound holds for $k - 1$ with constants $C_1$ and $C_2$. We may take $f^{(k)} \ge \lambda$.

*Step 1: easy cases.* If $\lambda \ge 1$, the first term is at least $N$. Let $\lambda < 1$ and put $H = \lceil \lambda^{-1/(K - 1)} \rceil$. If $H > N$, then $\lambda^{-1/(K - 1)} > N$, and the second term is at least $N^{1 - 2/K} N^{1/2} \ge N$. So let $H \le N$. Note that $\lambda^{-1/(K - 1)} \le H \le 2 \lambda^{-1/(K - 1)}$.

*Step 2: the differences.* For $1 \le h < H$ the function $f(x + h) - f(x)$ on $[a, b - h]$ has a derivative of order $k - 1$ between $h\lambda$ and $R h\lambda$. For $k - 1$ the number $K$ is replaced by $\frac K2$, and $2 \cdot \frac K2 - 2 = K - 2$. So the inner sum in @eq:anex-difference-step is at most
$$ C_1 R^{4/K} N (h\lambda)^{\frac{1}{K - 2}} + C_2 N^{1 - \frac 4K} (h\lambda)^{- \frac{1}{K - 2}} . $$

*Step 3: the sum over $h$.* Let $c = \frac{1}{K - 2} \le \frac12$. Then $\sum_{h < H} h^c \le H^{1 + c}$ and $\sum_{h < H} h^{-c} \le 2 H^{1 - c}$. So @eq:anex-difference-step gives
$$ |S|^2 \le \frac{2N^2}{H} + 4 C_1 R^{4/K} N^2 (H\lambda)^c + 8 C_2 N^{2 - \frac 4K} (H\lambda)^{-c} . $$

*Step 4: the choice of $H$.* By Step 1 the number $H\lambda$ lies between $\lambda^{(K - 2)/(K - 1)}$ and twice this number. So $(H\lambda)^{-c} \le \lambda^{-1/(K - 1)}$ and $(H\lambda)^c \le \sqrt2 \, \lambda^{1/(K - 1)}$. Also $\frac1H \le \lambda^{1/(K - 1)}$. Together
$$ |S|^2 \le (2 + 4 \sqrt2 \, C_1) R^{4/K} N^2 \lambda^{\frac{1}{K - 1}} + 8 C_2 N^{2 - \frac 4K} \lambda^{- \frac{1}{K - 1}} . $$
Take square roots and use $\sqrt{u + v} \le \sqrt u + \sqrt v$. This is the bound for $k$ with the constants $\sqrt{2 + 4 \sqrt2 \, C_1}$ and $\sqrt{8 C_2}$.

*Step 5: the constants.* From $C_1 = 3$ and $C_2 = 6$ we get $\sqrt{18.98} < 5$ and $\sqrt{48} < 7$. This is @thm:anex-third-derivative. If $C_1 \le 6$ and $C_2 \le 8$, then $2 + 4\sqrt2 \cdot 6 < 36$ and $8 \cdot 8 = 64$, so the new constants are again at most 6 and 8. This proves @thm:anex-kth-derivative for all $k$.
:::

::: example ex:anex-zeta-block (A block of a zeta sum)
Let $f(u) = -\frac{t}{2\pi} \log u$ on $[N + 1, 2N]$. Then $|f^{(k)}(u)| = \frac{(k - 1)! \, t}{2\pi u^k}$, so we can take $R = 2^k$. The second test gives $O(t^{1/2} + N t^{-1/2})$, and the third gives $O(N^{1/2} t^{1/6} + N t^{-1/6})$. The third is better for $N < t^{2/3}$. The constants are not good: for $t = 10^6$ and $N = 10^4$ the sum has the size 54.0, and the second test gives 2694.
:::

::: pitfall pit:anex-one-sign
The derivative $f^{(k)}$ must have one sign, and its size may change only by the factor $R$. On a long interval such as $[1, N]$ the derivatives of a logarithm change by a large factor. So first cut the interval into blocks $M < n \le 2M$.
:::

## The second process

The step from $f$ to $f(x + h) - f(x)$ is van der Corput's first process. His second process changes the sum into another sum, which is often shorter. By Poisson's formula (@thm:anzf-poisson) the sum of $e(f(n))$ is about the sum over $\nu$ of the integrals of $e(f(x) - \nu x)$. Let $f'' > 0$. The integral is small unless $f'(x) = \nu$ has a solution $x_\nu$ in $[a, b]$. Near this point the integral is like that of a Gaussian function, and the result is
$$ \sum_{a < n \le b} e(f(n)) = e(\tfrac18) \sum_{f'(a) \le \nu \le f'(b)} \frac{e(f(x_\nu) - \nu x_\nu)}{\sqrt{f''(x_\nu)}} + \text{errors} . $$ {#eq:anex-process-b}
We state this without proof and do not use it. The hypotheses and the errors are in [@titchmarsh1986, Chapter 4]. One can use the two processes in turn (@exr:anex-exponent-pairs).

::: check chk:anex-van-der-corput
1. Let $f(n) = \frac{n^2}{2} \sqrt{10^{-4}}$ and $N = 1000$. What does @thm:anex-second-derivative give?
2. In the proof of @thm:anex-kth-derivative, why do we need the bound for $k - 1$ for all $\lambda > 0$, and not only for small ones?
:::
