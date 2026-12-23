---
title: Lời giải
source: content/N2-multivariable-calculus/09-lagrange/solutions.md
source_hash: "2f391e6e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lag-curve
1. $f(\cos t, \sin t) = \cos t + \sin t = \sqrt2 \sin(t + \pi/4)$. Giá trị lớn nhất là $\sqrt2$, tại $t = \pi/4$, tức điểm $(1, 1)/\sqrt2$. Giá trị nhỏ nhất là $-\sqrt2$, tại $t = 5\pi/4$, tức điểm $-(1, 1)/\sqrt2$.
2. $\nabla f = (1, 1)$ và $\nabla g = (2, 0)$. Chúng không nằm trên một đường thẳng. Hướng tiếp tuyến tại $(1, 0)$ là $(0, 1)$, và $\nabla f \cdot (0, 1) = 1 > 0$, nên $f$ tăng khi ta đi lên theo đường tròn, ngược chiều kim đồng hồ.
:::

::: answer chk:lag-theorem
1. Elip là tập compact và $\nabla g = (2x, 8y)$ chỉ bằng không tại gốc tọa độ, điểm không nằm trên elip. Các phương trình là $1 = 2\lambda x$ và $2 = 8\lambda y$, nên $x = 1/(2\lambda)$ và $y = 1/(4\lambda)$. Ràng buộc cho $1/(4\lambda^2) + 1/(4\lambda^2) = 8$, nên $\lambda = \pm\tfrac14$. Với $\lambda = \tfrac14$ điểm là $(2, 1)$ với $f = 4$; với $\lambda = -\tfrac14$ điểm là $(-2, -1)$ với $f = -4$. Giá trị lớn nhất là 4 và giá trị nhỏ nhất là $-4$.
2. Bây giờ $1/(2\lambda^2) = c$, nên $\lambda = 1/\sqrt{2c}$ tại điểm cực đại, điểm đó là $(\sqrt{2c}/2, \sqrt{2c}/4)$, và $M(c) = \sqrt{2c}$. Khi đó $M'(c) = 1/\sqrt{2c}$, bằng $\tfrac14$ tại $c = 8$, chính là nhân tử ở phần 1.
:::

::: answer chk:lag-several
1. Các phương trình là $(1, 0, 0) = \lambda (2x, 2y, 2z) + \mu (0, 1, 1)$. Hai phương trình cuối cho $2\lambda y = 2\lambda z = -\mu$. Nếu $\lambda = 0$, phương trình đầu cho $1 = 0$, nên $\lambda \ne 0$ và $y = z$. Mặt phẳng cho $y = z = \tfrac12$, và mặt cầu cho $x^2 = \tfrac12$. Giá trị lớn nhất của $x$ là $1/\sqrt2$, tại $(1/\sqrt2, \tfrac12, \tfrac12)$, và giá trị nhỏ nhất là $-1/\sqrt2$.
2. Các gradient $(2x, 2y, 2z)$ và $(0, 1, 1)$ chỉ phụ thuộc khi $x = 0$ và $y = z$. Khi đó mặt phẳng cho $y = z = \tfrac12$, và $x^2 + y^2 + z^2 = \tfrac12 \ne 1$. Vậy không có điểm nào như vậy nằm trên đường tròn.
:::

::: answer chk:lag-applications
1. Theo @prop:lag-am-gm với $n = 3$, $xyz \le \big((x + y + z)/3\big)^3 = 8$, với dấu bằng tại $(2, 2, 2)$. Vậy giá trị lớn nhất là 8.
2. Ma trận là $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$, với các trị riêng 3 và 1 và các vectơ riêng $(1, 1)$ và $(1, -1)$. Theo @prop:rayleigh-quotient-extremum, giá trị lớn nhất là 3, tại $\pm(1, 1)/\sqrt2$, và giá trị nhỏ nhất là 1, tại $\pm(1, -1)/\sqrt2$.
:::

::: answer chk:lag-inequality
1. Bên trong, $\nabla(xy) = (y, x) = \mathbf{0}$ chỉ tại gốc tọa độ, nơi $f = 0$. Đó là một điểm yên ngựa: $f > 0$ trên đường thẳng $y = x$ và $f < 0$ trên đường thẳng $y = -x$. Trên mép, @ex:lag-circle cho giá trị lớn nhất 1 tại $\pm(1, 1)$ và giá trị nhỏ nhất $-1$ tại $\pm(1, -1)$. Đây là các giá trị cực trị trên hình tròn.
2. Tại $(1, 1)$ các phương trình $(1, 1) = \lambda (2, 2)$ cho $\lambda = \tfrac12 \ge 0$, đúng như @prop:lag-boundary-sign đòi hỏi tại một điểm cực đại. Tại các điểm cực tiểu, $\lambda = -\tfrac12 \le 0$.
:::

## Bài tập

::: solution exr:lag-practice
1. Các phương trình là $2xy = 2\lambda x$ và $x^2 = 2\lambda y$. Nếu $x = 0$, thì $y = \pm\sqrt3$ và $f = 0$. Nếu $x \ne 0$, thì $y = \lambda$ và $x^2 = 2y^2$, nên $3y^2 = 3$ và $y = \pm 1$, $x = \pm\sqrt2$, $f = 2y$. Giá trị lớn nhất là 2, tại $(\pm\sqrt2, 1)$, và giá trị nhỏ nhất là $-2$, tại $(\pm\sqrt2, -1)$.
2. Các phương trình nói rằng $(1, -2, 2) = 2\lambda (x, y, z)$, nên điểm cần tìm là một bội của $(1, -2, 2)$, vectơ có độ dài 3. Các điểm trên mặt cầu là $\pm(1, -2, 2)$. Giá trị lớn nhất là $f(1, -2, 2) = 9$ và giá trị nhỏ nhất là $-9$.
3. Như trong @ex:lag-quartic: giá trị lớn nhất là $\sqrt2$, tại $(\pm 2^{-1/4}, \pm 2^{-1/4})$, và giá trị nhỏ nhất là 1, tại $(\pm 1, 0)$ và $(0, \pm 1)$.
:::

::: solution exr:lag-ellipse-distance
Tìm giá trị nhỏ nhất và lớn nhất của $f = x^2 + y^2$. Tập $x^2 + xy + y^2 = 3$ đóng, và bị chặn vì $x^2 + xy + y^2 \ge \tfrac12 (x^2 + y^2)$. Gradient $(2x + y, x + 2y)$ chỉ bằng không tại gốc tọa độ. Từ các phương trình $2x = \lambda (2x + y)$ và $2y = \lambda (x + 2y)$, sau khi nhân phương trình thứ nhất với $y$, phương trình thứ hai với $x$ rồi trừ, ta được $0 = \lambda (y^2 - x^2)$. Ở đây $\lambda \ne 0$, vì nếu không thì $x = y = 0$. Vậy $y = x$ hoặc $y = -x$. Nếu $y = x$, thì $3x^2 = 3$, các điểm là $\pm(1, 1)$ và khoảng cách là $\sqrt2$. Nếu $y = -x$, thì $x^2 = 3$, các điểm là $\pm(\sqrt3, -\sqrt3)$ và khoảng cách là $\sqrt6$. Vậy các điểm gần nhất là $\pm(1, 1)$ và các điểm xa nhất là $\pm(\sqrt3, -\sqrt3)$.
:::

::: solution exr:lag-can
Diện tích là $A = 2\pi r^2 + 2\pi r h$ và ràng buộc là $\pi r^2 h = V$, với $r, h > 0$. Trên ràng buộc, $A \ge 2\pi r h = 2V/r$ và $A \ge 2\pi r^2$, nên $A$ lớn khi $r$ nhỏ hoặc lớn. Cố định một cái lon có diện tích $A_0$. Các lon có $A \le A_0$ có $r$ nằm trong một khoảng đóng $[r_0, r_1]$ với $r_0 > 0$, và $h = V/(\pi r^2)$, nên chúng lập thành một tập compact, và $A$ có giá trị nhỏ nhất trên đó. Đó là giá trị nhỏ nhất trong tất cả.

Các phương trình là $4\pi r + 2\pi h = \lambda \cdot 2\pi r h$ và $2\pi r = \lambda \pi r^2$. Phương trình thứ hai cho $\lambda = 2/r$, và khi đó phương trình thứ nhất cho $4\pi r + 2\pi h = 4\pi h$, nên $h = 2r$.
:::

::: solution exr:lag-two-constraints-practice
Đường cong đóng và bị chặn, và các gradient $(1, 1, 1)$ và $(0, 2y, 2z)$ độc lập trên nó, vì $y = z = 0$ không nằm trên mặt trụ. Các phương trình $(1, 2, 0) = \lambda (1, 1, 1) + \mu (0, 2y, 2z)$ cho $\lambda = 1$, $2\mu y = 1$ và $2\mu z = -1$. Vậy $z = -y$, và mặt trụ cho $y = \pm\sqrt2$. Mặt phẳng cho $x = 1 - y - z = 1$. Giá trị lớn nhất là $1 + 2\sqrt2$, tại $(1, \sqrt2, -\sqrt2)$, và giá trị nhỏ nhất là $1 - 2\sqrt2$, tại $(1, -\sqrt2, \sqrt2)$.
:::

::: solution exr:lag-weighted-am-gm
Cố định $s > 0$ và đặt $P(\mathbf{x}) = x_1^{w_1} \cdots x_n^{w_n}$ trên tập compact $T$ gồm các điểm có $x_i \ge 0$ và $w_1 x_1 + \dots + w_n x_n = s$. Hàm này liên tục trên tập đó, dương tại $(s, \dots, s)$, và bằng 0 khi có một $x_i = 0$. Vậy giá trị lớn nhất của nó đạt tại một điểm $\mathbf{a}$ có mọi $a_i > 0$. Tại đó $\partial_i P = w_i P / x_i$ và $\nabla g = (w_1, \dots, w_n)$, nên $w_i P(\mathbf{a})/a_i = \lambda w_i$ và mọi $a_i$ đều bằng $P(\mathbf{a})/\lambda$. Ràng buộc cho $a_i = s$, và $P(\mathbf{a}) = s^{w_1 + \dots + w_n} = s$. Vậy $P \le s$ trên $T$, với dấu bằng chỉ tại $\mathbf{a}$. Lấy $s = w_1 x_1 + \dots + w_n x_n$.
:::

::: solution exr:lag-plane-distance
Tìm giá trị nhỏ nhất của $f(\mathbf{x}) = \lVert \mathbf{x} - \mathbf{p} \rVert^2$ trên siêu phẳng. Giá trị nhỏ nhất tồn tại, như với parabol trong @sec:lag-applications: thu hẹp về tập compact gồm các điểm của siêu phẳng nằm trong một hình cầu đóng quanh $\mathbf{p}$ có giao với siêu phẳng. Gradient của $g = \mathbf{a} \cdot \mathbf{x}$ là $\mathbf{a} \ne \mathbf{0}$. Phương trình $2(\mathbf{x} - \mathbf{p}) = \lambda \mathbf{a}$ nói rằng $\mathbf{x} = \mathbf{p} + t\mathbf{a}$ với $t = \lambda/2$. Ràng buộc cho $\mathbf{a} \cdot \mathbf{p} + t \lVert \mathbf{a} \rVert^2 = b$, nên $t = (b - \mathbf{a} \cdot \mathbf{p}) / \lVert \mathbf{a} \rVert^2$. Đây là ứng viên duy nhất, và khoảng cách là $|t| \lVert \mathbf{a} \rVert = |\mathbf{a} \cdot \mathbf{p} - b| / \lVert \mathbf{a} \rVert$. Với $\mathbf{p} = \mathbf{0}$, nó bằng $|b| / \lVert \mathbf{a} \rVert$, như trong @prop:rn-distance-hyperplane.
:::

::: solution exr:lag-snell
1. Đoạn phía trên đường thẳng có độ dài $a / \cos\theta_1$ và đoạn phía dưới có độ dài $b / \cos\theta_2$, nên $T = a/(v_1 \cos\theta_1) + b/(v_2 \cos\theta_2)$, với $\theta_1, \theta_2$ thuộc $(-\pi/2, \pi/2)$. Đường đi cắt đường thẳng tại $x = a \tan\theta_1$ và kết thúc tại $x = a\tan\theta_1 + b\tan\theta_2$, nên ràng buộc là $a\tan\theta_1 + b\tan\theta_2 = d$.
2. Các phương trình là
$$ \frac{a \sin\theta_1}{v_1 \cos^2\theta_1} = \frac{\lambda a}{\cos^2\theta_1} , \qquad \frac{b \sin\theta_2}{v_2 \cos^2\theta_2} = \frac{\lambda b}{\cos^2\theta_2} , $$
nên $\sin\theta_1 / v_1 = \lambda = \sin\theta_2 / v_2$. Gradient của ràng buộc, $(a/\cos^2\theta_1, b/\cos^2\theta_2)$, không bao giờ bằng không, và $T$ dần tới vô cùng khi một góc dần tới $\pm\pi/2$, nên thời gian nhỏ nhất tồn tại và thỏa mãn các phương trình này.
:::

::: solution exr:lag-entropy
1. $\partial_i H = -\ln p_i - 1$ và $\nabla g = (1, \dots, 1)$. Vậy $-\ln p_i - 1 = \lambda$ với mọi $i$, mọi $p_i$ bằng nhau, và $p_i = 1/n$. Tại đó $H = -n \cdot \tfrac1n \ln \tfrac1n = \ln n$.
2. Hàm $t \ln t$ dần tới 0 khi $t \to 0^+$, nên $H$ mở rộng liên tục trên tập compact $T_n$ gồm các điểm có $p_i \ge 0$ và $\sum p_i = 1$, và nó có giá trị lớn nhất trên đó. Với $n = 1$, tập chỉ gồm một điểm và $H = 0 = \ln 1$. Cho $n \ge 2$. Tại một điểm có $p_j = 0$, $H$ là entropy của $n - 1$ số còn lại, nên theo giả thiết quy nạp $H \le \ln(n - 1) < \ln n$. Vì $H(1/n, \dots, 1/n) = \ln n$, giá trị lớn nhất đạt tại một điểm có mọi $p_i > 0$, nơi phần 1 áp dụng được. Vậy giá trị lớn nhất là $\ln n$.
:::

::: solution exr:lag-multiplier-rate
1. Các phương trình $(1, 1) = 2\lambda (x, y)$ cho $x = y$, nên $x = y = \sqrt{c/2}$ tại điểm cực đại, $M(c) = 2\sqrt{c/2} = \sqrt{2c}$, và $\lambda = 1/(2x) = 1/\sqrt{2c}$. Quả thật $M'(c) = 1/\sqrt{2c}$.
2. Các phương trình $(y, x) = \lambda (1, 1)$ cho $x = y = c/2$, nên $M(c) = c^2/4$ và $\lambda = c/2$. Quả thật $M'(c) = c/2$. Giá trị lớn nhất tồn tại vì $xy$ liên tục trên đoạn thẳng đóng $x, y \ge 0$, $x + y = c$, và bằng 0 tại hai đầu mút.
:::

::: solution exr:lag-disc-practice
Bên trong, $\nabla f = (2x, 1 - 2y) = \mathbf{0}$ chỉ tại $(0, \tfrac12)$, với $f = \tfrac14$. Ma trận Hesse là $\begin{pmatrix} 2 & 0 \\ 0 & -2 \end{pmatrix}$, nên đây là một điểm yên ngựa. Trên đường tròn, $2x = 2\lambda x$ và $1 - 2y = 2\lambda y$.

- Nếu $x = 0$, thì $y = \pm 1$. Tại $(0, 1)$, $f = 0$ và $\lambda = -\tfrac12$. Tại $(0, -1)$, $f = -2$ và $\lambda = -\tfrac32$.
- Nếu $\lambda = 1$, thì $1 - 2y = 2y$, nên $y = \tfrac14$ và $x = \pm\sqrt{15}/4$, với $f = \tfrac{15}{16} - \tfrac{1}{16} + \tfrac14 = \tfrac98$.

Giá trị lớn nhất là $\tfrac98$, tại $(\pm\sqrt{15}/4, \tfrac14)$, với $\lambda = 1 \ge 0$. Giá trị nhỏ nhất là $-2$, tại $(0, -1)$, với $\lambda = -\tfrac32 \le 0$. Điểm $(0, 1)$ có $\lambda < 0$, nên nó chỉ có thể là ứng viên cho một cực tiểu, và giá trị 0 của nó không phải là nhỏ nhất.
:::

::: solution exr:lag-second-eigenvalue
1. Tập này đóng và bị chặn, nên $\lambda_2$ tồn tại. Các gradient của $\mathbf{x} \cdot \mathbf{x}$ và $\mathbf{x} \cdot \mathbf{v}_1$ là $2\mathbf{x}$ và $\mathbf{v}_1$. Chúng chỉ phụ thuộc khi $\mathbf{x}$ là một bội của $\mathbf{v}_1$, điều không thể xảy ra với một vectơ đơn vị trực giao với $\mathbf{v}_1$.
2. Theo @thm:lagrange-several-constraints, $2A\mathbf{u} = 2\mu \mathbf{u} + \nu \mathbf{v}_1$. Theo @prop:rayleigh-quotient-extremum, $A\mathbf{v}_1 = \lambda_1 \mathbf{v}_1$, nên $\mathbf{v}_1 \cdot A\mathbf{u} = A\mathbf{v}_1 \cdot \mathbf{u} = \lambda_1 \mathbf{v}_1 \cdot \mathbf{u} = 0$. Lấy tích vô hướng của phương trình với $\mathbf{v}_1$: $0 = 0 + \nu$. Vậy $A\mathbf{u} = \mu \mathbf{u}$, và $\mu = \mathbf{u} \cdot A\mathbf{u} = \lambda_2$.
3. $Q = 4x^2 + 2xy + 4y^2 + 2z^2$. Giá trị lớn nhất trên mặt cầu là $\lambda_1 = 5$, tại $\mathbf{v}_1 = (1, 1, 0)/\sqrt2$. Trên các vectơ có $x + y = 0$, viết $\mathbf{x} = (t, -t, s)$ với $2t^2 + s^2 = 1$. Khi đó $Q = 6t^2 + 2s^2 = 3(2t^2) + 2s^2 \le 3$, với dấu bằng khi $s = 0$. Vậy $\lambda_2 = 3$, tại $\mathbf{u} = \pm(1, -1, 0)/\sqrt2$, và quả thật $A\mathbf{u} = 3\mathbf{u}$.
:::

::: solution exr:lag-degenerate
1. Trên đường cong, $(x - 1)^3 = y^2 \ge 0$, nên $x \ge 1$ và $f \ge x^2 \ge 1$. Dấu bằng chỉ xảy ra tại $(1, 0)$, điểm nằm trên đường cong.
2. Các phương trình là $2x = 3\lambda (x - 1)^2$ và $2y = -2\lambda y$. Phương trình thứ hai cho $y = 0$ hoặc $\lambda = -1$. Nếu $y = 0$, đường cong cho $x = 1$, và phương trình thứ nhất trở thành $2 = 0$. Nếu $\lambda = -1$, phương trình thứ nhất là $3x^2 - 4x + 3 = 0$, phương trình này không có nghiệm thực vì $16 - 36 < 0$.
3. Tại $(1, 0)$, $\nabla g = \mathbf{0}$, nên $\mu = 0$ và $\lambda = 1$ thỏa mãn. Tổng quát: nếu $\nabla g(\mathbf{a}) = \mathbf{0}$, lấy $\mu = 0$ và $\lambda = 1$. Nếu không, @thm:lagrange-one-constraint cho $\lambda$ với $\nabla f = \lambda \nabla g$, và $\mu = 1$ thỏa mãn. Dạng này là của Fritz John (1948), và đó là dạng mà Mathlib dùng để phát biểu định lý.
:::

::: solution exr:lag-lean
Trước hết chứng minh `ν ≠ 0`. Nếu `ν = 0`, thì `μ ≠ 0`, và phương trình trở thành `μ • g' = 0`, nên `g' = 0`, điều này sai. Sau đó chia cho `ν`: từ `ν • f' = -(μ • g')` ta được `f' = -(μ / ν) • g'`. Chứng minh này đã được kiểm tra với Mathlib:

```lean
import Mathlib.Analysis.Calculus.LagrangeMultipliers

example {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E]
    {f g : E → ℝ} {a : E} {f' g' : StrongDual ℝ E}
    (hext : IsLocalExtrOn f {x | g x = g a} a)
    (hg : HasStrictFDerivAt g g' a) (hf : HasStrictFDerivAt f f' a) (hg0 : g' ≠ 0) :
    ∃ c : ℝ, f' = c • g' := by
  obtain ⟨μ, ν, hne, h⟩ := hext.exists_multipliers_of_hasStrictFDerivAt_1d hg hf
  have hν : ν ≠ 0 := by
    rintro rfl
    have hμ : μ ≠ 0 := by
      intro hμ
      exact hne (by simp [hμ])
    rw [zero_smul, add_zero] at h
    exact hg0 ((smul_eq_zero.mp h).resolve_left hμ)
  refine ⟨-(μ / ν), ?_⟩
  have h2 : ν • f' = -(μ • g') := eq_neg_of_add_eq_zero_right h
  calc f' = ν⁻¹ • (ν • f') := by rw [smul_smul, inv_mul_cancel₀ hν, one_smul]
    _ = -(μ / ν) • g' := by
      rw [h2, smul_neg, smul_smul, div_eq_inv_mul]
      exact (neg_smul _ _).symm
```

Số `c = -(μ / ν)` chính là nhân tử $\lambda$. Trong $\mathbb{R}^n$, ánh xạ tuyến tính `f'` là $\mathbf{v} \mapsto \nabla f(\mathbf{a}) \cdot \mathbf{v}$, nên `f' = c • g'` nói rằng $\nabla f(\mathbf{a}) = \lambda \nabla g(\mathbf{a})$.
:::

::: solution exr:lag-second-order
1. Đặt $\varphi(t) = f(\boldsymbol{\gamma}(t))$. Dùng quy tắc dây chuyền hai lần, $\varphi''(0) = \mathbf{v} \cdot H_f(\mathbf{a}) \mathbf{v} + \nabla f(\mathbf{a}) \cdot \boldsymbol{\gamma}''(0)$. Tương tự, $g(\boldsymbol{\gamma}(t)) = c$ cho $0 = \mathbf{v} \cdot H_g(\mathbf{a}) \mathbf{v} + \nabla g(\mathbf{a}) \cdot \boldsymbol{\gamma}''(0)$. Trừ $\lambda$ lần đẳng thức thứ hai khỏi đẳng thức thứ nhất. Các số hạng chứa $\boldsymbol{\gamma}''(0)$ triệt tiêu, vì $\nabla f(\mathbf{a}) = \lambda \nabla g(\mathbf{a})$, và $H_f - \lambda H_g = H_L$.
2. $\varphi'(0) = \nabla f(\mathbf{a}) \cdot \mathbf{v} = \lambda \nabla g(\mathbf{a}) \cdot \mathbf{v} = 0$, vì $\nabla g(\mathbf{a}) \cdot \mathbf{v}$ là đạo hàm của $g(\boldsymbol{\gamma}(t)) = c$. Vậy $\varphi'(0) = 0$ và $\varphi''(0) < 0$, và tiêu chuẩn đạo hàm cấp hai của N1 cho một cực đại địa phương ngặt.
3. Ở đây $\lambda = \tfrac12$, $H_f = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, $H_g = 2I$, nên $H_L = \begin{pmatrix} -1 & 1 \\ 1 & -1 \end{pmatrix}$. Vận tốc là $\mathbf{v} = (-1, 1)$, và $\mathbf{v} \cdot H_L \mathbf{v} = -4$. Tính trực tiếp, $f(\boldsymbol{\gamma}(t)) = 2\cos(\pi/4 + t)\sin(\pi/4 + t) = \sin(\pi/2 + 2t) = \cos 2t$, hàm có đạo hàm cấp hai tại 0 bằng $-4$.
:::

::: solution exr:lag-isoperimetric-polygon
1. Tập các góc là compact, nên $A$ có giá trị lớn nhất. Nếu một $\theta_j = 0$ nào đó, thì có một $\theta_k$ khác dương; chuyển một lượng nhỏ $\varepsilon$ từ $\theta_k$ sang $\theta_j$ làm $2A$ thay đổi với tốc độ $\cos 0 - \cos\theta_k > 0$, nên $A$ tăng. Nếu một $\theta_j = \pi$ nào đó, thì vì $n \ge 3$, có một $\theta_k$ khác nhỏ hơn $\pi$, và theo trường hợp thứ nhất ta có thể lấy nó dương. Chuyển $\varepsilon$ từ $\theta_j$ sang $\theta_k$ làm $2A$ thay đổi với tốc độ $-\cos\pi + \cos\theta_k = 1 + \cos\theta_k > 0$. Vậy giá trị lớn nhất đạt tại một điểm có mọi $\theta_i$ thuộc $(0, \pi)$, một tập mở, và định lý Lagrange cho $\tfrac12 \cos\theta_i = \lambda$ với mọi $i$. Hàm côsin là đơn ánh trên $(0, \pi)$, nên mọi $\theta_i$ đều bằng $2\pi/n$.
2. Tâm và cạnh thứ $i$ tạo thành một tam giác có chiều cao $r$ và đáy $2r\tan\alpha_i$, nên diện tích của nó là $r^2 \tan\alpha_i$ và cạnh có độ dài $2r\tan\alpha_i$. Cộng theo $i$. Khi đó $p^2 = 4r^2 (\sum \tan\alpha_i)^2$, nên $p^2 / (4 \sum \tan\alpha_i) = r^2 \sum \tan\alpha_i = A$.
3. Đặt $F_0 = n \tan(\pi/n)$, giá trị tại các góc bằng nhau. Các điểm của tập mà $F \le F_0$ và mọi $\alpha_i \ge 0$ lập thành một tập compact: $F \le F_0$ giữ mỗi $\alpha_i$ không vượt quá $\arctan F_0 < \pi/2$. Vậy $F$ có giá trị nhỏ nhất trên đó. Nếu một $\alpha_j = 0$ nào đó, thì có một $\alpha_k$ khác dương, và chuyển $\varepsilon$ từ $\alpha_k$ sang $\alpha_j$ làm $F$ thay đổi với tốc độ $1 - 1/\cos^2\alpha_k < 0$; nên giá trị nhỏ nhất đạt tại một điểm có mọi $\alpha_i > 0$. Định lý Lagrange cho $1/\cos^2\alpha_i = \lambda$ với mọi $i$, và $1/\cos^2$ là đơn ánh trên $(0, \pi/2)$, nên mọi $\alpha_i = \pi/n$ và $F \ge n\tan(\pi/n)$. Theo phần 2, $A \le p^2/(4n\tan(\pi/n))$, với dấu bằng chỉ khi mọi $\alpha_i$ bằng nhau, tức là đa giác đều.
4. $\tan x > x$ với $0 < x < \pi/2$, vì đạo hàm của $\tan x - x$ là $\tan^2 x > 0$. Với $x = \pi/n$, điều này cho $n \tan(\pi/n) > \pi$, nên $A < p^2/(4\pi)$, diện tích của hình tròn có chu vi $p$. Và $n \tan(\pi/n) = \pi \cdot \tan x / x$ với $x = \pi/n \to 0$, biểu thức này dần tới $\pi$.
:::

::: hint exr:lag-second-eigenvalue
Với phần 2, định lý Lagrange với hai ràng buộc cho $2A\mathbf{u} = 2\mu\mathbf{u} + \nu\mathbf{v}_1$. Lấy tích vô hướng với $\mathbf{v}_1$ để chứng minh $\nu = 0$.
:::

::: hint exr:lag-degenerate
Với phần 2, phương trình thứ hai buộc $y = 0$ hoặc $\lambda = -1$; hãy thử cả hai. Với phần 3, chia thành các trường hợp $\nabla g(\mathbf{a}) = \mathbf{0}$ và $\nabla g(\mathbf{a}) \ne \mathbf{0}$.
:::

::: hint exr:lag-lean
Lấy `μ` và `ν` từ định lý của Mathlib bằng `obtain`. Chứng minh `ν ≠ 0` bằng phản chứng với `smul_eq_zero`, rồi lấy `c = -(μ / ν)`.
:::

::: hint exr:lag-second-order
Quy tắc dây chuyền cho $\frac{d}{dt} f(\boldsymbol{\gamma}(t)) = \nabla f(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t)$. Lấy đạo hàm thêm một lần bằng quy tắc đạo hàm của tích; đạo hàm của $\nabla f(\boldsymbol{\gamma}(t))$ là $H_f(\boldsymbol{\gamma}(t)) \boldsymbol{\gamma}'(t)$.
:::

::: hint exr:lag-isoperimetric-polygon
Ở các phần 1 và 3, trước hết đẩy điểm cực trị ra xa mép của tập các góc bằng cách chuyển một góc nhỏ từ cạnh này sang cạnh khác và tính tốc độ thay đổi. Bên trong, các phương trình Lagrange nói rằng $\cos\theta_i$, hay $1/\cos^2\alpha_i$, có cùng giá trị với mọi $i$.
:::
