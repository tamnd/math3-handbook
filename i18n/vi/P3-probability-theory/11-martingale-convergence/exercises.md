---
title: Bài tập
source: content/P3-probability-theory/11-martingale-convergence/exercises.md
source_hash: "825b49b5"
translator: agent
reviewed_by: ""
---

::: exercise exr:mconv-urn-one-two {level=1}
Bình Pólya bắt đầu với $1$ bi đỏ và $2$ bi xanh.

1. Viết hàm mật độ của $M_\infty$, và tìm $\mathbb{E}[M_\infty]$.
2. Tìm $\mathbb{P}(M_\infty > \frac12)$.
3. Tìm xác suất để hai lần rút đầu tiên đều ra bi đỏ theo hai cách: trực tiếp, và dưới dạng $\mathbb{E}[M_\infty^2]$.
:::

::: exercise exr:mconv-upcrossing-list {level=1}
Đếm số lần vượt lên của $[0, 2]$ và của $[-1, 3]$ bởi dãy $1, -1, 3, 0, 2, -2, 1, 4$.
:::

::: exercise exr:mconv-bounded {level=1}
1. Cho $(X_n)$ là một martingale với $\lvert X_n \rvert \le K$ với mỗi $n$. Chứng minh rằng $X_n \to X_\infty$ hầu chắc chắn và trong $L^1$, và rằng $X_n = \mathbb{E}[X_\infty \mid \mathcal{F}_n]$.
2. Cho $(X_n)$ là một martingale nhận giá trị nguyên với $\sup_n \mathbb{E}\lvert X_n \rvert < \infty$. Chứng minh rằng, hầu chắc chắn, mỗi quỹ đạo là hằng kể từ một thời điểm nào đó.
:::

::: exercise exr:mconv-urn-hit {level=2}
Trong bình Pólya xuất phát từ một bi đỏ và một bi xanh, đặt $\tau = \min\{n : M_n \ge \frac34\}$, với $\tau = \infty$ nếu không có $n$ như vậy.

1. Chứng minh rằng $\mathbb{P}(\tau < \infty) \le \frac23$.
2. Chứng minh rằng $\mathbb{P}(\tau < \infty) \ge \frac14$.
:::

::: exercise exr:mconv-branching-l2 {level=2}
Cho $(Z_n)$ là một quá trình phân nhánh xuất phát từ $Z_0 = 1$ với số con có kỳ vọng $m > 1$ và phương sai $\sigma^2 < \infty$, và đặt $W_n = Z_n / m^n$.

1. Chứng minh rằng $\mathbb{E}[W_{n+1}^2 \mid \mathcal{F}_n] = W_n^2 + \sigma^2 Z_n / m^{2n+2}$.
2. Suy ra $\operatorname{Var}(W_n) = \sigma^2 (1 - m^{-n}) / (m (m - 1))$.
3. Chứng minh rằng $W_n \to W$ trong $L^2$, rằng $\mathbb{E}[W] = 1$, và rằng $\mathbb{P}(W > 0) > 0$.
4. Với $p_0 = p_1 = \frac14$ và $p_2 = \frac12$, tìm $\operatorname{Var}(W)$, và so sánh $\operatorname{Var}(W_{30})$ với lần chạy có hạt giống $6$.
:::

::: exercise exr:mconv-double-or-nothing {level=2}
Cho $\xi_1, \xi_2, \ldots$ độc lập cùng phân phối với $\mathbb{P}(\xi_k = 0) = \mathbb{P}(\xi_k = 2) = \frac12$, và $M_n = \xi_1 \cdots \xi_n$.

1. Chứng minh rằng $M_n \to 0$ hầu chắc chắn, và rằng $(M_n)$ không khả tích đều.
2. Tìm $\rho_k$ của @thm:mconv-kakutani, và kiểm tra định lý.
3. Chứng minh rằng một martingale không âm với $M_0 = 1$ và $M_\infty = 0$ không bao giờ khả tích đều.
:::

::: exercise exr:mconv-dyadic-square {level=2}
Cho $U$ có phân phối đều trên $[0, 1)$ và $\mathcal{D}_n$ là các σ-đại số nhị phân của @sec:mconv-levy-upward.

1. Tìm $\mathbb{E}[U^2 \mid \mathcal{D}_n]$ trên khoảng $[j 2^{-n}, (j + 1) 2^{-n})$.
2. Chứng minh rằng $\lvert \mathbb{E}[U^2 \mid \mathcal{D}_n] - U^2 \rvert \le 2^{1 - n}$, và đối chiếu nó với bảng khi $U = 0.7$.
:::

::: exercise exr:mconv-l2-cauchy {level=2}
Cho $(X_n)$ là một martingale với $\sup_n \mathbb{E}[X_n^2] < \infty$.

1. Dùng @eq:mconv-orthogonal để chứng minh rằng $\mathbb{E}[(X_n - X_m)^2] \to 0$ khi $m, n \to \infty$.
2. Cho $\varepsilon_1, \varepsilon_2, \ldots$ là các dấu ngẫu nhiên cân đối độc lập. Chứng minh rằng $\sum_k \varepsilon_k / k$ hội tụ hầu chắc chắn, và tìm kỳ vọng và phương sai của tổng của nó.
:::

::: exercise exr:mconv-polya-general {level=3}
Trong một bình Pólya xuất phát từ $r$ bi đỏ và $b$ bi xanh, mỗi lần rút ta trả lại bi cùng với $c \ge 1$ bi mới cùng màu với nó. Chứng minh rằng tỉ lệ bi đỏ hội tụ hầu chắc chắn, và tìm phân phối của giới hạn.
:::

::: exercise exr:mconv-levy-borel-cantelli {level=3}
Cho $A_n \in \mathcal{F}_n$ với $n \ge 1$, và $p_n = \mathbb{P}(A_n \mid \mathcal{F}_{n-1})$. Đặt $M_n = \sum_{k \le n} (1_{A_k} - p_k)$.

1. Chứng minh rằng $(M_n)$ là một martingale.
2. Cố định $K > 0$, và đặt $\tau = \min\{n : p_1 + \cdots + p_{n+1} > K\}$. Chứng minh rằng $\tau$ là một thời điểm dừng và $M_{\tau \wedge n} \ge -K$.
3. Suy ra rằng, hầu chắc chắn, chỉ có hữu hạn biến cố $A_n$ xảy ra trên biến cố $\{\sum_n p_n < \infty\}$.
:::

::: exercise exr:mconv-tail-zero-one {level=3}
Cho $X_1, X_2, \ldots$ độc lập cùng phân phối với $\mathbb{P}(X_1 = 1) = \mathbb{P}(X_1 = -1) = \frac12$, và $S_n = X_1 + \cdots + X_n$.

1. Chứng minh rằng $A = \{S_n = 0 \text{ với vô hạn } n\}$ không phải là một biến cố đuôi.
2. Chứng minh rằng $A$ hoán đổi được, nên $\mathbb{P}(A)$ bằng $0$ hoặc $1$.
3. Dùng @thm:mconv-doob và @prop:mart-stopped để chứng minh rằng $\mathbb{P}(A) = 1$.
:::

::: exercise exr:mconv-doob1953 {level=4 source=doob1953}
Cuốn sách năm 1953 của Doob phát biểu các định lý hội tụ của nó cho các martingale đánh chỉ số bởi mọi số nguyên.

1. Tìm điều kiện của ông cho sự hội tụ khi $n \to \infty$, và so sánh nó với @thm:mconv-doob.
2. Tìm điều ông chứng minh khi $n \to -\infty$, và đối chiếu nó với @thm:mconv-backward.
3. Tìm cách ông dùng các định lý này cho kỳ vọng có điều kiện theo các σ-đại số tăng và giảm, và so sánh với @thm:mconv-levy-upward.
:::

::: exercise exr:mconv-kakutani1948 {level=4 source=kakutani1948}
Bài báo năm 1948 của Kakutani làm việc với tích phân $\rho(\mu, \nu) = \int \sqrt{d\mu \, d\nu}$ của hai phân phối.

1. Với $\nu = g \mu$, chứng minh rằng $\int (\sqrt{g} - 1)^2 \, d\mu = 2 (1 - \rho)$.
2. Chứng minh rằng $\prod_k \rho_k > 0$ khi và chỉ khi $\sum_k (1 - \rho_k) < \infty$, với $\rho_k \in (0, 1]$.
3. Tìm dạng của lưỡng phân trong bài báo, và so sánh nó với @prop:mconv-kakutani-measures.
:::

::: exercise exr:mconv-ks-compute {level=2 compute=true}
Dùng `PolyaLimits` và `KSBeta` của `examples/P3/mconv`.

1. Tìm khoảng cách Kolmogorov giữa phân phối của $M_{1000}$ trong $10^5$ bình xuất phát từ $(1, 1)$ và phân phối đều, với các hạt giống $1$ đến $5$.
2. Với bình xuất phát từ $(1, 2)$, so sánh khoảng cách đến $\beta_{1,2}$ với khoảng cách đến phân phối đều. Tìm chính xác khoảng cách thứ hai.
3. Khoảng cách đến $\beta_{1,1}$ thay đổi thế nào khi bình dừng sau $10$ lần rút thay vì $1000$?
:::

::: exercise exr:mconv-lean-convergence {level=2 lean=true}
Mathlib chứng minh @thm:mconv-doob dưới dạng `MeasureTheory.Submartingale.ae_tendsto_limitProcess`. Điều kiện của nó là `⨆ n, eLpNorm (f n) 1 μ < ∞`, một cận cho các chuẩn $L^1$ trong `ℝ≥0∞`, và giới hạn của nó là `limitProcess`. Hãy chứng minh rằng một martingale có các chuẩn $L^1$ không vượt quá $R$ hội tụ hầu chắc chắn.

```lean
open MeasureTheory Filter Topology
open scoped ENNReal NNReal

example {Ω : Type*} [mΩ : MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ]
    {𝒢 : Filtration ℕ mΩ} {X : ℕ → Ω → ℝ} (hX : Martingale X 𝒢 μ) (R : ℝ≥0)
    (hbdd : ∀ n, eLpNorm (X n) 1 μ ≤ R) :
    ∀ᵐ ω ∂μ, ∃ c, Tendsto (fun n => X n ω) atTop (𝓝 c) := by
  sorry
```
:::
