---
title: Bài tập
source: content/P3-probability-theory/05-weak-convergence/exercises.md
source_hash: "d3c481ff"
translator: agent
reviewed_by: ""
---

::: exercise exr:wconv-uniform-grid {level=1}
Cho $X_n$ có phân phối đều trên $n$ điểm $\{1/n, 2/n, \ldots, n/n\}$, và cho $U$ có phân phối đều trên $[0, 1]$.

1. Tính hàm phân phối $F_n$ của $X_n$, và chứng minh rằng $|F_n(x) - x| \le 1/n$ với $0 \le x \le 1$.
2. Dùng @prop:wconv-cdf để kết luận rằng $X_n \Rightarrow U$. Có đúng là $\mathbb{P}(X_n \in \mathbb{Q}) \to \mathbb{P}(U \in \mathbb{Q})$ không? Hãy giải thích câu trả lời bằng @def:wconv-continuity-set.
:::

::: exercise exr:wconv-dirac {level=1}
Cho $x_n$ và $x$ là các điểm của một không gian mêtric $S$. @ex:wconv-point-masses cho thấy $x_n \to x$ kéo theo $\delta_{x_n} \Rightarrow \delta_x$. Hãy chứng minh chiều đảo. Dùng hàm $f(y) = \max(0, 1 - d(y, x)/\varepsilon)$.
:::

::: exercise exr:wconv-normal-tight {level=1}
Cho $M > 0$ và $s_0 > 0$. Chứng minh rằng họ các phân phối chuẩn $N(m, s^2)$ với $|m| \le M$ và $0 < s \le s_0$ là chặt: hãy tìm một khoảng $[-a, a]$ với $N(m, s^2)([-a, a]) \ge 0.99$ cho mọi phân phối trong họ, theo $M$ và $s_0$. Họ $N(0, s^2)$, $s > 0$, có chặt không?
:::

::: exercise exr:wconv-closed-open {level=2}
Cho $\mu_n$ là phân phối đều trên $(0, 1/n)$.

1. Chứng minh rằng $\mu_n \Rightarrow \delta_0$.
2. Tìm một tập đóng $F$ với $\limsup_n \mu_n(F) < \delta_0(F)$ và một tập mở $G$ với $\liminf_n \mu_n(G) > \delta_0(G)$.
3. Những tập nào trong các tập $(-1, 1)$, $[0, 1]$, $(0, 2)$ và $\{1/2\}$ là tập liên tục của $\delta_0$? Với những tập nào thì $\mu_n(A) \to \delta_0(A)$?
:::

::: exercise exr:wconv-discontinuity-set {level=2}
Cho $h : S \to S'$ là một hàm giữa các không gian mêtric, và cho $D_h$ là tập các điểm gián đoạn của nó. Với $k \ge 1$, cho $A_k$ là tập các điểm $x$ sao cho với mỗi $\delta > 0$ có $y, z$ với $d(x, y) < \delta$, $d(x, z) < \delta$ và $d'(h(y), h(z)) \ge 1/k$.

1. Chứng minh rằng $D_h = \bigcup_k A_k$.
2. Chứng minh rằng mỗi $A_k$ là tập đóng. Vậy $D_h$ là một tập Borel, kể cả khi $h$ không Borel.
:::

::: exercise exr:wconv-shrinking-family {level=2}
Cho $\mathcal{F}$ là họ các phân phối $N(0, 1/n)$, $n \ge 1$.

1. Chứng minh rằng $\mathcal{F}$ chặt.
2. Tìm mọi giới hạn yếu của các dãy phân phối thuộc $\mathcal{F}$. Chứng minh rằng $\delta_0$ là một trong số đó, và nó không thuộc $\mathcal{F}$.
3. Kết luận rằng $\mathcal{F}$ compact tương đối nhưng không đóng đối với hội tụ yếu.
:::

::: exercise exr:wconv-wald {level=2}
Cho $S_n$ có phân phối nhị thức với các tham số $n$ và $p \in (0, 1)$, và $\hat p_n = S_n / n$.

1. Chứng minh rằng $\sqrt{\hat p_n (1 - \hat p_n)} \to \sqrt{p(1-p)}$ theo xác suất.
2. Chứng minh rằng $\sqrt{n} \, (\hat p_n - p) / \sqrt{\hat p_n (1 - \hat p_n)} \Rightarrow Z$, với một giá trị bất kỳ tại những chỗ mẫu số bằng $0$.
3. Cho $Y_n = \sqrt{n} \, (\hat p_n - p)$ với $p = \frac12$. Chứng minh rằng $Y_n \Rightarrow N(0, \frac14)$, nhưng $Y_n / Y_n'$ không nhất thiết tiến tới $1$ theo phân phối khi $Y_n'$ là một dãy thứ hai với $Y_n' \Rightarrow N(0, \frac14)$. Điều gì không thỏa mãn trong @thm:wconv-slutsky?
:::

::: exercise exr:wconv-delta-method {level=2}
Cho $\sqrt{n} \, (\hat\theta_n - \theta) \Rightarrow N(0, \sigma^2)$, và cho $g$ khả vi tại $\theta$.

1. Chứng minh rằng $\hat\theta_n \to \theta$ theo xác suất.
2. Viết $g(t) - g(\theta) = (g'(\theta) + r(t))(t - \theta)$ với $r(t) \to 0$ khi $t \to \theta$ và $r(\theta) = 0$. Chứng minh rằng $r(\hat\theta_n) \to 0$ theo xác suất.
3. Dùng @thm:wconv-slutsky để kết luận rằng $\sqrt{n} \, (g(\hat\theta_n) - g(\theta)) \Rightarrow N(0, g'(\theta)^2 \sigma^2)$.
4. Với trung bình mẫu của các biến độc lập cùng phân phối mũ có kỳ vọng $\theta$, hãy tìm phân phối giới hạn của $\sqrt{n} \, (1/\bar X_n - 1/\theta)$.
:::

::: exercise exr:wconv-quantile-gap {level=2}
Cho $\mu_n$ là phân phối đều trên $\{1/n, \ldots, n/n\}$ và $\mu$ là phân phối đều trên $[0, 1]$, như trong @exr:wconv-uniform-grid. Tính $\mathbb{E}|X_n - X|$ với phép ghép cặp phân vị của @prop:wconv-skorokhod-real, và kiểm tra rằng nó bằng $\int |F_n(x) - F(x)| \, dx$.
:::

::: exercise exr:wconv-wasserstein {level=3}
Cho $F$ và $G$ là hàm phân phối của các phân phối có kỳ vọng hữu hạn. Chứng minh rằng
$$ \int_0^1 |F^{-1}(u) - G^{-1}(u)| \, du = \int_{-\infty}^\infty |F(x) - G(x)| \, dx . $$
Cả hai vế đều là diện tích của tập các điểm $(x, u)$ trong $\mathbb{R} \times (0, 1)$ nằm giữa hai đồ thị. Hãy dùng quy tắc đổi chỗ của @prop:rv-quantile-switch để mô tả tập này theo hai cách, và dùng định lý Tonelli.
:::

::: exercise exr:wconv-semicontinuous {level=3}
Một hàm $f : S \to \mathbb{R}$ là nửa liên tục dưới nếu $\{f > t\}$ là tập mở với mọi $t$. Cho $\mu_n \Rightarrow \mu$ trên một không gian mêtric $S$.

1. Cho $f$ nửa liên tục dưới và bị chặn dưới. Chứng minh rằng $\liminf_n \int f \, d\mu_n \ge \int f \, d\mu$. Dùng dạng (4) của @thm:wconv-portmanteau và @prop:fub-tail-formula.
2. Hãy suy ra dạng (3) của @thm:wconv-portmanteau, và bất đẳng thức Fatou @eq:wconv-fatou mà không dùng @prop:wconv-skorokhod-real.
:::

::: exercise exr:wconv-helly-compact {level=3}
Cho $\bar{\mathbb{R}} = [-\infty, \infty]$ với mêtric $d(x, y) = |\arctan x - \arctan y|$. Đây là một không gian mêtric compact.

1. Theo @thm:wconv-prokhorov, hãy chứng minh rằng mọi dãy phân phối trên $\bar{\mathbb{R}}$ có một dãy con hội tụ yếu.
2. Dùng điều này để chứng minh lại @thm:wconv-helly: phân phối giới hạn trên $\bar{\mathbb{R}}$ cho hàm phân phối khuyết, và khối lượng bị mất là khối lượng của $\{-\infty, \infty\}$.
:::

::: exercise exr:wconv-prokhorov-real {level=3}
Hãy chứng minh trực tiếp nửa sau của @thm:wconv-prokhorov trên $\mathbb{R}$. Cho $\mathcal{F}$ là một họ phân phối trên $\mathbb{R}$ sao cho mọi dãy trong $\mathcal{F}$ có một dãy con hội tụ yếu. Giả sử $\mathcal{F}$ không chặt, và chọn $\varepsilon > 0$ và $\mu_n \in \mathcal{F}$ với $\mu_n([-n, n]) \le 1 - \varepsilon$. Lấy một dãy con hội tụ yếu với giới hạn $\mu$, và dùng các tập mở $(-m, m)$ trong dạng (4) của @thm:wconv-portmanteau để đi tới một mâu thuẫn.
:::

::: exercise exr:wconv-levy-metric {level=3}
1. Chứng minh rằng khoảng cách Lévy @eq:wconv-levy là một mêtric trên các hàm phân phối trên $\mathbb{R}$. Với bất đẳng thức tam giác, hãy chứng minh rằng điều kiện với $\varepsilon_1$ cho $(F, G)$ và điều kiện với $\varepsilon_2$ cho $(G, H)$ cho điều kiện với $\varepsilon_1 + \varepsilon_2$ cho $(F, H)$.
2. Cho $\mu_n \Rightarrow \mu$ và $\varepsilon > 0$. Chọn các điểm liên tục $x_0 < x_1 < \cdots < x_k$ của $F$ với $x_i - x_{i-1} < \varepsilon$, $F(x_0) < \varepsilon$ và $F(x_k) > 1 - \varepsilon$. Chứng minh rằng $L(F_n, F) \le 2\varepsilon$ với mọi $n$ đủ lớn. Điều này hoàn tất phần 1 của @prop:wconv-metric.
:::

::: exercise exr:wconv-prokhorov-1956 {level=4 source=prokhorov1956}
Hãy đọc chương đầu tiên trong bài báo năm 1956 của Prokhorov. Ông làm việc với các phân phối trên một không gian mêtric khả li đầy đủ và mêtric của @def:wconv-levy-prokhorov. Hãy tìm điều kiện của ông cho tính compact tương đối của một họ phân phối, và so sánh nó với @def:wconv-tight và @thm:wconv-prokhorov. Những kết quả nào của ông chưa được chứng minh trong chương này?
:::

::: exercise exr:wconv-skorokhod-1956 {level=4 source=skorokhod1956}
Hãy đọc các mục đầu tiên trong bài báo năm 1956 của Skorokhod. Hãy tìm phát biểu của định lý biểu diễn của ông và so sánh nó với @thm:wconv-skorokhod. Ông làm việc với các quá trình có quỹ đạo có thể nhảy. Hãy giải thích bằng lời của bạn vì sao khoảng cách đều giữa các quỹ đạo như vậy không phải là một mêtric tốt, và ông đặt loại khoảng cách nào vào chỗ của nó.
:::

::: exercise exr:wconv-distance-compute {level=2 compute=true}
Hãy dùng @alg:wconv-kolmogorov-distance và @alg:wconv-levy-distance cho số đếm nhị thức chuẩn hóa với $p = 0.1$, so với phân phối chuẩn.

1. Tính $K_n$ và $L_n$ với $n = 10$, $100$, $1000$ và $10^4$, cùng các tích $\sqrt{n} \, K_n$ và $\sqrt{n} \, L_n$.
2. So sánh $K_n$ với cận Berry-Esseen của @prop:berry-esseen cho $p = 0.1$.
3. So sánh các tích này với các tích trong @ex:wconv-distances cho $p = 0.5$ và $p = 0.3$. Chúng phụ thuộc vào $p$ như thế nào?
:::

::: exercise exr:wconv-lean {level=2 lean=true}
Trong Mathlib, các phân phối trên một không gian tôpô $\Omega$ tạo thành kiểu `ProbabilityMeasure Ω`, với tôpô của hội tụ yếu. Hãy chứng minh dạng tập đóng (3) của @thm:wconv-portmanteau bằng `ProbabilityMeasure.limsup_measure_closed_le_of_tendsto`. Các độ đo được ép kiểu thành các hàm trên tập với giá trị trong `ℝ≥0∞`.

```lean
open MeasureTheory Filter Topology

example {Ω : Type*} [MeasurableSpace Ω] [TopologicalSpace Ω] [OpensMeasurableSpace Ω]
    [HasOuterApproxClosed Ω] {μ : ProbabilityMeasure Ω} {μs : ℕ → ProbabilityMeasure Ω}
    (hμ : Tendsto μs atTop (𝓝 μ)) {F : Set Ω} (hF : IsClosed F) :
    limsup (fun n ↦ (μs n : Measure Ω) F) atTop ≤ (μ : Measure Ω) F := by
  sorry
```
:::
