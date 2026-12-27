---
title: "Bài tập"
source: content/N15-several-complex-variables/02-hartogs-extension/exercises.md
source_hash: "211a1f82"
translator: agent
reviewed_by: ""
---

::: exercise exr:hart-four-sets {level=1}
Vẽ các miền Reinhardt sau trong mặt phẳng của $\lvert z \rvert$ và $\lvert w \rvert$ và trong mặt phẳng lôgarit. Những miền nào lồi lôgarit?

1. $\lvert z \rvert + \lvert w \rvert < 1$
2. $\sqrt{\lvert z \rvert} + \sqrt{\lvert w \rvert} < 1$
3. $\lvert z \rvert < \lvert w \rvert < 1$
4. $\max(\lvert z \rvert, \lvert w \rvert) < 1$ và $\min(\lvert z \rvert, \lvert w \rvert) < \frac12$
:::

::: exercise exr:hart-double-power {level=1}
Tìm miền hội tụ của $\sum_{k \ge 0} z^k w^{2k}$ và hình ảnh của miền này trong mặt phẳng lôgarit. Tại những điểm biên $(z, w)$ nào thì tổng có thác triển?
:::

::: exercise exr:hart-segment {level=1}
Cho $n \ge 2$, cho $B \subset \mathbb{C}^n$ là một hình cầu mở, và cho $K \subset B$ là một đoạn thẳng đóng.

1. Chỉ ra rằng $B \setminus K$ liên thông và mỗi $f \in \mathcal{O}(B \setminus K)$ thác triển được lên $B$.
2. Cho $K = \{ (z, w) \in B_2 : z = 0, w \in \mathbb{R} \}$. Tập này không compact. Dùng @thm:hart-figure, chỉ ra rằng mỗi $f \in \mathcal{O}(B_2 \setminus K)$ vẫn thác triển được lên $B_2$.
:::

::: exercise exr:hart-radial {level=1}
Cho $f(\zeta) = \varphi(\lvert \zeta \rvert)$ liên tục trên $\mathbb{C}$ và có giá compact. Chỉ ra rằng biến đổi Cauchy của $f$ là $u(z) = \frac2z \int_0^{\lvert z \rvert} \varphi(s) \, s \, ds$ với $z \ne 0$. Kiểm tra @ex:hart-disc bằng chính phép tính này.
:::

::: exercise exr:hart-zeros-compact {level=1}
Cho $n \ge 2$ và $f \in \mathcal{O}(\mathbb{C}^n)$, và giả sử $Z = \{ f = 0 \}$ khác rỗng. Chỉ ra rằng $Z$ không compact.
:::

::: exercise exr:hart-root-bound {level=2}
Cho $f \in \mathcal{O}(\Delta^2 \setminus \{ z = 0 \})$ và $\lvert f(z, w) \rvert \le \lvert z \rvert^{-1/2}$. Chỉ ra rằng $f$ thác triển được lên $\Delta^2$, và thác triển này thỏa mãn $\lvert f \rvert \le 1$.
:::

::: exercise exr:hart-values {level=2}
Cho $n \ge 2$, cho $f$ là một hàm chỉnh hình trên vỏ cầu $S = \{ r < \lvert z \rvert < R \}$, và gọi $F$ là thác triển của $f$ lên $B(0, R)$. Chỉ ra rằng $F$ và $f$ có cùng tập giá trị. Chỉ ra rằng điều này sai với $n = 1$, ngay cả khi $f$ có thác triển.
:::

::: exercise exr:hart-triangle {level=2}
Cho $T = \{ (z, w) : \lvert z \rvert < \lvert w \rvert < 1 \}$ và $f \in \mathcal{O}(T)$ có chuỗi Laurent $\sum c_{jk} z^j w^k$.

1. Với những $(j, k)$ nào thì $c_{jk} = 0$ với mọi $f$ như vậy?
2. Giả sử $f$ bị chặn. Chỉ ra rằng $c_{jk} = 0$ cả khi $j + k < 0$.
3. Chỉ ra rằng $\frac{z^2}{w}$ bị chặn trên $T$ và tiến tới 0 khi $(z, w) \to (0, 0)$ trong $T$. Chỉ ra rằng hàm này không có thác triển chỉnh hình lên $\Delta^2$.
:::

::: exercise exr:hart-three {level=2}
Cho $\Omega$ là hợp của ba song đĩa có tâm 0 và các bán kính $(1, 8)$, $(4, 4)$ và $(8, 1)$. Tìm $\hat\Omega$ của @thm:hart-reinhardt, và tính cả hai thể tích. Câu trả lời là gì nếu song đĩa ở giữa có các bán kính $(2, 2)$?
:::

::: exercise exr:hart-moment-bumps {level=2}
Cho $\varphi \in C^\infty_c(\mathbb{C})$ chỉ phụ thuộc vào $\lvert \zeta \rvert$, với $\varphi \ge 0$ và không đồng nhất bằng 0.

1. Tìm các mômen $m_j$ của $f_k(\zeta) = \bar\zeta^k \varphi(\zeta)$ với $k \ge 0$.
2. Cho $f \in C^1_c(\mathbb{C})$ có $m_j = 0$ với mọi $j > N$. Tìm các số $c_0, \ldots, c_N$ sao cho $\frac{\partial v}{\partial \bar z} = f - \sum_{k=0}^N c_k f_k$ có một nghiệm với giá compact.
3. Nêu một $f \in C^\infty_c(\mathbb{C})$ mà không tổng hữu hạn nào của các $f_k$ là đủ.
:::

::: exercise exr:hart-submanifold {level=2}
Cho $M \subset \mathbb{C}^n$ là một tập compact, khác rỗng, và là một đa tạp con phức có số chiều $k$. Chỉ ra rằng $k = 0$ và $M$ hữu hạn.
:::

::: exercise exr:hart-l2 {level=2}
Cho $f \in \mathcal{O}(\Delta^2 \setminus \{ z = 0 \})$ với $\int \lvert f \rvert^2 \, d\lambda < \infty$. Chỉ ra rằng $f$ thác triển được lên $\Delta^2$. Điều kiện $\int \lvert f \rvert \, d\lambda < \infty$ có đủ không?
:::

::: exercise exr:hart-points {level=2 compute=true}
Cho $f(z, w) = \frac{e^{zw}}{2 - z - w}$ như trong @ex:hart-circle.

1. Tính các sai số của @eq:hart-sum tại $(0.8, 0.3)$ với $N = 8, 16, 32$ và $c = 0.6$, rồi với $c = 0.7$.
2. Nhân cho ta tỉ số $0.3 / c$, và cực điểm của $f(0.8, \cdot)$ cho ta tỉ số $c / 1.2$. Với $c$ nào thì tỉ số lớn hơn trong hai tỉ số này nhỏ nhất? So sánh với phần 1.
:::

::: exercise exr:hart-zero-q {level=3}
Cho $1 \le q < n$, và cho $f$ là một dạng trơn kiểu $(0, q)$ trên $\mathbb{C}^n$ có giá compact và $\bar\partial f = 0$. Chỉ ra rằng có một dạng trơn $u$ kiểu $(0, q - 1)$ có giá compact và $\bar\partial u = f$. Gợi ý: viết $f = d\bar z_n \wedge g + h$, lấy biến đổi $G$ của $g$ theo $z_n$, và chỉ ra rằng $\bar\partial G = f$. Sau đó dùng quy nạp theo $q$ khi $\lvert z_n \rvert$ lớn. Với $q = n$, nêu một $f$ sao cho không có $u$ nào như vậy.
:::

::: exercise exr:hart-meromorphic {level=3}
Các thương cũng thác triển được từ một hình Hartogs. Cho $D \subseteq \mathbb{C}$ là một miền, $D_0 \subseteq D$ là một tập mở khác rỗng, $0 \le b < 1$, và cho $f$ là một hàm chỉnh hình trên $D \times \{ b < \lvert w \rvert < 1 \}$ có chuỗi Laurent $f(z, w) = \sum_{k \in \mathbb{Z}} a_k(z) w^k$. Cho $m \ge 0$. Giả sử với mỗi $z \in D_0$ có một đa thức $q_z \ne 0$ của $w$ có bậc không vượt quá $m$ sao cho $q_z(w) f(z, w)$ thác triển được thành một hàm chỉnh hình của $w \in \Delta$.

1. Viết $q_z(w) = \sum_{i=0}^m q_i w^i$. Chỉ ra rằng $\sum_{i=0}^m q_i \, a_{-k-i}(z) = 0$ với mọi $k \ge 1$.
2. Chỉ ra rằng có $q_0, \ldots, q_m \in \mathcal{O}(D)$, không phải tất cả đều đồng nhất bằng 0, sao cho $Q f$ với $Q(z, w) = \sum_i q_i(z) w^i$ thác triển được thành một hàm $G \in \mathcal{O}(D \times \Delta)$. Vậy $f = \frac GQ$ ở nơi $Q \ne 0$. Gợi ý: những định thức nào của các số $a_{-k-i}(z)$ bằng 0 trên $D_0$?
3. Cho $g, h \in \mathcal{O}(D_0 \times \Delta)$, giả sử $h$ không có không điểm nào với $\lvert w \rvert > b$, và giả sử $f = \frac gh$ với $z \in D_0$ và $b < \lvert w \rvert < 1$. Chỉ ra rằng giả thiết trên đúng trên một tập $D_0$ nhỏ hơn với một $m$ nào đó.
:::

::: exercise exr:hart-bochner {level=3}
Cho $n \ge 2$ và $\Omega = \mathbb{C}^n \setminus \{0\}$. Một dấu mũ trên một thừa số có nghĩa là bỏ thừa số đó. Đặt
$$ f = \sum_{j=1}^n (-1)^{j-1} \frac{\bar z_j}{\lvert z \rvert^{2n}} \, d\bar z_1 \wedge \cdots \wedge \widehat{d\bar z_j} \wedge \cdots \wedge d\bar z_n . $$

1. So sánh với @eq:hart-form khi $n = 2$, và chỉ ra rằng $\bar\partial f = 0$.
2. Cho $\chi$ là một hàm trơn trên $\mathbb{R}$ có $\chi(s) = 1$ với $s \le 1$ và $\chi(s) = 0$ với $s \ge 2$, và đặt $\varphi(z) = \chi(\lvert z \rvert)$. Tính $\bar\partial \varphi \wedge f$, và tích phân của hệ số của dạng này trên $\mathbb{C}^n$.
3. Chỉ ra rằng không có dạng trơn $u$ nào trên $\Omega$ thỏa mãn $\bar\partial u = f$.
:::

::: exercise exr:hart-lines {level=4 source=maneelon2015}
Ta có thể hạn chế một chuỗi lũy thừa hình thức $F = \sum_\nu c_\nu z^{\nu_1} w^{\nu_2}$ trên đường thẳng $w = tz$. Với $P_k(z, w) = \sum_{i + j = k} c_{ij} z^i w^j$, ta được chuỗi một biến $\sum_k P_k(1, t) z^k$. Gọi $E(F)$ là tập mọi $t \in \mathbb{C}$ mà với $t$ đó chuỗi này có bán kính hội tụ dương.

1. Cho $t_1, t_2, \ldots$ là các số khác nhau tạo thành một tập trù mật trong $\mathbb{C}$, và $F = \sum_{k \ge 0} k! \prod_{i=1}^k (w - t_i z)$. Chỉ ra rằng mọi $t_j$ đều thuộc $E(F)$.
2. Chỉ ra rằng chuỗi $F$ này không hội tụ trên bất kỳ hình cầu nào có tâm 0, và với mọi $\varepsilon > 0$, không có hàm chỉnh hình nào trên $B(0, \varepsilon)$ nhận $F$ làm chuỗi Taylor.
3. Cho $F$ là một chuỗi lũy thừa hình thức bất kỳ sao cho $E(F)$ chứa một đĩa. Chỉ ra rằng $F$ hội tụ trên một hình cầu. Gợi ý: dùng @thm:baire-category cho các tập gồm mọi $t$ có $\lvert P_k(1, t) \rvert \le m^k$ với mọi $k \ge 1$, và sau đó dùng các ước lượng Cauchy cho các đa thức $P_k(1, t)$.
4. Chỉ ra rằng với một chuỗi không hội tụ trên hình cầu nào, tập $E(F)$ là một hợp đếm được của các tập đóng không có điểm trong.
:::

::: exercise exr:hart-lean {level=2 lean=true}
Cho $f(z, \zeta)$ là một hàm xác định với $z$ trong một tập mở $U$ và $\zeta$ trên đường tròn $C(0, c)$. Chứng minh bằng Lean rằng tích phân $\int_{C(0,c)} \frac{f(z, \zeta)}{\zeta - w} \, d\zeta$ chỉnh hình theo $w$ khi $z$ cố định, và chỉnh hình theo $z$ khi $w$ cố định. Trong định lý thứ hai, $f'$ là đạo hàm của $f$ theo $z$. Giả thiết cho biết cả $f$ và $f'$ đều liên tục. Với một hàm chỉnh hình $f$, điều này đúng, theo @thm:hsev-equivalent. Định lý `hasFPowerSeriesOn_cauchy_integral` của Mathlib giúp ích cho phần về biến $w$. Với biến $z$, hãy dùng định lý `intervalIntegral.hasDerivAt_integral_of_dominated_loc_of_deriv_le`.

```lean
import Mathlib.Analysis.Calculus.ParametricIntervalIntegral
import Mathlib.Analysis.Complex.CauchyIntegral

open Metric Set MeasureTheory

theorem cauchy_holomorphic_right {g : ℂ → ℂ} {c : ℝ} (hc : 0 < c)
    (hg : ContinuousOn g (sphere 0 c)) :
    DifferentiableOn ℂ (fun w => ∮ ζ in C(0, c), (ζ - w)⁻¹ * g ζ) (ball 0 c) := by
  sorry

theorem cauchy_holomorphic_left {U : Set ℂ} (hU : IsOpen U) {c : ℝ} (hc : 0 < c)
    {f f' : ℂ → ℂ → ℂ}
    (hf : ContinuousOn (fun p : ℂ × ℂ => f p.1 p.2) (U ×ˢ sphere 0 c))
    (hf' : ContinuousOn (fun p : ℂ × ℂ => f' p.1 p.2) (U ×ˢ sphere 0 c))
    (hd : ∀ z ∈ U, ∀ ζ ∈ sphere (0 : ℂ) c, HasDerivAt (fun z => f z ζ) (f' z ζ) z)
    {w : ℂ} (hw : w ∈ ball 0 c) :
    DifferentiableOn ℂ (fun z => ∮ ζ in C(0, c), (ζ - w)⁻¹ * f z ζ) U := by
  sorry
```
:::

## Cùng trao đổi

- Một người bạn nói: “Hàm $\frac{1}{z}$ trên $\mathbb{C}^2$ là một hàm có điểm kỳ dị, nên @cor:hart-isolated sai.” Bạn trả lời thế nào?
- Ta có ba chứng minh rằng có thể bỏ một điểm khi $n \ge 2$: theo @thm:hart-figure, theo @thm:hart-extension và theo @prop:hart-codim2. Bạn sẽ trình bày chứng minh nào trước, và mỗi chứng minh nói thêm được điều gì?
- Với $n = 1$, phương trình với giá compact cần vô hạn điều kiện. Với $n \ge 2$, phương trình này cần $\bar\partial f = 0$. Điều kiện duy nhất này yếu hơn hay mạnh hơn?
