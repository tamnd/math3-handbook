---
title: Solutions
---

## Check yourself

::: answer chk:cpl-monotone
1. Yes, it is strictly decreasing from $a_1 = \tfrac12$. Over a common denominator,
$$ a_n - a_{n+1} = \frac{n((n+1)^2 + 1) - (n+1)(n^2 + 1)}{(n^2 + 1)((n+1)^2 + 1)} = \frac{n^2 + n - 1}{(n^2 + 1)((n+1)^2 + 1)} > 0 . $$
2. $x_1 = 2$, $x_2 = \tfrac74 = 1.75$, $x_3 = \tfrac{97}{56} \approx 1.73214$. Compare $\sqrt{3} \approx 1.73205$.
3. By induction $a_n < 4$: if $a_n < 4$, then $a_{n+1} < (4 + 4)/2 = 4$. Then $a_{n+1} - a_n = (4 - a_n)/2 > 0$, so the sequence increases. It converges by @thm:monotone-convergence, and the limit satisfies $L = (L + 4)/2$, so $L = 4$.
:::

::: answer chk:cpl-number-e
1. $e_2 = \tfrac94 = 2.25$, $e_3 = \tfrac{64}{27} \approx 2.370$, $f_3 = \tfrac{256}{81} \approx 3.160$, $f_2 = \tfrac{27}{8} = 3.375$.
2. $3/n < 10^{-4}$ for $n > 30000$, so $n = 30001$ is enough.
3. For $n = 1$ the term $f_{n-1} = f_0$ is not defined, since it contains $1/0$; also $n^2 - 1 = 0$.
:::

::: answer chk:cpl-subsequences
1. Yes, with $n_k = 2k + 1$. Yes, with $n_k = k^2$. No, the index 2 is used twice.
2. $a_{4k+1} = \sin(2k\pi + \pi/2) = 1$ and $a_{4k+3} = \sin(2k\pi + 3\pi/2) = -1$.
3. For $1/n$ every term is a peak, since $1/m > 1/n$ for $n > m$. For $a_n = n$ no term is a peak.
:::

::: answer chk:cpl-cauchy
1. There is an $\varepsilon > 0$ such that for every $N$ there are $m, n \ge N$ with $\lvert a_m - a_n \rvert \ge \varepsilon$.
2. $N = 100$. For $m, n \ge 100$ both $1/m$ and $1/n$ lie in $(0, \tfrac1{100}]$, so they differ by less than $\tfrac1{100}$.
3. $\lvert a_{n+1} - a_n \rvert = 1/3^n$, so the proposition applies with $C = 1$ and $r = \tfrac13$. It gives $\lvert a_5 - L \rvert \le 3^{-5} / (1 - \tfrac13) = \tfrac{1}{162}$. In fact $L = -\tfrac14$ and $a_5 = -\tfrac{20}{81}$, so the error is $\tfrac{1}{324}$.
:::

::: answer chk:cpl-limsup
1. $\limsup a_n = 1$ and $\liminf a_n = -1$.
2. $\sup_n a_n = a_2 = \tfrac32$ and $\limsup a_n = 1$.
3. No: by condition 1 of @prop:limsup-characterization only finitely many terms exceed $3.01$. Yes, and they must: by condition 2 infinitely many terms exceed $2.99$.
:::

## Exercises

::: solution exr:cpl-recursions
1. The terms are $1, \tfrac73, \tfrac{25}{9}, \tfrac{79}{27}, \dots$. If $a_n < 3$ then $a_{n+1} < (3 + 6)/3 = 3$, so $a_n < 3$ for all $n$. Then $a_{n+1} - a_n = (6 - 2a_n)/3 > 0$. The limit satisfies $L = (L + 6)/3$, so $L = 3$.
2. If $0 \le a_n < 3$ then $0 < a_{n+1} < \sqrt{9} = 3$. Also $a_{n+1}^2 - a_n^2 = 6 + a_n - a_n^2 = (3 - a_n)(2 + a_n) > 0$. The limit satisfies $L^2 = 6 + L$ and $L \ge 0$, so $L = 3$.
3. If $0 < a_n \le \tfrac12$ then $0 < a_{n+1} = a_n \cdot a_n \le \tfrac12 a_n < a_n$. The sequence decreases and is bounded below by 0. The limit satisfies $L = L^2$ and $L \le \tfrac12$, so $L = 0$. In fact $a_n = 2^{-2^{n-1}}$.
:::

::: solution exr:cpl-divergence
1. $a_{2k} = 2k/(2k + 1) \to 1$ and $a_{2k+1} \to -1$.
2. $a_{3k} = \cos(2k\pi) = 1$ and $a_{3k+1} = \cos(2k\pi + 2\pi/3) = -\tfrac12$.
3. $a_{8k} = 1/(8k) \to 0$ and $a_{8k+2} = 1 + 1/(8k + 2) \to 1$.
4. For odd $n$, $\sin^2(n\pi/2) = 1$, so $a_{2k+1} = 2k + 1$ is not bounded. A convergent sequence is bounded (@prop:convergent-bounded).
:::

::: solution exr:cpl-limsup-compute
1. The even terms $2 - 1/n$ rise toward 2 and the odd terms $-(2 - 1/n)$ fall toward $-2$. So $\sup_n a_n = \limsup a_n = 2$ and $\inf_n a_n = \liminf a_n = -2$, and neither 2 nor $-2$ is a term.
2. The exponent $n(n+1)/2$ is odd for $n = 1, 2$ and even for $n = 3, 4$, and the pattern repeats with period 4. The terms are $-1, -1, 1, 1, -1, -1, \dots$. So $\sup = \limsup = 1$ and $\inf = \liminf = -1$, all attained.
3. The terms are $2, 3, 0, \tfrac54, \tfrac{12}{5}, 0, \tfrac87, \tfrac94, 0, \dots$. The supremum is $a_2 = 3$ and the infimum is 0, both terms. The terms with $r_n = 2$ tend to 2, and every term is at most $2(1 + 1/n)$, so $\limsup a_n = 2$ by @prop:limsup-characterization. The terms with $r_n = 0$ are 0, so $\liminf a_n = 0$.
:::

::: solution exr:cpl-cauchy-check
1. Cauchy: for $m, n \ge N$, $\lvert a_m - a_n \rvert = \lvert 1/m - 1/n \rvert < 1/N$, which is less than $\varepsilon$ when $N > 1/\varepsilon$.
2. Not Cauchy: $\lvert a_{n+1} - a_n \rvert = 2$ for every $n$, so $\varepsilon = 1$ has no $N$.
3. Cauchy: $a_{n+1} - a_n = 1/(n+1)! \le 1/2^n$, since $(n+1)! \ge 2^n$ by induction. Apply @prop:cpl-geometric-steps with $C = 1$ and $r = \tfrac12$.
4. Not Cauchy: $a_{2n} - a_n$ is a sum of $n$ terms, each at least $1/\sqrt{2n}$, so it is at least $\sqrt{n/2} \ge 1/\sqrt{2}$. So $\varepsilon = \tfrac12$ has no $N$.
:::

::: solution exr:cpl-e-variants
1. $(1 + 1/n)^{2n} = e_n^2 \to e^2$.
2. $(1 + 1/n)^{n+5} = e_n (1 + 1/n)^5 \to e \cdot 1 = e$.
3. For $n \ge 2$, $(1 - 1/n)^n = \bigl( n/(n-1) \bigr)^{-n} = \bigl( 1 + 1/(n-1) \bigr)^{-n} = 1/f_{n-1} \to 1/e$.
4. Let $g_n = (1 + 1/(2n))^n$. Then $g_n^2 = (1 + 1/(2n))^{2n} = e_{2n}$, a subsequence of $(e_n)$, so $g_n^2 \to e$ by @prop:cpl-subsequence-limit. By @exr:seq-root-limit, $g_n \to \sqrt{e}$.
:::

::: solution exr:cpl-e-bounds
1. $e > e_6 \approx 2.5216 > 2.5$; the term $e_5 \approx 2.4883$ is not enough. $e < f_5 = (6/5)^6 = 46656/15625 \approx 2.9860 < 3$; the term $f_4 \approx 3.0518$ is not enough.
2. $f_n - e_n = e_n / n < 3/n$, so $n \ge 3000$ is enough. With the exact gap $e_n / n$, the least such $n$ is 2718.
3. Both sequences are strictly monotone, so $e_n < e_{n+1} \le e$ and $e \le f_{n+1} < f_n$. So $e$ differs from every $e_n$ and every $f_n$.
:::

::: solution exr:cpl-heron-compute
1. $3, \tfrac{19}{6}, \tfrac{721}{228}, \tfrac{1039681}{328776}$. Each $p/q$ after the first has $p^2 - 10 q^2 = 1$, so the defects are $-1$, $\tfrac1{36}$, $\tfrac1{51984}$ and $1/108093658176 \approx 9.3 \times 10^{-12}$.
2. $2, \tfrac94, \tfrac{161}{72}, \tfrac{51841}{23184}$, with $p^2 - 5q^2 = 1$ and defects $-1$, $\tfrac1{16}$, $\tfrac1{5184}$ and $1/537497856$.
3. $1, \tfrac{11}{2}, \tfrac{161}{44} \approx 3.659, \tfrac{45281}{14168} \approx 3.196$. Since $x_1 = 1$ is far below $\sqrt{10}$, the number $c/x_1 = 10$ is far above it, and the mean $5.5$ overshoots. Three steps bring the term below $3.2$, and from then on each step squares the error.
4. For $n \ge 2$, $x_n \ge \sqrt{c}$, so $2 x_n \ge 2 \sqrt{c}$ in @eq:cpl-heron-error. For $c = 10$: $x_3 - \sqrt{10} \approx 3.04 \times 10^{-6}$, so $x_4 - \sqrt{10} \le (3.04 \times 10^{-6})^2 / 6.32 \approx 1.5 \times 10^{-12}$. Indeed $x_4 = 3.16227766016984\dots$ and $\sqrt{10} = 3.16227766016838\dots$, so $x_4$ has 11 correct decimals.
:::

::: solution exr:cpl-pell-recursion
1. $0, \tfrac12, \tfrac25, \tfrac5{12}, \tfrac{12}{29}, \tfrac{29}{70}$. It is not monotone: the terms go up, down, up, down.
2. If $0 \le a_n \le \tfrac12$, then $2 \le 2 + a_n \le \tfrac52$ and $\tfrac25 \le a_{n+1} \le \tfrac12$. Next, $a_{n+1} - a_n = \dfrac{1}{2 + a_n} - \dfrac{1}{2 + a_{n-1}} = \dfrac{a_{n-1} - a_n}{(2 + a_n)(2 + a_{n-1})}$, and the denominator is at least 4.
3. By induction $\lvert a_{n+1} - a_n \rvert \le 4^{-(n-1)} \lvert a_2 - a_1 \rvert = 2 \cdot 4^{-n}$. So @prop:cpl-geometric-steps applies with $C = 2$ and $r = \tfrac14$. The limit $L \in [0, \tfrac12]$ satisfies $L(2 + L) = 1$, so $L = \sqrt{2} - 1 \approx 0.41421$. Compare $\tfrac{29}{70} \approx 0.41429$.
:::

::: solution exr:cpl-nested-roots
Let $L = \tfrac12 (1 + \sqrt{1 + 4c})$, the positive root of $L^2 = c + L$. Since $L^2 > c$, $a_1 = \sqrt{c} < L$, and if $a_n < L$ then $a_{n+1} = \sqrt{c + a_n} < \sqrt{c + L} = L$. Next $a_2 = \sqrt{c + \sqrt{c}} > a_1$, and if $a_n > a_{n-1}$ then $a_{n+1} = \sqrt{c + a_n} > \sqrt{c + a_{n-1}} = a_n$. So the sequence increases and is bounded by $L$. Its limit $M$ satisfies $M^2 = c + M$ and $M \ge \sqrt{c} > 0$, so $M = L$. For $c = 6$ the limit is 3, and for $c = 12$ it is 4.
:::

::: solution exr:cpl-subsequence-tests
1. Let $(a_n)$ increase and $a_{n_k} \to L$. The subsequence increases, so $a_{n_k} \le L$ for all $k$. For each $n$ there is a $k$ with $n_k \ge n$, and then $a_n \le a_{n_k} \le L$. So $(a_n)$ is bounded above and converges by @thm:monotone-convergence. Its limit equals the limit $L$ of the subsequence, by @prop:cpl-subsequence-limit.
2. Suppose $a_n \not\to L$. Then there is an $\varepsilon > 0$ with $\lvert a_n - L \rvert \ge \varepsilon$ for infinitely many $n$. These terms form a bounded subsequence, which has a convergent subsequence by @thm:bolzano-weierstrass, with a limit $x$. Then $\lvert x - L \rvert \ge \varepsilon$ by @prop:limit-preserves-le. This is a convergent subsequence of $(a_n)$ with a limit other than $L$, a contradiction.
3. Let $a_n = n$ for odd $n$ and $a_n = 0$ for even $n$. A convergent subsequence is bounded, so from some $k$ on it uses only even indices, and it tends to 0. But $(a_n)$ diverges.
:::

::: solution exr:cpl-limsup-sum
1. For each $n$ and $k \ge n$, $a_k + b_k \le S_n(a) + S_n(b)$, where $S_n$ is the supremum of the tail. So $S_n(a + b) \le S_n(a) + S_n(b)$. Let $n \to \infty$.
2. $a_n = (-1)^n$ and $b_n = -(-1)^n$. Then $a_n + b_n = 0$, so the left side is 0 and the right side is 2.
3. Let $b_n \to b$, so $\limsup b_n = b$ and $\limsup (-b_n) = -b$. Part 1 gives $\limsup (a_n + b_n) \le \limsup a_n + b$. Part 1 applied to $a_n = (a_n + b_n) + (-b_n)$ gives $\limsup a_n \le \limsup (a_n + b_n) - b$.
4. $\inf \{ a_k : k \ge n \} = -\sup \{ -a_k : k \ge n \}$ for each $n$. Let $n \to \infty$.
:::

::: solution exr:cpl-subsequential-limits
1. $E = \{-1, 1\}$; $E = \{0\}$; $E = \{0, 1, 2\}$.
2. By @prop:cpl-limsup-subsequence, $\limsup a_n \in E$ and every $x \in E$ has $x \le \limsup a_n$.
3. Choose indices step by step. Since $x_k \in E$, some subsequence tends to $x_k$, so $\lvert a_n - x_k \rvert < 1/k$ for infinitely many $n$. Let $n_k > n_{k-1}$ be one of them. Then $\lvert a_{n_k} - x \rvert \le 1/k + \lvert x_k - x \rvert \to 0$, so $x \in E$.
4. List the fractions $j/q$ for $q = 1, 2, 3, \dots$ and $j = 0, 1, \dots, q$ in this order: $0, 1, 0, \tfrac12, 1, 0, \tfrac13, \tfrac23, 1, \dots$. Each rational in $[0, 1]$ occurs infinitely often, so it lies in $E$. Each $x \in [0, 1]$ is a limit of rationals in $[0, 1]$ (@thm:reals-rationals-dense), so $x \in E$ by part 3. All terms lie in $[0, 1]$, so $E \subseteq [0, 1]$.
:::

::: solution exr:cpl-mct-implies-complete
Let $A$ be nonempty with an upper bound $b$, and pick $a \in A$. Build intervals $[c_k, d_k]$ with $c_0 = a$ and $d_0 = b$. Keep two properties: $d_k$ is an upper bound of $A$, and some element of $A$ is at least $c_k$. Let $m$ be the midpoint. If $m$ is an upper bound, set $[c_{k+1}, d_{k+1}] = [c_k, m]$; if not, set it to $[m, d_k]$. Both properties hold again, and $d_k - c_k = (b - a)/2^k$.

The sequence $(c_k)$ increases and is bounded above by $b$, so it converges to some $s$. The sequence $(-d_k)$ increases and is bounded above by $-a$, so $(d_k)$ converges to some $t$. By the Archimedean property $1/2^k \le 1/k \to 0$, so $t - s = \lim (d_k - c_k) = 0$.

Now $s$ is an upper bound: each $x \in A$ has $x \le d_k$ for all $k$, so $x \le t = s$. And no $u < s$ is an upper bound: take $k$ with $c_k > u$; some $x \in A$ has $x \ge c_k > u$. So $s = \sup A$.
:::

::: hint exr:cpl-cauchy-implies-complete
Build $c_k$ and $d_k$ as in the solution of @exr:cpl-mct-implies-complete. For $m > n$ both $c_m$ and $c_n$ lie in $[c_n, d_n]$, so $\lvert c_m - c_n \rvert \le (b - a)/2^n$. By the Archimedean property $(c_k)$ is a Cauchy sequence, so it converges to some $s$. Then $d_k = c_k + (b - a)/2^k \to s$ too, and the last paragraph of that solution shows $s = \sup A$.
:::

::: solution exr:cpl-root-test-limsup
1. If $q < 1$, pick $r$ with $q < r < 1$. Condition 1 of @prop:limsup-characterization with $\varepsilon = r - q$ gives $\sqrt[n]{a_n} < r$, so $a_n < r^n$, for $n \ge N$. The series converges by comparison with the geometric series (@thm:comparison-test). If $q > 1$, condition 2 with $\varepsilon = q - 1$ gives $\sqrt[n]{a_n} > 1$, so $a_n > 1$, for infinitely many $n$. Then $a_n \not\to 0$, and the series diverges by @prop:ser-terms-to-zero.
2. The roots are $\tfrac12$ for even $n$ and $\tfrac13$ for odd $n$, so they have no limit, and $q = \tfrac12 < 1$. The series converges. The ratio test does not decide either: $a_{n+1}/a_n$ is $(2/3)^n / 3$ for even $n$ and $(3/2)^n / 2$ for odd $n$.
:::

::: hint exr:cpl-sin-n-dense
The pigeonhole step gives integers $k < l$ with $\lvert (l - k) - 2\pi m \rvert < 2\pi / N$ for some integer $m$. Let $h = l - k$ and $\delta = h - 2\pi m$. Then $\delta \ne 0$, since $\pi$ is irrational, and $\sin(n + jh) = \sin(n + j\delta)$ for every $j$. The points $j\delta$ for $j = 1, 2, 3, \dots$ step through an interval of length $2\pi$ in steps shorter than $2\pi/N$. So for each $t$ some $jh$ has $\sin(jh)$ within $2\pi/N$ of $\sin t$, since $\lvert \sin x - \sin y \rvert \le \lvert x - y \rvert$. Let $N$ grow, and choose the indices increasing.
:::
