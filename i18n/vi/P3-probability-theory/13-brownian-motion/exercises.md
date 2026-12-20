---
title: Bài tập
source: content/P3-probability-theory/13-brownian-motion/exercises.md
source_hash: "daff4109"
translator: agent
reviewed_by: ""
---

::: exercise exr:brown-covariance {level=1}
Cho $B$ là một chuyển động Brown. Tìm $\operatorname{Cov}(B_2, B_5)$, $\operatorname{Cov}(B_2 + B_5, B_5 - B_2)$ và $\operatorname{Var}(B_1 + B_2 + B_3)$.
:::

::: exercise exr:brown-increment-law {level=1}
Tìm phân phối của $B_2 - B_1$, xác suất $\mathbb{P}(B_2 - B_1 > 1)$, và xác suất $\mathbb{P}(B_2 > B_1 > 0)$.
:::

::: exercise exr:brown-bridge-variance {level=1}
Đặt $X_t = B_t - t B_1$ với $0 \le t \le 1$.

1. Tìm $\operatorname{Var} X_t$ và, với $s \le t$, $\operatorname{Cov}(X_s, X_t)$.
2. Chứng minh rằng $\operatorname{Cov}(X_t, B_1) = 0$.
:::

::: exercise exr:brown-sum-law {level=1}
Tìm phân phối của $B_1 + B_2$, và xác suất $\mathbb{P}(B_1 + B_2 > \sqrt{5})$.
:::

::: exercise exr:brown-exit-numbers {level=1}
Cho $\tau$ là thời điểm thoát của $B$ khỏi $(-2, 3)$. Tìm xác suất để $B$ rời khoảng tại $-2$, xác suất để nó rời khoảng tại $3$, và $\mathbb{E}[\tau]$.
:::

::: exercise exr:brown-scaling-covariance {level=2}
1. Với những $a > 0$ nào thì $(c^{-a} B_{ct})_{t \ge 0}$ là một chuyển động Brown với mọi $c > 0$? Dùng hiệp phương sai.
2. Chứng minh rằng $\max_{s \le 4} B_s$ có phân phối của $2 \max_{s \le 1} B_s$, và tìm $\mathbb{P}(\max_{s \le 4} B_s \ge 2)$.
:::

::: exercise exr:brown-time-inversion {level=2}
Đặt $X_0 = 0$ và $X_t = t B_{1/t}$ với $t > 0$. Không tính trước hiệp phương sai của $X$, hãy chứng minh rằng với $0 \le u \le s < t$, $X_t - X_s$ có phân phối $N(0, t - s)$ và $\operatorname{Cov}(X_u, X_t - X_s) = 0$. Từ đó suy ra phần 1 của @def:brown-brownian cho $X$ bằng @prop:brown-increments.
:::

::: exercise exr:brown-qv-moments {level=2}
Cho $\pi$ là một phân hoạch của $[0, t]$ thành $n$ đoạn có độ dài $h_1, \ldots, h_n$.

1. Chứng minh rằng $\mathbb{E}\, Q(B, \pi) = t$ và $\operatorname{Var} Q(B, \pi) = 2 \sum_k h_k^2$.
2. Chứng minh rằng trong các phân hoạch thành $n$ đoạn, phân hoạch đều có phương sai nhỏ nhất, bằng $2t^2/n$.
3. So sánh với phương sai mẫu $0.03171$ của @sec:brown-paths với $t = 1$ và $n = 64$.
:::

::: exercise exr:brown-reflection-ten {level=2}
Cho $S$ là một bước ngẫu nhiên đơn giản và $M_{10} = \max_{k \le 10} S_k$.

1. Tìm $\mathbb{P}(M_{10} \ge 3)$ bằng @thm:brown-walk-reflection, và đối chiếu với các số đếm quỹ đạo trong @sec:brown-martingales.
2. Tìm $\mathbb{P}(M_{10} \ge 3, S_{10} = 0)$.
:::

::: exercise exr:brown-bridge-psd {level=2}
Chứng minh rằng $c(s, t) = \min(s, t) - st$ nửa xác định dương trên $[0, 1]$ mà không dùng quá trình nào. Viết $\sum_{i,j} a_i a_j c(t_i, t_j)$ qua $f = \sum_i a_i \mathbf{1}_{[0, t_i]}$ như trong @eq:brown-min-psd.
:::

::: exercise exr:brown-levy-route {level=3}
Bài tập này cho một con đường thứ hai qua @thm:brown-levy-construction.

1. Chỉ dùng $\mathbb{E} Z^4 = 3$ để chứng minh rằng $\mathbb{P}(M_n > 2^{n/3}) \le \frac32 \, 2^{-n/3}$, với $M_n$ như trong chứng minh. Từ đó suy ra sự hội tụ đều của chuỗi mà không cần @prop:brown-gaussian-tail.
2. Đặt $h_0 = \mathbf{1}_{[0, 1]}$ và cho $h_{n,k}$ bằng $2^{(n-1)/2}$ trên nửa trái và bằng $-2^{(n-1)/2}$ trên nửa phải của giá của $s_{n,k}$, và bằng $0$ ở những nơi khác. Chứng minh rằng $s_{n,k}(t) = \int_0^t h_{n,k}$ và $\int h_{n,k}^2 = 1$.
3. Các hàm Haar này lập thành một cơ sở trực chuẩn của $L^2[0, 1]$. Dùng đẳng thức Parseval để chứng minh rằng $\sum_e e(s) \, e(t) = \min(s, t)$, với tổng lấy theo mọi hàm Schauder $e$.
:::

::: exercise exr:brown-qv-route {level=3}
Cho $\pi_n$ là phân hoạch đều của $[0, t]$ thành $n$ đoạn. Khi đó $\sum_n \lvert \pi_n \rvert = \infty$, nên chứng minh của @thm:brown-quadratic-variation không cho một giới hạn hầu chắc chắn.

1. Chứng minh rằng $\mathbb{E}\big[(Z^2 - 1)^4\big] = 60$ với $Z \sim N(0, 1)$.
2. Chứng minh rằng $\mathbb{E}\big[(Q(B, \pi_n) - t)^4\big] \le 72 t^4 / n^2$.
3. Từ đó suy ra $Q(B, \pi_n) \to t$ hầu chắc chắn.
:::

::: exercise exr:brown-nowhere-route {level=3}
Cho $\alpha > \frac12$, $M > 0$, và cho $K$ là một số nguyên với $K(\alpha - \frac12) > 1$.

1. Chứng minh rằng hầu chắc chắn không có $t \in [0, 1)$ nào thỏa mãn $\lvert B_s - B_t \rvert \le M (s - t)^\alpha$ với mọi $s \in [t, t + \delta]$, với bất kỳ $\delta > 0$ nào. Dùng $K$ số gia liên tiếp có độ dài $1/n$, như trong chứng minh của @thm:brown-nowhere-differentiable.
2. Suy ra @thm:brown-nowhere-differentiable từ phần 1.
:::

::: exercise exr:brown-reflection-route {level=3}
Bài tập này chứng minh công thức thứ hai của @thm:brown-walk-reflection bằng truy hồi. Đặt $p_n(a) = \mathbb{P}(M_n \ge a)$ và $r_n(a) = \mathbb{P}(S_n \ge a) + \mathbb{P}(S_n > a)$ với các số nguyên $a \ge 0$.

1. Chứng minh rằng $p_n(a) = \frac12 p_{n-1}(a - 1) + \frac12 p_{n-1}(a + 1)$ với $n \ge 1$ và $a \ge 1$, với $p_{n-1}(0) = 1$.
2. Chứng minh rằng $r_n$ thỏa mãn cùng hệ thức truy hồi đó, rằng $r_n(0) = 1$, và rằng $p_0 = r_0$.
3. Kết luận rằng $p_n = r_n$, và suy ra $M_n / \sqrt{n} \Rightarrow \lvert Z \rvert$.
:::

::: exercise exr:brown-wiener1923 {level=4 source=wiener1923}
Bài báo năm 1923 của Wiener tính trung bình của các phiếm hàm của quỹ đạo, chẳng hạn các tích phân của $B$ theo thời gian [@wiener1923].

1. Chứng minh rằng $(t, \omega) \mapsto B_t(\omega)$ đo được trên $[0, 1] \times \Omega$, và rằng $\mathbb{E} \int_0^1 B_t^2 \, dt = \frac12$.
2. Chứng minh rằng $\mathbb{E}\big[(\int_0^1 B_t \, dt)^2\big] = \frac13$, và rằng $\int_0^1 B_t \, dt$ có phân phối $N(0, \frac13)$.
:::

::: exercise exr:brown-levy1948 {level=4 source=levy1948}
Lévy đã tìm ra môđun liên tục chính xác của $B$ [@levy1948]. Hãy chứng minh một dạng yếu hơn từ chuỗi @eq:brown-levy-series: hầu chắc chắn có một hằng số $C$ sao cho
$$ \lvert B_t - B_s \rvert \le C \sqrt{h \log(1/h)} \quad \text{với mọi } s, t \in [0, 1] \text{ với } \lvert t - s \rvert \le h \le \tfrac12 . $$
Chặn $\lvert F_n(t) - F_n(s) \rvert$ theo hai cách, bằng độ dốc của các hàm lều và bằng chiều cao của chúng, và tách tổng tại mức $m$ với $2^{-m} \approx h$.
:::

::: exercise exr:brown-grid-max {level=2 compute=true}
Viết một chương trình ước lượng $\mathbb{P}(\max_{k \le n} B_{k/n} \ge 1)$ từ $100\,000$ quỹ đạo lưới gồm $n$ bước trên $[0, 1]$, với $n = 10$, $100$ và $1000$.

1. So sánh các ước lượng với $2(1 - \Phi(1)) = 0.3173$, và các sai số với $0.25/\sqrt{n}$.
2. Hiệu chỉnh Siegmund nói rằng cực đại trên lưới hành xử như cực đại thực sự với mức được dời lên một lượng $0.5826/\sqrt{n}$. So sánh các ước lượng với $2\big(1 - \Phi(1 + 0.5826/\sqrt{n})\big)$.
:::

::: exercise exr:brown-lean-increment {level=2 lean=true}
Trong Mathlib, `ProbabilityTheory.IsPreBrownianReal B P` nói rằng $B$ là một quá trình Gauss với kỳ vọng $0$ và hiệp phương sai $\min(s, t)$, có chỉ số $t \ge 0$ trong `ℝ≥0`. Bổ đề `variance_id_gaussianReal` nói rằng $N(0, v)$ có phương sai $v$, và `IsPreBrownianReal.hasLaw_sub` cho phân phối của một số gia. Hãy đọc phát biểu về số gia độc lập bằng `#check`, rồi chứng minh rằng $\operatorname{Var}(B_t - B_s) = t - s$.

```lean
open MeasureTheory ProbabilityTheory
open scoped NNReal

#check @ProbabilityTheory.IsPreBrownianReal.hasIndepIncrements

example {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} {B : ℝ≥0 → Ω → ℝ}
    (hB : IsPreBrownianReal B P) (s t : ℝ≥0) (hst : s ≤ t) :
    Var[B t - B s; P] = (t : ℝ) - s := by
  sorry
```
:::
