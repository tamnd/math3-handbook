---
title: Three uses
---

The derivative tests give results for three problems.

## Zeta on the middle line

::: theorem thm:anex-zeta-half (Exponent one sixth)
For $t \ge 2$
$$ \zeta(\tfrac12 + it) = O(t^{1/6} \log t) . $$ {#eq:anex-zeta-half}
:::

::: proof
*Step 1: a finite sum.* Take $x = t$ in @lem:anzf-approximation. The term $\frac{x^{1 - s}}{s - 1}$ is at most $t^{1/2} \cdot t^{-1} \le 1$, and the error is $O(t^{-1/2})$. So $\zeta(\frac12 + it) = \sum_{n \le t} n^{-1/2 - it} + O(1)$. Cut the sum into the term $n = 1$ and the blocks $N < n \le \min(2N, t)$ with $N = 1, 2, 4, \dots$ There are $O(\log t)$ blocks.

*Step 2: one block.* The factor $n^{-1/2}$ falls and is at most $N^{-1/2}$. By partial summation the block is at most $N^{-1/2} \max_M |\sum_{N < n \le M} n^{-it} |$ with $M \le 2N$. The derivatives of the phase are in @ex:anex-zeta-block. For $N \le t^{2/3}$ we use @thm:anex-third-derivative with $\lambda = \frac{t}{8\pi N^3}$ and $R = 8$. The block is $O( N^{1/2} \lambda^{1/6} + \lambda^{-1/6} ) = O( t^{1/6} + N^{1/2} t^{-1/6} ) = O(t^{1/6})$. For $t^{2/3} < N \le t$ we use @thm:anex-second-derivative with $\lambda = \frac{t}{8\pi N^2}$ and $R = 4$. The block is $O( N^{1/2} \lambda^{1/2} + N^{-1/2} \lambda^{-1/2} ) = O( t^{1/2} N^{-1/2} + N^{1/2} t^{-1/2} ) = O(t^{1/6})$. Add the $O(\log t)$ blocks.
:::

At $t = 10^5$ we have $|\zeta(\frac12 + it)| = 5.880$ and $t^{1/6} = 6.813$. Bourgain proved $O_\varepsilon(t^{13/84 + \varepsilon})$ for each $\varepsilon > 0$ [@bourgain2017]. The Lindelöf hypothesis says that every exponent $\varepsilon > 0$ is possible (@fig:anex-exponents).

::: figure fig:anex-exponents {fig=t3-anex-exponents width=0.9}
Exponents $\mu$ with $\zeta(\frac12 + it) = O_\varepsilon(t^{\mu + \varepsilon})$: from convexity, from @thm:anex-zeta-half, and Bourgain's exponent $\frac{13}{84} = 0.1548$.
:::

## A wider region without zeros

Near the line $\sigma = 1$ the short blocks count as much as the long ones. For $N = t^{1/u}$ with a large $u$ we need a derivative test of a large order $k$, with constants that do not depend on $k$.

::: lemma lem:anex-dyadic-power (Short blocks)
Let $2 \le N \le t$ and $N < N' \le 2N$ with integers $N$ and $N'$. Put $u = \frac{\log t}{\log N}$, so $u \ge 1$. Then
$$ \Big|\sum_{N < n \le N'} n^{-it} \Big| \le 52 \, N^{1 - 2^{-u - 2}} . $$ {#eq:anex-dyadic-power}
:::

::: proof
Let $k = \lfloor u \rfloor + 2$ and $K = 2^{k - 1}$, so $k \ge 3$ and $1 < k - u \le 2$. For $f(x) = -\frac{t}{2\pi} \log x$ on $[N, 2N]$ we use @thm:anex-kth-derivative with $\lambda = \frac{(k - 1)! \, t}{2\pi (2N)^k}$ and $R = 2^k$. Since $t = N^u$, we have $\lambda \le (k - 1)! \, N^{-1}$ and $\frac1\lambda \le 2\pi \, 2^k \, N^2$. Both $(k - 1)!$ and $2\pi \, 2^k$ are at most $4^{K - 1}$ (for $k = 3$ the numbers are 2, 50.3 and 64). So their roots of order $2K - 2$ are at most 2. Moreover $R^{2/K} = 2^{2k/K} \le 2^{3/2} \le 3$. The theorem gives the bound $36 N^{1 - \frac{1}{2K - 2}} + 16 N^{1 - \frac 2K + \frac{1}{K - 1}}$. Here $\frac2K - \frac{1}{K - 1} = \frac{K - 2}{K (K - 1)} \ge \frac{1}{2K - 2}$ because $K \ge 4$. So the sum is at most $52 N^{1 - \frac{1}{2K - 2}}$. Finally $\frac{1}{2K - 2} \ge \frac{1}{2K} = 2^{-k} \ge 2^{-u - 2}$.
:::

::: theorem thm:anex-littlewood (Littlewood)
There is a constant $c > 0$ such that $\zeta(\sigma + it) \neq 0$ for $t \ge 3$ and
$$ \sigma \ge 1 - c \, \frac{\log\log t}{\log t} . $$ {#eq:anex-littlewood}
:::

::: proof
Write $L = \log t$, $v = \log\log t$ and $\theta(t) = \frac{v^2}{L}$.

*Step 1: $\zeta(s) = O(\log^2 t)$ for $\sigma \ge 1 - \theta(t)$ and large $t$.* For $\sigma \ge 2$ we have $|\zeta(s)| \le \zeta(2)$. Let $1 - \theta(t) \le \sigma \le 2$. As in the last proof, @lem:anzf-approximation with $x = t$ gives $\zeta(s) = \sum_{n \le t} n^{-s} + O(1)$, and there are $O(L)$ blocks. The block $N = 1$ is $O(1)$. For $2 \le N \le t$ partial summation and @lem:anex-dyadic-power bound a block by
$$ 52 \, N^{1 - \sigma - 2^{-u - 2}} = 52 \exp\Big( \frac Lu (1 - \sigma - 2^{-u - 2}) \Big) \le 52 \exp\Big( \frac Lu (\theta(t) - 2^{-u - 2}) \Big) . $$
If $2^{-u - 2} \ge \theta(t)$, this is at most 52. If not, then $2^{u + 2} > \frac{L}{v^2}$, so
$$ u > \frac{v - 2 \log v}{\log 2} - 2 \ge v \qquad (v \ge 30) , $$
because $\frac{1}{\log 2} > 1.44$. Then the block is at most $52 \exp(\frac{L\theta}{u}) \le 52 \, e^v = 52 \log t$. The sum of $O(\log t)$ blocks is $O(\log^2 t)$.

*Step 2: the hypotheses of @thm:anzr-general-region.* By Step 1 there is a constant $C \ge 1$ such that $|\zeta(\sigma + it)| \le e^{\varphi(t)}$ with $\varphi(t) = 2v + C$, for $t \ge t_0$ and $\sigma \ge 1 - \theta(t)$. We take $t_0 \ge t_1$ so large that $v \ge 30$ for $t \ge t_0$. Then $\varphi$ grows and $\varphi \ge 1$. The function $\theta = v^2 e^{-v}$ falls for $v \ge 2$, and $\theta \le \frac12$. Also $\log\frac1\theta = v - 2 \log v \le \varphi$.

*Step 3: the region.* For $t \ge t_0 + 1$ there is no zero with $\sigma \ge 1 - \frac{1}{5600} \cdot \frac{\theta(2t + 1)}{\varphi(2t + 1)}$. Let $v_1 = \log\log(2t + 1) \ge v \ge 1$. Then $\varphi(2t + 1) \le (2 + C) v_1$ and $\log(2t + 1) \le 2L$, so $\frac{\theta(2t + 1)}{\varphi(2t + 1)} \ge \frac{v_1}{(2 + C) \log(2t + 1)} \ge \frac{v}{2 (2 + C) L}$. This proves @eq:anex-littlewood for $t \ge t_0 + 1$ with a constant $c$. For $3 \le t \le t_0 + 1$ there are only finitely many zeros $\beta + i\gamma$, and $\beta < 1$ by @thm:anzr-zeta. A smaller $c$ keeps them out of the region.
:::

The constant $c$ is effective, but it is very small. The region is wider than that of @thm:anzr-zeta by the factor $\log\log t$. Vinogradov and Korobov found a wider region still (@sec:anzr-general).

## The sawtooth function

Let $\{x\} = x - \lfloor x \rfloor$ and $b(x) = \{x\} - \frac12$. When we replace $\lfloor x \rfloor$ by $x - \frac12$, the error is $b(x)$. Its Fourier series does not converge uniformly, so we use trigonometric polynomials below and above $b(x)$, as in @fig:anex-sawtooth.

::: figure fig:anex-sawtooth {fig=t3-anex-sawtooth width=0.95}
The function $b(x)$ and the polynomials $A^-$ and $A^+$ of @lem:anex-sawtooth, with the degree 5 and $K = 5$ on the left, and with the degree 20 and $K = 10$ on the right.
:::

::: lemma lem:anex-sawtooth (Sawtooth function)
Let $K, D \ge 1$ be integers. There are real trigonometric polynomials $A^{\pm}(x) = \sum_{|k| \le D} c_k^{\pm} e(kx)$ with $A^-(x) \le b(x) \le A^+(x)$ for all $x$ and
$$ c_0^{\pm} = \pm \Big( \frac{1}{2K} + \frac{K}{\pi^2 D} \Big) , \qquad |c_k^{\pm}| \le \min\Big( \frac{1}{2\pi |k|} , \frac{K}{2\pi^2 k^2} \Big) \quad (k \neq 0) . $$ {#eq:anex-sawtooth}
Hence for real numbers $x_1, \dots, x_M$
$$ \Big|\sum_{n = 1}^M b(x_n) \Big| \le \frac MK + \sum_{k = 1}^\infty \min\Big( \frac1k , \frac{K}{k^2} \Big) \Big|\sum_{n = 1}^M e(k x_n) \Big| . $$ {#eq:anex-sawtooth-sum}
:::

::: proof
For $u \ge 0$ we have $b(x) - b(x - u) = u - (\lfloor x \rfloor - \lfloor x - u \rfloor) \le u$. Take the mean over $0 \le u \le \frac1K$:
$$ b(x) \le \frac{1}{2K} + K \int_0^{1/K} b(x - u) \, du = \frac{1}{2K} + K \Big( \beta(x) - \beta(x - \tfrac1K) \Big) , \qquad \beta(x) = \frac{\{x\}^2 - \{x\}}{2} + \frac{1}{12} . $$
The function $\beta$ is continuous with $\beta' = b$ between the integers, and $\beta(x) = \sum_{k \neq 0} \frac{e(kx)}{4\pi^2 k^2}$ by @lem:anzf-bernoulli-fourier. So the last term is $\sum_{k \neq 0} c_k e(kx)$ with $c_k = \frac{K}{4\pi^2 k^2} (1 - e(-\frac kK))$. The bracket is at most 2 and at most $\frac{2\pi |k|}{K}$. The terms with $|k| > D$ add up to at most $\frac{K}{\pi^2} \sum_{k > D} \frac{1}{k^2} \le \frac{K}{\pi^2 D}$. Put this number into the constant term. This is $A^+$. From $b(x + u) \le b(x) + u$ we get $A^-$ in the same way.

For @eq:anex-sawtooth-sum add the inequalities for $x = x_n$, and let $D \to \infty$. The numbers $k$ and $-k$ give conjugate sums.
:::

::: lemma lem:anex-fractional-sum (Sawtooth of a smooth function)
Let $l \le m$ and $N \ge m - l + 1$ be integers, $\lambda > 0$ and $R \ge 1$. Let $g$ be twice differentiable on $[l, m]$ with $\lambda \le g'' \le R\lambda$, or with $\lambda \le -g'' \le R\lambda$. Then
$$ \sum_{n = l}^m b(g(n)) = O_R(N \lambda^{1/3} + \lambda^{-1/2}) . $$ {#eq:anex-fractional-sum}
:::

::: proof
For $\lambda \ge 1$ the bound is trivial. Let $\lambda < 1$ and $K = \lceil \lambda^{-1/3} \rceil$. By @thm:anex-second-derivative $\sum_n e(k g(n)) = O_R(N (k\lambda)^{1/2} + (k\lambda)^{-1/2})$. Put this into @eq:anex-sawtooth-sum. Since
$$ \sum_{k \ge 1} \min\Big( \frac1k , \frac{K}{k^2} \Big) k^{1/2} \le \sum_{k \le K} k^{-1/2} + K \sum_{k > K} k^{-3/2} = O(K^{1/2}) $$
and $\sum k^{-3/2}$ converges, we get $O_R(\frac NK + N (K\lambda)^{1/2} + \lambda^{-1/2})$. Here $\frac1K \le \lambda^{1/3}$ and $K\lambda \le 2\lambda^{2/3}$.
:::

## The divisor problem and the circle problem

::: theorem thm:anex-divisor (Voronoi, Sierpiński)
Let $r_2(n)$ be the number of pairs $(u, v)$ of integers with $u^2 + v^2 = n$. For $x \ge 2$
$$ \sum_{n \le x} \tau(n) = x \log x + (2\gamma - 1) x + O(x^{1/3} \log x) , \qquad \sum_{0 \le n \le x} r_2(n) = \pi x + O(x^{1/3}) . $$ {#eq:anex-divisor}
:::

::: proof
*Step 1: divisors.* Let $w = \sqrt x$. The hyperbola method (@lem:ands-hyperbola) and $\lfloor y \rfloor = y - \frac12 - b(y)$ give
$$ \sum_{n \le x} \tau(n) = 2 \sum_{n \le w} \Big\lfloor \frac xn \Big\rfloor - \lfloor w \rfloor^2 = 2x \sum_{n \le w} \frac1n - 2 \sum_{n \le w} b\Big( \frac xn \Big) - \lfloor w \rfloor - \lfloor w \rfloor^2 . $$
By @thm:anzf-euler-maclaurin $\sum_{n \le w} \frac1n = \log w + \gamma - \frac{b(w)}{w} + O(w^{-2})$. Also $\lfloor w \rfloor + \lfloor w \rfloor^2 = (\lfloor w \rfloor + \frac12)^2 - \frac14 = (w - b(w))^2 - \frac14$. The terms $2w \, b(w)$ cancel, and
$$ \sum_{n \le x} \tau(n) = x \log x + (2\gamma - 1) x - 2 \sum_{n \le w} b\Big( \frac xn \Big) + O(1) . $$ {#eq:anex-divisor-sawtooth}
The $n \le x^{1/3}$ give at most $x^{1/3}$ in the last sum. The other $n$ lie in $O(\log x)$ blocks from $N$ to $\min(2N, w)$. There $g(u) = \frac xu$ has $\frac{x}{4N^3} \le g''(u) \le \frac{2x}{N^3}$. By @lem:anex-fractional-sum with $\lambda = \frac{x}{4N^3}$ and $R = 8$ a block is $O(x^{1/3} + (N^3 / x)^{1/2})$. The second term is at most $x^{1/4}$ because $N \le \sqrt x$.

*Step 2: the circle.* The sum counts the points of $\mathbb{Z}^2$ in the disc of radius $w$. There are $1 + 4 \lfloor w \rfloor$ points on the axes and $4Q$ others, where $Q$ counts the points with $m, n \ge 1$. Let $v = \frac{w}{\sqrt2}$ and $g(u) = \sqrt{x - u^2}$. One of the two coordinates is at most $v$, so
$$ Q = 2 \sum_{1 \le n \le v} \lfloor g(n) \rfloor - \lfloor v \rfloor^2 = 2 \sum_{1 \le n \le v} g(n) - 2 \sum_{1 \le n \le v} b(g(n)) - \lfloor v \rfloor - \lfloor v \rfloor^2 . $$
On $[0, v]$ the derivative $g'$ is monotone and bounded by 1. Partial summation gives
$$ \sum_{1 \le n \le v} g(n) = \int_0^v g(u) \, du - b(v) g(v) + b(0) g(0) + \int_0^v b(u) g'(u) \, du = \frac{\pi x}{8} + \frac{v^2}{2} - v \, b(v) - \frac w2 + O(1) . $$
Here the first integral is the area of a sector and a triangle, and the second is $O(1)$ by a partial integration. As in Step 1, $\lfloor v \rfloor + \lfloor v \rfloor^2 = v^2 - 2v \, b(v) + O(1)$. So $Q = \frac{\pi x}{4} - w - 2 \sum b(g(n)) + O(1)$, and
$$ \sum_{0 \le n \le x} r_2(n) = 1 + 4 \lfloor w \rfloor + 4Q = \pi x - 8 \sum_{1 \le n \le v} b(\sqrt{x - n^2}) + O(1) . $$ {#eq:anex-circle-sawtooth}
Since $-g''(u) = x (x - u^2)^{-3/2}$ lies between $\frac1w$ and $\frac{3}{w}$, @lem:anex-fractional-sum with $\lambda = \frac1w$ and $N \le w$ gives $O(w^{2/3} + w^{1/2}) = O(x^{1/3})$.
:::

For $x = 10^{10}$ the divisor error is 622.6 and the circle error is $-1078.9$, while $x^{1/3} = 2154.4$ and $x^{1/4} = 316.2$.

::: figure fig:anex-divisor-error {fig=t3-anex-divisor-error width=0.95}
The error $\Delta(x) = \sum_{n \le x} \tau(n) - x \log x - (2\gamma - 1) x$ for $x \le 10^5$, with the curves $\pm x^{1/3}$ (dashed) and $\pm x^{1/4}$.
:::

One expects the bound $O_\varepsilon(x^{1/4 + \varepsilon})$ in both problems, and no exponent below $\frac14$ is possible. Huxley proved the exponent $\frac{131}{416} = 0.3149$ with a power of $\log x$ [@huxley2003].

::: check chk:anex-uses
1. In the proof of @thm:anex-zeta-half, for which $N$ is the bound of a block about $t^{1/6}$ in both tests?
2. Let $t = N^{5.5}$. Which order $k$ does the proof of @lem:anex-dyadic-power use, and which power of $N$ is saved by the lemma?
:::
