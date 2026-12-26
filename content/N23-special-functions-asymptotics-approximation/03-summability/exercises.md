---
title: Exercises
---

::: exercise exr:smby-odd-numbers {level=1}
Consider the series $1 - 3 + 5 - 7 + \cdots = \sum_{n \ge 0} (-1)^n (2n + 1)$.

1. Show that $\sum_{n \ge 0} (-1)^n (2n + 1) x^n = \frac{1 - x}{(1 + x)^2}$ for $|x| < 1$, and find the Abel sum.
2. Compute the partial sums and the Cesàro means of order 1. Is the series summable $(C, 1)$?
:::

::: exercise exr:smby-negative-entries {level=1}
Let $\sigma_n = \frac{s_0 + \dots + s_n}{n + 1}$ and $t_n = 2 \sigma_n - s_n$.

1. Write down the matrix of this method, and show that it is regular.
2. Let $s_k = 1$ if $k = 2^j$ for an integer $j \ge 0$, and $s_k = 0$ for all other $k$. Show that $\liminf t_n = -1$. Which hypothesis of @prop:smby-core is not satisfied?
:::

::: exercise exr:smby-first-mean {level=1}
1. Show from @eq:smby-cesaro-order that $\sigma_n^1 = \sum_{j=0}^{n} \big( 1 - \frac{j}{n + 1} \big) a_j$, and that this is the mean of $\sigma_0^0, \dots, \sigma_n^0$.
2. Let $a_n = 2^{-n}$. Compute $\sigma_n^0$ and $\sigma_n^1$. How large is the error of each at $n = 9$?
:::

::: exercise exr:smby-product {level=2}
Let $A$ and $B$ be regular matrices with finite rows: each row has only finitely many entries that are not 0. Let $AB$ be the matrix with the entries $\sum_j a_{nj} b_{jk}$.

1. Show that the method of $AB$ is first $B$ and then $A$, and that $AB$ is regular.
2. Show that the method of $AB$ sums each sequence that the method of $B$ sums, to the same number.
3. Let $B$ be the matrix of the Cesàro means and $A$ the matrix of $t_n = s_{2n}$. Which numbers do $AB$ and $BA$ give to the sequence $1, 0, 1, 0, \dots$?
:::

::: exercise exr:smby-weighted-mean {level=2}
Let $p_0 > 0$, $p_n \ge 0$ for $n \ge 1$, and $P_n = p_0 + \dots + p_n$. The weighted means of $(s_n)$ are $t_n = \frac{1}{P_n} \sum_{k=0}^{n} p_k s_k$.

1. Show that this method is regular if and only if $P_n \to \infty$. Compare the condition with @thm:smby-norlund-regular, and find weights for which only one of the two methods is regular.
2. Let $p_n = \frac{1}{n + 1}$. Show that a sequence that is summable $(C, 1)$ to $s$ has weighted means that tend to $s$.
:::

::: exercise exr:smby-cosines {level=2}
Let $\theta$ be real and not a multiple of $2\pi$.

1. Show that $\sum_{n \ge 0} e^{in\theta}$ has the Abel sum $\frac{1}{1 - e^{i\theta}}$, and deduce the Abel sums of $\sum_{n \ge 1} \cos n\theta$ and $\sum_{n \ge 1} \sin n\theta$.
2. Show that the series is summable $(C, 1)$, and that $\sigma_n$ differs from the sum by at most $\frac{2}{(n + 1) \, |1 - e^{i\theta}|^2}$.
3. What happens for $\theta = 0$?
:::

::: exercise exr:smby-doubling-blocks {level=2}
Let $s_0 = 0$. For $n \ge 1$ let $2^m$ be the largest power of 2 that is at most $n$, and let $s_n = 1$ if $m$ is even, $s_n = 0$ if $m$ is odd.

1. Compute $\sigma_n$ for $n = 2^{m+1} - 1$, and find the limits for even and for odd $m$.
2. Show that the limit points of $(\sigma_n)$ are exactly the numbers in $[\frac13, \frac23]$.
3. Show that the logarithmic means $\frac{1}{P_n} \sum_{k \le n} \frac{s_k}{k + 1}$ with $P_n = \sum_{k \le n} \frac{1}{k + 1}$ tend to $\frac12$.
:::

::: exercise exr:smby-abel-not-cesaro {level=3}
Let $f(x) = e^{1/(1 + x)} = \sum_{n \ge 0} a_n x^n$ for $|x| < 1$.

1. Show that $\sum a_n$ has the Abel sum $\sqrt e$.
2. Suppose that $|a_n| \le C (n + 1)^K$ for all $n$, with an integer $K \ge 0$. Bound $|f(x)|$ for $-1 < x < 0$, and find a contradiction as $x \to -1$.
3. Conclude that $\sum a_n$ is not summable $(C, k)$ for any $k > -1$.
:::

::: exercise exr:smby-cauchy-product {level=2}
Let $\sum a_n = A$ and $\sum b_n = B$ converge, and let $c_n = \sum_{j \le n} a_j b_{n-j}$ be the terms of the [[cauchy-product]].

1. Let $A_n$, $B_n$ and $C_n$ be the partial sums of the three series. Show that $C_0 + \dots + C_n = \sum_{j=0}^{n} A_j B_{n-j}$.
2. Show that $\sum c_n$ is summable $(C, 1)$ to $AB$. Conclude that if $\sum c_n$ converges, then its sum is $AB$.
3. The product of $\sum \frac{(-1)^n}{\sqrt{n + 1}}$ with itself diverges (@ex:ser-cauchy-fails). Find its sum $(C, 1)$ to four decimals.
:::

::: exercise exr:smby-lambert {level=2}
Let $\mu(1) = 1$. For $n > 1$ let $\mu(n) = (-1)^r$ if $n$ is a product of $r$ different primes, and $\mu(n) = 0$ if the square of a prime divides $n$.

1. Show that $\sum_{d | m} \mu(d) = 0$ for each integer $m > 1$.
2. Show that the means of $\sum_{n \ge 1} \frac{\mu(n)}{n}$ with Lambert's function are $\varepsilon e^{-\varepsilon}$ for each $\varepsilon > 0$. What is the sum by Lambert's method?
3. What would follow for $\sum \frac{\mu(n)}{n}$ if we knew that it converges?
:::

::: exercise exr:smby-log-means {level=2}
Let $t \ne 0$ be real, and let $s_n = n^{it}$ for $n \ge 1$.

1. Show that $\sum_{n \le N} n^{-1 + it}$ is bounded as $N \to \infty$. Compare $n^{-1+it}$ with $\int_n^{n+1} x^{-1+it} \, dx$.
2. Conclude that the logarithmic means $\frac{1}{\ln N} \sum_{n=1}^{N} \frac{s_n}{n}$ tend to 0.
3. Show that $\frac1N \sum_{n=1}^{N} s_n = \frac{N^{it}}{1 + it} + O \big( \frac{\ln N}{N} \big)$, and that these means have no limit.
:::

::: exercise exr:smby-euler-composition {level=2}
Let $q, r > 0$.

1. Show that the $(E, q)$ means of the $(E, r)$ means of a sequence are its $(E, q + r + qr)$ means.
2. Let $0 < q < r$. Show that a series that is summable $(E, q)$ to $s$ is summable $(E, r)$ to $s$.
3. For which $q$ is the method $(E, 1)$, applied twice, the method $(E, q)$? Check the answer with the discs of @prop:smby-euler-geometric.
:::

::: hint
Compare the coefficient of $s_j$ on both sides, and use $\binom nk \binom kj = \binom nj \binom{n - j}{k - j}$.
:::

::: exercise exr:smby-euler-borel {level=3}
Let $q > 0$, and let $\sum a_n$ be summable $(E, q)$ to $s$, with the partial sums $s_n$ and the $(E, q)$ means $t_n$.

1. Show that $s_n = \sum_{k=0}^{n} \binom nk (-q)^{n-k} (1 + q)^k \, t_k$. Conclude that there are numbers $C$ and $R$ with $|a_n| \le C R^n$ for all $n$, so that $a(t) = \sum \frac{a_n t^n}{n!}$ converges for all $t$.
2. Show that $e^{-u} \sum_{n \ge 0} \frac{s_n u^n}{n!} = e^{-(1+q) u} \sum_{n \ge 0} \frac{t_n \, ((1 + q) u)^n}{n!}$ for $u \ge 0$.
3. Conclude that $\sum a_n$ is Borel summable to $s$.
4. Find a Borel summable series that is summable $(E, q)$ for no $q > 0$.
:::

::: exercise exr:smby-holder-means {level=3}
Let $\sigma_n$ be the usual Cesàro means of $(s_n)$, and let $h_n = \frac{\sigma_0 + \dots + \sigma_n}{n + 1}$ be the means of the means. This is the method of Hölder of order 2.

1. Show that $\sigma_n^2 = \frac{2(n + 1)}{n + 2} h_n - \frac{2}{(n + 1)(n + 2)} \sum_{m=0}^{n-1} (m + 1) h_m$.
2. Show that $h_n = \frac{n + 2}{2(n + 1)} \sigma_n^2 + \frac{1}{2(n + 1)} \sum_{m=0}^{n-1} \sigma_m^2$.
3. Conclude that $h_n \to s$ if and only if $\sigma_n^2 \to s$.
:::

::: exercise exr:smby-tauberian-needed {level=1}
Let $s_n = (-1)^m$ with $m = \lfloor \sqrt n \rfloor$, for $n \ge 0$.

1. Show that $(s_n)$ is bounded and divergent, and that it is summable $(C, 1)$ to 0.
2. The terms of the series are $a_0 = 1$ and $a_n = s_n - s_{n-1}$ for $n \ge 1$. Show that $n a_n$ is not bounded. (Chapter 4 proves that a series that is summable $(C, 1)$ converges if $n a_n$ is bounded.)
:::

::: exercise exr:smby-mazur-orlicz {level=4 source=mazurorlicz1954}
Prove this theorem of Mazur and Orlicz: if a regular matrix $A$ sums a bounded divergent sequence, then it sums an unbounded sequence. Let $C$ be a bound of the absolute row sums.

1. Show that there is a bounded divergent $(x_k)$ with $z_n = \sum_k a_{nk} x_k \to 0$. Let $H = \sup_k |x_k|$, and show that there is a $\delta > 0$ with $|x_k| \ge \delta$ for infinitely many $k$.
2. Let $\varepsilon > 0$ and $K \ge 0$. Construct numbers $K \le \kappa_1 < \kappa_2 < \dots < \kappa_m$ such that the sequence $v_k = \frac1m \cdot \#\{ j : \kappa_j < k \}$ satisfies $\big| \sum_k a_{nk} v_k x_k \big| \le \varepsilon$ for all $n \ge 0$.
3. Choose such sequences $v^{(1)}, v^{(2)}, \dots$ with $\varepsilon = 2^{-i}$ and with numbers $K_i \to \infty$. Let $y_k = x_k \sum_{i \ge 1} v_k^{(i)}$. Show that $(y_k)$ is unbounded, and that the $K_i$ can be chosen such that $\sum_k |a_{nk} y_k| < \infty$ for each $n$.
4. Show that $\sum_k a_{nk} y_k \to 0$ as $n \to \infty$.
:::

::: hint
In step 2 the row $n$ sees the jump at $\kappa_j$ in one of three ways. Its weight lies almost completely to the right of $\kappa_j$, or almost completely to the left, or it is spread on both sides. Choose the $\kappa_j$ so far apart that each row is spread for at most one $j$.
:::

::: exercise exr:smby-zeta-3 {level=2 compute=true}
Let $\eta(x) = (1 - x^2)^7$ for $0 \le x < 1$ and $\eta(x) = 0$ for $x \ge 1$. For integers $N \ge 1$ let $r_N = \sum_{n \ge 1} n^3 \eta(\frac nN) - N^4 \int_0^\infty x^3 \eta(x) \, dx$.

1. Show that the integral is $\frac{1}{144}$.
2. Use the Euler-Maclaurin formula to show that $r_N = \frac{1}{120} + \frac{1}{36 N^2} + O(\frac{1}{N^4})$. Why is the constant $\zeta(-3)$?
3. Compute $r_N$ for $N = 10, 20, 40$, and remove the term with $\frac{1}{N^2}$ by the combination $\frac{4 r_{2N} - r_N}{3}$.
:::

::: exercise exr:smby-lean {level=2 lean=true}
Let $s_n \to s$ be a convergent sequence of real numbers. Prove in Lean that the means $\frac{1}{n + 1} \sum_{k \le n} s_k$ tend to $s$. The theorem `Filter.Tendsto.cesaro` of Mathlib has the means $\frac1n \sum_{k < n} s_k$, so the index must be moved by one.
:::

## Talk about it

- Two people disagree about the series $1 - 1 + 1 - 1 + \cdots$. One says that it has no sum, and the other one says that its sum is $\frac12$. What must each of them add to the sentence to make it true?
- You find the equation $1 + 2 + 3 + \cdots = -\frac{1}{12}$ in a video. Explain in three minutes what is wrong with it, and which two true statements are behind it. Use @fig:smby-parabola.
- A stronger method sums more series. Why do we not always use the strongest method that we know? Think of the speed for convergent series (@ex:smby-jump), and of what a sum by a strong method says about the partial sums.
