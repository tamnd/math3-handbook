---
title: "Bài tập"
source: content/P7-mathematical-statistics/05-m-estimators/exercises.md
source_hash: "a1933776"
translator: agent
reviewed_by: ""
---

::: exercise exr:mzes-three-zeros {level=1}
Tìm trung bình, trung vị và trung bình cắt tỉa ở mức $\alpha = \frac15$ của dữ liệu $1, 2, 4, 5, 18$. Viết mỗi số này dưới dạng không điểm của một tổng $\sum_i w_i \, \psi(x_i - \theta)$. Những trọng số $w_i$ nào phụ thuộc vào dữ liệu? Điều gì thay đổi nếu $18$ trở thành $180$?
:::

::: exercise exr:mzes-variance-influence {level=1}
Tìm hàm ảnh hưởng của phương sai tại một phân phối có kỳ vọng $\mu$ và phương sai $\sigma^2$. Độ nhạy với sai số thô của phương sai là bao nhiêu?
:::

::: exercise exr:mzes-gamma-shape {level=1}
Một phân phối gamma với tham số hình dạng $a$ và kỳ vọng $\mu$ có phương sai $\mu^2/a$. Ước lượng mômen của $(\mu, a)$ là nghiệm của các phương trình ứng với $\psi = \big( x - \mu, \, a (x - \mu)^2 - \mu^2 \big)$. Chỉ ra rằng $\sqrt n \, (\hat a_n - a) \Rightarrow N(0, 2 a (a + 1))$. Khi $\mu = a$, mômen trung tâm cấp ba và cấp bốn là $2a$ và $3a^2 + 6a$.
:::

::: exercise exr:mzes-runaway {level=1}
Cho $\Theta = [0, \infty)$, cho $X$ bằng $1$ hoặc $-1$, mỗi giá trị với xác suất $\frac12$, và đặt $m_\theta(x) = -\frac{\theta}{1 + \theta^2} + \frac{x \theta}{1 + \theta}$. Chỉ ra rằng $P_n m_\theta$ hội tụ đều về $P m_\theta$, và hàm $P m_\theta$ đạt giá trị lớn nhất tại đúng một điểm. Giả sử $P_n m_{\hat\theta_n} \ge \sup_\theta P_n m_\theta - \frac1n \lvert \bar X \rvert$. Chỉ ra rằng $P(\hat\theta_n \ge n - 1) \to \frac12$.
:::

::: exercise exr:mzes-mean-variance {level=2}
Cho $P$ có mômen cấp bốn hữu hạn và phương sai $\sigma^2 > 0$. Dùng @thm:mzes-asymptotic-normal để tìm phân phối giới hạn của cặp (trung bình, phương sai) của mẫu. Khi nào phân phối này trùng với phân phối $N(0, I^{-1})$ mà mô hình chuẩn cho?
:::

::: exercise exr:mzes-uniform {level=2}
Cho $p_\theta = \frac1\theta$ trên $(0, \theta]$ và bằng $0$ ở những nơi khác, với $\Theta = [a, b]$ và $0 < a < \theta_0 < b$.

1. Dùng @thm:mzes-wald để chỉ ra rằng ước lượng hợp lý cực đại là vững.
2. Những điều kiện cổ điển nào không đúng? Tìm phân phối giới hạn của $n (\theta_0 - \hat\theta_n)$.
:::

::: exercise exr:mzes-expectile {level=2}
Cho $0 < \tau < 1$. Expectile mức $\tau$ của một phân phối là điểm thấp nhất $e$ của kỳ vọng của $\lvert \tau - \mathbf{1}\{x < \theta\} \rvert \, (x - \theta)^2$. Cho phân phối này có phương sai hữu hạn $\sigma^2 > 0$ và không có khối lượng tại $e$. Tìm phân phối giới hạn của expectile của mẫu. Tính $e$ và phương sai này cho $\tau = 0.9$ và $N(0, 1)$.
:::

::: exercise exr:mzes-mom-breakdown {level=2}
Tìm điểm sụp đổ của trung vị của các trung bình với $K$ khối có cỡ $b$. Điểm sụp đổ này là bao nhiêu khi $n = 1008$ và $K = 56$?
:::

::: exercise exr:mzes-overdispersion {level=2}
Trong một hồi quy Poisson, giả sử kỳ vọng đúng, nhưng $\operatorname{Var}(y \mid x) = \phi \, E(y \mid x)$ với một hằng số $\phi > 0$. Giả sử các điều kiện cổ điển đúng. Chỉ ra rằng khi nhân ma trận hiệp phương sai thông thường với $\phi$, ta được ma trận đúng. Ước lượng $\phi$ cho @ex:mzes-breaks, và so sánh sai số chuẩn mới với sai số chuẩn sandwich.
:::

::: exercise exr:mzes-two-starts {level=2}
1. Hai ước lượng ban đầu có các sai số là $O_P(1/\sqrt n)$. Chỉ ra rằng dưới các điều kiện cổ điển, hai ước lượng một bước tương ứng chênh nhau $o_P(1/\sqrt n)$.
2. Giả sử thêm rằng $\lvert \dot\psi_\theta(x) - \dot\psi_{\theta'}(x) \rvert \le L(x) \lvert \theta - \theta' \rvert$ ở gần $\theta_0$ với $P L < \infty$. Chỉ ra rằng một ước lượng ban đầu có sai số $o_P(n^{-1/4})$ là đủ tốt.
:::

::: exercise exr:mzes-random-design {level=3}
Cho các cặp $(z_i, e_i)$ độc lập và có cùng một phân phối, và $y_i = z_i^{\mathsf T} \beta_0 + e_i$. Khi biết $z$, giả sử $e$ có một mật độ $f(u \mid z) \le C$ liên tục tại $u = 0$, và có trung vị $0$. Giả sử $Q = E z z^{\mathsf T}$ hữu hạn và $J = E f(0 \mid z) \, z z^{\mathsf T}$ khả nghịch. Tìm phân phối giới hạn của ước lượng có tổng sai số tuyệt đối nhỏ nhất.
:::

::: exercise exr:mzes-median-bias {level=3}
Gọi $\mathcal{Q}$ là tập các phân phối $(1 - \varepsilon) \Phi + \varepsilon G$ với $G$ là một phân phối bất kỳ, trong đó $\varepsilon \in (0, \frac12)$ cố định. Đặt $b = \Phi^{-1} \big( \frac{1}{2(1 - \varepsilon)} \big)$.

1. Chỉ ra rằng mỗi trung vị của mỗi phân phối thuộc $\mathcal{Q}$ nằm trong $[-b, b]$, và giá trị $b$ đạt được.
2. Cho $T$ là một ánh xạ từ các phân phối vào các số, dịch chuyển cùng với dữ liệu: nếu $X$ có phân phối $F$ và $X + s$ có phân phối $F_s$ thì $T(F_s) = T(F) + s$. Chỉ ra rằng $\sup_{F \in \mathcal{Q}} \lvert T(F) \rvert \ge b$. Gợi ý: tìm một phân phối vừa là $(1 - \varepsilon) N(b, 1) + \varepsilon G_1$ vừa là $(1 - \varepsilon) N(-b, 1) + \varepsilon G_2$.
:::

::: exercise exr:mzes-huber-scale {level=3}
Cho $X_i = \theta_0 + Y_i$ với các $Y_i$ độc lập và có cùng một phân phối đối xứng quanh $0$. Đặt $\psi(u) = \max(-k, \min(k, u))$, và cho $\hat\sigma_n > 0$ là một ước lượng bất kỳ với $\hat\sigma_n - \sigma_0 = O_P(1/\sqrt n)$, trong đó $\sigma_0 > 0$ là một số. Giả sử $P(\lvert Y_1 \rvert = k \sigma_0) = 0$ và $p = P(\lvert Y_1 \rvert < k \sigma_0) > 0$. Chỉ ra rằng các không điểm $\hat\theta_n$ của $\sum_i \psi \big( (X_i - \theta)/\hat\sigma_n \big)$ có cùng phân phối giới hạn như khi tham số tỉ lệ $\sigma_0$ đã biết, với phương sai $E \min(Y_1^2, k^2 \sigma_0^2) / p^2$. Bạn dùng tính đối xứng ở đâu?
:::

::: exercise exr:mzes-mean-tail {level=4 source=catoni2012}
Cho $n \ge 1$, $\sigma > 0$ và $0 < \delta \le \frac12 \ln 2$.

1. Tìm một phân phối có kỳ vọng $0$ và phương sai $\sigma^2$ sao cho $\lvert \bar X \rvert \ge \sigma / \sqrt{2 n \delta}$ với xác suất ít nhất $\delta$.
2. Chỉ ra rằng khi $\delta \to 0$, có thể thay thừa số $2$ bằng một thừa số tiến tới $1$ và không phụ thuộc vào $n$.
3. Suy ra rằng không có hằng số $C$ nào cho $P \big( \lvert \bar X - \mu \rvert \le C \sigma \sqrt{\ln(1/\delta)/n} \big) \ge 1 - \delta$ với mọi phân phối có phương sai hữu hạn, mọi $n$ và mọi $\delta$ nhỏ.
:::

::: exercise exr:mzes-coverage {level=2 compute=true}
Mô phỏng dữ liệu của @ex:mzes-gamma với $\theta_0 = 1$ cho $n = 20$, $50$ và $200$. Khoảng thông thường $\bar X \pm 1.96 \, \bar X / \sqrt n$ chứa $\theta_0$ với tần suất bao nhiêu, và khoảng dùng sai số chuẩn sandwich chứa $\theta_0$ với tần suất bao nhiêu?
:::

::: exercise exr:mzes-lean {level=2 lean=true}
Chứng minh trong Lean @thm:mzes-argmax cho các điểm cao nhất chính xác. Hai tên có ích là `tendstoInMeasure_iff_dist` và `measure_mono`.

```lean
open MeasureTheory Filter

example {Ω Θ : Type*} [MeasurableSpace Ω] [PseudoMetricSpace Θ] {μ : Measure Ω}
    (M : Θ → ℝ) (Mn : ℕ → Ω → Θ → ℝ) (θ₀ : Θ) (est : ℕ → Ω → Θ) (Δ : ℕ → Ω → ℝ)
    (hΔ : ∀ n ω θ, |Mn n ω θ - M θ| ≤ Δ n ω)
    (hlim : TendstoInMeasure μ Δ atTop (fun _ => 0))
    (hsep : ∀ ε > 0, ∃ η > 0, ∀ θ, ε ≤ dist θ θ₀ → M θ ≤ M θ₀ - η)
    (hest : ∀ n ω, Mn n ω θ₀ ≤ Mn n ω (est n ω)) :
    TendstoInMeasure μ est atTop (fun _ => θ₀) := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy một bạn cùng lớp.** Dùng @fig:mzes-argmax để giải thích vì sao một cực đại tách biệt là đủ.
- **Thảo luận.** Khi nào ta được phép bỏ hai giá trị nằm xa các giá trị còn lại, và phải cho người đọc biết điều gì?
- **Dự án.** Lấy dữ liệu lệch, chẳng hạn thu nhập. Tính trung bình, trung vị và ước lượng Huber cùng với sai số chuẩn của chúng. Mỗi số này ước lượng đại lượng nào?
