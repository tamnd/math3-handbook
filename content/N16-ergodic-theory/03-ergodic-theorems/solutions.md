---
title: Solutions
---

## Check yourself

::: answer chk:bkh-opening
1. The digits of $\frac15 = \frac{3}{15}$ are $0011$ repeated, so the share tends to $\frac12$.
2. Each set is invariant, so $\mathcal{I} = \mathcal{B}$ and $\mathbb{E}[f \mid \mathcal{I}] = f$. Indeed $A_N f = f$ for each $N$.
3. The invariant sets are the measurable sets that are symmetric about $\frac12$. So $\mathbb{E}[f \mid \mathcal{I}](x) = \frac{f(x) + f(1 - x)}{2} = \frac{x^2 + (1 - x)^2}{2}$. This function is symmetric, and it has the same integral as $f$ over each symmetric set.
:::

::: answer chk:bkh-mean
1. If $Uf = f$, then $f_0 = 0$ and $f_{n+1} = f_n$, so $f = 0$. Hence $H^U = \{0\}$, and $A_N f \to 0$ for each $f \in \ell^2$.
2. It uses $\lVert U^*f \rVert \le \lVert f \rVert$. The matrix sends $(1, 0)$ to itself. Its adjoint has the rows $(1, 0)$ and $(1, 1)$ and sends $(1, 0)$ to $(1, 1)$. The matrix is no contraction, since it sends $(0, 1)$ to $(1, 1)$.
3. Yes. $e_k(x + \alpha) = e^{2 \pi i k \alpha} e_k(x)$, and $e^{2 \pi i k \alpha} \ne 1$ since $\alpha$ is irrational. So $h = \frac{1}{e^{2 \pi i k \alpha} - 1} e_k$ satisfies $h \circ R_\alpha - h = e_k$.
:::

::: answer chk:bkh-khinchin
1. $\mu(A) = \frac12$, and $\mu(A \cap T^{-n}A)$ is $\frac12$ for even $n$ and $0$ for odd $n$. The bound is $\frac14 - \frac18 = \frac18$, so the condition holds for the even $n$. The mean is $\frac14$. Here it is equal to $\mu(A)^2$, and $T$ is not ergodic on $[0, 1)$, but it exchanges $A$ and its complement.
2. This gives one good $n$ among the first $N$ integers. For bounded gaps we need a good $n$ in each block $[M, M + N)$ with the same $N$ for all $M$.
:::

::: answer chk:bkh-maximal
1. It is possible. Take the rotation $R_\alpha$ by an irrational $\alpha \in (0, 1)$ and $f = \alpha - 1_{[1 - \alpha, 1)}$, so $\int f \, d\mu = 0$. By @ex:bkh-interval $S_N f(x) = R_\alpha^N x - x$ for $x \in [0, 1)$. The orbit of $x$ is dense, so it has a point greater than $x$. So $S_N f(x) > 0$ for some $N$, and $E = X$. The function $f = 0$ is no example, since then $E$ is empty.
2. The function $M_N \circ T$ is not negative, so its integral over $E_N$ is at most its integral over $X$. This is $\int_X M_N \, d\mu$, since $T$ keeps $\mu$.
3. For $\lambda \le \lVert f \rVert_1$, since the right side is then at least $1$.
:::

::: answer chk:bkh-pointwise
1. The averages along a cycle converge to the mean of $f$ over the cycle. The sets in $\mathcal{I}$ are the unions of cycles.
2. No. It uses the maximal ergodic theorem, and it gives the limit in $L^1$ without the limit in $L^2$.
3. By the definition of the conditional expectation with the set $X \in \mathcal{I}$ we have $\int f \, d\mu = \int \mathbb{E}[f \mid \mathcal{I}] \, d\mu = 0$. The hypothesis $f \ge 0$ is not used.
:::

::: answer chk:bkh-ergodic
1. The word $11$ has the frequency $\frac14$. At even places we use the map $\sigma^2$. It is the Bernoulli shift on pairs of symbols, so it is ergodic. The frequency among the even places is $\frac14$ too, and among all places it is $\frac18$.
2. The share is $\int_0^{1/4} \rho \, dm = \frac2\pi \arcsin \sqrt{\tfrac14} = \frac13$.
3. No. In base $4$ the digits are $1, 1, 1, \dots$. The number is $\frac13$, and a rational number is not normal in any base.
:::

::: answer chk:bkh-kingman
1. Yes, since $\sqrt{m + n} \le \sqrt m + \sqrt n$. The limit is $0$, and it is the infimum, but no $n$ has $\frac{a_n}{n} = 0$.
2. Take any system and the constants $g_n = n - n^2$. Then $g_1 = 0$ and $g_{m+n} = g_m + g_n - 2mn \le g_m + g_n$. Also $\frac{g_n}{n} = 1 - n \to -\infty$.
3. $\lambda = \lim_n \frac1n \log \lVert A^n \rVert$. This is $\log r$ for the spectral radius $r$ of $A$, by @thm:man-gelfand. If $A$ is nilpotent, then $r = 0$ and $\lambda = -\infty$.
:::

::: answer chk:bkh-speed
1. Like $\frac1N$ at most. Both waves are coboundaries in $L^2$ (@chk:bkh-mean), so $\lVert A_N f \rVert_2 \le \frac CN$. By @prop:bkh-best-rate $N \lVert A_N f \rVert_2$ does not tend to $0$.
2. Here $f = e_1 \circ T - e_1$, and $S_N f = e_{2^N} - e_1$. These two waves are orthogonal, so $\lVert A_N f \rVert_2 = \frac{\sqrt2}{N}$.
3. Little. From $\lvert S_N f \rvert \le 10^3$ for $N = 10^6$ and $\lvert f \rvert \le 1$ we get only $\lvert A_{10^7} f \rvert \le \frac{10^3 + 9 \cdot 10^6}{10^7} = 0.9001$.
:::

::: answer chk:bkh-computing
1. No. All partial sums are integers with an absolute value of at most $10^{15} < 2^{53}$, and floating point numbers of $64$ bits represent them exactly.
2. Each $W$ is orthogonal with $\lVert W \rVert = 1$, so each $r = 1$ and the output is $0$, up to rounding.
3. If $c \lVert W \rVert \le \lVert W \rVert' \le C \lVert W \rVert$ with $c > 0$, then the two outputs differ by at most $\frac1N \max(\lvert \log c \rvert, \lvert \log C \rvert)$. All norms on a space of matrices are equivalent.
:::

## Solutions

::: solution exr:bkh-permutation
Let $p$ be the length of the cycle that contains $x$, and let $c = \sum_{n=0}^{p-1} f(T^n x)$ be the sum over the cycle. For $N = qp + r$ with $0 \le r < p$ we have $\lvert S_N f(x) - qc \rvert \le p \max \lvert f \rvert$. Divide by $N$. Since $\frac qN \to \frac1p$, the limit is $\frac cp$, the mean of $f$ over the cycle.
:::

::: solution exr:bkh-axis
A rotation by $\varphi \in (0, 2\pi)$ fixes the points of the axis only. So $H^U = \mathbb{R}u$ and $Pf = \langle u, f \rangle u$. The vector $h = f - Pf$ lies in the plane orthogonal to $u$. Identify this plane with $\mathbb{C}$ such that $U$ is the multiplication by $e^{i\varphi}$. Then
$$ \lVert A_N f - Pf \rVert = \lVert A_N h \rVert = \frac{\lVert h \rVert}{N} \Big\lvert \frac{e^{iN\varphi} - 1}{e^{i\varphi} - 1} \Big\rvert = \frac{\lvert \sin (N\varphi/2) \rvert}{N \lvert \sin (\varphi/2) \rvert} \, \lVert f - Pf \rVert . $$
The error is $0$ if $N\varphi$ is a multiple of $2\pi$. In all cases it is at most $\frac{\lVert f - Pf \rVert}{N \lvert \sin (\varphi/2) \rvert}$.
:::

::: solution exr:bkh-no-limit
Let the digit number $n$ be $1$ if $(2j)! \le n < (2j + 1)!$ for some $j \ge 1$, and $0$ if not. This sequence does not end in ones only, so these are the digits of a number.

Among the first $N = (2j + 1)! - 1$ digits at least $(2j + 1)! - (2j)!$ are ones. So the share is at least $1 - \frac{1}{2j + 1}$, which tends to $1$. Among the first $N = (2j)! - 1$ digits all ones are at places before $(2j - 1)!$. So the share is at most $\frac{(2j - 1)!}{(2j)! - 1}$, which tends to $0$.
:::

::: solution exr:bkh-third
A set $A$ is invariant exactly if $A + \frac13 = A$ on the circle: $R_{1/3}^{-1}A = A - \frac13$. So $\mathcal{I}$ consists of the Borel sets with the period $\frac13$. We claim that
$$ \mathbb{E}[f \mid \mathcal{I}](x) = \frac{f(x) + f(x + \frac13) + f(x + \frac23)}{3} . $$
The right side is invariant, so it is $\mathcal{I}$-measurable by @lem:bkh-invariant. For $A \in \mathcal{I}$ each of the three terms has the integral $\int_A f \, dm$ over $A$, since the rotation keeps $m$ and $A$.

For $f = e_k$ the sum is $\frac13 (1 + \omega^k + \omega^{2k}) e_k$ with $\omega = e^{2 \pi i / 3}$. This is $e_k$ if $3$ divides $k$, and $0$ if not.
:::

::: solution exr:bkh-lp
For $K > 0$ let $f_K = f$ where $\lvert f \rvert \le K$, and $f_K = 0$ elsewhere. By dominated convergence $\lVert f - f_K \rVert_p \to 0$ for $K \to \infty$. By Minkowski's inequality and since $T$ keeps integrals, $\lVert A_N(f - f_K) \rVert_p \le \lVert f - f_K \rVert_p$. The conditional expectation is a contraction of $L^p$ too: for real functions this is @prop:cexp-contraction, and for complex functions we apply it to both parts and get the factor $2$ at most. So
$$ \lVert A_N f - \mathbb{E}[f \mid \mathcal{I}] \rVert_p \le 3 \lVert f - f_K \rVert_p + \lVert D_N \rVert_p , \qquad D_N = A_N f_K - \mathbb{E}[f_K \mid \mathcal{I}] . $$
Fix $K$. The function $f_K$ is bounded, so $\lVert D_N \rVert_2 \to 0$ by @thm:bkh-von-neumann. If $p \le 2$, then $\lVert D_N \rVert_p \le \lVert D_N \rVert_2$ on a probability space. If $p > 2$, we use $\lvert D_N \rvert \le 4K$ and get $\int \lvert D_N \rvert^p \, d\mu \le (4K)^{p-2} \int \lvert D_N \rvert^2 \, d\mu \to 0$. So the upper limit of the left side is at most $3 \lVert f - f_K \rVert_p$ for each $K$, and it is $0$. In an ergodic system part 4 of @lem:bkh-invariant gives the limit $\int f \, d\mu$.
:::

::: solution exr:bkh-zero
By @thm:bkh-birkhoff $\mathbb{E}[f \mid \mathcal{I}] = 0$ almost everywhere. So $\int f \, d\mu = 0$, and $f \ge 0$ gives $f = 0$ almost everywhere.

It is not necessary that $f$ is integrable. Let $f \ge 0$ be measurable and $f_1 = \min(f, 1)$. This function is integrable, and $0 \le A_N f_1 \le A_N f \to 0$. So $f_1 = 0$ almost everywhere, and then $f = 0$ almost everywhere.
:::

::: solution exr:bkh-next-term
We have $f(T^n x) = S_{n+1} f(x) - S_n f(x)$. So
$$ \frac{f(T^n x)}{n} = \frac{n + 1}{n} A_{n+1} f(x) - A_n f(x) . $$
By @thm:bkh-birkhoff both terms have the same finite limit for almost every $x$, and the difference tends to $0$.
:::

::: solution exr:bkh-infinite
Let $K \ge 1$ be an integer and $f_K = \min(f, K)$. This function is bounded, and the system is ergodic. So $A_N f \ge A_N f_K \to \int f_K \, d\mu$ outside a null set $Z_K$. Outside the null set $\bigcup_K Z_K$ we get $\liminf_N A_N f \ge \int f_K \, d\mu$ for all $K$. By monotone convergence the right side tends to $\int f \, d\mu = \infty$.
:::

::: solution exr:bkh-every-base
For each $b \ge 2$ the numbers that are not normal in base $b$ form a null set $Z_b$, by @cor:bkh-normal. There are countably many bases, so $\bigcup_{b \ge 2} Z_b$ is a null set. Each number outside it is normal in all bases.
:::

::: solution exr:bkh-past
The map $T^{-1}$ keeps $\mu$, since $\mu(TA) = \mu(T^{-1}(TA)) = \mu(A)$. Its invariant σ-algebra is $\{ A : TA = A \}$. If $TA = A$, then $A = T^{-1}(TA) = T^{-1}A$, and if $T^{-1}A = A$, then $TA = A$. So both maps have the same invariant σ-algebra $\mathcal{I}$. By @thm:bkh-birkhoff for $T$ and for $T^{-1}$ both limits are $\mathbb{E}[f \mid \mathcal{I}]$ almost everywhere.
:::

::: solution exr:bkh-transfer
Let $f^* = \mathbb{E}[f \mid \mathcal{I}]$. The sum telescopes, so $A_N f = \frac1N (g \circ T^N - g)$ almost everywhere, and by @thm:bkh-birkhoff this tends to $f^*$ almost everywhere. Let $\varepsilon > 0$. Since $T^N$ keeps $\mu$,
$$ \mu \{ \lvert g \circ T^N \rvert > \varepsilon N \} = \mu \{ \lvert g \rvert > \varepsilon N \} \to 0 , $$
because $\lvert g \rvert$ is finite everywhere. So $\mu \{ \lvert A_N f \rvert > 2 \varepsilon \} \to 0$. By @prop:lsp-modes a limit almost everywhere is a limit in measure, so $\mu \{ \lvert f^* \rvert > 3 \varepsilon \} \le \mu \{ \lvert f^* - A_N f \rvert > \varepsilon \} + \mu \{ \lvert A_N f \rvert > 2 \varepsilon \} \to 0$. Hence $f^* = 0$ almost everywhere, and $\int f \, d\mu = \int f^* \, d\mu = 0$.
:::

::: solution exr:bkh-differences
Let $h_k = \frac1k \sum_{i=1}^{k} 1_{T^{-n_i}A}$. Then $\int h_k \, d\mu = \mu(A)$, and by the inequality of Cauchy and Schwarz $\int h_k^2 \, d\mu \ge \mu(A)^2$. For $i < j$ we have
$$ \mu(T^{-n_i}A \cap T^{-n_j}A) = \mu \big( T^{-n_i}(A \cap T^{-(n_j - n_i)}A) \big) = \mu(A \cap T^{-(n_j - n_i)}A) . $$
Suppose that all these numbers are at most $c = \mu(A)^2 - \varepsilon$. Then $c \ge 0$. The $k$ terms with $i = j$ in the double sum for $k^2 \int h_k^2 \, d\mu$ are at most $1$, so
$$ \mu(A)^2 \le \int h_k^2 \, d\mu \le \frac1k + c = \frac1k + \mu(A)^2 - \varepsilon . $$
This is false for $k > \frac1\varepsilon$.

Now let $R$ be the set of the $n \ge 1$ with @eq:bkh-khinchin, and suppose that $R$ is not syndetic. Then for each $L$ there is a block of $L$ consecutive positive integers outside $R$. Let $n_1 = 1$. If $n_1 < \dots < n_j$ are chosen, take $M \ge 1$ such that $M, M + 1, \dots, M + n_j$ are outside $R$, and let $n_{j+1} = M + n_j$. The differences $n_{j+1} - n_i$ with $i \le j$ lie in this block. So no difference $n_j - n_i$ with $i < j$ is in $R$. This contradicts the first part.
:::

::: solution exr:bkh-return-to-zero
Let $A = \{ x : S_n f(x) \ne 0 \text{ for all } n \ge 1 \}$. Let $x \in X$, and let $i < j$ be two times with $T^i x \in A$ and $T^j x \in A$. By @eq:bkh-cocycle $S_j f(x) - S_i f(x) = S_{j-i} f(T^i x) \ne 0$. So the integers $S_i f(x)$ for the times $i < N$ with $T^i x \in A$ are all different. They lie between $-m_N$ and $m_N$ with $m_N = \max_{n \le N} \lvert S_n f(x) \rvert$. So
$$ S_N 1_A(x) \le 2 m_N + 1 . $$
By @thm:bkh-birkhoff and ergodicity $\frac{S_n f(x)}{n} \to 0$ for almost every $x$. For such an $x$ also $\frac{m_N}{N} \to 0$: given $\varepsilon > 0$, we have $\lvert S_n f(x) \rvert \le \varepsilon n$ for all $n \ge n_0$, so $m_N \le \varepsilon N + m_{n_0}$. Hence $A_N 1_A \to 0$ almost everywhere. The limit is $\mu(A)$, so $\mu(A) = 0$.

Then $\bigcup_{k \ge 0} T^{-k}A$ is a null set. Let $x$ be outside it. There is an $n_1 \ge 1$ with $S_{n_1} f(x) = 0$. Since $T^{n_1}x \notin A$, there is an $m \ge 1$ with $S_m f(T^{n_1}x) = 0$, and $S_{n_1 + m} f(x) = S_{n_1} f(x) + S_m f(T^{n_1}x) = 0$. In this way we find infinitely many zeros. Ergodicity is used only for $\frac{S_n f}{n} \to 0$.
:::

::: solution exr:bkh-zero-exponent
Call the first matrix $D$ and the second one $J$. Then $J^2$ is the unit matrix and $D J = J D^{-1}$. Let $\eta_k = 1$ if the number of the factors $J$ among $M_1, \dots, M_{k-1}$ is even, and $\eta_k = -1$ if it is odd. Let $B_k$ be the event that $M_k = D$. By induction on $n$,
$$ M_n \cdots M_1 = J^{s_n} D^{W_n} , \qquad W_n = \sum_{k=1}^{n} \eta_k 1_{B_k} , $$
where $s_n$ is the number of the factors $J$: a new factor $D$ gives $D J^{s_n} D^{W_n} = J^{s_n} D^{W_n \pm 1}$ with the sign $\eta_{n+1}$. The matrix $J$ keeps the norm, and $D^w$ has the entries $2^w$ and $2^{-w}$ on the diagonal. So $\log \lVert M_n \cdots M_1 \rVert = \lvert W_n \rvert \log 2$.

We compute $\mathbb{E}[W_n^2]$. The terms with $k = l$ have the sum $\frac n2$. Let $k < l$ and let $\tau_i = -1$ if $M_i = J$ and $\tau_i = 1$ if $M_i = D$. Then $\eta_l = \eta_k \tau_k \tau_{k+1} \cdots \tau_{l-1}$, and $\tau_k = 1$ on $B_k$. So
$$ \mathbb{E}[\eta_k 1_{B_k} \eta_l 1_{B_l}] = \mathbb{E}[1_{B_k} \tau_{k+1} \cdots \tau_{l-1} 1_{B_l}] = \tfrac12 \cdot \mathbb{E}[\tau_{k+1}] \cdots \mathbb{E}[\tau_{l-1}] \cdot \tfrac12 . $$
Since $\mathbb{E}[\tau_i] = 0$, this is $\frac14$ for $l = k + 1$ and $0$ for $l > k + 1$. So $\mathbb{E}[W_n^2] = \frac n2 + 2 (n - 1) \frac14 = n - \frac12$.

By @eq:bkh-exponent-inf and the inequality of Cauchy and Schwarz
$$ \lambda \le \frac1n \, \mathbb{E}\big[ \log \lVert M_n \cdots M_1 \rVert \big] = \frac{\log 2}{n} \, \mathbb{E}[\lvert W_n \rvert] \le \frac{\log 2}{\sqrt n} $$
for each $n$. So $\lambda \le 0$. All norms are at least $1$, so $\lambda \ge 0$. The matrix $D$ by itself has the exponent $\log 2$.
:::

::: solution exr:bkh-no-rate
Let $c_j = 20^{-j}$. We choose integers $k_1, k_2, \dots \ge 1$ and times $N_1 < N_2 < \dots$ and put
$$ f = \sum_{j=1}^{\infty} c_j e_{k_j} . $$
The series converges uniformly for each choice. So $f$ is continuous with $\int f \, dm = 0$, and $A_N f = \sum_j c_j A_N e_{k_j}$.

Suppose that $k_i$ and $N_i$ are chosen for $i < j$. For $k \ne 0$ the geometric sum gives $\lvert A_N e_k(x) \rvert \le \frac{1}{N \lvert \sin \pi k \alpha \rvert}$ for all $x$. So we can choose $N_j > N_{j-1}$ such that
$$ a_{N_j} \le \frac{c_j}{j} , \qquad \sum_{i < j} c_i \, \lvert A_{N_j} e_{k_i}(x) \rvert \le \frac{c_j}{10} \quad \text{for all } x . $$
By @thm:dirichlet-approximation there is a $k_j \ge 1$ for which the distance $\delta$ of $k_j \alpha$ to the nearest integer satisfies $2 \pi N_j \delta \le \frac{1}{10}$. For $0 \le n < N_j$ we have $\lvert e_{k_j}(x + n\alpha) - e_{k_j}(x) \rvert \le 2 \pi n \delta \le \frac{1}{10}$. So $\lvert A_{N_j} e_{k_j}(x) \rvert \ge \frac{9}{10}$ for all $x$.

The later terms are small: $\sum_{i > j} c_i = \frac{c_j}{19}$. Together, for each $x$ and each $j$,
$$ \lvert A_{N_j} f(x) \rvert \ge \Big( \frac{9}{10} - \frac{1}{10} - \frac{1}{19} \Big) c_j \ge \frac{c_j}{2} \ge \frac j2 \, a_{N_j} . $$
So the upper limit is $\infty$ at every $x$. For each $x$ the same holds for the real part or for the imaginary part of $f$. @thm:bkh-krengel gives one real function for almost all $x$, and it holds for every invertible ergodic map of the interval that keeps $m$.
:::

::: solution exr:bkh-wiener-wintner
*The inequality.* Put $u_n = 0$ for $n < 0$ and for $n \ge N$, and let $s = \sum_n u_n$. Each $u_n$ appears $H$ times in $\sum_m \sum_{h=0}^{H-1} u_{m-h}$, and the inner sum is $0$ except for $0 \le m \le N + H - 2$. By the inequality of Cauchy and Schwarz
$$ H^2 \lvert s \rvert^2 \le (N + H) \sum_m \Big\lvert \sum_{h=0}^{H-1} u_{m-h} \Big\rvert^2 \le (N + H) \bigg( H \sum_n \lvert u_n \rvert^2 + 2 \sum_{h=1}^{H-1} (H - h) \Big\lvert \sum_n u_{n+h} \overline{u_n} \Big\rvert \bigg) , $$
because a pair of indices with the difference $h$ appears in $H - h$ of the inner sums. Use $\sum_n \lvert u_n \rvert^2 \le N$ and $H - h \le H$, and divide by $N^2 H^2$.

*Waves.* Let $T$ be the doubling map, $k \ne 0$ and $u_n = e^{2 \pi i n \theta} e_k(T^n x)$. Then $u_{n+h} \overline{u_n} = e^{2 \pi i h \theta} \, e_{k(2^h - 1)}(T^n x)$. The absolute value of $\sum_n u_{n+h} \overline{u_n}$ does not depend on $\theta$. By @thm:bkh-birkhoff the averages of $e_{k(2^h - 1)}$ tend to $0$ outside a null set $Z_{k,h}$, for each $h \ge 1$. For $x$ outside $\bigcup_h Z_{k,h}$ the inequality gives
$$ \limsup_{N \to \infty} \ \sup_{\theta \in \mathbb{R}} \Big\lvert \frac1N \sum_{n=0}^{N-1} e^{2 \pi i n \theta} e_k(T^n x) \Big\rvert^2 \le \frac1H \quad \text{for each } H , $$
so the averages tend to $0$ for all $\theta$. For $k = 0$ the averages of $e^{2 \pi i n \theta}$ tend to $1$ for an integer $\theta$ and to $0$ for each other $\theta$. So there is a null set $Z$ such that for all $x \notin Z$, all $\theta$ and all trigonometric polynomials the averages converge.

*All integrable functions.* The trigonometric polynomials are dense in $L^2(\mathbb{T})$ (@thm:hilb-trig-complete), and bounded functions are dense in $L^1(\mathbb{T})$. Since $\lVert \cdot \rVert_1 \le \lVert \cdot \rVert_2$, there are trigonometric polynomials $p_j$ with $\lVert f - p_j \rVert_1 \le 4^{-j}$. By @cor:bkh-weak-bound for $\lvert f - p_j \rvert$,
$$ m \Big\{ \sup_{N \ge 1} A_N \lvert f - p_j \rvert > 2^{-j} \Big\} \le 2^{-j} . $$
By @prop:mct-borel-cantelli almost every $x$ lies in only finitely many of these sets. Let $x \notin Z$ be such a point and let $\theta \in \mathbb{R}$. For all large $j$ and all $N$ the averages of $e^{2 \pi i n \theta} f(T^n x)$ and of $e^{2 \pi i n \theta} p_j(T^n x)$ differ by at most $2^{-j}$. The second ones converge for $N \to \infty$. So the first ones are a Cauchy sequence, and they converge. The set of the exceptional $x$ does not depend on $\theta$.
:::

::: solution exr:bkh-fibonacci-run
Call `TopExponent` of the package `averages` for $100$ blocks of $10^5$ steps with one random generator (PCG with the seed $(4, 16)$). Let $l_1, \dots, l_{100}$ be the results. Their mean is $0.12395$. The standard deviation of the $l_i$ divided by $\sqrt{100}$ is the standard error, $0.000116$. So $\lambda$ should lie between $0.12372$ and $0.12418$, which is the range of two standard errors.

The known value $0.12398$ is in this range, $0.2$ standard errors above the mean. We cannot count on this. A range of two standard errors is wrong in about one of twenty runs. It is wrong for the seed $1$ of @sec:bkh-computing. There is one more error, since each block starts with the unit matrix. By @eq:bkh-exponent-inf the expected value of a block is at least $\lambda$, for the operator norm. For $n$ steps the bounds of @ex:bkh-fibonacci are about $\frac{0.7}{n}$ above $\lambda$. So this bias is about $10^{-5}$. The program takes the largest entry in place of the operator norm. This lowers a block by at most $\frac{\log 2}{10^5} < 10^{-5}$. Both errors are small beside the standard error.
:::

::: solution exr:bkh-lean
```lean
import Mathlib.Analysis.Subadditive

open Filter Topology

theorem fekete (a : ℕ → ℝ) (h0 : ∀ n, 0 ≤ a n)
    (h : ∀ m n, a (m + n) ≤ a m + a n) :
    ∃ l, Tendsto (fun n => a n / n) atTop (𝓝 l) := by
  have hs : Subadditive a := h
  have hb : BddBelow (Set.range fun n => a n / n) := by
    refine ⟨0, ?_⟩
    rintro _ ⟨n, rfl⟩
    exact div_nonneg (h0 n) n.cast_nonneg
  exact ⟨hs.lim, hs.tendsto_lim hb⟩
```

`Subadditive a` is the inequality for all $m, n$. The theorem `Subadditive.tendsto_lim` of Mathlib needs that the numbers $\frac{a_n}{n}$ are bounded below, and here $0$ is a bound. The code was checked with Lean 4.36.0 and Mathlib.
:::
