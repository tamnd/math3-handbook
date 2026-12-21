---
title: Solutions
---

## Check yourself

::: answer chk:jll-opening
1. Each pixel of a bitmap is 0 or 1, so each entry of $x - y$ is $-1$, 0 or 1. Its square is 1 exactly where the pixels differ, and $\lVert x - y \rVert^2$ adds these squares.
2. A linear map has $f(x) - f(y) = f(x - y)$. So the squared distance of the images is the squared length of $f(x - y)$, which equals $\lVert x - y \rVert^2$ on average.
3. The difference of two scores is the orthogonal projection of $x - y$ onto the span of the first $k$ principal directions, written in an orthonormal basis. An orthogonal projection never makes a vector longer. The mean is subtracted from both points, so it cancels in $x - y$.
:::

::: answer chk:jll-subgaussian
1. $\operatorname{E} e^{tX} = \frac12 e^t + \frac12 e^{-t} = \cosh t$. The variable lies in $[-1, 1]$, so @prop:jll-gaussian-bounded gives the proxy $2^2/4 = 1$. The variable $3X$ lies in $[-3, 3]$, and the proposition gives $6^2/4 = 9$, which is also $3^2 \cdot 1$.
2. Not in general. $X + X = 2X$ lies in $\operatorname{subG}(4\sigma^2)$, and for a random sign no smaller proxy works (@exr:jll-independence). The two terms are not independent.
3. $P(\lvert S - 50 \rvert \ge 20) \le 2 e^{-2 \cdot 400/100} = 2 e^{-8}$, which is about $6.7 \cdot 10^{-4}$.
:::

::: answer chk:jll-norm
1. By @eq:jll-chi, $\lVert f(x) \rVert^2 = \lVert x \rVert^2 Q/k$ with $Q \sim \chi^2(k)$. So the mean is $\lVert x \rVert^2$ and the variance is $\lVert x \rVert^4 \cdot 2k/k^2 = 2 \lVert x \rVert^4 / k$.
2. The bound is 1.318, which is larger than 1, and every probability is at most 1.
3. $(r^{\mathsf T} x)^2 = (r_1 + r_2)^2$ is 4 when the two signs agree and 0 when they differ, each with probability $\frac12$. So $\operatorname{E} (r^{\mathsf T} x)^2 = 2 = \lVert x \rVert^2$, and $\operatorname{E} \lVert Rx \rVert^2 / k = 2$.
:::

::: answer chk:jll-lemma
1. A pair with $x_i = x_j$ satisfies @eq:jll-keep with $0 \le 0 \le 0$ for every $f$, so it never fails. The proof uses linearity in $f(x_i) - f(x_j) = f(x_i - x_j)$, which makes the pair a question about one fixed vector.
2. Since $\ln n^2 = 2 \ln n$, the right side doubles. For $\varepsilon = 0.25$ the denominator is $\frac1{32} - \frac1{192} = \frac5{192}$ in place of $\frac1{12}$. So the right side grows by the factor $\frac{192}{60} = 3.2$.
3. When $48 \ln n < 1024$, that is, $n < e^{64/3}$, which is about $1.8 \cdot 10^9$.
:::

::: answer chk:jll-subspace
1. Both sides of @eq:jll-embedding are multiplied by $c^2$ when $v$ is replaced by $cv$. So the inequality holds for $v \ne 0$ when it holds for $v / \lVert v \rVert$, and it holds for $v = 0$.
2. The two points are at the distance 2. For $\rho \le 2$ a $\rho$-net must contain both points, and for $\rho > 2$ one point is enough. The bound $1 + 2/\rho$ is at least 2 exactly when $\rho \le 2$.
3. Row $i$ of $GU$ is $g_i^{\mathsf T} U$, where $g_i$ is row $i$ of $G$. Entry $j$ of it is $g_i^{\mathsf T} u_j$, which is normal with the variance $\lVert u_j \rVert^2 = 1$ by @thm:normal-affine. Two entries of the same row have the covariance $u_j^{\mathsf T} u_l = 0$, and a jointly normal vector with uncorrelated entries has independent entries. Different rows are independent.
:::

::: answer chk:jll-sketch
1. $Xb - y = [X \ y] \begin{bmatrix} b \\ -1 \end{bmatrix}$ is a linear combination of the columns of $[X \ y]$.
2. The factor multiplies $\lVert S(Xb - y) \rVert$ by $1/\sqrt{m}$ for every $b$. A positive factor does not change which $b$ minimizes.
3. The squared ratio is at most $(1 + 0.5)/(1 - 0.5) = 3$, so the ratio of the norms is at most $\sqrt{3}$.
:::

::: answer chk:jll-randomized
1. Row $i$ of $A \Omega$ is $a_i^{\mathsf T} \Omega = (\Omega^{\mathsf T} a_i)^{\mathsf T}$. The matrix $\Omega^{\mathsf T}$ is an $\ell \times n$ matrix of independent standard normal entries, the same for every row. So each row is the image of $a_i$ under one Gaussian random projection, without the factor $1/\sqrt{\ell}$.
2. The middle inequality, $\lVert f(x_i) - f(x_{j'}) \rVert^2 \le \lVert f(x_i) - f(x_j) \rVert^2$.
3. Many squared distances of the bitmaps are equal. Then the set of the 10 nearest indices is not unique, and a neighbour at the same distance as the 10th one is as near as any of them.
:::

## Solutions

::: solution exr:jll-mean-variance
By @eq:jll-chi, $\lVert f(x) \rVert^2 = \lVert x \rVert^2 Q / k$ with $Q \sim \chi^2(k)$, and $Q$ has the mean $k$ and the variance $2k$ (@prop:sdist-chi-squared-mgf). So
$$ \operatorname{E} \lVert f(x) \rVert^2 = \lVert x \rVert^2 , \qquad \operatorname{Var} \lVert f(x) \rVert^2 = \frac{\lVert x \rVert^4}{k^2} \cdot 2k = \frac{2 \lVert x \rVert^4}{k} . $$
The ratio has the standard deviation $\sqrt{2/k}$, which is at most 0.1 when $k \ge 200$.
:::

::: solution exr:jll-million
For $\varepsilon = 0.1$ the denominator is $\frac{1}{200} - \frac{1}{3000} = \frac{7}{1500}$, and $4 \ln 10^6 = 24 \ln 10$. So $k \ge 24 \ln 10 \cdot \frac{1500}{7} = 11841.9$, and 11842 rows are needed. For $\varepsilon = 0.2$ the denominator is $\frac{13}{750}$, and $k \ge 24 \ln 10 \cdot \frac{750}{13} = 3188.2$, so 3189 rows. For $n = 10^9$ and $\varepsilon = 0.1$, $4 \ln n = 36 \ln 10$ and $k \ge 17762.8$, so 17763 rows. A thousand times as many points cost half as many rows again. Half the distortion costs more than three times as many rows.
:::

::: solution exr:jll-sign-proxy
$\operatorname{E} X = 0$ and $\operatorname{E} e^{tX} = \cosh t$. The two series are
$$ \cosh t = \sum_{j \ge 0} \frac{t^{2j}}{(2j)!} , \qquad e^{t^2/2} = \sum_{j \ge 0} \frac{t^{2j}}{2^j \, j!} . $$
The product $(2j)!$ contains the $j$ even factors $2, 4, \dots, 2j$, whose product is $2^j j!$. So $(2j)! \ge 2^j j!$, each term of the first series is at most the term of the second, and $\cosh t \le e^{t^2/2}$.
:::

::: solution exr:jll-uniform-proxy
1. $\operatorname{E} e^{tU} = \frac12 \int_{-1}^1 e^{tu} \, du = \frac{e^t - e^{-t}}{2t} = \frac{\sinh t}{t}$.
2. The two series are
$$ \frac{\sinh t}{t} = \sum_{j \ge 0} \frac{t^{2j}}{(2j + 1)!} , \qquad e^{t^2/6} = \sum_{j \ge 0} \frac{t^{2j}}{6^j \, j!} . $$
We show $(2j + 1)! \ge 6^j j!$. For $j = 0$ both sides are 1. From $j$ to $j + 1$ the left side gains the factor $(2j + 2)(2j + 3) = 2(j + 1)(2j + 3)$, and the right side the factor $6(j + 1)$, which is not larger since $2j + 3 \ge 3$. All the terms are nonnegative, so $\sinh(t)/t \le e^{t^2/6}$. With $\operatorname{E} U = 0$, this says $U \in \operatorname{subG}(\frac13)$.
3. By @exr:jll-variance-proxy each proxy is at least $\operatorname{Var} U = \frac13$.
:::

::: solution exr:jll-coins
Each toss lies in $[0, 1]$, so $\sum_i (b_i - a_i)^2 = 1000$, and the two tails of @eq:jll-hoeffding give
$$ P(\lvert S - 500 \rvert \ge s) \le 2 e^{-2 s^2 / 1000} = 2 e^{-s^2/500} . $$
For $s = 50$ the bound is $2 e^{-5} = 0.0135$. The bound is at most 0.01 when $s^2 \ge 500 \ln 200$, that is, $s \ge 51.47$, so the least whole number is $s = 52$. The standard deviation of $S$ is $\sqrt{250}$, and 52 lies between 3 and 4 standard deviations.
:::

::: solution exr:jll-variance-proxy
The bound @eq:jll-subgaussian at $t$ and at $-t$ gives $\operatorname{E} e^{\lvert tX \rvert} \le \operatorname{E} e^{tX} + \operatorname{E} e^{-tX} < \infty$. So the moment generating function is finite near 0, and
$$ \operatorname{E} e^{tX} = 1 + t \operatorname{E} X + \frac{t^2}{2} \operatorname{E} X^2 + o(t^2) , \qquad e^{\sigma^2 t^2 / 2} = 1 + \frac{\sigma^2 t^2}{2} + o(t^2) . $$
If $\operatorname{E} X = \mu \ne 0$, then for small $t$ with the sign of $\mu$ the left side is $1 + t\mu + o(t)$, larger than the right side. So @eq:jll-subgaussian forces $\mu = 0$. Then subtract 1, divide by $t^2$ and let $t \to 0$: $\operatorname{E} X^2 \le \sigma^2$. Since the mean is 0, this is the variance.
:::

::: solution exr:jll-tail-moments
$$ \operatorname{E} X^2 = \int_0^\infty 2s \, P(\lvert X \rvert \ge s) \, ds \le \int_0^\infty 4s \, e^{-s^2/2} \, ds = \Big[ -4 e^{-s^2/2} \Big]_0^\infty = 4 . $$
@exr:jll-variance-proxy gives the better bound $\operatorname{E} X^2 \le 1$. The tail bound loses a factor because it forgets the moment generating function.
:::

::: solution exr:jll-independence
1. A random sign lies in $\operatorname{subG}(1)$ by @prop:jll-gaussian-bounded, and @thm:jll-subgaussian-sum with $a_1 = a_2 = 1$ gives $X + X' \in \operatorname{subG}(2)$.
2. $\operatorname{E} e^{2tX} = \frac12 (e^{2t} + e^{-2t}) = \cosh 2t$. The series give
$$ \cosh 2t - e^{t^2} = (1 + 2t^2 + O(t^4)) - (1 + t^2 + O(t^4)) = t^2 + O(t^4) , $$
which is positive for small $t \ne 0$. So @eq:jll-subgaussian fails for $\sigma^2 = 2$.
3. The proxy 4: $2X \in \operatorname{subG}(4)$ by scaling, and $\operatorname{Var} 2X = 4$, so by @exr:jll-variance-proxy no smaller proxy works.
:::

::: solution exr:jll-signs-mean
For one row $r$, let $Y = (r^{\mathsf T} x)^2 = \sum_j x_j^2 + 2 \sum_{j < l} r_j r_l x_j x_l$. Each product $r_j r_l$ with $j < l$ is a random sign. Two such products for different pairs are uncorrelated, since $\operatorname{E} r_j r_l r_{j'} r_{l'} = 0$ unless the pairs are equal. So $\operatorname{E} Y = \lVert x \rVert^2$ and
$$ \operatorname{Var} Y = 4 \sum_{j < l} x_j^2 x_l^2 = 2 \Big( \lVert x \rVert^4 - \sum_j x_j^4 \Big) . $$
The $k$ rows are independent, so $\lVert Rx \rVert^2 / k$ has the mean $\lVert x \rVert^2$ and the variance $\operatorname{Var} Y / k$. This is never larger than the Gaussian variance $2 \lVert x \rVert^4 / k$. It is 0 exactly when $\sum_j x_j^4 = \lVert x \rVert^4$, that is, when $x$ has at most one entry that is not zero. Then $\lVert Rx \rVert^2 = k \lVert x \rVert^2$ for every $R$.
:::

::: solution exr:jll-inner-products
By linearity, $f(x)^{\mathsf T} f(y) = \frac14 (\lVert f(x + y) \rVert^2 - \lVert f(x - y) \rVert^2)$. Subtract $x^{\mathsf T} y = \frac14 (\lVert x + y \rVert^2 - \lVert x - y \rVert^2)$:
$$ \lvert f(x)^{\mathsf T} f(y) - x^{\mathsf T} y \rvert \le \frac{\varepsilon}{4} \big( \lVert x + y \rVert^2 + \lVert x - y \rVert^2 \big) = \frac{\varepsilon}{4} \big( 2 \lVert x \rVert^2 + 2 \lVert y \rVert^2 \big) . $$
Apply @thm:jll-lemma to the $2n$ points $x_1, \dots, x_n, -x_1, \dots, -x_n$. Their differences include $x_i - x_j$ and $x_i + x_j$. For unit vectors the error is then at most $\varepsilon$, with $\ln (2n)$ in place of $\ln n$ in @eq:jll-bound.
:::

::: solution exr:jll-lean-mgf
The lemma `mgf_id_gaussianReal` of Mathlib states the moment generating function of `gaussianReal μ v` as the function `fun t => Real.exp (μ * t + v * t ^ 2 / 2)`. So a rewrite closes the first goal. For the standard normal law the rewrite leaves `Real.exp (0 * t + 1 * t ^ 2 / 2) = Real.exp (t ^ 2 / 2)`, up to the cast of `v` to the real numbers. Then `simp` removes the factors 0 and 1.

```lean
import Mathlib.Probability.Distributions.Gaussian.Real

open ProbabilityTheory

theorem jll_mgf_normal (μ : ℝ) (v : NNReal) (t : ℝ) :
    mgf id (gaussianReal μ v) t = Real.exp (μ * t + v * t ^ 2 / 2) := by
  rw [mgf_id_gaussianReal]

theorem jll_mgf_std_normal (t : ℝ) :
    mgf id (gaussianReal 0 1) t = Real.exp (t ^ 2 / 2) := by
  rw [mgf_id_gaussianReal]
  simp
```
:::

::: solution exr:jll-chi-best
1. Let $\varphi(\lambda) = -\lambda (1 + \varepsilon) k - \frac{k}{2} \ln (1 - 2\lambda)$, the logarithm of the bound. Then $\varphi'(\lambda) = -(1 + \varepsilon) k + k/(1 - 2\lambda)$ and $\varphi''(\lambda) = 2k/(1 - 2\lambda)^2 > 0$. So $\varphi$ is convex, and it is least where $1 - 2\lambda = 1/(1 + \varepsilon)$, that is, at $\lambda = \varepsilon / (2(1 + \varepsilon))$. There $\varphi = -\frac{k}{2} (\varepsilon - \ln (1 + \varepsilon))$, which is @eq:jll-chi-upper.
2. Let $\psi(\lambda) = \lambda (1 - \varepsilon) k - \frac{k}{2} \ln (1 + 2\lambda)$ for $\lambda > 0$. It is convex, and $\psi'(\lambda) = 0$ gives $1 + 2\lambda = 1/(1 - \varepsilon)$, so $\lambda = \varepsilon/(2(1 - \varepsilon))$ and $\psi = \frac{k}{2} (\varepsilon + \ln (1 - \varepsilon))$.
3. The lower bound is the smaller one when $\varepsilon + \ln (1 - \varepsilon) \le -(\varepsilon - \ln (1 + \varepsilon))$, that is, when $\ln \frac{1 + \varepsilon}{1 - \varepsilon} \ge 2\varepsilon$. This holds, since $\ln \frac{1 + \varepsilon}{1 - \varepsilon} = 2 \sum_{j \ge 0} \frac{\varepsilon^{2j+1}}{2j+1}$ and every term of the series is positive. The proof of @thm:jll-chi-squared shows that the lower exponent is at most $-\varepsilon^2/2$. The upper exponent $\varepsilon - \ln(1 + \varepsilon)$ is less than $\varepsilon^2/2$, since $\ln(1 + \varepsilon) > \varepsilon - \varepsilon^2/2$ for $\varepsilon > 0$. So the upper tail needs the cubic term.
:::

::: solution exr:jll-beta
With the new $k$, $k (\varepsilon^2/2 - \varepsilon^3/3)/2 \ge (2 + \beta) \ln n$. So a pair fails with probability at most $2 e^{-(2 + \beta) \ln n} = 2 n^{-2-\beta}$. By the union bound some pair fails with probability at most
$$ \frac{n (n - 1)}{2} \cdot 2 n^{-2-\beta} < n^{-\beta} . $$
For the bitmaps with $\beta = 1$ the right side is $\frac{6}{4}$ times $359.706$, that is, 539.56, so 540 rows.
:::

::: solution exr:jll-net-lower
1. The open balls $B(t, \rho)$ with $t \in T$ cover $B$. So the sum of their volumes is at least the volume of $B$: $\lvert T \rvert c_d \rho^d \ge c_d$, and $\lvert T \rvert \ge \rho^{-d}$.
2. Take a maximal separated set $T \subseteq B$, as in the proof of @thm:jll-net. If some $y \in B$ had $\lVert y - t \rVert \ge \rho$ for all $t \in T$, we could add $y$ to $T$. So $T$ is a $\rho$-net. The balls $B(t, \rho/2)$ are disjoint and lie in $B(0, 1 + \rho/2)$, and the volumes give $\lvert T \rvert \le (1 + 2/\rho)^d$.
3. The least size lies between $(1/\rho)^d$ and $(1 + 2/\rho)^d$. For $\rho < 1$ both are powers of a number larger than 1, so both grow exponentially in $d$.
:::

::: solution exr:jll-sketch-coefficients
1. $X \tilde b - y = X (\tilde b - \hat b) + \hat r$. By the normal equations (@thm:normal-equations), $X^{\mathsf T} \hat r = 0$, so $(Xc)^{\mathsf T} \hat r = c^{\mathsf T} X^{\mathsf T} \hat r = 0$ for each $c$. Pythagoras gives the identity.
2. By @eq:jll-sketch and part 1, $\lVert X (\tilde b - \hat b) \rVert^2 \le \big( \frac{1 + \varepsilon}{1 - \varepsilon} - 1 \big) \lVert \hat r \rVert^2 = \frac{2\varepsilon}{1 - \varepsilon} \lVert \hat r \rVert^2$.
3. Let $\sigma_p$ be the least singular value of $X$. Then $\lVert Xc \rVert \ge \sigma_p \lVert c \rVert$, so
$$ \lVert \tilde b - \hat b \rVert \le \frac{1}{\sigma_p} \sqrt{\frac{2\varepsilon}{1 - \varepsilon}} \, \lVert \hat r \rVert . $$
When $X$ is badly conditioned, $\sigma_p$ is small. A change of $b$ along the right singular vector of $\sigma_p$ changes $Xb$ little, so the residual hardly sees it, and the coefficients can move far.
:::

::: solution exr:jll-random-subspace
1. Let $Q_1 = g_1^2 + \dots + g_k^2$ and $Q_2 = g_{k+1}^2 + \dots + g_d^2$. They are independent, with the laws $\chi^2(k)$ and $\chi^2(d - k)$, and $\lVert g \rVert^2 = Q_1 + Q_2$, so $L = Q_1/(Q_1 + Q_2)$. By symmetry the numbers $\operatorname{E} y_i^2$ are equal, and their sum is $\operatorname{E} \lVert y \rVert^2 = 1$. So each is $1/d$, and $\operatorname{E} L = k/d$.
2. Then $L = Q_1 / (Q_1 + Q_2) \le (1 + a) k / ((1 - a) d)$.
3. Let $a = \varepsilon / (2 + \varepsilon)$ and $h(a) = a^2/2 - a^3/3$. If $L > (1 + \varepsilon) k/d$, then $Q_1 > (1 + a) k$ or $Q_1 + Q_2 < (1 - a) d$. Since $Q_1 + Q_2 \sim \chi^2(d)$ and $d \ge k$, @thm:jll-chi-squared and the union bound give
$$ P\big( L > (1 + \varepsilon) k/d \big) \le e^{-k h(a)/2} + e^{-d h(a)/2} \le 2 e^{-k h(a)/2} . $$
For the lower tail let $a' = \varepsilon/(2 - \varepsilon)$, so that $(1 - a')/(1 + a') = 1 - \varepsilon$. The event $L < (1 - \varepsilon) k/d$ needs $Q_1 < (1 - a') k$ or $Q_1 + Q_2 > (1 + a') d$, and its probability is at most $2 e^{-k h(a')/2}$. Since $a \le a'$ and $h$ is increasing on $(0, 1)$, both tails are at most $2 e^{-k h(a)/2}$.
4. For a pair with $x_i \ne x_j$ let $u = (x_i - x_j) / \lVert x_i - x_j \rVert$. Then $\lVert \sqrt{d/k} \, P u \rVert^2$ has the law of $(d/k) L$, so the pair fails with probability at most $4 e^{-k h(a)/2}$. If $k \ge (4 \ln n + 2 \ln 2) / h(\varepsilon/(2 + \varepsilon))$, this is at most $2/n^2$, and the union bound over the pairs gives the success probability at least $1/n$, as in @thm:jll-lemma. For small $\varepsilon$, $h(\varepsilon/(2 + \varepsilon))$ is near $\varepsilon^2/8$, so this simple proof asks for about four times as many rows as @eq:jll-bound. Dasgupta and Gupta bound the law of $L$ directly and lose no such factor [@dasgupta2003].
:::

::: solution exr:jll-achlioptas
1. By the multinomial theorem $(r^{\mathsf T} x)^{2q}$ is a sum of terms $c_\alpha \prod_j (r_j x_j)^{\alpha_j}$ with $c_\alpha > 0$ and $\sum_j \alpha_j = 2q$, and $(g^{\mathsf T} x)^{2q}$ has the same terms with $g$ in place of $r$. By independence, a term has the expectation $c_\alpha \prod_j x_j^{\alpha_j} \operatorname{E} r_j^{\alpha_j}$. If some $\alpha_j$ is odd, $\operatorname{E} r_j^{\alpha_j} = \operatorname{E} g_j^{\alpha_j} = 0$. If all are even, $\prod_j x_j^{\alpha_j} \ge 0$ and $\operatorname{E} r_j^{\alpha_j} = 1 \le \operatorname{E} g_j^{\alpha_j}$. So each term for $r$ is at most the term for $g$.
2. For $t \ge 0$, $e^{tY} = \sum_q t^q Y^q / q!$ has nonnegative terms, so part 1 gives $\operatorname{E} e^{tY} \le \operatorname{E} e^{t (g^{\mathsf T} x)^2}$. The variable $g^{\mathsf T} x$ is standard normal (@thm:normal-affine), so its square has the law $\chi^2(1)$, and the right side is $(1 - 2t)^{-1/2}$. The rows of $R$ are independent, so $\operatorname{E} e^{t \lVert Rx \rVert^2} \le (1 - 2t)^{-k/2}$, and the proof of the upper tail of @thm:jll-chi-squared goes through unchanged.
3. The cross terms of $Y$ have the mean 0, so $\operatorname{E} Y = \lVert x \rVert^2 = 1$, and part 1 gives $\operatorname{E} Y^2 \le \operatorname{E} (g^{\mathsf T} x)^4 = 3$. So $\operatorname{E} e^{-\lambda Y} \le 1 - \lambda + \frac32 \lambda^2$. Markov's inequality for $e^{-\lambda \lVert Rx \rVert^2}$, as in the proof of the lower tail, gives
$$ P\big( \lVert Rx \rVert^2 \le (1 - \varepsilon) k \big) \le e^{\lambda (1 - \varepsilon) k} \big( \operatorname{E} e^{-\lambda Y} \big)^k \le \Big( e^{\lambda (1 - \varepsilon)} \big( 1 - \lambda + \tfrac32 \lambda^2 \big) \Big)^k . $$
4. Both tails are now at most $e^{-k (\varepsilon^2/2 - \varepsilon^3/3)/2}$, so @eq:jll-one-vector holds for $Rx/\sqrt{k}$, for each $x$ after scaling to length 1. The proof of @exr:jll-beta then gives the success probability $1 - n^{-\beta}$.
:::

::: hint exr:jll-bitmaps-draws
Use one matrix of 400 rows for each seed, and take its first $k$ rows for each $k$, as the function `Extremes` does. The distortion is the larger of $1 - \min r_{ij}$ and $\max r_{ij} - 1$. Each seed needs all 1613706 pairs at each $k$, so update the squared distances row by row, as `Recall` does.
:::
