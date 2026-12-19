---
title: The Berry-Esseen theorem
---

P1 stated the Berry-Esseen bound with the constant $0.4748$ and gave no proof (@prop:berry-esseen). This section proves it with the constant $3$, as the **Berry-Esseen theorem**. The proof needs a new tool: an inequality that turns a bound on characteristic functions into a bound on distribution functions.

## The exact error for the binomial law

::: example ex:lind-binomial-error (The binomial law with p = 0.1)
Let $S_n$ have the binomial law with the parameters $n$ and $p = 0.1$, and let $d_n = \sup_x \lvert \mathbb{P}(S_n \le x) - \Phi((x - np)/\sqrt{npq}) \rvert$. The binomial law is a lattice law, so the supremum is at an atom, taken from the left or from the right. @alg:lind-berry-esseen computes it from the exact law. For one trial, $\rho/\sigma^3 = (p^2 + q^2)/\sqrt{pq} = 2.7333$. The table gives $d_n$, the product $\sqrt{n} \, d_n$, and the ratio of $d_n$ to $\rho/(\sigma^3 \sqrt{n})$.

| $n$ | $10$ | $100$ | $1000$ | $10^4$ |
|:---|---:|---:|---:|---:|
| $d_n$ | $0.23610$ | $0.08316$ | $0.02660$ | $0.00842$ |
| $\sqrt{n} \, d_n$ | $0.7466$ | $0.8316$ | $0.8411$ | $0.8421$ |
| $d_n \sigma^3 \sqrt{n} / \rho$ | $0.2732$ | $0.3042$ | $0.3077$ | $0.3081$ |

For the fair coin, $\rho/\sigma^3 = 1$ and $\sqrt{n} \, d_n$ is $0.3891$, $0.3979$, $0.3988$ and $0.3989$. So $d_n$ falls like $1/\sqrt{n}$, and the constant in front of $\rho/(\sigma^3 \sqrt{n})$ stays below $0.4$ in both cases.
:::

::: algorithm alg:lind-berry-esseen (The exact error for the binomial law)
```go file=examples/P3/clt/clt.go region=berryesseen
m, s := float64(n)*p, math.Sqrt(float64(n)*p*(1-p))
return KolmogorovLattice(Binomial(n, p), m, s)
```
:::

`Binomial` computes the probabilities $\binom{n}{k} p^k q^{n-k}$ with the logarithm of the gamma function, and `KolmogorovLattice` compares the distribution function with $\Phi$ at each atom, from both sides. It needs $O(n)$ steps. @fig:lind-berry-esseen draws the gap for $n = 100$ and the product $\sqrt{n} \, d_n$ for both values of $p$.

::: figure fig:lind-berry-esseen {fig=p3-lind-berry-esseen width=1.0 panels=2}
(a) The distribution function of the standardized binomial law with $n = 100$ and $p = 0.1$, against $\Phi$. The largest gap, $0.083$, is at a jump. (b) The product $\sqrt{n} \, d_n$ against $\log_{10} n$, for $p = 0.1$ (dots) and $p = 0.5$ (circles), with the Berry-Esseen bounds $0.4748 \rho/\sigma^3$ (dashed).
:::

## The smoothing inequality

A distribution function $F$ is not smooth, and its characteristic function need not be integrable. The idea is to add a small independent variable $Y$ with a smooth law, whose characteristic function vanishes outside $[-T, T]$. Then the inversion formula applies to $X + Y$, and the error that $Y$ adds is of the size $1/T$. The law of $Y$ comes from @prop:chf-polya. Scaled by $1/T$, it has the density and the characteristic function
$$ h_T(y) = \frac{1 - \cos Ty}{\pi T y^2} , \qquad \omega_T(t) = \Big( 1 - \frac{\lvert t \rvert}{T} \Big)_+ . $$ {#eq:lind-smoothing-kernel}

::: proposition prop:lind-smoothing (The smoothing inequality)
Let $F$ and $G$ be distribution functions with the characteristic functions $\varphi$ and $\gamma$ and finite first absolute moments. Suppose that $G$ has a density bounded by $m$. Then for each $T > 0$,
$$ \sup_x \lvert F(x) - G(x) \rvert \le \frac{1}{\pi} \int_{-T}^{T} \frac{\lvert \varphi(t) - \gamma(t) \rvert}{\lvert t \rvert} \, dt + \frac{24 m}{\pi T} . $$ {#eq:lind-smoothing}
:::

::: proof
Let $\Delta = F - G$, $\eta = \sup_x \lvert \Delta(x) \rvert$, and $\eta_T = \frac{1}{2\pi} \int_{-T}^{T} \lvert \varphi(t) - \gamma(t) \rvert / \lvert t \rvert \, dt$. Then @eq:lind-smoothing says $\eta \le 2 \eta_T + 24m/(\pi T)$. We may assume $\eta_T < \infty$. In fact $\lvert \varphi(t) - 1 \rvert \le \lvert t \rvert \int \lvert x \rvert \, dF(x)$, by $\lvert e^{iu} - 1 \rvert \le \lvert u \rvert$, and the same holds for $\gamma$, so the integrand is bounded.

Step 1. Let $X \sim F$, $X' \sim G$, and $Y$ with the density $h_T$, independent of $X$ and of $X'$. By @prop:chf-sum, $X + Y$ and $X' + Y$ have the characteristic functions $\varphi \omega_T$ and $\gamma \omega_T$. They vanish outside $[-T, T]$, so by @prop:chf-density the two laws have continuous densities $f_T$ and $g_T$, with
$$ f_T(x) - g_T(x) = \frac{1}{2\pi} \int_{-T}^{T} e^{-itx} (\varphi(t) - \gamma(t)) \omega_T(t) \, dt . $$
Let $\Delta_T(x) = \mathbb{P}(X + Y \le x) - \mathbb{P}(X' + Y \le x)$. By Fubini's theorem (@thm:fub-fubini), $\Delta_T(x) = \int \Delta(x - y) h_T(y) \, dy$. Let
$$ R(x) = \frac{1}{2\pi} \int_{-T}^{T} e^{-itx} \, \frac{(\varphi(t) - \gamma(t)) \omega_T(t)}{-it} \, dt . $$
The function $u(t) = (\varphi(t) - \gamma(t)) \omega_T(t)/(-it)$ is bounded and vanishes outside $[-T, T]$. By @thm:mct-parameter-derivative, $R' = f_T - g_T = \Delta_T'$. By the Riemann-Lebesgue lemma (@exr:ftc-riemann-lebesgue), $R(x) \to 0$ as $x \to \pm \infty$, and $\Delta_T(x) \to 0$ too, since it is the difference of two distribution functions. So $R - \Delta_T$ is a constant that tends to $0$, and $\Delta_T = R$. Hence $\lvert \Delta_T(x) \rvert \le \eta_T$ for all $x$.

Step 2. Let $0 < \varepsilon < \eta$. Suppose first that $\Delta(x_0) \ge \eta - \varepsilon$ for some $x_0$. For $s \ge 0$, $F(x_0 + s) \ge F(x_0)$ and $G(x_0 + s) \le G(x_0) + ms$, so $\Delta(x_0 + s) \ge \eta - \varepsilon - ms$. Let $h = \eta/(2m)$ and $x_1 = x_0 + h$. For $\lvert y \rvert \le h$, the point $x_1 - y = x_0 + (h - y)$ has $0 \le h - y \le 2h$, so
$$ \Delta(x_1 - y) \ge \eta - \varepsilon - m(h - y) = \frac{\eta}{2} - \varepsilon + my . $$
For $\lvert y \rvert > h$, $\Delta(x_1 - y) \ge -\eta$. The density $h_T$ is even, so the term $my$ integrates to $0$ over $\lvert y \rvert \le h$. With $q = \mathbb{P}(\lvert Y \rvert > h)$,
$$ \eta_T \ge \Delta_T(x_1) \ge \Big( \frac{\eta}{2} - \varepsilon \Big)(1 - q) - \eta q \ge \frac{\eta}{2} - \varepsilon - \frac{3 \eta}{2} q . $$
Since $1 - \cos Ty \le 2$, $q \le 2 \int_h^\infty \frac{2}{\pi T y^2} \, dy = \frac{4}{\pi T h}$, and $\frac{3\eta}{2} q \le \frac{6 \eta}{\pi T h} = \frac{12 m}{\pi T}$. Let $\varepsilon \to 0$: $\eta \le 2 \eta_T + 24m/(\pi T)$. If instead $\Delta(x_0) \le -\eta + \varepsilon$, the same steps with $s \le 0$, $x_1 = x_0 - h$, and the signs reversed give the same bound.
:::

The term $24m/(\pi T)$ is the price of the smoothing. A large $T$ makes it small, but then the integral covers more of the line, where $\varphi$ and $\gamma$ may differ more. The proof of the theorem chooses $T$ of the order $\sqrt{n}$.

## The theorem

::: theorem thm:lind-berry-esseen (The Berry-Esseen theorem)
Let $X_1, X_2, \ldots$ be independent with the same law, the mean $\mu$, the variance $\sigma^2 > 0$, and $\rho = \mathbb{E} \lvert X_1 - \mu \rvert^3 < \infty$. Let $F_n$ be the distribution function of $(X_1 + \cdots + X_n - n \mu)/(\sigma \sqrt{n})$. Then for each $n \ge 1$,
$$ \sup_x \lvert F_n(x) - \Phi(x) \rvert \le \frac{3 \rho}{\sigma^3 \sqrt{n}} . $$
:::

::: proof
Replace $X_k$ by $(X_k - \mu)/\sigma$. Then $\mu = 0$, $\sigma = 1$, $\rho$ becomes $\rho/\sigma^3$, and $\rho \ge 1$ by the remark after @prop:berry-esseen. For $n \le 9$ the bound is at least $3/\sqrt{9} = 1$, and a distance between two distribution functions is at most $1$. So let $n \ge 10$.

Let $\varphi$ be the characteristic function of $X_1$. Then $F_n$ has the characteristic function $\varphi(t/\sqrt{n})^n$, by @prop:chf-sum and part 4 of @prop:chf-basic. Apply @prop:lind-smoothing with $G = \Phi$, $m = 1/\sqrt{2\pi}$ and $T = 4\sqrt{n}/(3\rho)$. The second term is
$$ \frac{24 m}{\pi T} = \frac{18}{\pi \sqrt{2\pi}} \cdot \frac{\rho}{\sqrt{n}} = 2.2858 \, \frac{\rho}{\sqrt{n}} . $$
For the first term, fix $t$ with $\lvert t \rvert \le T$ and let $s = t/\sqrt{n}$, so that $\rho \lvert s \rvert \le 4/3$. By part 3 of @thm:chf-moments with $n = 2$,
$$ \Big\lvert \varphi(s) - 1 + \frac{s^2}{2} \Big\rvert \le \frac{\rho \lvert s \rvert^3}{6} \le \frac{4}{3} \cdot \frac{s^2}{6} = \frac{2 s^2}{9} . $$
Since $\rho \ge 1$, also $\lvert s \rvert \le 4/3$, so $1 - s^2/2 \ge 0$, and so $\lvert \varphi(s) \rvert \le 1 - s^2/2 + 2s^2/9 = 1 - 5s^2/18 \le e^{-5s^2/18}$. Let $a = \varphi(s)$, $b = e^{-s^2/2}$ and $c = e^{-5s^2/18}$. Then $\lvert a \rvert \le c$ and $b \le c$. By @lem:chf-power-gap applied to $a/c$ and $b/c$,
$$ \lvert a^n - b^n \rvert = c^n \Big\lvert \Big( \frac{a}{c} \Big)^n - \Big( \frac{b}{c} \Big)^n \Big\rvert \le n c^{n-1} \lvert a - b \rvert . $$
Since $\lvert e^{-x} - 1 + x \rvert \le x^2/2$ for $x \ge 0$, $\lvert a - b \rvert \le \rho \lvert s \rvert^3/6 + s^4/8$. For $n \ge 10$, $c^{n-1} = e^{-5(n-1)t^2/(18n)} \le e^{-t^2/4}$. So
$$ \lvert \varphi(t/\sqrt{n})^n - e^{-t^2/2} \rvert \le e^{-t^2/4} \Big( \frac{\rho \lvert t \rvert^3}{6\sqrt{n}} + \frac{t^4}{8n} \Big) . $$
Divide by $\lvert t \rvert$ and integrate over $\mathbb{R}$, with $\int t^2 e^{-t^2/4} \, dt = 4\sqrt{\pi}$ and $\int \lvert t \rvert^3 e^{-t^2/4} \, dt = 16$:
$$ \frac{1}{\pi} \int_{-T}^{T} \frac{\lvert \varphi(t/\sqrt{n})^n - e^{-t^2/2} \rvert}{\lvert t \rvert} \, dt \le \frac{2}{3\sqrt{\pi}} \cdot \frac{\rho}{\sqrt{n}} + \frac{2}{\pi n} . $$
Since $\rho \ge 1$ and $n \ge 10$, $\frac{2}{\pi n} \le \frac{2}{\pi \sqrt{10}} \cdot \frac{\rho}{\sqrt{n}}$. The three constants are $0.3761$, $0.2013$ and $2.2858$, and their sum is $2.8632 < 3$.
:::

The constant $3$ is not the best. The proof loses in each step: the smoothing kernel is not the best one, the bound on $\lvert \varphi \rvert$ is crude, and the error terms are added. Esseen's first proof gave $7.59$ [@esseen1942]. With much more work, Shevtsova reduced it to $0.4748$ [@shevtsova2011], and P1 quotes her result. No constant below $0.4097$ works for all laws. In the example, the ratio $d_n \sigma^3 \sqrt{n}/\rho$ stays near $0.31$ for $p = 0.1$ and near $0.40$ for the fair coin.

The same method works for independent terms with different laws. Then $\rho/(\sigma^3 \sqrt{n})$ is replaced by Lyapunov's ratio $\rho_n = \sum_k \mathbb{E} \lvert X_{n,k} \rvert^3$ of @def:lind-lyapunov with $\delta = 1$. Feller proves the bound $6 \rho_n$ in this form [@feller1971]. For the cycles of @ex:lind-cycles-clt, the ratio $d_n/\rho_n$ is $0.3254$, $0.3007$, $0.2873$, $0.2773$ and $0.2756$ for $n = 10, 10^2, \ldots, 10^5$. So the error of the normal approximation to the number of cycles is about $0.28 \rho_n$, and $\rho_n$ is $0.29$ for $n = 10^5$. @fig:lind-opening shows both.

::: check chk:lind-berry-esseen
1. For the fair coin, $\rho/\sigma^3 = 1$. How large must $n$ be for the bound of @thm:lind-berry-esseen to be at most $0.01$? And for the bound $0.4748 \rho/(\sigma^3 \sqrt{n})$?
2. In the proof of @prop:lind-smoothing, why can we not take $Y = 0$?
3. The binomial law with $n = 100$ and $p = 0.1$ has $d_n = 0.08316$. Compare it with the bounds of @thm:lind-berry-esseen and of @prop:berry-esseen.
:::
