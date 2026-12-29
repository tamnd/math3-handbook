---
title: "Bài tập"
source: content/D9-boolean-functions/10-majority-is-stablest/exercises.md
source_hash: "7634a104"
translator: agent
reviewed_by: ""
---

::: exercise exr:mjst-lambda-ends {level=1}
Cho $a, b \in [0, 1]$. Chỉ ra rằng $\Lambda_\rho(a, b) \to \min(a, b)$ khi $\rho \to 1$ và $\Lambda_\rho(a, b) \to \max(a + b - 1, 0)$ khi $\rho \to -1$.
:::

::: exercise exr:mjst-halfspace-given {level=1}
Cho $H = \{ z_1 \le 0 \}$ trong $\mathbb{R}^n$ và cho $(G, G')$ tương quan với hệ số $\rho$. Tìm $\Pr[G' \in H \mid G \in H]$ với $\rho = \frac{1}{2}$ và với $\rho = -\frac{1}{2}$.
:::

::: exercise exr:mjst-quotient-half {level=1}
Tính chính xác $q(-\frac{1}{2})$ từ @eq:mjst-quotient, và chỉ ra rằng giá trị này lớn hơn $q^*$.
:::

::: exercise exr:mjst-product {level=1}
Cho $F = \frac{1}{2}(1 + x_1 x_2)$. Chỉ ra rằng $F$ thỏa mãn giả thiết của @cor:mjst-low-degree với $\varepsilon = \frac{1}{100}$ nhưng không thỏa mãn với $\varepsilon = 10^{-4}$. Chỉ ra rằng $\operatorname{Stab}_{0.9}[F] > \Lambda_{0.9}(\frac{1}{2}, \frac{1}{2})$. Vì sao điều này không mâu thuẫn?
:::

::: exercise exr:mjst-best-rational {level=1}
Tính cận $\frac{3}{4} + \frac{3}{2\pi} \arcsin \frac{1}{3}$ của @cor:mjst-condorcet đến năm chữ số. Một hàm độc tài cho kết quả hợp lý với xác suất $1$. Vì sao hàm độc tài không phải là một phản ví dụ?
:::

::: exercise exr:mjst-triangle {level=2}
Cho $\Gamma$ là một tam giác. Chỉ ra rằng $\mathrm{Opt}(\Gamma) = \frac{2}{3}$ và $\mathrm{SDP}(\Gamma) = \frac{3}{4}$. Dùng $\lvert v_1 + v_2 + v_3 \rvert^2 \ge 0$. So sánh $\mathrm{Opt}/\mathrm{SDP}$ với $q^*$.
:::

::: exercise exr:mjst-quotient-digits {level=2 compute=true}
Viết một chương trình tìm $\theta^*$ của @lem:mjst-quotient bằng phương pháp chia đôi và in ra $q^*$ đến sáu chữ số.
:::

::: exercise exr:mjst-complement {level=2}
Cho $A \subseteq \mathbb{R}^n$ đo được và cho $(G, G')$ tương quan với hệ số $\rho$. Chỉ ra rằng $\Pr[G \notin A, G' \notin A] = 1 - 2\gamma_n(A) + \Pr[G \in A, G' \in A]$. Tìm độ ổn định của hai nửa đường thẳng $\lvert z \rvert \ge 0.67449$ trên đường thẳng với $\rho = \frac{1}{2}$.
:::

::: exercise exr:mjst-not-boolean {level=2}
Cho $0 < \mu < 1$ và $0 < \rho < 1$. Tìm một hàm $f \colon \{-1, 1\}^n \to [0, 1]$ có trung bình $\mu$, có mọi độ ảnh hưởng bằng $0$ và có $\operatorname{Stab}_\rho[f] < \Lambda_\rho(\mu, \mu)$.
:::

::: exercise exr:mjst-not-concave {level=2}
Cho $u$ có các đạo hàm cấp hai liên tục trên một tập mở $D \subseteq \mathbb{R}^2$, và cho ma trận Hesse của $u$ có định thức âm tại $p \in D$. Chỉ ra rằng $u$ không lõm trên bất kỳ hình tròn mở nào có tâm $p$.
:::

::: exercise exr:mjst-few-coordinates {level=2}
Cho $f \colon \{-1, 1\}^n \to \mathbb{R}$ và $k \ge 1$. Chỉ ra rằng $\sum_i \operatorname{Inf}_i^{\le k}[f] \le k \operatorname{Var}(f)$. Suy ra rằng một hàm Boole $f$ có không quá $k/\delta$ tọa độ với $\operatorname{Inf}_i^{\le k}[f] > \delta$.
:::

::: exercise exr:mjst-signed {level=2}
Cho $f \colon \{-1, 1\}^n \to [-1, 1]$ có trung bình $0$ và có mọi $\operatorname{Inf}_i[f] \le 4\varepsilon$, với $0 < \varepsilon \le e^{-e}$, và cho $0 \le \rho < 1$. Chỉ ra rằng $\operatorname{Stab}_\rho[f] \le \frac{2}{\pi} \arcsin \rho + 4 C_\rho \psi(\varepsilon)$.
:::

::: exercise exr:mjst-half-lines {level=3}
Cho $n = 1$, $0 < \rho < 1$ và $0 < a, b < 1$. Chỉ ra rằng @eq:mjst-borell là một đẳng thức với $f = 1_{(-\infty, s]}$ và $g = 1_{(-\infty, t]}$, trong đó $\Phi(s) = a$ và $\Phi(t) = b$. Chỉ ra rằng bất đẳng thức là ngặt với $g = 1_{[-t, \infty)}$.
:::

::: exercise exr:mjst-surface-limit {level=3}
Cho $0 < a < 1$. Chỉ ra rằng $(a - \Lambda_\rho(a, a))/\sqrt{1 - \rho} \to I(a)/\sqrt{\pi}$ khi $\rho \to 1$.
:::

::: exercise exr:mjst-tightness {level=4}
Cho $0 < \mu < 1$, $0 \le \rho < 1$ và $u = \Phi^{-1}(\mu)$. Cho $f_n(x) = 1$ nếu $x_1 + \dots + x_n \le u \sqrt{n}$, và $f_n(x) = 0$ trong trường hợp còn lại.

1. Chỉ ra rằng một xác suất điểm của phân phối nhị thức $\binom{m}{j} 2^{-m}$ không vượt quá $1/\sqrt{m}$, và suy ra $\operatorname{Inf}_i[f_n] \le 1/\sqrt{n - 1}$ với $n \ge 2$.
2. Dùng @thm:lind-multivariate, chỉ ra rằng $\mathbb{E}[f_n] \to \mu$ và $\operatorname{Stab}_\rho[f_n] \to \Lambda_\rho(\mu, \mu)$.

Vậy không thể hạ số hạng chính của @thm:mjst-majority-stablest xuống, với bất kỳ trung bình nào.
:::

::: exercise exr:mjst-lean-dictator {level=2 lean=true}
Trên một bit, ta viết `true` cho $-1$. Một cặp $(x, y)$ tương quan với hệ số $\rho$, trong đó $x$ và $y$ đều là một bit, có các trọng số $\frac{1 + \rho}{4}$ khi $x = y$ và $\frac{1 - \rho}{4}$ khi $x \ne y$. Chứng minh trong Lean rằng hàm độc tài qua phép thử của @sec:mjst-max-cut với xác suất $\frac{1 - \rho}{2}$.

```lean
import Mathlib

noncomputable def w (ρ : ℝ) (x y : Bool) : ℝ := if x = y then (1 + ρ) / 4 else (1 - ρ) / 4

theorem dictator_accept (ρ : ℝ) :
    ∑ x : Bool, ∑ y : Bool, (if x = y then (0 : ℝ) else w ρ x y) = (1 - ρ) / 2 := by
  sorry
```
:::

## Cùng trao đổi

- Một người bạn nói rằng hàm độc tài là quy tắc tốt nhất, vì nó ổn định nhất. Hãy dùng bảng của @sec:mjst-opening để trả lời.
- Để hạ số hạng sai số, bạn sẽ thử cải thiện bước nào của chứng minh @thm:mjst-majority-stablest trước tiên? Hãy xem @eq:mjst-error.
- *Dạy lại cho người khác.* Trong mười phút, hãy giải thích chứng minh của @thm:mjst-borell với @fig:mjst-flow.
