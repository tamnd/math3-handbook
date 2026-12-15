---
title: Solutions
---

## Check yourself

::: answer chk:jd-random-vectors
1. $F_{X,Y}(3.5, 2) = \mathbb{P}(X \le 3) \, \mathbb{P}(Y \le 2) = \frac{3 \cdot 2}{36} = \frac16$. The rectangle formula gives $\mathbb{P}(2 < X \le 4, \ 1 < Y \le 3) = \frac{4 \cdot 3 - 2 \cdot 3 - 4 \cdot 1 + 2 \cdot 1}{36} = \frac{4}{36} = \frac19$: two values of $X$ and two values of $Y$.
2. $\{X \le x, X \le y\} = \{X \le \min(x, y)\}$, so $F_{X,Y}(x, y) = F_X(\min(x, y))$.
3. Let $y \to \infty$: $F_X(x) = 1 - e^{-x}$, and in the same way $F_Y(y) = 1 - e^{-2y}$, for $x, y \ge 0$. Then $\mathbb{P}(X \le 1, Y > 1) = F_X(1) - F(1, 1) = (1 - e^{-1}) e^{-2} \approx 0.086$.
:::

::: answer chk:jd-joint-densities
1. $\mathbb{P}(X = Y) = p(0, 0) + p(1, 1) + p(2, 2) = \frac18 + \frac28 + \frac18 = \frac12$, and $\mathbb{P}(Y - X = 1) = p(0, 1) + p(1, 2) + p(2, 3) = \frac12$. The third toss is a head with the probability $\frac12$.
2. $\int_0^1 \int_0^2 xy \, dy \, dx = \frac12 \cdot 2 = 1$, so $c = 1$. Then $f_X(x) = \int_0^2 xy \, dy = 2x$ on $[0, 1]$ and $f_Y(y) = \int_0^1 xy \, dx = \frac{y}{2}$ on $[0, 2]$.
3. The density is 2 on the triangle $0 < x < y < 1$. The part with $y > 2x$ is the triangle with the corners $(0, 0)$, $(0, 1)$ and $(\frac12, 1)$, of the area $\frac14$. So $\mathbb{P}(Y > 2X) = 2 \cdot \frac14 = \frac12$.
4. $\mathbb{P}(\max(X, Y) = k) = \frac{2k - 1}{36}$, so $\mathbb{E}[\max(X, Y)] = \frac{1 + 6 + 15 + 28 + 45 + 66}{36} = \frac{161}{36} \approx 4.47$.
:::

::: answer chk:jd-independence
1. The cell $(0, 2)$: $p(0, 2) = 0$, but $\mathbb{P}(X = 0) \, \mathbb{P}(Y = 2) = \frac14 \cdot \frac38 > 0$.
2. Yes. $6 e^{-2x - 3y} = 2e^{-2x} \cdot 3 e^{-3y}$, and both factors are densities, so they are the marginal densities, by @thm:independence-product-density.
3. No. If $X + Y > 1.8$, then $X > 0.8$ and $Y > 0.8$, so $|X - Y| < 0.2$. So $\mathbb{P}(X + Y > 1.8, \ X - Y > 0.2) = 0$, but both events have a positive probability.
:::

::: answer chk:jd-sums
1. $\mathbb{P}(X + Y = s)$ is $\frac19$, $\frac29$, $\frac39$, $\frac29$, $\frac19$ for $s = 0, 1, 2, 3, 4$.
2. The total number of calls is $\operatorname{Poisson}(3)$ by @thm:jd-poisson-sum, so the probability is $e^{-3} \approx 0.050$.
3. The density of the sum is $s$ on $[0, 1]$, so $\mathbb{P}(U_1 + U_2 \le 0.5) = \int_0^{0.5} s \, ds = \frac18$. The triangle $u_1 + u_2 \le 0.5$ in the unit square has the area $\frac12 \cdot 0.5^2 = \frac18$.
:::

::: answer chk:jd-covariance
1. $\operatorname{Var}(2X - Y) = 4 \cdot 4 + 9 = 25$, and $\operatorname{Cov}(X + Y, X - Y) = \operatorname{Var}(X) - \operatorname{Var}(Y) = -5$.
2. $\operatorname{Cov}(X, -3X + 5) = -3 \operatorname{Var}(X)$ and $\sigma(-3X + 5) = 3 \sigma(X)$, so $\rho = -1$.
3. $T = 10 - H$, so $\operatorname{Cov}(H, T) = -\operatorname{Var}(H) = -2.5$ and $\rho(H, T) = -1$.
:::

::: answer chk:jd-change-of-variables
1. $\mathbb{P}(R \le r) = \frac{\pi r^2}{\pi} = r^2$ for $0 \le r \le 1$, so $R$ has the density $2r$ on $[0, 1]$.
2. $\mathbb{P}(R > 2) = e^{-2} \approx 0.135$. The angle is independent of $R$ and uniform, so $\mathbb{P}(Y > 0, R \le 1) = \frac12 (1 - e^{-1/2}) \approx 0.197$.
3. The chord $2 |\sin(\Delta / 2)|$ is longer than 1 when $|\sin(\Delta/2)| > \frac12$. The angle $\Delta / 2$ is uniform on $[0, \pi)$, and the condition holds on $(\frac{\pi}{6}, \frac{5\pi}{6})$. So the probability is $\frac23$.
:::

::: answer chk:jd-bivariate-normal
1. $\operatorname{Var}(X + Y) = 1 + 1 + 2 \cdot 0.6 = 3.2$, and $X + Y \sim \mathcal{N}(0, 3.2)$. So $\mathbb{P}(X + Y > 2) = 1 - \Phi(2 / \sqrt{3.2}) \approx 1 - \Phi(1.12) \approx 0.13$.
2. $\operatorname{Cov}(X, Y - aX) = \rho - a$, so $a = \rho$. Yes: by part 3 of @prop:jd-bivariate-normal, $(X, Y - \rho X)$ has the law of $(Z_1, \sqrt{1 - \rho^2} Z_2)$, a pair of independent variables.
3. For $\rho < 0$ they are long along the line $y = -x$. The ratio of the half-axes is $\sqrt{(1 - \rho)/(1 + \rho)} = \sqrt{1.3 / 0.7} \approx 1.36$.
:::

## Exercises

::: solution exr:jd-table-marginals
1. $X$ takes the values $0, 1, 2$ with the probabilities $0.3$, $0.5$, $0.2$, and $Y$ takes the values $0, 1$ with the probabilities $0.4$, $0.6$.
2. No: $p(0, 0) = 0.1$, but $\mathbb{P}(X = 0) \, \mathbb{P}(Y = 0) = 0.12$.
3. $\mathbb{P}(X > Y) = p(1, 0) + p(2, 0) + p(2, 1) = 0.4$. Next $\mathbb{E}[XY] = 1 \cdot 0.3 + 2 \cdot 0.1 = 0.5$, $\mathbb{E}[X] = 0.9$ and $\mathbb{E}[Y] = 0.6$, so $\operatorname{Cov}(X, Y) = 0.5 - 0.54 = -0.04$.
:::

::: solution exr:jd-cdf-rectangle
1. $F_X(x) = F(x, 1) = \frac12 x(x + 1)$ for $0 \le x \le 1$.
2. $F(1, 1) - F(\frac12, 1) - F(1, \frac12) + F(\frac12, \frac12) = 1 - \frac38 - \frac38 + \frac18 = \frac38$.
3. $F = \frac12 (x^2 y + x y^2)$, so $\frac{\partial F}{\partial x} = xy + \frac12 y^2$ and $\frac{\partial^2 F}{\partial x \, \partial y} = x + y$, the density of @ex:jd-x-plus-y.
:::

::: solution exr:jd-factor-check
1. $f_X(x) = e^{-x}$ and $f_Y(y) = e^{-y}$; $f = f_X f_Y$, so they are independent.
2. $f_X(x) = \int_x^1 8xy \, dy = 4x(1 - x^2)$ and $f_Y(y) = \int_0^y 8xy \, dx = 4y^3$ on $(0, 1)$. The product is positive for $x > y$, where $f = 0$, so they are dependent (@pit:jd-region-not-product).
3. $f_X(x) = \frac14 \int_{-1}^1 (1 + xy) \, dy = \frac12$ on $[-1, 1]$, and $f_Y = \frac12$ too. The product is $\frac14 \ne f$, so they are dependent.
:::

::: solution exr:jd-sum-difference
1. $\operatorname{Var}(X) = \operatorname{Var}(Y) = \frac{35}{12}$, so $\operatorname{Var}(U) = \operatorname{Var}(V) = \frac{35}{6}$; $-Y$ has the same variance as $Y$.
2. $\operatorname{Cov}(X + Y, X - Y) = \operatorname{Var}(X) - \operatorname{Var}(Y) = 0$.
3. No. $U = 2$ forces $X = Y = 1$ and $V = 0$, so $\mathbb{P}(U = 2, V = 1) = 0$, but $\mathbb{P}(U = 2) \, \mathbb{P}(V = 1) = \frac{1}{36} \cdot \frac{5}{36} > 0$.
:::

::: solution exr:jd-correlation-units
1. $\operatorname{Cov}(aX + b, cY + d) = ac \operatorname{Cov}(X, Y)$ by @prop:jd-covariance-rules, and the standard deviations are $|a| \sigma(X)$ and $|c| \sigma(Y)$. So the correlation is $\frac{ac}{|ac|} \rho(X, Y)$.
2. No. Here $a = 1.8 > 0$, so the correlation is the same in both tables. The covariance changes by the factor $1.8$.
:::

::: solution exr:jd-exponential-sum
1. $f_{X+Y}(s) = \int_0^s \lambda e^{-\lambda x} \lambda e^{-\lambda (s - x)} \, dx = \lambda^2 e^{-\lambda s} \int_0^s dx = \lambda^2 s e^{-\lambda s}$ for $s > 0$.
2. The sum $S_n$ of the first $n$ variables is independent of $X_{n+1}$ by @prop:jd-functions-independent. If $S_n$ has the stated density, then $f_{S_{n+1}}(s) = \int_0^s \frac{\lambda^n x^{n-1} e^{-\lambda x}}{(n-1)!} \lambda e^{-\lambda (s - x)} dx = \frac{\lambda^{n+1} e^{-\lambda s}}{(n-1)!} \cdot \frac{s^n}{n}$, which is the formula for $n + 1$.
3. With $\lambda = 1$, $\mathbb{P}(X + Y > 3) = \int_3^\infty s e^{-s} \, ds = (1 + 3) e^{-3} \approx 0.199$.
:::

::: solution exr:jd-indicator-covariance
1. Each ordering of the balls is equally likely, so the ball at draw $i$ is each ball with the probability $\frac1N$, and the pair of balls at the draws $i$ and $j$ is each ordered pair with the probability $\frac{1}{N(N-1)}$. Count the red balls and the ordered pairs of red balls.
2. $\operatorname{Cov}(I_i, I_j) = \frac{K(K-1)}{N(N-1)} - \frac{K^2}{N^2} = -\frac{p(1 - p)}{N - 1}$. A red ball at draw $i$ leaves fewer red balls for draw $j$.
3. $\operatorname{Var}\big( \sum_i I_i \big) = np(1-p) - n(n-1) \frac{p(1-p)}{N-1} = np(1 - p) \frac{N - n}{N - 1}$.
:::

::: solution exr:jd-min-max
1. $\mathbb{E}[m] = \int_0^1 x \cdot 2(1 - x) \, dx = \frac13$ and $\mathbb{E}[M] = \int_0^1 y \cdot 2y \, dy = \frac23$.
2. $\{m, M\} = \{U, V\}$, so $mM = UV$ and $\mathbb{E}[mM] = \mathbb{E}[U] \, \mathbb{E}[V] = \frac14$. So $\operatorname{Cov}(m, M) = \frac14 - \frac29 = \frac{1}{36}$.
3. $\mathbb{E}[m^2] = \int_0^1 x^2 \cdot 2(1 - x) \, dx = \frac16$, so $\operatorname{Var}(m) = \frac16 - \frac19 = \frac{1}{18}$. In the same way $\operatorname{Var}(M) = \frac12 - \frac49 = \frac{1}{18}$. So $\rho(m, M) = \frac{1/36}{1/18} = \frac12$.
:::

::: solution exr:jd-binomial-sum
1. With $q = 1 - p$, $\mathbb{P}(X + Y = j) = \sum_k \binom{m}{k} p^k q^{m-k} \binom{n}{j-k} p^{j-k} q^{n-j+k} = p^j q^{m+n-j} \sum_k \binom{m}{k} \binom{n}{j-k} = \binom{m+n}{j} p^j q^{m+n-j}$.
2. A group of $j$ people has $k$ women and $j - k$ men for one $k$, and there are $\binom{m}{k} \binom{n}{j-k}$ such groups.
3. Let $X$ count the successes in the first $m$ of $m + n$ independent trials and $Y$ in the last $n$. They are independent by @prop:jd-functions-independent, and $X + Y$ counts all the successes.
:::

::: solution exr:jd-sample-variance
1. Write $X_i - \bar X = (X_i - \mu) - (\bar X - \mu)$, square and add. The middle term is $-2 (\bar X - \mu) \sum_i (X_i - \mu) = -2n (\bar X - \mu)^2$.
2. $\mathbb{E}\big[ \sum_i (X_i - \bar X)^2 \big] = n \sigma^2 - n \cdot \frac{\sigma^2}{n} = (n - 1) \sigma^2$, since $\operatorname{Var}(\bar X) = \sigma^2 / n$.
3. The mean $\bar X$ is closer to the data than $\mu$, so the squares about $\bar X$ are too small on average. Division by $n$ would give the mean $\frac{n-1}{n} \sigma^2$.
:::

::: solution exr:jd-portfolio
1. $\operatorname{Cov}(X, Y) = 2\rho$, so $v(t) = 4t^2 + (1 - t)^2 + 4\rho \, t(1 - t)$.
2. For $\rho = 0$, $v'(t) = 8t - 2(1 - t) = 0$ at $t = \frac15$, and $v(\frac15) = \frac{4}{25} + \frac{16}{25} = 0.8$. This is less than both variances: two independent risks partly cancel.
3. For $\rho = 0.5$, $v(t) = 3t^2 + 1$, so the best choice is $t = 0$ with $v = 1$. For $\rho = -1$, $v(t) = (3t - 1)^2$, so $t = \frac13$ gives a return with no variance at all.
:::

::: solution exr:jd-lean-covariance
```lean
open MeasureTheory ProbabilityTheory

example {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} {X Y : Ω → ℝ}
    (h : IndepFun X Y μ) (hX : MemLp X 2 μ) (hY : MemLp Y 2 μ) :
    cov[X, Y; μ] = 0 := by
  exact h.covariance_eq_zero hX hY
```

`MemLp X 2 μ` says that $X$ is measurable, up to a null set, and that $\mathbb{E}[X^2] < \infty$: the finite second moment of @prop:jd-covariance-rules. The theorem does not ask that $\mu$ is a probability measure. If $X = 0$ almost everywhere, the covariance is 0; otherwise the proof in Mathlib shows that independence forces $\mu$ to have the total mass 1.
:::

::: solution exr:jd-bertrand-sim
1. With the seed $(2026, 7)$ the test of the package prints the table of @sec:jd-change-of-variables.
2. A model function draws a point in the disc by rejection, as in the region `midpoint`, and an angle $\varphi$ uniform in $[0, \pi)$. The distance of the chord from the centre is $|x \sin \varphi - y \cos \varphi|$. With $10^6$ chords and the seed $(2026, 11)$ the frequency of long chords is $0.6081$.
3. The chord is long when $R |\sin \Phi| < \frac12$. For $R \le \frac12$ this always holds. For $R = r > \frac12$ it has the probability $\frac{2}{\pi} \arcsin \frac{1}{2r}$. With the density $2r$ of $R$ and an integration by parts,
$$ \frac14 + \int_{1/2}^1 2r \cdot \frac{2}{\pi} \arcsin \frac{1}{2r} \, dr = \frac13 + \frac{\sqrt3}{2\pi} \approx 0.6090 . $$
The simulation is within 2 standard deviations, $0.0005$ each, of this value. Each new model gives a new answer.
:::

::: hint exr:jd-convolution-general
1. $\mathbb{P}(S \le t) = \int_{-\infty}^{\infty} \int_{-\infty}^{t - x} f(x, y) \, dy \, dx$. Put $y = s - x$ in the inner integral and swap the order.
2. For $s \le 1$ the integrand $f(x, s - x) = s$ is nonzero for $0 \le x \le s$; for $s \ge 1$, for $s - 1 \le x \le 1$.
3. $\mathbb{E}[S] = \frac76$, and also $\mathbb{E}[X] + \mathbb{E}[Y] = 2 \cdot \frac{7}{12}$.
:::

::: hint exr:jd-uncorrelated-dependent
1. $\mathbb{E}[XY] = \frac12 \mathbb{E}[\sin 2\Theta] = 0$, but $X^2 + Y^2 = 1$.
2. If $X = a + bI$ and $Y = c + dJ$ with indicators $I$, $J$, then $\operatorname{Cov}(I, J) = 0$ gives $\mathbb{P}(I = 1, J = 1) = \mathbb{P}(I = 1) \, \mathbb{P}(J = 1)$. The other three cells follow by subtraction.
3. Take $(X, Y)$ uniform on the four points $(\pm 1, 0)$ and $(0, \pm 1)$.
:::

::: hint exr:jd-needle
1. The distance from the centre to the end of the needle, measured across the lines, is $\frac12 \sin \Theta$.
2. The joint density is $\frac{2}{\pi}$ on $[0, \frac12] \times [0, \pi)$; integrate it over $d \le \frac12 \sin \theta$.
3. Use $\hat\pi = 2n / C$ with $C$ crossings. The standard deviation of $C / n$ is $\sqrt{p(1 - p)/n} \approx 0.015$ with $p = 2/\pi$, and the estimate of $\pi$ has the standard deviation about $\frac{2}{p^2} \cdot 0.015 \approx 0.075$.
:::

::: hint exr:jd-ratio-cauchy
1. $X = R \cos \Theta$ and $Y = R \sin \Theta$.
2. The tangent has the period $\pi$, so $\tan \Theta$ has the law of $\tan$ of a uniform angle in $(-\frac{\pi}{2}, \frac{\pi}{2})$. Then $\mathbb{P}(\tan \Theta \le t) = \frac12 + \frac{1}{\pi} \arctan t$.
3. $X$ is often near 0, so the ratio is often large.
:::

::: hint exr:jd-ellipse-probability
1. Part 3 of @prop:jd-bivariate-normal gives $(X, W)$ the law of $(Z_1, Z_2)$.
2. Use @eq:jd-complete-square.
3. The region is $X^2 + W^2 \le c$; use @ex:jd-polar-normal.
4. $c = -2 \log(1 - q)$ for the probability $q$: $0.58$, $1.39$, $2.77$ and $5.99$.
:::

::: hint exr:jd-bertrand
1. With $\ell \in [0, 2]$: in the model of the endpoints $\mathbb{P}(L \le \ell) = \frac{2}{\pi} \arcsin \frac{\ell}{2}$; in the model of the radius $1 - \sqrt{1 - \ell^2/4}$; in the model of the midpoint $\ell^2 / 4$. At $\ell = \sqrt 3$ these give back $\frac13$, $\frac12$ and $\frac14$.
2. Jaynes asks that the answer does not change when the circle is turned, scaled or moved a little relative to the straws. Only the radius model, with the answer $\frac12$, passes, and his experiment with straws agreed with it [@jaynes1973].
3. Count the long chords, and compare the fraction with $\frac13$, $\frac12$ and $\frac14$ by the standard deviation $\sqrt{p(1-p)/n}$.
:::
