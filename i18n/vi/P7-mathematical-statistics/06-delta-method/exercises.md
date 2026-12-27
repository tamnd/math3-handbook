---
title: "Bài tập"
source: content/P7-mathematical-statistics/06-delta-method/exercises.md
source_hash: "6ccd182a"
translator: agent
reviewed_by: ""
---

::: exercise exr:dlth-reciprocal {level=1}
Cho dữ liệu có kỳ vọng $\mu > 0$ và phương sai $\sigma^2 > 0$. Tìm phân phối giới hạn của $\sqrt n \, (1/\bar X - 1/\mu)$ và của $\sqrt n \, (\ln \bar X - \ln \mu)$. Phân phối thứ hai có gì đặc biệt khi dữ liệu có phân phối mũ?
:::

::: exercise exr:dlth-square {level=1}
Cho dữ liệu có kỳ vọng $\mu$ và phương sai $\sigma^2 > 0$. Tìm phân phối giới hạn của $\bar X^2$, với tốc độ đúng, khi $\mu = 0$ và khi $\mu \ne 0$.
:::

::: exercise exr:dlth-log-odds {level=1}
Hai nhóm độc lập có các cỡ $n_1, n_2 \to \infty$ và các xác suất thành công $p_1, p_2 \in (0, 1)$. Chỉ ra rằng tổng các nghịch đảo của các số đếm ước lượng phương sai của $\hat\beta$ trong Mục 6.1. Tính một khoảng tin cậy cho tỉ số chênh của bảng ở mục đó.
:::

::: exercise exr:dlth-median-mean {level=1}
Tìm phân phối giới hạn của cặp (trung vị, trung bình) đối với dữ liệu từ $N(\mu, \sigma^2)$. Vì sao hiệu của chúng gần như độc lập với trung bình?
:::

::: exercise exr:dlth-gini {level=2}
Độ sai khác trung bình Gini là trung bình của $\lvert X_i - X_j \rvert$ trên mọi cặp $i < j$. Tìm phân phối giới hạn của thống kê này đối với dữ liệu có phương sai hữu hạn. Tính phương sai của phân phối giới hạn đó cho phân phối mũ có kỳ vọng $1$.
:::

::: exercise exr:dlth-poisson-tests {level=2}
Tổng của $40$ số đếm Poisson là $50$. Kiểm định giả thuyết rằng kỳ vọng bằng $1$ bằng ba thống kê của @thm:dlth-wilks. Dữ liệu nào làm cho $Q_n^W$ vô dụng?
:::

::: exercise exr:dlth-invariance {level=2}
Cho $\eta = g(\theta)$ với một hàm tăng $g$. Chỉ ra rằng khoảng cho $\eta$ thu được từ $Q_n^L$ là ảnh của khoảng cho $\theta$. Với các số đếm của @exr:dlth-poisson-tests, tính khoảng Wald cho kỳ vọng, khi dùng lôgarit và khi không dùng lôgarit.
:::

::: exercise exr:dlth-symmetry {level=2}
Một bảng có $a$ hàng và $a$ cột, và mọi xác suất đều dương. Tìm thống kê Pearson cho giả thuyết $\pi_{ij} = \pi_{ji}$ với mọi $i, j$, và số bậc tự do của thống kê này.
:::

::: exercise exr:dlth-two-variances {level=2}
Hai mẫu độc lập cùng có cỡ $n$ đến từ hai phân phối có cùng phương sai và cùng mômen bậc bốn chuẩn hóa $\kappa = E(X - \mu)^4/\sigma^4 > 1$. Tìm phân phối giới hạn của $\sqrt n \, \ln(S_1^2/S_2^2)$. Một kiểm định ở mức $5$ phần trăm dùng giá trị tới hạn dành cho dữ liệu chuẩn. Tìm kích thước của kiểm định này trong giới hạn khi $\kappa = 6$, giá trị của phân phối Laplace.
:::

::: exercise exr:dlth-quarter {level=2}
Cho $Z \sim N(0, \mathbf{1}_2)$, và cho $S$ là một hình quạt đóng có đỉnh $0$ và góc $\alpha \in (0, \pi)$. Chỉ ra rằng $\lvert Z \rvert^2 - d(Z, S)^2$ có phân phối với các trọng số @eq:dlth-weights. Tìm $\alpha$ khi $S = I^{1/2} \{ h_1, h_2 \ge 0 \}$, và tìm giá trị tới hạn ở mức $5$ phần trăm khi $\alpha = \frac\pi2$.
:::

::: exercise exr:dlth-kendall {level=3}
Cho $(X_i, Y_i)$ là các cặp độc lập có cùng một phân phối, và cho $X_1$ và $Y_1$ có các hàm phân phối liên tục $F$ và $G$. Thống kê Kendall $\hat\tau$ là trung bình của $\operatorname{sgn} \big( (X_i - X_j)(Y_i - Y_j) \big)$ trên mọi $i < j$. Cho $X_1$ và $Y_1$ độc lập. Tìm hình chiếu của $\hat\tau$, phương sai chính xác và phân phối giới hạn của $\hat\tau$. Điều gì thay đổi khi $Y_1 = X_1$?
:::

::: exercise exr:dlth-equations {level=3}
Cho $\gamma$ là một ánh xạ khả vi liên tục hai lần từ một lân cận của $\theta_0$ vào $\mathbb{R}^r$ với $\gamma(\theta_0) = 0$, và đạo hàm của ánh xạ này tại $\theta_0$ có hạng $r$.

1. Chỉ ra rằng giả thuyết $\gamma(\theta) = 0$ đặt ra $r$ điều kiện theo nghĩa của Mục 6.6.
2. Cho $\delta$ là một ánh xạ thứ hai như vậy, có cùng các không điểm gần $\theta_0$. Chỉ ra rằng các thống kê Wald của $\gamma$ và của $\delta$ chênh nhau $o_P(1)$.
:::

::: exercise exr:dlth-boot-square {level=3}
Cho dữ liệu có kỳ vọng $0$ và phương sai $\sigma^2 > 0$, và đặt $W_n = \sqrt n \, \bar X$. Chỉ ra rằng $P^*(\bar X^{*2} < \bar X^2) = \Phi(2 \lvert W_n \rvert / \sigma) - \frac12 + o_P(1)$. Suy ra rằng bootstrap không vững đối với $\varphi(x) = x^2$. Biến ngẫu nhiên nào có một phân phối bootstrap đúng trong giới hạn đối với $n \bar X^2$?
:::

::: exercise exr:dlth-degenerate {level=4}
Cho $h(x, y) = \theta + \sum_{j=1}^m \lambda_j \, g_j(x) g_j(y)$ với $P g_j = 0$, $P g_j^2 = 1$ và $P g_i g_j = 0$ khi $i \ne j$.

1. Chỉ ra rằng $\zeta_1 = 0$ và $n (U_n - \theta) \Rightarrow \sum_j \lambda_j (Z_j^2 - 1)$ với các biến $Z_j$ chuẩn tắc độc lập.
2. Cho $P$ chỉ có hữu hạn giá trị. Chỉ ra rằng mỗi hàm đối xứng $h$ với $\zeta_1 = 0$ có dạng này.
3. Cho dữ liệu là các số thứ tự của các ô với các xác suất $\pi_1, \ldots, \pi_m > 0$, và đặt $h(x, y) = \mathbf{1}\{x = y\}/\pi_x - 1$. Biểu diễn thống kê Pearson khi các xác suất đã biết qua $U_n$, và suy ra phân phối giới hạn của thống kê này từ phần 1.
:::

::: exercise exr:dlth-sizes {level=2 compute=true}
Tính kích thước chính xác của ba kiểm định cho kỳ vọng Poisson bằng $0.2$ ở mức $0.05$ với $n = 20$, $50$, $100$ và $200$. Kiểm định nào có kích thước gần mức của nó nhất?
:::

::: exercise exr:dlth-lean {level=2 lean=true}
Chứng minh trong Lean phương pháp delta cho một biến. Giả thiết `hT` thay cho $r_n \to \infty$. Hai tên có ích là `continuousAt_dslope_same` và `TendstoInDistribution.continuous_comp_prodMk_of_tendstoInMeasure_const`.

```lean
open MeasureTheory Filter

example {Ω Ω' : Type*} [MeasurableSpace Ω] [MeasurableSpace Ω']
    {μ : Measure Ω} [IsProbabilityMeasure μ] {ν : Measure Ω'} [IsProbabilityMeasure ν]
    (T : ℕ → Ω → ℝ) (Z : Ω' → ℝ) (r : ℕ → ℝ) (θ : ℝ) (φ : ℝ → ℝ)
    (hφ : Measurable φ) (hd : DifferentiableAt ℝ φ θ) (hm : ∀ n, AEMeasurable (T n) μ)
    (hT : TendstoInMeasure μ T atTop (fun _ => θ))
    (h : TendstoInDistribution (fun n ω => r n * (T n ω - θ)) atTop Z (fun _ => μ) ν) :
    TendstoInDistribution (fun n ω => r n * (φ (T n ω) - φ θ)) atTop
      (fun ω => Z ω * deriv φ θ) (fun _ => μ) ν := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy một bạn cùng lớp.** Dùng @fig:dlth-three-tests để giải thích vì sao ba kiểm định đo gần như cùng một khoảng cách.
- **Thảo luận.** Một chương trình in ra giá trị p theo $\chi^2_1$ cho một thành phần phương sai. Bạn làm gì với giá trị này?
- **Dự án.** Tính bốn khoảng của @ex:dlth-three-intervals cho dữ liệu mà bạn biết rõ. Bạn tin khoảng nào?
