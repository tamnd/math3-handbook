---
title: "Bài tập"
source: content/C13-monte-carlo-methods/04-importance-sampling/exercises.md
source_hash: "5765e138"
translator: agent
reviewed_by: ""
---

::: exercise exr:imps-shift-variance {level=1}
Cho $p = \mathbb{P}(Z > a)$ với $Z$ chuẩn tắc, và cho $q = \mathcal{N}(\mu, 1)$. Chỉ ra rằng $w(x) = e^{-\mu x + \mu^2/2}$ và $\mathbb{E}_q[w^2 \mathbf{1}\{X > a\}] = e^{\mu^2} \bar{\Phi}(a + \mu)$, trong đó $\bar{\Phi} = 1 - \Phi$. Kiểm tra phương sai tương đối $5.6773$ của @sec:imps-opening với $a = \mu = 5$.
:::

::: exercise exr:imps-optimal-indicator {level=1}
Cho $f = \mathbf{1}_A$ với $\pi(A) > 0$. Chỉ ra rằng mật độ quan trọng tối ưu của @prop:imps-zero-variance là $\pi$ với điều kiện $A$, và rằng mọi trọng số đều bằng $\pi(A)$. Vì sao điều này không giúp ích trong thực tế?
:::

::: exercise exr:imps-normal-weights {level=1}
Cho $\pi = \mathcal{N}(0, 1)$ và $q = \mathcal{N}(0, s^2)$. Chỉ ra rằng $\mathbb{E}_q w^2 = s^2/\sqrt{2s^2 - 1}$ khi $2s^2 > 1$, và $\mathbb{E}_q w^2 = \infty$ trong trường hợp ngược lại. Tính giá trị này với $s^2 = 2$. Chỉ ra rằng $\mathbb{E}_q (wf)^2 = \infty$ với $f(x) = x^2$ khi $2s^2 \le 1$.
:::

::: exercise exr:imps-ess-values {level=1}
Tính ESS của các trọng số $1, 2, 3, 4$. Sau đó cho $n - 1$ trọng số bằng 1 và một trọng số bằng $M$. Tìm ESS, và tính nó với $n = M = 100$.
:::

::: exercise exr:imps-best-shift {level=2}
Trong @exr:imps-shift-variance, chỉ ra rằng một điểm cực tiểu $\mu$ của $e^{\mu^2} \bar{\Phi}(a + \mu)$ là nghiệm của $2\mu \bar{\Phi}(a + \mu) = \varphi(a + \mu)$. Dùng $x < \varphi(x)/\bar{\Phi}(x) < x + 1/x$ với $x > 0$ để chỉ ra rằng phương trình này có một nghiệm trong $(a, a + 1/(2a))$. So sánh với phép dịch $5.097184$ của @sec:imps-estimator.
:::

::: exercise exr:imps-bias-two {level=2}
Cho $q$ là phân phối đều trên $\{0, 1\}$, cho $w_u(0) = 1$ và $w_u(1) = 2$, và cho $f(x) = x$. Tìm $\pi$ và $\theta$. Tính $\mathbb{E} \tilde{\theta}_2$ cho ước lượng tự chuẩn hóa với $n = 2$, và chỉ ra rằng nó bị chệch.
:::

::: exercise exr:imps-entropy-exponential {level=2}
Cho $\pi$ là phân phối mũ với cường độ 1 và $q$ là phân phối mũ với cường độ $\kappa > 0$. Chỉ ra rằng $L = \kappa - 1 - \log \kappa$ và rằng $\mathbb{E}_q w^2 = 1/(\kappa(2 - \kappa))$ với $\kappa < 2$. So sánh $e^L$ với $\mathbb{E}_q w^2$ khi $\kappa = 0.5$ và khi $\kappa = 1.9$. Điều gì xảy ra khi $\kappa \ge 2$?
:::

::: exercise exr:imps-chi-gauss {level=2}
Cho $\pi = \mathcal{N}(0, I_d)$ và $q = \mathcal{N}(\mu, I_d)$ trên $\mathbb{R}^d$. Chỉ ra rằng $\chi^2(\pi \| q) = e^{\lvert \mu \rvert^2} - 1$ và $L = \lvert \mu \rvert^2/2$. Tìm giới hạn của @prop:imps-ess-limit với $d = 1$ và $\mu = 1.5$.
:::

::: exercise exr:imps-shift-efficiency {level=2}
Cho $p_a = \mathbb{P}(Z > a)$, và dùng @def:imps-logarithmic-efficiency với $a \to \infty$ thay cho $n \to \infty$. Chỉ ra rằng phép dịch $\mu = ca$ với $c > 0$ cho giới hạn $1 - (c - 1)^2/2$ của tỉ số $\log \mathbb{E}_q R^2/(2 \log p_a)$. Vậy chỉ có $c = 1$ là có hiệu quả lôgarit. Dùng $\log \bar{\Phi}(x) = -x^2/2 + O(\log x)$.
:::

::: exercise exr:imps-crude-growth {level=2}
Trong bối cảnh của @thm:imps-log-efficiency, chỉ ra rằng giá trị ghi lại thô $\mathbf{1}\{S_n \ge na\}$ có $\frac{1}{n} \log \big( (1 - p_n)/p_n \big) \to I(a)$. Nó có hiệu quả lôgarit không?
:::

::: exercise exr:imps-cramer-root {level=2}
Cho $X$ có phân phối chuẩn với kỳ vọng $-m < 0$ và phương sai $s^2$. Chỉ ra rằng nghiệm Cramér của @eq:imps-cramer-root là $\gamma = 2m/s^2$, và tìm phân phối nghiêng. Giả thiết nào của @thm:imps-siegmund không thỏa?
:::

::: exercise exr:imps-joint-limit {level=2 compute=true}
Trong ví dụ về phân phối hậu nghiệm của @sec:imps-self-normalized, đặt $A_i = w_u(X_i)(X_i - \theta)$ và $B_i = w_u(X_i) - c$. Thực hiện $4000$ lần chạy có hạt giống với $n = 1000$, và ước lượng ma trận hiệp phương sai của $(\sqrt{n} \bar{A}_n, \sqrt{n} \bar{B}_n)$. So sánh nó với ma trận của $(A_1, B_1)$ tính bằng cầu phương. Vì sao chứng minh của @thm:imps-self-normalized chỉ cần phân phối của $\bar{A}_n$?
:::

::: exercise exr:imps-lundberg {level=3}
Trong bối cảnh của @thm:imps-siegmund, chỉ ra rằng $M_n = e^{\gamma S_n}$ là một martingale. Áp dụng phần 1 của @thm:mart-optional-stopping cho $\tau \wedge n$ và chỉ ra rằng $\mathbb{P}(\tau \le n) \le e^{-\gamma u}$. Suy ra $\psi(u) \le e^{-\gamma u}$.
:::

::: exercise exr:imps-two-sided {level=3}
Cho các $X_i$ có phân phối chuẩn tắc, $a > 0$ và $p_n = \mathbb{P}(\lvert S_n \rvert \ge na)$. Chỉ ra rằng phép nghiêng theo bất kỳ $\theta \in \mathbb{R}$ nào cũng cho $\liminf_n \frac{1}{n} \log \mathbb{E}_\theta R_n^2 \ge -a^2/2$, trong khi $2 \lim_n \frac{1}{n} \log p_n = -a^2$. Sau đó chỉ ra rằng hỗn hợp $\frac{1}{2}(\mathbb{P}_a + \mathbb{P}_{-a})$ có hiệu quả lôgarit.
:::

::: exercise exr:imps-cd-sharp {level=2}
Cho $\pi = \mathcal{N}(a, 1)$ và $q = \mathcal{N}(0, 1)$, nên $L = a^2/2$. Cố định $\varepsilon \in (0, 1)$. Dùng @thm:imps-chatterjee-diaconis để chỉ ra rằng, khi $a \to \infty$, $n = \lceil e^{(1 + \varepsilon)L} \rceil$ cho $\mathbb{E} \lvert I_n(1) - 1 \rvert \to 0$, và $n = \lfloor e^{(1 - \varepsilon)L} \rfloor$ cho $\mathbb{P}(I_n(1) \ge \frac{1}{2}) \to 0$.
:::

::: exercise exr:imps-lean-change {level=2 lean=true}
Phát biểu trong Lean phép đổi độ đo đứng sau @prop:imps-unbiased, và chứng minh nó bằng `MeasureTheory.integral_toReal_rnDeriv_mul`:

```lean
open MeasureTheory in
example {α : Type*} [MeasurableSpace α] (μ ν : Measure α) [IsProbabilityMeasure μ]
    [IsProbabilityMeasure ν] (h : μ ≪ ν) (f : α → ℝ) :
    ∫ x, f x ∂μ = ∫ x, (μ.rnDeriv ν x).toReal * f x ∂ν := by
  sorry
```

Ở đây $\mu$ là phân phối mục tiêu, $\nu$ là phân phối đề xuất, và `μ.rnDeriv ν` là trọng số $w$.
:::

## Cùng trao đổi

- Một đồng nghiệp báo cáo một giá trị ước lượng bằng lấy mẫu quan trọng với một thanh sai số nhỏ và ESS bằng 9900 trên $10^4$. Hãy liệt kê ba cách mà giá trị đó vẫn có thể sai. Dùng @sec:imps-ess.
- Vì sao đuôi của $q$ phải nặng hơn đuôi của $\pi f$? Giải thích bằng @fig:imps-weights.
- *Dạy lại cho người khác.* Vẽ @fig:imps-tilting lên bảng. Giải thích vì sao kỳ vọng nghiêng phải nằm tại $na$, chứ không nằm bên phải điểm đó.
- Dự án: Với bước ngẫu nhiên của @sec:imps-siegmund, thay phép nghiêng $\gamma$ bằng $\gamma' = 0.8\gamma$ và $1.2\gamma$ với trọng số $e^{-\gamma' S_\tau + \tau \Lambda(\gamma')}$, trọng số này vẫn cho ước lượng không chệch khi kỳ vọng nghiêng $\Lambda'(\gamma')$ dương. Vẽ độ lệch chuẩn tương đối theo $u$, và giải thích sự tăng trưởng mà bạn thấy.
