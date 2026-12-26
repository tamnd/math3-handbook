---
title: Solutions
---

## Check yourself

::: answer chk:smby-opening
1. Let $S$ be the sum. The series without its first term is $-2$ times the series, so $S - 1 = -2S$ and $S = \frac13$.
2. Without its first term the series is the same series. So a sum $S$ would satisfy $S - 1 = S$.
3. The partial sums are $1, 0, 0, 1, 0, 0, \dots$, and their means tend to $\frac13$. So zeros in other places give a third value.
:::

::: answer chk:smby-matrix
1. For every $c$. The absolute row sums are $|c| + |1 - c|$, each column has at most two entries that are not 0, and the row sums are 1.
2. Condition 1 holds, with $C = 2$. Condition 2 fails in column 0, and the null sequence $1, 0, 0, \dots$ has $t_n = 1$ for $n \ge 1$. Condition 3 fails, since the row sums are 2, and the constant sequence $1$ has $t_n = 2$.
3. The first inequality is $\frac{k_{j-1} + 1}{n_j + 1} \le \frac18$. If we take $k_j = n_j$, then block $j$ is at least 7 times as long as all blocks before it together. The third inequality allows $k_j + 1 \ge \frac78 (n_j + 1)$, and then the factor is at least 6.
:::

::: answer chk:smby-cesaro-order
1. The numbers are $1, \frac32, \frac{15}{8}, \frac{35}{16}$. For the convolution, $A_n^{-1/2} = 1, \frac12, \frac38$ for $n = 0, 1, 2$. The sum is $\frac38 + \frac12 \cdot \frac12 + \frac38 = 1 = A_2^0$.
2. The series is summable $(C, 1)$ to the same sum. So $a_n = o(n)$.
3. For $k > -1$ all $A_n^k$ are positive, so the weights $w_n(x)$ are positive, and their absolute values have the sum 1. And $(1 - x)^{k+1} \to 0$ needs $k + 1 > 0$. This is the reason why each weight tends to 0.
:::

::: answer chk:smby-abel
1. The terms are $(-1)^{n-1} (3n - 2)$. The sum is $3 \cdot \frac14 - 2 \cdot \frac12 = -\frac14$.
2. It is $h_2(1) = 0$. In @eq:smby-abel-powers this is $(2^3 - 1) \frac{B_3}{3} = 0$.
3. For $\operatorname{Re} s \le 0$ and $x \ne 0$ the integral with $h_0$ does not converge at $t = 0$, because $h_0(x) \ne 0$ and $t^{s-1}$ is not integrable there. The factor $t^{s+m-1}$ is integrable for $\operatorname{Re} s + m > 0$. We take $\operatorname{Re} s + m > 1$, since then the integrand is also bounded.
:::

::: answer chk:smby-borel
1. Here $a(t) = \sum \frac{(-t)^n}{n!} + \sum \frac{n (-t)^n}{n!} = (1 - t) e^{-t}$. The Borel sum is $\int_0^\infty (1 - t) e^{-2t} \, dt = \frac12 - \frac14 = \frac14$, the same as the Abel sum.
2. $\operatorname{Re} i = 0 < 1$, so the first series has the Borel sum $\frac{1}{1 - i} = \frac{1 + i}{2}$. The second one has $\operatorname{Re} z = 1$, and it has no Borel sum.
3. By @eq:smby-borel-forms it is $\sin(e^T) + I(T)$. The integral $I(T)$ converges and $\sin(e^T)$ has no limit, so the sum of the two has none.
:::

::: answer chk:smby-euler
1. The rows are $0, 1, \frac12, \frac56$, then $\frac12, \frac34, \frac23$, then $\frac58, \frac{17}{24}$, then $\frac23$. The first numbers of the rows are $E_0 = 0$, $E_1 = \frac12$, $E_2 = \frac58$ and $E_3 = \frac23$.
2. The condition $|z + 1| < 2$ means $-3 < z < 1$. So $\sum (-4)^n$ is not summable $(E, 1)$. It is summable $(E, 2)$, because $|-4 + 2| = 2 < 3$.
3. For $c_k = (-x)^k$ the terms are $b_m = \frac23 \big( \frac{1 - 2x}{3} \big)^m$, and $1 - \frac{1 - 2x}{3} = \frac23 (1 + x)$. So the error is $\int_0^1 \frac{w(x)}{1 + x} \big( \frac{1 - 2x}{3} \big)^n \, dx$. Its absolute value is at most $3^{-n} a_0$, since $|1 - 2x| \le 1$ on $[0, 1]$. For odd $n$ the error need not be $\ge 0$.
:::

::: answer chk:smby-kernel
1. The function $\cos t$ has no bounded variation on $[0, \infty)$, and it does not tend to 0. The second function is not continuous at 0. It gives every series the sum $a_0$.
2. Yes, it decreases from 1 to 0. The sum is $1 - 0.36788 + 0.01832 - 0.00012 = 0.650$.
3. It is $\frac{1}{N + 1} \sum_{n=0}^{N} s_n$, because $a_n$ occurs in $s_n, \dots, s_N$, that is, $N + 1 - n$ times.
:::

::: answer chk:smby-norlund
1. For $n \ge 1$ they are the means of neighbors $\frac{s_{n-1} + s_n}{2}$. They give $\frac12$, as $(C, 1)$ does, and as @thm:smby-norlund-consistent demands.
2. No. We have $P_n = n! \big( 1 + \frac1n + \frac{1}{n(n-1)} + \cdots \big)$, and $\frac{p_n}{P_n} \to 1$.
3. $r_n = n + 1$ and $R_n = \frac{(n + 1)(n + 2)}{2}$. This is the method $(C, 2)$.
:::

::: answer chk:smby-cutoff
1. The Euler-Maclaurin formula gives $N \int_0^\infty \eta \, dx - \frac12 + O(\frac1N)$, because the sum starts at $n = 1$ and half of $\eta(0) = 1$ is missing. And $\zeta(0) = -\frac12$.
2. Yes. For $0 < x < 1$ we have $\sum_{n \ge 0} a_n x^n - a_0 = x \sum_{n \ge 0} a_{n+1} x^n$, and one side converges exactly if the other one does. As $x \to 1-$ the factor $x$ tends to 1. So one series has the Abel sum $s$ exactly if the other one has $s - a_0$.
3. Without its first term the series is $-2 + 3 - 4 + \cdots$. A combination of the two gives $1 - 1 + 1 - \cdots$ up to a sign, and this series has the sum $\frac12$. There is no contradiction.
:::

::: answer chk:smby-link-ergodic
1. The orbit is $0, \frac13, \frac23, 0, \dots$ with the values $1, 1, 0, 1, \dots$ So the limit is $\frac23$, and $\int f = \frac12$. The rotation by $\frac13$ is not ergodic.
2. No. Let $b_n$ be the sequence of @exr:smby-doubling-blocks, and let $s_{2n} = b_n$ and $s_{2n+1} = 1 - b_n$. Then $s_{2n} + s_{2n+1} = 1$, so the means of $(s_n)$ tend to $\frac12$, but the means of $(b_n)$ have no limit.
:::

## Solutions

::: solution exr:smby-odd-numbers
1. The series is $2x \cdot \sum_{n \ge 1} n (-1)^n x^{n-1} + \sum_{n \ge 0} (-x)^n = -\frac{2x}{(1 + x)^2} + \frac{1}{1 + x} = \frac{1 - x}{(1 + x)^2}$. The limit for $x \to 1-$ is 0.
2. By induction $s_n = (-1)^n (n + 1)$. These are the terms of @ex:smby-alternating, so $s_0 + \dots + s_n$ is $\frac n2 + 1$ for even $n$ and $-\frac{n + 1}{2}$ for odd $n$. The means of order 1 have the limit points $\frac12$ and $-\frac12$. The series is not summable $(C, 1)$. This also follows from @prop:smby-cesaro-growth, since $2n + 1$ is not $o(n)$.
:::

::: solution exr:smby-negative-entries
1. The entries are $a_{nk} = \frac{2}{n + 1}$ for $k < n$, $a_{nn} = \frac{2}{n + 1} - 1$ and $a_{nk} = 0$ for $k > n$. The absolute row sums are at most $2 + 1 = 3$. Each column tends to 0. The row sums are $2 - 1 = 1$. By @thm:smby-silverman-toeplitz the matrix is regular.
2. Among $s_0, \dots, s_n$ at most $\log_2 n + 1$ numbers are 1 (for $n \ge 1$), so $\sigma_n \to 0$. For $n = 2^j$ we get $t_n = 2 \sigma_n - 1 \to -1$. Since $\sigma_n \ge 0$ and $s_n \le 1$, no $t_n$ is less than $-1$. So $\liminf t_n = -1$, although $\liminf s_k = 0$. The entries on the diagonal are negative for $n \ge 2$.
:::

::: solution exr:smby-first-mean
1. $A_n^1 = n + 1$ and $\frac{A_{n-j}^1}{A_n^1} = \frac{n + 1 - j}{n + 1}$. This is the first formula. The term $a_j$ occurs in $s_j, \dots, s_n$, and these are $n + 1 - j$ of the partial sums $\sigma_0^0, \dots, \sigma_n^0$. So the mean of these sums has the same coefficients.
2. $\sigma_n^0 = 2 - 2^{-n}$, and $\sigma_n^1 = \frac{1}{n + 1} \sum_{j \le n} (2 - 2^{-j}) = 2 - \frac{2 - 2^{-n}}{n + 1}$. For $n = 9$ the errors are $2^{-9} = 0.00195$ and $\frac{2 - 2^{-9}}{10} = 0.19980$. The mean remembers the first partial sums for a long time.
:::

::: solution exr:smby-product
1. Let $u = Bs$ and $t = Au$. All sums are finite, so $t_n = \sum_j a_{nj} \sum_k b_{jk} s_k = \sum_k \big( \sum_j a_{nj} b_{jk} \big) s_k$. Row $n$ of $AB$ is finite too, because only finitely many rows of $B$ occur in it. If $s_k \to s$, then $u_j \to s$ and $t_n \to s$. So $AB$ is regular.
2. If $u = Bs$ tends to $s$, then $Au$ tends to $s$, because $A$ is regular.
3. $AB$ takes the means $\sigma_{2n} = \frac{n + 1}{2n + 1} \to \frac12$. $BA$ takes the means of $s_0, s_2, s_4, \dots$, which are all 1, and gives 1. So the order matters.
:::

::: solution exr:smby-weighted-mean
1. The entries $a_{nk} = \frac{p_k}{P_n}$ for $k \le n$ are $\ge 0$ and have the row sum 1. So the method is regular exactly if each column tends to 0. Column 0 is $\frac{p_0}{P_n}$ with $p_0 > 0$, so $P_n \to \infty$ is necessary. If $P_n \to \infty$, then $\frac{p_k}{P_n} \to 0$ for each $k$. For $p_n = 2^n$ the weighted means are regular and the Nörlund means are not. For $p_n = 2^{-n}$ it is the other way round.
2. Write $s_k = (k + 1) \sigma_k - k \sigma_{k-1}$. Then
$$ \sum_{k=0}^{n} \frac{s_k}{k + 1} = \sum_{k=0}^{n} \sigma_k - \sum_{k=0}^{n-1} \frac{k + 1}{k + 2} \sigma_k = \sigma_n + \sum_{k=0}^{n-1} \frac{\sigma_k}{k + 2} . $$
After division by $P_n$ this is a mean of $\sigma_0, \dots, \sigma_n$ with weights $\ge 0$. The sequence with all $s_k = 1$ shows that the weights have the sum 1. Each column tends to 0, since $P_n \to \infty$. So the matrix is regular, and the means tend to $s$.
:::

::: solution exr:smby-cosines
1. Let $z = e^{i\theta} \ne 1$. For $0 \le x < 1$ the sum $\sum z^n x^n = \frac{1}{1 - xz}$ tends to $\frac{1}{1 - z}$. We have $\frac{1}{1 - z} = \frac{1 - \cos\theta + i \sin\theta}{2 - 2 \cos\theta} = \frac12 + \frac i2 \cot \frac\theta2$. The term $n = 0$ is 1. So the Abel sums are $\sum_{n \ge 1} \cos n\theta = -\frac12$ and $\sum_{n \ge 1} \sin n\theta = \frac12 \cot \frac\theta2$.
2. $s_n = \frac{1 - z^{n+1}}{1 - z}$, so
$$ \sigma_n = \frac{1}{1 - z} - \frac{1}{n + 1} \cdot \frac{z + z^2 + \dots + z^{n+1}}{1 - z} = \frac{1}{1 - z} - \frac{z (1 - z^{n+1})}{(n + 1)(1 - z)^2} . $$
Since $|1 - z^{n+1}| \le 2$, the bound follows.
3. For $\theta = 0$ all terms of the cosine series are 1. This series is not summable by Abel's method, see @pit:smby-abel-positive. The sine series has the terms 0 and the sum 0.
:::

::: solution exr:smby-doubling-blocks
1. The block with number $m$ has the $2^m$ indices $2^m, \dots, 2^{m+1} - 1$. For $m = 2j$ there are $1 + 4 + \dots + 4^j = \frac{4^{j+1} - 1}{3}$ ones up to $n = 2^{m+1} - 1$, so $\sigma_n = \frac{4^{j+1} - 1}{3 \cdot 2 \cdot 4^j} \to \frac23$. For $m = 2j + 1$ the number of ones is the same and $n + 1 = 4^{j+1}$, so $\sigma_n \to \frac13$.
2. In a block of ones the means increase, and in a block of zeros they decrease or stay 0. So for large $n$ they lie between numbers that tend to $\frac13$ and $\frac23$, and no other limit point is possible. Since $|\sigma_n - \sigma_{n-1}| \le \frac{1}{n + 1}$, the steps tend to 0. The means go from near $\frac13$ to near $\frac23$ infinitely often, so they come arbitrarily close to each number between them, again and again.
3. The sum of $\frac{1}{k + 1}$ over block $m$ is $\ln 2 + O(2^{-m})$. So up to the end of block $M$ we have $\sum \frac{s_k}{k + 1} = \frac M2 \ln 2 + O(1)$ and $P_n = M \ln 2 + O(1)$. Inside a block both sums change by at most 1. So the quotient tends to $\frac12$.
:::

::: solution exr:smby-abel-not-cesaro
1. The function is holomorphic on $\mathbb{C} \setminus \{-1\}$, so its power series converges for $|x| < 1$, and $f(x) \to f(1) = e^{1/2}$ as $x \to 1-$.
2. We have $(n + 1)^K \le K! \, A_n^K$, since $A_n^K = \frac{(n + 1)(n + 2) \cdots (n + K)}{K!}$. So @eq:smby-generating gives $|f(x)| \le \sum |a_n| |x|^n \le C K! \, (1 - |x|)^{-K-1}$. For $x = -1 + \delta$ with $0 < \delta < 1$ this says $e^{1/\delta} \le C K! \, \delta^{-K-1}$. This is false for small $\delta$, because the exponential function grows faster than each power of $\frac1\delta$.
3. If $\sum a_n$ is summable $(C, k)$, it is summable $(C, K)$ for each integer $K \ge \max(k, 0)$ by @thm:smby-cesaro-inclusion. Then $a_n = o(n^K)$ by @prop:smby-cesaro-growth, and $|a_n| \le C (n + 1)^K$ for all $n$ with some $C$. Step 2 excludes this.
:::

::: solution exr:smby-cauchy-product
1. The number $C_0 + \dots + C_n$ is the coefficient of $x^n$ in $\frac{1}{(1 - x)^2} \sum c_k x^k = \frac{\sum a_k x^k}{1 - x} \cdot \frac{\sum b_k x^k}{1 - x}$, as an identity of formal power series. The two factors have the coefficients $A_j$ and $B_j$.
2. Write $A_j = A + \alpha_j$ with $\alpha_j \to 0$, and let $|B_j| \le H$. Then
$$ \frac{C_0 + \dots + C_n}{n + 1} = A \cdot \frac{B_0 + \dots + B_n}{n + 1} + \frac{1}{n + 1} \sum_{j=0}^{n} \alpha_j B_{n-j} . $$
The first part tends to $AB$, since the Cesàro means are regular. The second part is at most $\frac{H}{n + 1} \sum_{j \le n} |\alpha_j|$, and this tends to 0 for the same reason. If $\sum c_n$ converges, its sum is also its $(C, 1)$ sum, so it is $AB$.
3. The factor is $\sum_{n \ge 1} (-1)^{n-1} n^{-1/2} = 0.6048986$ by @ex:smby-abel-half. Its square is $0.3659$.
:::

::: solution exr:smby-lambert
1. Let $p_1, \dots, p_r$ be the different primes that divide $m$, with $r \ge 1$. The divisors $d$ with $\mu(d) \ne 0$ are the products of some of them. There are $\binom rj$ products of $j$ primes, so the sum is $\sum_j \binom rj (-1)^j = (1 - 1)^r = 0$.
2. Put $x = e^{-\varepsilon}$ and $a_n = \frac{\mu(n)}{n}$. With $\varphi(t) = \frac{t}{e^t - 1}$ the mean is $\sum a_n \varphi(n \varepsilon) = \varepsilon \sum_{n \ge 1} \mu(n) \frac{x^n}{1 - x^n}$. We expand $\frac{x^n}{1 - x^n} = \sum_{j \ge 1} x^{nj}$. The double series converges absolutely, because $\sum_n \frac{x^n}{1 - x^n} \le \frac{1}{1 - x} \sum_n x^n < \infty$. We collect the terms with $nj = m$ as in @eq:smby-lambert-series, and step 1 leaves only $m = 1$. So the mean is $\varepsilon x = \varepsilon e^{-\varepsilon}$. It tends to 0, and this is the sum by Lambert's method.
3. By @thm:smby-cutoff-regular the sum would be 0. That the series converges is a form of the prime number theorem, and it does not follow from this calculation.
:::

::: solution exr:smby-log-means
1. For $n \le x \le n + 1$ we have $|x^{-1+it} - n^{-1+it}| \le \int_n^{n+1} |{-1} + it| \, u^{-2} \, du \le |{-1} + it| \, n^{-2}$. So $\sum_{n \le N} n^{-1+it}$ differs from $\int_1^{N+1} x^{-1+it} \, dx = \frac{(N + 1)^{it} - 1}{it}$ by at most $|{-1} + it| \sum n^{-2}$. The integral has an absolute value of at most $\frac{2}{|t|}$. So the sums are bounded.
2. A bounded number divided by $\ln N$ tends to 0.
3. For $n \le x \le n + 1$ we have $|x^{it} - n^{it}| \le \frac{|t|}{n}$. So $\sum_{n \le N} n^{it}$ is $\int_1^N x^{it} \, dx + O(\ln N) = \frac{N^{1+it}}{1 + it} + O(\ln N)$ for $N \ge 2$. Division by $N$ gives the formula. The numbers $N^{it} = e^{it \ln N}$ lie on the unit circle. Their angles $t \ln N$ are unbounded, and their steps tend to 0, so each point of the circle is a limit point. The means have no limit.
:::

::: hint exr:smby-euler-composition
Compare the coefficient of $s_j$ on both sides, and use $\binom nk \binom kj = \binom nj \binom{n - j}{k - j}$.
:::

::: solution exr:smby-euler-composition
1. The coefficient of $s_j$ in the $(E, q)$ mean with the index $n$ of the $(E, r)$ means is
$$ \sum_{k=j}^{n} \frac{1}{(1 + q)^n} \binom nk q^{n-k} \frac{1}{(1 + r)^k} \binom kj r^{k-j} = \frac{\binom nj}{(1 + q)^n (1 + r)^j} \sum_{k=j}^{n} \binom{n-j}{k-j} q^{n-k} \Big( \frac{r}{1 + r} \Big)^{k-j} . $$
The last sum is $\big( q + \frac{r}{1 + r} \big)^{n-j} = \frac{(q + qr + r)^{n-j}}{(1 + r)^{n-j}}$ by the binomial theorem. With $Q = q + r + qr$ we have $1 + Q = (1 + q)(1 + r)$. So the coefficient is $\frac{1}{(1 + Q)^n} \binom nj Q^{n-j}$, as we want.
2. Let $p = \frac{r - q}{1 + q} > 0$. Then $p + q + pq = r$. So the $(E, r)$ means are the $(E, p)$ means of the $(E, q)$ means. The method $(E, p)$ is regular, so if the $(E, q)$ means tend to $s$, the $(E, r)$ means tend to $s$ too.
3. $Q = 1 + 1 + 1 = 3$. For the geometric series, one step with $(E, 1)$ turns $z^k$ into $\big( \frac{z + 1}{2} \big)^n$, and two steps give $\frac12 \big( \frac{z + 1}{2} + 1 \big) = \frac{z + 3}{4}$. The condition is $|z + 3| < 4$, the disc of $(E, 3)$.
:::

::: solution exr:smby-euler-borel
1. Put $t_k = (1 + q)^{-k} \sum_j \binom kj q^{k-j} s_j$ into the right side. The coefficient of $s_j$ is $\binom nj \sum_{k=j}^{n} \binom{n-j}{k-j} (-q)^{n-k} q^{k-j} = \binom nj (q - q)^{n-j}$. This is 1 for $j = n$ and 0 for $j < n$. So the formula is true. The means converge, so $|t_k| \le H$ for all $k$, and $|s_n| \le H (1 + 2q)^n$. Then $|a_n| \le |s_n| + |s_{n-1}| \le 2H (1 + 2q)^n$, with $s_{-1} = 0$. So $\sum \frac{|a_n| t^n}{n!} \le 2H e^{(1 + 2q) t} < \infty$.
2. All series converge absolutely, by the bounds in step 1. We multiply two of them with @thm:cauchy-product:
$$ e^{qu} \sum_{n=0}^{\infty} \frac{s_n u^n}{n!} = \sum_{n=0}^{\infty} \frac{u^n}{n!} \sum_{k=0}^{n} \binom nk q^{n-k} s_k = \sum_{n=0}^{\infty} \frac{((1 + q) u)^n}{n!} t_n . $$
Multiply by $e^{-(1+q) u}$.
3. The right side in step 2 is the mean of $(t_n)$ with Poisson weights of the parameter $T = (1 + q) u$. We saw in the proof of @thm:smby-borel-regular that such means tend to $s$ if $t_n \to s$. So $e^{-u} S(u) \to s$, and the exponential form of Borel's method gives the sum $s$. By the first point after @eq:smby-borel-forms the series is Borel summable to $s$.
4. By step 1 a series with terms that grow faster than each $R^n$ is not summable $(E, q)$. Take $a(t) = e^{-t^2}$, that is, $a_{2m} = (-1)^m \frac{(2m)!}{m!}$ and $a_{2m+1} = 0$. Then $\int_0^\infty e^{-t} e^{-t^2} \, dt$ converges, and $|a_{2m}| \ge m!$.
:::

::: solution exr:smby-holder-means
Let $S_n^1 = (n + 1) \sigma_n$ and $S_n^2 = \sum_{m \le n} S_m^1 = \frac{(n + 1)(n + 2)}{2} \sigma_n^2$.

1. Let $D_m = \sigma_0 + \dots + \sigma_m = (m + 1) h_m$. Summation by parts gives
$$ S_n^2 = \sum_{m=0}^{n} (m + 1) (D_m - D_{m-1}) = (n + 1) D_n - \sum_{m=0}^{n-1} D_m , \qquad D_{-1} = 0 . $$
Divide by $\frac{(n + 1)(n + 2)}{2}$.
2. We have $\sigma_m = \frac{S_m^2 - S_{m-1}^2}{m + 1}$ with $S_{-1}^2 = 0$. Summation by parts gives
$$ (n + 1) h_n = \sum_{m=0}^{n} \sigma_m = \frac{S_n^2}{n + 1} + \sum_{m=0}^{n-1} S_m^2 \Big( \frac{1}{m + 1} - \frac{1}{m + 2} \Big) = \frac{n + 2}{2} \sigma_n^2 + \frac12 \sum_{m=0}^{n-1} \sigma_m^2 . $$
3. Let $\sigma_n^2 \to s$. In step 2 the first part tends to $\frac s2$. The second part is $\frac{n}{2(n + 1)}$ times the mean of $\sigma_0^2, \dots, \sigma_{n-1}^2$, so it tends to $\frac s2$ too. Hence $h_n \to s$. Now let $h_n \to s$. In step 1 the first part tends to $2s$. The numbers $m + 1$ for $0 \le m \le n - 1$ have the sum $\frac{n(n + 1)}{2}$. So the second part is $-\frac{n}{n + 2}$ times a weighted mean of $h_0, \dots, h_{n-1}$ with the weights $m + 1$. It tends to $-s$ by @exr:smby-weighted-mean. Hence $\sigma_n^2 \to 2s - s = s$.
:::

::: solution exr:smby-tauberian-needed
1. The values $1$ and $-1$ occur infinitely often. The number $m$ belongs to the $2m + 1$ indices $m^2 \le n < (m + 1)^2$. Let $M = \lfloor \sqrt n \rfloor$. The full blocks before $M^2$ have the sum $\sum_{m < M} (-1)^m (2m + 1) = (-1)^{M-1} M$ (@exr:smby-odd-numbers), and the last block adds at most $2M + 1$ in absolute value. So $|s_0 + \dots + s_n| \le 3M + 1$ and $n + 1 > M^2$. The means tend to 0.
2. For $n = m^2$ with $m \ge 1$ the sign changes, so $|a_n| = 2$ and $n |a_n| = 2m^2$.
:::

::: hint exr:smby-mazur-orlicz
In step 2 the row $n$ sees the jump at $\kappa_j$ in one of three ways. Its weight lies almost completely to the right of $\kappa_j$, or almost completely to the left, or it is spread on both sides. Choose the $\kappa_j$ so far apart that each row is spread for at most one $j$.
:::

::: solution exr:smby-mazur-orlicz
1. Let $A$ sum the bounded divergent sequence $(x_k')$ to $s$, and let $x_k = x_k' - s$. This sequence is bounded and divergent. Since the row sums tend to 1, $z_n \to s - s \cdot 1 = 0$. The sequence $(x_k)$ does not tend to 0. So there is a $\delta > 0$ with $|x_k| \ge \delta$ for infinitely many $k$.
2. Let $\varepsilon' = \frac\varepsilon4$, and choose an integer $m \ge \frac{2 C H}{\varepsilon}$. For the sequence that is $x_k$ for $k > \kappa$ and 0 for $k \le \kappa$, the transform is
$$ g_n(\kappa) = \sum_{k > \kappa} a_{nk} x_k = z_n - \sum_{k \le \kappa} a_{nk} x_k , \qquad \text{so} \quad \sum_{k=0}^{\infty} a_{nk} v_k x_k = \frac1m \sum_{j=1}^{m} g_n(\kappa_j) . $$
Let $\kappa_1 = K$. If $\kappa_j$ is chosen, choose $N_j$ (larger than $N_{j-1}$) with $|z_n| \le \varepsilon'$ and $H \sum_{k \le \kappa_j} |a_{nk}| \le \varepsilon'$ for all $n > N_j$. This is possible, because each column tends to 0. Then choose $\kappa_{j+1} > \kappa_j$ with $H \sum_{k > \kappa_{j+1}} |a_{nk}| \le \varepsilon'$ for the finitely many rows $n \le N_j$.

    Fix a row $n$. If $n > N_j$, the second formula for $g_n$ gives $|g_n(\kappa_j)| \le 2 \varepsilon'$. If $j \ge 2$ and $n \le N_{j-1}$, the first formula gives $|g_n(\kappa_j)| \le \varepsilon'$. Since the $N_j$ increase, at most one $j$ is left, the one with $N_{j-1} < n \le N_j$ (or $n \le N_1$ for $j = 1$). For it $|g_n(\kappa_j)| \le CH$. So the mean over $j$ is at most $\frac{CH}{m} + 2 \varepsilon' \le \frac\varepsilon2 + \frac\varepsilon2 = \varepsilon$.
3. Choose $K_i \ge i$ so large that $\sum_{k > K_i} |a_{nk}| \le 2^{-i}$ for the rows $n \le i$, and let $v^{(i)}$ be the sequence of step 2 for $\varepsilon = 2^{-i}$ and $K = K_i$. It is 0 for $k \le K_i$, it lies in $[0, 1]$, and it is 1 for all large $k$. So $u_k = \sum_i v_k^{(i)}$ is a finite sum for each $k$, and $u_k \to \infty$. For infinitely many $k$ we have $|y_k| \ge \delta u_k$, so $(y_k)$ is unbounded. For fixed $n$ we use Tonelli's theorem for sums:
$$ \sum_{k=0}^{\infty} |a_{nk}| u_k = \sum_{i=1}^{\infty} \sum_{k=0}^{\infty} |a_{nk}| v_k^{(i)} \le \sum_{i < n} C + \sum_{i \ge \max(n, 1)} 2^{-i} < \infty . $$
4. By the last bound we may exchange the sums, and $\sum_k a_{nk} y_k = \sum_{i \ge 1} G_n^{(i)}$ with $G_n^{(i)} = \sum_k a_{nk} v_k^{(i)} x_k$. By step 2, $|G_n^{(i)}| \le 2^{-i}$ for all $n$. For fixed $i$ the sequence $v^{(i)} x$ differs from $x$ in finitely many places. So $G_n^{(i)} - z_n$ is a combination of finitely many columns, and $G_n^{(i)} \to 0$ as $n \to \infty$. The series over $i$ converges uniformly in $n$ (@prop:nsp-m-test), so we may take the limit term by term, and $\sum_k a_{nk} y_k \to 0$.
:::

::: solution exr:smby-zeta-3
1. With $u = x^2$ it is $\frac12 \int_0^1 u (1 - u)^7 \, du = \frac12 \mathrm{B}(2, 8) = \frac12 \cdot \frac{1! \, 7!}{9!} = \frac{1}{144}$.
2. On $[0, N]$ the function $f(x) = x^3 (1 - \frac{x^2}{N^2})^7$ is a polynomial, $f(x) = x^3 - \frac{7 x^5}{N^2} + \cdots$ We use the formula of Euler and Maclaurin on this interval. At $x = N$ all derivatives up to the order 6 are 0. At $x = 0$ we have $f(0) = f'(0) = 0$, $f'''(0) = 6$ and $f^{(5)}(0) = -\frac{840}{N^2}$. So the terms with $B_4$ and $B_6$ are
$$ -\frac{B_4}{4!} \cdot 6 = \frac{1}{120} , \qquad -\frac{B_6}{6!} \cdot \Big( -\frac{840}{N^2} \Big) = \frac{1}{42 \cdot 720} \cdot \frac{840}{N^2} = \frac{1}{36 N^2} . $$
The term with $B_8$ and the remainder contain $f^{(7)}$ at the ends and $\int_0^N |f^{(8)}| \, dx$. Since $f(x) = N^3 g(\frac xN)$ with a fixed polynomial $g$, both are $O(N^{-4})$. The constant comes from $B_4$ in the same way as $\zeta(-3) = -\frac{B_4}{4} = \frac{1}{120}$ in @prop:gz-zeta-bernoulli.
3. The values are $r_{10} = 0.0086562$, $r_{20} = 0.0084064$ and $r_{40} = 0.0083509$. The combinations are $0.0083231$ from the first two and $0.0083324$ from the last two. The value $\frac{1}{120}$ is $0.0083333$.
:::

::: solution exr:smby-lean
The theorem of Mathlib gives the limit of $\frac1n \sum_{k < n} s_k$. We compose it with the map $n \mapsto n + 1$, which tends to infinity.

```lean
import Mathlib.Analysis.Asymptotics.SpecificAsymptotics

open Filter Topology

theorem mean_tendsto (s : ℕ → ℝ) (l : ℝ) (h : Tendsto s atTop (𝓝 l)) :
    Tendsto (fun n : ℕ => 1 / ((n : ℝ) + 1) * ∑ k ∈ Finset.range (n + 1), s k)
      atTop (𝓝 l) := by
  have h1 := h.cesaro.comp (tendsto_add_atTop_nat 1)
  refine h1.congr fun n => ?_
  simp [one_div]
```
:::
