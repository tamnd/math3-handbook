---
title: "Bài tập"
source: content/P7-mathematical-statistics/07-empirical-processes/exercises.md
source_hash: "ee6b2145"
translator: agent
reviewed_by: ""
---

::: exercise exr:dnkc-three-atoms {level=1}
Cho $P$ có khối lượng $\frac12$ tại $0$ và $\frac14$ tại $1$ và tại $2$. Tìm số ngoặc trong $L_1(P)$ của lớp các nửa đường thẳng $\mathbf{1}_{(-\infty, t]}$ với $\varepsilon = \frac14$ và với $\varepsilon = 0.3$.
:::

::: exercise exr:dnkc-bridge-covariance {level=1}
Cho $P$ là phân phối đều trên $[0, 1]$ và $f_t = \mathbf{1}_{(-\infty, t]}$. Tìm $\operatorname{Cov}(G_P f_s, G_P f_t)$ và so sánh với hiệp phương sai của $W_t - t W_1$, trong đó $W$ là một chuyển động Brown. Phương sai lớn nhất ở đâu?
:::

::: exercise exr:dnkc-size-three {level=1}
Hai mẫu cỡ $3$ đến từ cùng một phân phối liên tục. Dùng @eq:dnkc-two-samples để tìm phân phối của khoảng cách lớn nhất giữa chúng. Những thứ tự nào của sáu giá trị cho khoảng cách $1$?
:::

::: exercise exr:dnkc-rational-intervals {level=1}
Cho $\mathcal{F}$ gồm các hàm chỉ thị của mọi hợp hữu hạn các khoảng có đầu mút hữu tỉ. Chỉ ra rằng $\lVert P_n - P \rVert_{\mathcal{F}} = 1$ với phân phối đều trên $[0, 1]$ và mọi $n$. Cận trên đúng này có đạt được không?
:::

::: exercise exr:dnkc-finite {level=2}
Cho $\mathcal{F} = \{f_1, \ldots, f_m\}$ với $P f_i^2 < \infty$. Chỉ ra rằng $\mathcal{F}$ là một lớp Donsker đối với $P$, trước hết bằng @thm:dnkc-donsker, rồi chỉ bằng định lý giới hạn trung tâm.
:::

::: exercise exr:dnkc-union {level=2}
Chỉ ra rằng hợp của hai lớp Donsker $\mathcal{F}$ và $\mathcal{G}$ đối với $P$ là một lớp Donsker đối với $P$.
:::

::: exercise exr:dnkc-one-side {level=2}
1. Trong @thm:dnkc-two-samples, gọi $D^+$ là giá trị lớn nhất của $F_n - F_n'$. Chỉ ra rằng $P(D^+ \ge \frac kn) = \binom{2n}{n+k} / \binom{2n}{n}$.
2. Chỉ ra rằng $P(\sup B > x) = e^{-2x^2}$ với $x > 0$.
:::

::: exercise exr:dnkc-discs {level=2}
Chỉ ra rằng lớp các hàm chỉ thị của mọi hình tròn đóng trong mặt phẳng là một lớp Donsker đối với mọi $P$.
:::

::: exercise exr:dnkc-cramer-mises {level=2}
Cho $F$ liên tục và đặt $C_n = n \int (F_n - F)^2 \, dF$, đây là thống kê Cramér-von Mises. Chỉ ra rằng $C_n \Rightarrow \int_0^1 B(t)^2 \, dt$, và rằng $E \, C_n = \frac16$ với mọi $n$.
:::

::: exercise exr:dnkc-trimmed-mean {level=2}
Cho $0 < \alpha < \frac12$ và đặt $T(F) = \frac{1}{1 - 2\alpha} \int_\alpha^{1-\alpha} F^{-1}(u) \, du$. Giả sử $F$ thỏa mãn giả thiết của @lem:dnkc-quantile trên $[\alpha, 1 - \alpha]$. Tìm đạo hàm Hadamard của $T$ tại $F$, và phân phối giới hạn của $\sqrt n \, (T(F_n) - T(F))$. Tính phương sai với $N(0, 1)$ và $\alpha = 0.1$.
:::

::: exercise exr:dnkc-lipschitz-functions {level=3}
Cho $\mathcal{F}$ gồm mọi hàm $f : [0, 1] \to \mathbb{R}$ có $f(0) = 0$ và $\lvert f(s) - f(t) \rvert \le \lvert s - t \rvert$. Chỉ ra rằng $3^{1/\varepsilon}$ hình cầu bán kính $3 \varepsilon$ theo khoảng cách của chuẩn sup phủ $\mathcal{F}$ với $\varepsilon \le 1$, và rằng $\mathcal{F}$ là một lớp Donsker đối với mọi $P$ trên $[0, 1]$.
:::

::: exercise exr:dnkc-jump {level=3}
Cho $X = 0$ với xác suất $\frac12$, và trong trường hợp còn lại, cho $X$ có phân phối đều trên $[0, 1]$. Chỉ ra rằng phân phối giới hạn của $\sqrt n \, \sup_t (F_n(t) - F(t))$ có hàm phân phối $\Phi(2x) - \frac12 e^{-2x^2}$ với $x > 0$. So sánh xác suất vượt quá $x = 1.2239$ với xác suất tương ứng của một $F$ liên tục. Gợi ý: quá trình $(1 - t) \, W(t/(1-t))$ là một cầu Brown trên $[0, 1)$.
:::

::: exercise exr:dnkc-regression-jump {level=3}
Cho $X$ có phân phối đều trên $[0, 1]$ và $Y = \mathbf{1}\{X > \theta_0\} + e$ với $0 < \theta_0 < 1$, trong đó $e$ độc lập với $X$, $E e = 0$ và $E e^2 < \infty$. Gọi $\hat\theta_n$ là điểm cực tiểu hóa $\sum_i (Y_i - \mathbf{1}\{X_i > \theta\})^2$ trên $[0, 1]$. Dùng @thm:dnkc-rate để chỉ ra rằng $n (\hat\theta_n - \theta_0) = O_P(1)$. Gợi ý: lấy $d(\theta) = \lvert \theta - \theta_0 \rvert^{1/2}$.
:::

::: exercise exr:dnkc-bridge-eigenvalues {level=4 source=andersondarling1952}
1. Chỉ ra rằng $\int_0^1 (\min(s, t) - s t) \sin(\pi j s) \, ds = \frac{1}{\pi^2 j^2} \sin(\pi j t)$ với $j \ge 1$.
2. Chỉ ra rằng $\int_0^1 B(t)^2 \, dt = \sum_{j \ge 1} Z_j^2 / (\pi^2 j^2)$ hầu chắc chắn, với các biến độc lập $Z_j$ có phân phối $N(0, 1)$.
3. Tìm kỳ vọng, phương sai và biến đổi Laplace của phân phối này.
:::

::: exercise exr:dnkc-normality-table {level=2 compute=true}
Mở rộng @ex:dnkc-normality: tìm các điểm 10, 5 và 1 phần trăm của $\hat D$ với $n = 20$. Kiểm định ở mức 5 phần trăm bác bỏ thường xuyên đến mức nào khi dữ liệu đến từ một phân phối mũ?
:::

::: exercise exr:dnkc-lean {level=2 lean=true}
Chứng minh @thm:dnkc-gc-bracketing trong Lean từ luật mạnh số lớn cho hai đầu của các ngoặc. Ở đây `E n f` là trung bình của `f` trên $n$ dữ liệu đầu tiên, và đây là một hàm đơn điệu của `f`.

```lean
open MeasureTheory Filter Topology

example {S : Type*} [MeasurableSpace S] {P : Measure S} (E : ℕ → (S → ℝ) → ℝ)
    (hE : ∀ n, Monotone (E n)) (F : Set (S → ℝ)) (hF : ∀ f ∈ F, Integrable f P)
    (hB : ∀ ε > 0, ∃ B : Finset ((S → ℝ) × (S → ℝ)),
      (∀ b ∈ B, Integrable b.1 P ∧ Integrable b.2 P ∧ ∫ x, b.2 x ∂P < ∫ x, b.1 x ∂P + ε ∧
        Tendsto (E · b.1) atTop (𝓝 (∫ x, b.1 x ∂P)) ∧
        Tendsto (E · b.2) atTop (𝓝 (∫ x, b.2 x ∂P))) ∧
      ∀ f ∈ F, ∃ b ∈ B, b.1 ≤ f ∧ f ≤ b.2) :
    ∀ ε > 0, ∀ᶠ n in atTop, ∀ f ∈ F, |E n f - ∫ x, f x ∂P| < ε := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy một bạn cùng lớp.** Dùng @fig:dnkc-equicontinuity để giải thích tính đồng liên tục cấm điều gì.
- **Thảo luận.** Vì sao bootstrap dùng được cho trung vị mà không dùng được cho khoảng tốt nhất?
- **Dự án.** Tìm khoảng cách lớn nhất giữa hai mẫu mà bạn quan tâm, và xác suất chính xác của nó.
