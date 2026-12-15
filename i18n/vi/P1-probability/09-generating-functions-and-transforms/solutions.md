---
title: Lời giải
source: content/P1-probability/09-generating-functions-and-transforms/solutions.md
source_hash: "e88ea771"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gf-pgf
1. $(1 + s)^3 / 8 = (\frac12 + \frac12 s)^3$, hàm sinh xác suất của $\operatorname{Bin}(3, \frac12)$. Hệ số của $s^2$ là $\mathbb{P}(X = 2) = \frac38$, và $G'(1) = 3 \cdot 2^2 / 8 = \frac32$.
2. $G(s) = \frac{1}{n + 1} (1 + s + \cdots + s^n) = \dfrac{1 - s^{n+1}}{(n + 1)(1 - s)}$.
3. (a) Có: $X = 2$ với xác suất 1. (b) Không: hệ số của $s^2$ là $-\frac12 < 0$, và theo @prop:gf-pgf-properties các hệ số của một hàm sinh xác suất là các xác suất. (c) Có: $s \, e^{s-1}$ là $s$ nhân với hàm sinh xác suất của $\operatorname{Poisson}(1)$, nên nó là hàm sinh xác suất của $1 + Y$ với $Y \sim \operatorname{Poisson}(1)$.
:::

::: answer chk:gf-sums
1. $(\frac12 + \frac12 s)^3 (\frac12 + \frac12 s)^5 = (\frac12 + \frac12 s)^8$, nên $X + Y \sim \operatorname{Bin}(8, \frac12)$.
2. $X + Y \sim \operatorname{Poisson}(3)$, nên $\mathbb{P}(X + Y = 1) = 3 e^{-3} \approx 0.149$.
3. Theo @prop:gf-random-sum, hàm sinh xác suất là $G_N(\frac23 + \frac13 s) = \big( \frac12 + \frac12 (\frac23 + \frac13 s) \big)^{10} = (\frac56 + \frac16 s)^{10}$. Số lá thư được giữ lại có phân phối $\operatorname{Bin}(10, \frac16)$.
:::

::: answer chk:gf-branching
1. $G(s) = \frac12 + \frac12 s^2$, nên $\mu = 1$. Ở đây $p_1 = 0 < 1$, và @thm:extinction-probability cho $q = 1$.
2. $G(s) = (\frac14 + \frac34 s)^2$. Phương trình $G(s) = s$ là $9s^2 - 10 s + 1 = 0$, với các nghiệm $\frac19$ và 1. Vậy $q = \frac19$.
3. Quá trình tuyệt chủng đúng khi mỗi gia đình trong ba gia đình tuyệt chủng. Ba gia đình độc lập, và mỗi gia đình tuyệt chủng với xác suất $q$.
:::

::: answer chk:gf-mgf
1. $M_X(t) = \frac12 (e^t + e^{-t}) = \cosh t = \sum_k t^{2k} / (2k)!$. Hệ số của $t^4$ là $\frac{1}{4!}$, nên $\mathbb{E}[X^4] = 1$. Điều này cũng rõ từ $X^4 = 1$.
2. $M_X(t) = e^{2t^2}$ theo @prop:mgf-normal. Khi đó $M_X''(t) = (4 + 16 t^2) e^{2t^2}$, nên $\mathbb{E}[X^2] = 4$.
3. $M_X'(t) = 6 (1 - 2t)^{-4}$, nên $\mathbb{E}[X] = 6$. Đây là hàm sinh mômen của $\operatorname{Gamma}(3, \frac12)$, với kỳ vọng $3 / \frac12 = 6$.
:::

::: answer chk:gf-uniqueness
1. Theo @thm:mgf-sum-independent, $M_Y(t) = e^{5(e^t - 1)} / e^{2(e^t - 1)} = e^{3(e^t - 1)}$, hàm sinh mômen của $\operatorname{Poisson}(3)$. Theo @thm:mgf-uniqueness, $Y \sim \operatorname{Poisson}(3)$.
2. $e^{2t + 8t^2} = e^{\mu t + \sigma^2 t^2/2}$ với $\mu = 2$ và $\sigma^2 = 16$, nên $X \sim \mathcal{N}(2, 16)$ theo @prop:mgf-normal và @thm:mgf-uniqueness.
3. Định lý cần một hàm sinh mômen hữu hạn trên một khoảng $(-h, h)$. Hàm sinh mômen của phân phối lôga chuẩn vô hạn với mọi $t > 0$, nên định lý không áp dụng được.
:::

::: answer chk:gf-forward
1. $M_X(t) = e^{e^t - 1}$. Với $e^t = 4$, cận là $4^{-4} e^{3} = e^3 / 256 \approx 0.078$. Giá trị chính xác là $1 - e^{-1} (1 + 1 + \frac12 + \frac16) \approx 0.019$.
2. Với phân phối Cauchy, $M_X(t) = \infty$ với mọi $t > 0$, nên cận chỉ nói rằng $\mathbb{P}(X \ge a) \le \infty$.
:::

## Bài tập

::: solution exr:gf-classic-pgfs
1. $G(s) = \mathbb{E}[s^{X+1}] = s (q + ps)^n$. Khi đó $G'(s) = (q + ps)^n + nps (q + ps)^{n-1}$, và $G'(1) = 1 + np$.
2. $G(s) = \mathbb{E}[(s^2)^Y] = e^{\lambda (s^2 - 1)}$. Khi đó $G'(1) = 2\lambda$.
3. Số lần thất bại $X$ có $\mathbb{P}(X = k) = q^k p$ với $k \ge 0$. Vậy $G(s) = \sum_k p (qs)^k = \dfrac{p}{1 - qs}$ với $|s| < 1/q$, và $G'(1) = pq/(1 - q)^2 = q/p$.
:::

::: solution exr:gf-read-pmf
1. $\frac14 (s + s^2)^2 = \frac14 s^2 + \frac12 s^3 + \frac14 s^4$. Vậy $\mathbb{P}(X = 2) = \frac14$, $\mathbb{P}(X = 3) = \frac12$ và $\mathbb{P}(X = 4) = \frac14$, và kỳ vọng bằng 3. $X$ là tổng của hai biến độc lập nhận giá trị 1 hoặc 2 với xác suất $\frac12$ mỗi giá trị.
2. $\frac{1}{2 - s} = \frac12 \sum_{k \ge 0} (s/2)^k$. Vậy $\mathbb{P}(X = k) = 2^{-(k+1)}$ với $k \ge 0$: $X + 1 \sim \operatorname{Geom}(\frac12)$. Kỳ vọng là $G'(1) = 1/(2 - 1)^2 = 1$.
:::

::: solution exr:gf-classic-mgfs
1. $M(t) = G(e^t) = (q + p e^t)^n$, hữu hạn với mọi $t$.
2. $M(t) = \sum_{k \ge 1} q^{k-1} p e^{tk} = \dfrac{p e^t}{1 - q e^t}$, hữu hạn khi $q e^t < 1$, tức là $t < \log(1/q)$.
3. Với $|t| < 1$, $M(t) = \frac12 \int_0^\infty e^{(t - 1) x} \, dx + \frac12 \int_0^\infty e^{-(t + 1) x} \, dx = \frac12 \big( \frac{1}{1 - t} + \frac{1}{1 + t} \big) = \frac{1}{1 - t^2}$. Với $|t| \ge 1$ một trong hai tích phân là vô hạn. Chuỗi $1 + t^2 + t^4 + \cdots$ cho $\mathbb{E}[X] = 0$ và $\mathbb{E}[X^2] = 2! \cdot 1 = 2$, nên $\operatorname{Var}(X) = 2$.
:::

::: solution exr:gf-dice-three
Như trong @ex:gf-three-dice, hệ số của $s^9$ trong $G(s)^3$ là hệ số của $s^6$ trong $(1 - 3s^6 + \cdots)(1 - s)^{-3}$, tức là $\binom82 - 3 \binom22 = 28 - 3 = 25$. Vậy $\mathbb{P}(\text{tổng} = 9) = \frac{25}{216}$, so với $\frac{27}{216}$ cho tổng 10. Sáu cách phân tích không đồng khả năng. 216 kết cục có thứ tự mới đồng khả năng, và một cách phân tích với ba mặt khác nhau, như $6 + 2 + 1$, đến từ 6 kết cục có thứ tự, còn $3 + 3 + 3$ chỉ đến từ một. Các cách phân tích của 9 có các số đếm $6, 6, 3, 3, 6, 1$, và các cách phân tích của 10 có $6, 6, 3, 3, 6, 3$.
:::

::: solution exr:gf-normal-sum
1. Theo @thm:mgf-sum-independent và @prop:mgf-normal, $M_{X+Y}(t) = e^{(\mu_1 + \mu_2) t + (\sigma_1^2 + \sigma_2^2) t^2 / 2}$, hàm sinh mômen của $\mathcal{N}(\mu_1 + \mu_2, \sigma_1^2 + \sigma_2^2)$. Hàm sinh mômen này hữu hạn với mọi $t$, nên @thm:mgf-uniqueness cho phân phối.
2. $-Y \sim \mathcal{N}(-\mu_2, \sigma_2^2)$ theo @thm:normal-affine, và nó độc lập với $X$. Vậy $X - Y \sim \mathcal{N}(\mu_1 - \mu_2, \sigma_1^2 + \sigma_2^2)$. Các phương sai cũng cộng lại với một hiệu.
3. Cho $W$ và $H$ là các chiều cao. Khi đó $W - H \sim \mathcal{N}(-13, 113)$, và $\mathbb{P}(W > H) = \mathbb{P}(W - H > 0) = 1 - \Phi(13 / \sqrt{113}) \approx 1 - \Phi(1.22) \approx 0.11$.
:::

::: solution exr:gf-exponential-moments
1. Với $|t| < \lambda$, $M(t) = \frac{1}{1 - t/\lambda} = \sum_n t^n / \lambda^n$. Theo @thm:mgf-moments, hệ số của $t^n$ là $\mathbb{E}[X^n] / n!$, nên $\mathbb{E}[X^n] = n! / \lambda^n$.
2. Đặt $m_n = \mathbb{E}[X^n] = \int_0^\infty x^n \lambda e^{-\lambda x} \, dx$. Tích phân từng phần với $u = x^n$ và $dv = \lambda e^{-\lambda x} dx$ cho $m_n = [-x^n e^{-\lambda x}]_0^\infty + n \int_0^\infty x^{n-1} e^{-\lambda x} \, dx = \frac{n}{\lambda} m_{n-1}$ với $n \ge 1$. Với $m_0 = 1$, quy nạp cho $m_n = n! / \lambda^n$.
3. Với $m = 1/\lambda$, $\mathbb{E}[(X - m)^3] = \mathbb{E}[X^3] - 3m \mathbb{E}[X^2] + 3m^2 \mathbb{E}[X] - m^3 = \frac{6}{\lambda^3} - \frac{6}{\lambda^3} + \frac{3}{\lambda^3} - \frac{1}{\lambda^3} = \frac{2}{\lambda^3}$. Giá trị dương cho thấy cái đuôi dài bên phải.
:::

::: solution exr:gf-pgf-variance
1. $G(s) = ps/(1 - qs)$, $G'(s) = p/(1 - qs)^2$ và $G''(s) = 2pq/(1 - qs)^3$. Vậy $G'(1) = 1/p$ và $G''(1) = 2q/p^2$, và $\operatorname{Var}(X) = \frac{2q}{p^2} + \frac1p - \frac{1}{p^2} = \frac{2q + p - 1}{p^2} = \frac{q}{p^2}$.
2. Đặt $H = G^r$. Khi đó $H' = r G^{r-1} G'$ và $H'' = r(r-1) G^{r-2} (G')^2 + r G^{r-1} G''$. Tại $s = 1$, với $G(1) = 1$: $H'(1) = r/p$ và $H''(1) = r(r-1)/p^2 + 2rq/p^2$. Vậy kỳ vọng là $r/p$, và phương sai là $\frac{r(r-1) + 2rq}{p^2} + \frac{r}{p} - \frac{r^2}{p^2} = \frac{r(2q + p - 1)}{p^2} = \frac{rq}{p^2}$.
:::

::: solution exr:gf-branching-compute
1. `Law{0.25, 0.25, 0.5}.Extinction(1e-12, 1000)` trả về 0.5, và `Frequency` với hạt giống của phép kiểm thử, $n = 100$, $M = 1000$ và 10000 lần chạy trả về 0.5026.
2. Xây dựng phân phối với $p_k = e^{-1.5} 1.5^k / k!$ với $k < 20$ và phần còn lại dồn vào 20. Phép lặp đạt $q = 0.41719$ sau 55 bước với dung sai $10^{-12}$. Mô phỏng với cùng các thiết lập cho 0.4130. Độ lệch chuẩn của một tỉ lệ trên 10000 lần chạy vào khoảng $\sqrt{0.42 \cdot 0.58 / 10000} \approx 0.005$, nên hiệu nằm trong một độ lệch chuẩn.
3. `Extinction(0, n)` thực hiện $n$ bước và trả về $q_n$. Các giá trị $1 - q_n$ là 0.158, 0.0194 và 0.00199, so với $2/n = 0.2$, 0.02 và 0.002. Trong trường hợp tới hạn, $1 - q_n$ giảm về 0 chậm, như $2/(\sigma^2 n)$, và ở đây $\sigma^2 = 1$. Với hạt giống của phép kiểm thử và 10000 lần chạy, tỉ lệ các lần chạy còn sống sau 100 thế hệ là 0.0181, gần với $1 - q_{100} = 0.0194$.
:::

::: solution exr:gf-lean-mgf-normal
Định lý nhận giả thiết về phân phối và điểm $t$:

```lean
open MeasureTheory ProbabilityTheory

example {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} {X : Ω → ℝ}
    (μ : ℝ) (v : NNReal) (hX : HasLaw X (gaussianReal μ v) P) (t : ℝ) :
    mgf X P t = Real.exp (μ * t + v * t ^ 2 / 2) :=
  mgf_gaussianReal hX t
```

Phương sai $v$ thuộc `NNReal`, kiểu của các số thực $\ge 0$, và Lean ép kiểu nó sang $\mathbb{R}$ trong công thức. Với $v = 0$, phân phối `gaussianReal μ 0` là khối lượng điểm tại $\mu$, và công thức cho $e^{\mu t}$, hàm sinh mômen của hằng số $\mu$. Sách yêu cầu $\sigma > 0$ trong @def:normal-law, nên phát biểu của Mathlib tổng quát hơn một chút.
:::

::: solution exr:gf-binary-branching
1. $G(s) = q + ps^2$ và $\mu = 2p$. Phương trình $ps^2 - s + q = 0$ có các nghiệm $s = 1$ và $s = q/p$, vì tổng của chúng là $1/p$ và tích của chúng là $q/p$.
2. Theo @thm:extinction-probability, $q_{\text{ext}}$ là điểm bất động nhỏ nhất trong $[0, 1]$. Nếu $p \le \frac12$ thì $q/p \ge 1$, và điểm bất động nhỏ nhất trong $[0, 1]$ là 1. Nếu $p > \frac12$, nó là $q/p < 1$. Trong cả hai trường hợp nó bằng $\min(1, q/p)$.
3. Với $p = 0.6$, xác suất tuyệt chủng là $0.4 / 0.6 = \frac23$. Xác suất tuyệt chủng trước hoặc tại thế hệ thứ hai là $q_2 = G(G(0)) = G(0.4) = 0.4 + 0.6 \cdot 0.16 = 0.496$.
:::

::: solution exr:gf-random-sum-mean
1. $G_S = G_N \circ G_X$, nên $G_S'(s) = G_N'(G_X(s)) \, G_X'(s)$. Cho $s$ tăng đến 1. Khi đó $G_X(s) \to 1$, và theo @prop:gf-pgf-moments $\mathbb{E}[S] = \mathbb{E}[N] \, \mathbb{E}[X_1]$.
2. $G_S'' = G_N''(G_X) (G_X')^2 + G_N'(G_X) \, G_X''$. Với $m = \mathbb{E}[X_1]$, tại $s = 1$ điều này cho $\mathbb{E}[S(S - 1)] = \mathbb{E}[N(N - 1)] m^2 + \mathbb{E}[N] \, \mathbb{E}[X_1 (X_1 - 1)]$. Theo @prop:gf-pgf-moments,
$$ \operatorname{Var}(S) = \mathbb{E}[N(N-1)] m^2 + \mathbb{E}[N] \, \mathbb{E}[X_1(X_1 - 1)] + \mathbb{E}[N] m - \mathbb{E}[N]^2 m^2 . $$
Thay $\mathbb{E}[N(N-1)] = \operatorname{Var}(N) + \mathbb{E}[N]^2 - \mathbb{E}[N]$ và $\mathbb{E}[X_1(X_1 - 1)] = \operatorname{Var}(X_1) + m^2 - m$. Các số hạng chứa $\mathbb{E}[N]^2 m^2$, $\mathbb{E}[N] m^2$ và $\mathbb{E}[N] m$ triệt tiêu, và $\operatorname{Var}(S) = \mathbb{E}[N] \operatorname{Var}(X_1) + \operatorname{Var}(N) m^2$.
3. Với $N \sim \operatorname{Poisson}(\lambda)$ và $X_i \sim \operatorname{Ber}(p)$: $\lambda p (1 - p) + \lambda p^2 = \lambda p$, phương sai của $\operatorname{Poisson}(\lambda p)$.
:::

::: hint exr:gf-extinction-markov
1. $\mathbb{P}(Z_n \ge 1) \le \mathbb{E}[Z_n] = \mu^n \to 0$, và $\{Z_n \ge 1\}$ giảm về biến cố không tuyệt chủng. Với thời điểm tuyệt chủng $T$, $\mathbb{E}[T] = \sum_{n \ge 0} \mathbb{P}(T > n) \le \sum_n \mu^n$ theo @prop:tail-formula.
2. $H(s) = G(s) - s$ có $H(1) = 0$ và $H'(s) = G'(s) - 1 < G'(1) - 1 = 0$ trên $[0, 1)$, vì $G'$ tăng ngặt khi $p_k > 0$ với một $k \ge 2$ nào đó. Nếu mọi $p_k = 0$ với $k \ge 2$ thì $\mu = p_1 < 1$. Vậy $H$ giảm ngặt, và $H(s) > 0$ với $s < 1$. Giới hạn $q$ của $q_n$ là một điểm bất động, nên $q = 1$.
3. $H(1) = 0$ và $H'(1) = \mu - 1 > 0$, nên $H(s) < 0$ với $s < 1$ gần 1. Vì $H(0) = p_0 \ge 0$, @thm:intermediate-value cho một điểm bất động $s_0 < 1$, và $q_n \le s_0$ với mọi $n$ theo quy nạp, vì $G$ tăng.
:::

::: hint exr:gf-mgf-sum
1. Theo @thm:mgf-sum-independent, $M_{\bar X}(t) = \mathbb{E}[e^{(t/n)(X_1 + \cdots + X_n)}] = M(t/n)^n$.
2. $\big( e^{\mu t/n + \sigma^2 t^2 / (2n^2)} \big)^n = e^{\mu t + (\sigma^2/n) t^2/2}$, nên $\bar X \sim \mathcal{N}(\mu, \sigma^2/n)$. Với phân phối mũ, $(1 - t/(n\lambda))^{-n}$ là hàm sinh mômen của $\operatorname{Gamma}(n, n\lambda)$.
3. $n \log M(t/n) = n \big( mt/n + O(1/n^2) \big) \to mt$, theo @thm:mgf-moments và $\log(1 + x) = x + O(x^2)$. Giới hạn $e^{mt}$ là hàm sinh mômen của hằng số $m$: trung bình $\bar X$ tiến về $m$. Chương 10 chứng minh luật số lớn này, và Chương 11 dùng số hạng tiếp theo của chuỗi.
:::

::: hint exr:gf-generation-variance
1. $G_{n+1}'(s) = G_n'(G(s)) \, G'(s)$ và $G_{n+1}''(s) = G_n''(G(s)) \, G'(s)^2 + G_n'(G(s)) \, G''(s)$. Tại $s = 1$ hãy dùng $G_n''(1) = v_n + \mu^{2n} - \mu^n$ và $G''(1) = \sigma^2 + \mu^2 - \mu$.
2. Hãy kiểm tra rằng công thức thỏa mãn hệ thức truy hồi và $v_1 = \sigma^2$.
3. $Z_n$ bằng 0 với xác suất gần 1, và lớn trên một biến cố nhỏ. Kỳ vọng $1 = \mathbb{E}[Z_n]$ đến từ các giá trị lớn hiếm gặp.
:::

::: hint exr:gf-loaded-dice-impossible
Tổng sẽ có hàm sinh xác suất $s^2 a(s) \, b(s) = \frac{1}{11} s^2 (1 + s + \cdots + s^{10})$. Với $s \ne 1$, $1 + s + \cdots + s^{10} = (1 - s^{11})/(1 - s)$, khác 0, và tại $s = 1$ giá trị là 11. Vậy $a(s) \, b(s)$ không có nghiệm thực. Hệ số của $s^{10}$ là $a_5 b_5 = \frac{1}{11} > 0$, nên $a$ và $b$ đều có bậc 5. Một đa thức thực bậc lẻ có một nghiệm thực (@thm:intermediate-value), mâu thuẫn.
:::

::: hint exr:gf-sicherman-dice
1. Hàm sinh xác suất của con xúc xắc thứ nhất là $\frac16 (s + 2s^2 + 2s^3 + s^4) = \frac16 s (1 + s)(1 + s + s^2)$, và của con thứ hai là $\frac16 s (1 + s)(1 + s + s^2)(1 - s + s^2)^2$. Tích là $\big( \frac16 s (1 + s)(1 + s + s^2)(1 - s + s^2) \big)^2$.
2. Mỗi hàm sinh xác suất, nhân với 6, là một tích của bốn thừa số với các số mũ nguyên. Giá trị 6 tại $s = 1$ buộc phải có một thừa số $1 + s$ và một thừa số $1 + s + s^2$, và các mặt dương buộc phải có một thừa số $s$. Chỉ số mũ của $1 - s + s^2$ là tự do, với các giá trị 0, 1 hoặc 2.
:::

::: hint exr:gf-family-names
1. $\sum_{k \ge 1} \frac15 (\frac35)^{k-1} = \frac15 \cdot \frac52 = \frac12$. Khi đó $G(s) = \frac12 + \frac{s}{5 - 3s}$, và $\mu = G'(1) = \frac{5}{(5 - 3)^2} = \frac54$.
2. $G(s) = s$ cho $(5 - 3s)(s - \frac12) = s$, tức là $6s^2 - 11s + 5 = 0$, với các nghiệm $\frac56$ và 1. Vậy $q = \frac56$.
3. $q^m = (\frac56)^m$. Với $m = 10$ giá trị này vào khoảng 0.16.
4. Watson chứng minh rằng $q$ là một điểm bất động của $G$, và ông lấy điểm bất động 1. @thm:extinction-probability cho thấy $q$ là điểm bất động nhỏ nhất, và nó nhỏ hơn 1 khi $\mu > 1$.
:::
