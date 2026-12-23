---
title: Sums with a slow phase
---

## A linear phase

For $f(n) = n\alpha$ the sum is geometric, and we can say all about it.

::: lemma lem:anex-geometric (Geometric sum)
Let $\alpha$ be real, and let $I$ be an interval with at most $N$ integers. Then
$$ \Big| \sum_{n \in I} e(n\alpha) \Big| \le \min\Big( N, \frac{1}{2 \lVert \alpha \rVert} \Big) . $$ {#eq:anex-geometric}
If $\alpha$ is an integer, the minimum is $N$.
:::

::: proof
The bound $N$ is the trivial bound. Let $\alpha$ be no integer, and let $a, a + 1, \dots, a + M - 1$ be the integers of $I$. The sum is $e(a\alpha) \frac{e(M\alpha) - 1}{e(\alpha) - 1}$. We have $|e(\alpha) - 1| = 2 |\sin \pi\alpha| = 2 \sin(\pi \lVert \alpha \rVert)$ and $|e(M\alpha) - 1| \le 2$. So the sum is at most $\frac{1}{\sin \pi \lVert \alpha \rVert}$. For $0 \le y \le \frac12$ the sine is concave, so $\sin \pi y \ge 2y$.
:::

This explains the first walk: for $\alpha = \frac{\sqrt 5 - 1}{2}$ we have $\lVert \alpha \rVert = 0.382$, so no partial sum is larger than 1.31.

Most sums of this chapter are turned into many linear sums, with the phases $m\alpha$ for $m = 1, \dots, M$. So we have to add the bounds @eq:anex-geometric. The points $m\alpha$ modulo 1 can come close to 0. How often? If $\alpha$ is near a fraction $\frac aq$, then $q$ consecutive points are near the $q$ different fractions with denominator $q$. @fig:anex-minima shows this.

::: figure fig:anex-minima {fig=t3-anex-minima width=0.9}
The points $n\alpha$ modulo 1 for $n = 1, \dots, 13$ and $\alpha = \frac{\sqrt 5 - 1}{2}$, with the number $n$ above each point. The ticks are the multiples of $\frac{1}{13}$. The fraction $\frac{8}{13}$ is a convergent of $\alpha$, and each point is within $\frac{1}{13}$ of its own tick. So only a few points can be close to the integers 0 and 1.
:::

::: lemma lem:anex-sum-minima (Sums of minima)
Let $\alpha$ be real, and let $a$ and $q \ge 1$ be integers with $\gcd(a, q) = 1$ and $|\alpha - \frac aq| \le \frac{1}{q^2}$.

(a) For each real $\beta$, each real $X > 0$ and each block of at most $M \ge 1$ consecutive integers $m$
$$ \sum_m \min\Big( X, \frac{1}{2 \lVert m\alpha + \beta \rVert} \Big) \le \Big( \frac Mq + 1 \Big) \big( 3X + q \log 8q \big) . $$ {#eq:anex-minima-block}

(b) For each real $X \ge 1$ and each integer $M \ge 1$
$$ \sum_{m = 1}^M \min\Big( \frac Xm, \frac{1}{2 \lVert m\alpha \rVert} \Big) \le 6 \Big( \frac Xq + M + q \Big) \log 8qM . $$ {#eq:anex-minima-weighted}
:::

::: proof
*Step 1: one block of $q$ integers.* Let $m = m_0 + r$ with $0 \le r < q$. Write $\alpha = \frac aq + \delta$ with $|\delta| \le \frac{1}{q^2}$, and $m_0 \alpha + \beta = \frac{b + \eta}{q}$ with an integer $b$ and $|\eta| \le \frac12$. Then
$$ m\alpha + \beta = \frac{ar + b}{q} + \frac{\eta + qr\delta}{q} , \qquad |\eta + qr\delta| \le \frac12 + 1 = \frac32 . $$
Since $\gcd(a, q) = 1$, the numbers $ar + b$ run through all classes modulo $q$. Let $k$ be the number with $k \equiv ar + b$ and $-\frac q2 < k \le \frac q2$. Each $k$ comes once, and $\lVert m\alpha + \beta \rVert \ge \frac1q (|k| - \frac32)$. For $k = -1, 0, 1$ we use the bound $X$. The other terms give at most
$$ 2 \sum_{2 \le k \le q/2} \frac{q}{2 (k - \frac32)} \le q \Big( 2 + \int_2^{q/2} \frac{du}{u - \frac32} \Big) \le q (2 + \log q) \le q \log 8q , $$
where the integral is only there for $q \ge 4$. So one block, or a part of it, gives at most $3X + q \log 8q$. The $M$ integers of (a) lie in at most $\frac Mq + 1$ blocks. This proves (a).

*Step 2: the first $\frac q2$ integers.* For $1 \le m \le \frac q2$ the number $\frac{ma}{q}$ is no integer, so $\lVert \frac{ma}{q} \rVert \ge \frac1q$. The error $m |\delta| \le \frac{1}{2q}$ is at most half of this. So $\lVert m\alpha \rVert \ge \frac12 \lVert \frac{ma}{q} \rVert$, and these $m$ give at most
$$ \sum_{r = 1}^{q - 1} \frac{1}{\lVert r/q \rVert} \le 2 \sum_{1 \le k \le q/2} \frac qk \le 2q (1 + \log q) \le 2q \log 8q . $$

*Step 3: the other integers.* We cut them into blocks $\frac q2 + (h - 1) q < m \le \frac q2 + hq$ with $h = 1, 2, \dots$ In block $h$ we have $\frac Xm \le \frac{2X}{hq}$. By Step 1 the block gives at most $\frac{6X}{hq} + q \log 8q$. There are at most $\frac Mq + 1 \le M + 1$ blocks, so together they give at most
$$ \frac{6X}{q} \big( 1 + \log(M + 1) \big) + (M + q) \log 8q . $$
Here $1 + \log(M + 1) \le \log 2eM \le \log 8qM$. Add the bound of Step 2.
:::

In (a) the sum of the bounds is about $M \log q$ if $X \le q \le M$. So most of the points $m\alpha$ give bounded terms. For $q = 1$ the hypothesis says that $|\alpha - a| \le 1$, which holds for every $\alpha$ with a suitable $a$. Then (a) says less than the trivial bound $MX$, up to a factor. The lemma is useful for $q$ in the middle, and @thm:cfr-error gives such $q$: each convergent $\frac aq$ of $\alpha$ satisfies the hypothesis.

## A phase that is nearly linear

Now let $f$ be a differentiable function. The step from $n$ to $n + 1$ changes the phase by about $f'(n)$. If $f'(n)$ stays away from all integers, neighboring terms point in different directions, as in a geometric sum. If $f'$ is also monotone, we can compare the sum with a telescoping sum.

::: theorem thm:anex-kusmin-landau (Kusmin, Landau)
Let $0 < \lambda \le \frac12$, let $a \le b$ be integers, and let $f$ be differentiable on $[a, b]$. Suppose that $f'$ is monotone and that $\lVert f'(x) \rVert \ge \lambda$ for all $x$ in $[a, b]$. Then
$$ \Big| \sum_{n = a}^b e(f(n)) \Big| \le \cot \frac{\pi\lambda}{2} \le \frac{2}{\pi\lambda} . $$ {#eq:anex-kusmin-landau}
:::

::: proof
If $a = b$, the sum has size 1, and $\cot \frac{\pi\lambda}{2} \ge \cot \frac\pi4 = 1$. Let $a < b$.

*Step 1: a normal form.* A derivative takes all values between two of its values. So $f'$ stays in one interval $[k + \lambda, k + 1 - \lambda]$ with an integer $k$. Replace $f(x)$ by $f(x) - kx$. This changes no term, and now $\lambda \le f' \le 1 - \lambda$. If $f'$ falls, replace $f(x)$ by $x - f(x)$. The new sum is the complex conjugate of the old one, and the new derivative $1 - f'$ rises between the same limits. So let $f'$ rise.

*Step 2: a telescoping sum.* Write $e_n = e(f(n))$ and $g_n = f(n + 1) - f(n)$ for $a \le n < b$. By the mean value theorem $g_n$ is a value of $f'$ in $(n, n + 1)$. So $\lambda \le g_a \le g_{a + 1} \le \dots \le g_{b - 1} \le 1 - \lambda$. Since $e_n - e_{n + 1} = e_n (1 - e(g_n))$, we have
$$ e_n = (e_n - e_{n + 1}) \, C_n , \qquad C_n = \frac{1}{1 - e(g_n)} = \frac12 \big( 1 + i \cot \pi g_n \big) . $$
Add these for $a \le n < b$, add $e_b$, and collect the factors of each $e_n$:
$$ \sum_{n = a}^b e_n = e_a C_a + \sum_{n = a + 1}^{b - 1} e_n (C_n - C_{n - 1}) + e_b (1 - C_{b - 1}) . $$ {#eq:anex-telescoping}

*Step 3: the sizes.* The cotangent falls on $(0, \pi)$, so the numbers $\cot \pi g_n$ fall. The middle sum is at most
$$ \frac12 \sum_{n = a + 1}^{b - 1} (\cot \pi g_{n - 1} - \cot \pi g_n) = \frac12 (\cot \pi g_a - \cot \pi g_{b - 1}) . $$
Moreover $|C_a| = \frac{1}{2 \sin \pi g_a}$ and $|1 - C_{b - 1}| = \frac{1}{2 \sin \pi g_{b - 1}}$. The formulas $\frac{1 + \cos y}{\sin y} = \cot \frac y2$ and $\frac{1 - \cos y}{\sin y} = \tan \frac y2$ give in total
$$ \Big| \sum_{n = a}^b e_n \Big| \le \frac12 \cot \frac{\pi g_a}{2} + \frac12 \tan \frac{\pi g_{b - 1}}{2} \le \frac12 \cot \frac{\pi\lambda}{2} + \frac12 \tan\Big( \frac\pi2 - \frac{\pi\lambda}{2} \Big) = \cot \frac{\pi\lambda}{2} . $$
The last inequality of the theorem is $\tan y \ge y$ for $0 \le y < \frac\pi2$.
:::

This is the **Kusmin-Landau inequality**. The bound does not contain the number of terms.

::: example ex:anex-log-phase (The first part of a zeta sum)
Let $f(u) = -\frac{t}{2\pi} \log u$ with $t > 0$. Then $f'(u) = -\frac{t}{2\pi u}$ rises. For $u \ge \frac t\pi$ we have $|f'(u)| \le \frac12$, so $\lVert f'(u) \rVert = \frac{t}{2\pi u}$. On $N \le n \le 2N$ with $N \ge \frac t\pi$ we can take $\lambda = \frac{t}{4\pi N}$, and
$$ \Big| \sum_{n = N}^{2N} n^{-it} \Big| \le \frac{8N}{t} . $$
For $t = 1000$ and $N = 1000$ the bound is 8, and the sum has the size 3.01. There are 1001 terms.
:::

::: pitfall pit:anex-monotone
Both hypotheses are needed on the whole interval. It is not enough that $f'(n)$ is far from the integers at the integers $n$, and it is not enough that $f'$ is far from 0. If $f'(x) = k$ for an integer $k$, then the terms near $x$ point in the same direction, and they add up. For $f(x) = \frac{x^2}{2M}$ and $|x| \le M$ the terms with $|x| \le \frac12 \sqrt M$ have phases between 0 and $\frac18$. So the sum has a part of size at least $c \sqrt M$, although $f'$ is monotone.
:::

::: check chk:anex-slow
1. Let $\lVert \alpha \rVert = 0.01$ and $N = 1000$. Which bound does @lem:anex-geometric give?
2. Which bound does @thm:anex-kusmin-landau give for $f(n) = n\alpha$ with $\lVert \alpha \rVert = \lambda$? Compare it with @lem:anex-geometric for small $\lambda$.
3. Where does the proof of @lem:anex-sum-minima use $\gcd(a, q) = 1$?
:::
