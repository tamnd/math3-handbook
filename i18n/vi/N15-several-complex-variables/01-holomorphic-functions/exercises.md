---
title: "Bài tập"
source: content/N15-several-complex-variables/01-holomorphic-functions/exercises.md
source_hash: "a22db7ea"
translator: agent
reviewed_by: ""
---

::: exercise exr:hsev-square {level=1}
Cho $f(z) = \lvert z \rvert^2$ trên $\mathbb{C}^n$. Tính $\bar\partial f$ và $\partial\bar\partial f$. Tại những điểm nào $f$ khả vi phức?
:::

::: exercise exr:hsev-ellipsoid {level=1}
Cho $a, b > 0$. Tìm thể tích của $\{ (z, w) : \lvert z \rvert^2 / a^2 + \lvert w \rvert^2 / b^2 < 1 \}$ theo hai cách: bằng @eq:hsev-volume, và bằng một ánh xạ tuyến tính và @eq:hsev-jacobian.
:::

::: exercise exr:hsev-product-series {level=1}
Tìm chuỗi lũy thừa của $\frac{1}{(1 - z)(1 - w)}$ tại gốc tọa độ, và mọi điểm của $\mathbb{C}^2$ mà tại đó chuỗi hội tụ tuyệt đối.
:::

::: exercise exr:hsev-closed-forms {level=1}
Trong các dạng $\bar w \, d\bar z + \bar z \, d\bar w$, $\bar w \, d\bar z - \bar z \, d\bar w$ và $e^z w \bar z \, d\bar z$ trên $\mathbb{C}^2$, những dạng nào $\bar\partial$-đóng? Giải $\bar\partial u = f$ cho những dạng đó.
:::

::: exercise exr:hsev-cusp {level=1}
Cho $M = \{ (z, w) : z^2 = w^3 \}$. Chỉ ra rằng $t \mapsto (t^3, t^2)$ là một song ánh từ $\mathbb{C}$ lên $M$, và $M$ bỏ đi gốc tọa độ là một đa tạp con phức. Chỉ ra rằng ở gần gốc tọa độ, $M$ không là một đồ thị $w = g(z)$ hay $z = g(w)$ với $g$ chỉnh hình.
:::

::: exercise exr:hsev-modulus-only {level=2}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở và $f \in \mathcal{O}(\Omega)$. Giả sử $f(z) = f(w)$ nếu $\lvert z_1 \rvert = \lvert w_1 \rvert$ và $z_j = w_j$ với $j \ge 2$. Chỉ ra rằng $\partial_1 f = 0$ trên $\Omega$.
:::

::: exercise exr:hsev-growth {level=2}
Cho $f \in \mathcal{O}(\mathbb{C}^2)$ và $\lvert f(z, w) \rvert \le C (1 + \lvert z \rvert)^\alpha (1 + \lvert w \rvert)^\beta$ với các số thực $\alpha, \beta \ge 0$. Chỉ ra rằng $f$ là một đa thức, có bậc không vượt quá $\alpha$ theo $z$ và không vượt quá $\beta$ theo $w$.
:::

::: exercise exr:hsev-ball-automorphisms {level=2}
Chỉ ra rằng một ma trận unita cho ta một tự đẳng cấu của $B_n$. Sau đó chỉ ra rằng mỗi tự đẳng cấu của $B_n$ có dạng $U \circ \varphi_a$ với một ma trận unita $U$ và $a \in B_n$, đồng thời $U$ và $a$ là duy nhất.
:::

::: exercise exr:hsev-torus-maximum {level=2}
Cho $f$ liên tục trên $\overline{P}(a, r)$ và chỉnh hình trên $P(a, r)$. Chỉ ra rằng $\lvert f \rvert$ đạt giá trị lớn nhất trên $\overline{P}(a, r)$ tại một điểm của hình xuyến $\mathbb{T}(a, r)$.

Với hình cầu, ta cần toàn bộ biên: cho $S \subset \partial B_n$ với $S \ne \partial B_n$. Tìm một hàm $f$ liên tục trên $\overline{B_n}$ và chỉnh hình trên $B_n$ sao cho $\lvert f \rvert$ không đạt giá trị lớn nhất trên $\overline{B_n}$ tại bất kỳ điểm nào của $S$.
:::

::: exercise exr:hsev-schwarz-ball {level=2}
Cho $F \colon B_n \to B_m$ chỉnh hình với $F(0) = 0$. Chỉ ra rằng $\lvert F(z) \rvert \le \lvert z \rvert$ trên $B_n$ và $\lvert F'(0) v \rvert \le \lvert v \rvert$ với mọi $v$.
:::

::: exercise exr:hsev-hurwitz {level=2}
1. Cho $\Omega \subseteq \mathbb{C}^n$ là một miền. Giả sử các hàm $f_k \in \mathcal{O}(\Omega)$ không có không điểm và hội tụ đều địa phương tới $f$. Chỉ ra rằng $f = 0$, hoặc $f$ không có không điểm.
2. Cho $n \ge 2$, cho $f$ chỉnh hình ở gần $a$ và $f(a) = 0$. Chỉ ra rằng mỗi lân cận của $a$ chứa một không điểm khác của $f$.
:::

::: exercise exr:hsev-fold {level=2}
Cho $F(z, w) = (z, zw)$. Tìm $F(\Delta^2)$, và chỉ ra rằng tập này không mở. Chỉ ra rằng $F$ là ánh xạ song chỉnh hình từ $\{ (z, w) \in \Delta^2 : z \ne 0 \}$ lên ảnh của tập đó, và tính thể tích của $F(\Delta^2)$.
:::

::: exercise exr:hsev-lines {level=2}
Cho $f(z, w) = \frac{z \lvert w \rvert^2}{\lvert z \rvert^2 + \lvert w \rvert^2}$ và $f(0, 0) = 0$. Chỉ ra rằng $f$ liên tục trên $\mathbb{C}^2$ và chỉnh hình trên mỗi đường thẳng phức đi qua 0. Chỉ ra rằng $f$ không chỉnh hình ở gần 0. Hàm $f$ có khả vi thực tại 0 không?
:::

::: exercise exr:hsev-torus {level=2 compute=true}
Cho $T_N f(z)$ là tổng @eq:hsev-grid, và cho $R > r$. Giả sử với mỗi $j$, hàm $f$ chỉnh hình trên một tập mở chứa
$$ E_j = \{ \zeta : \lvert \zeta_j \rvert \le R_j , \ \lvert \zeta_i \rvert \le r_i \text{ với } i \ne j \} , \qquad \text{và } \lvert f \rvert \le M \text{ trên } E_j . $$

1. Cho $z \in P(0, r)$, và gọi $q$ là số lớn nhất trong tất cả các số $\lvert z_j \rvert / r_j$ và $r_j / R_j$. Chỉ ra rằng
$$ \lvert T_N f(z) - f(z) \rvert \le \frac{3 n M q^N}{(1 - q)^n (1 - q^N)} . $$
2. Tính sai số cho $f = \frac{1}{3 - z - w}$ trên hình xuyến đơn vị tại $z = 0$ với $N = 4, 8, 16, 32$. Hệ số nào của chuỗi quyết định sai số, và hệ số đó giảm như thế nào?
:::

::: exercise exr:hsev-cartan-fails {level=3}
1. Cho $F(z, w) = (z, w + z^2)$ trên $\mathbb{C}^2$. Tính $F^m$, và cho biết vì sao điều này không mâu thuẫn với chứng minh của @thm:hsev-cartan.
2. Chỉ ra rằng cả $\mathbb{C}^2$ lẫn $\Delta \times \mathbb{C}$ đều không song chỉnh hình với một miền bị chặn nào.
:::

::: exercise exr:hsev-polydisc-automorphisms {level=3}
Chỉ ra rằng mỗi tự đẳng cấu của $\Delta^n$ có dạng $z \mapsto (g_1(z_{\sigma(1)}), \ldots, g_n(z_{\sigma(n)}))$ với một hoán vị $\sigma$ và các tự đẳng cấu $g_j$ của $\Delta$.
:::

::: exercise exr:hsev-shears {level=4 source=forstnerickutzschebauch2022}
Gọi $G$ là nhóm gồm mọi tự đẳng cấu $F$ của $\mathbb{C}^2$ có $F(0) = 0$ và $F'(0) = I$. Với một miền bị chặn chứa 0, nhóm tương ứng là tầm thường theo @thm:hsev-cartan.

1. Với $h \in \mathcal{O}(\mathbb{C})$ có $h(0) = h'(0) = 0$, đặt $S_h(z, w) = (z, w + h(z))$. Chỉ ra rằng $h \mapsto S_h$ là một đồng cấu đơn ánh vào $G$. Vậy $G$ chứa một bản sao của nhóm cộng $\mathbb{C}^N$ với mỗi $N$.
2. Chỉ ra rằng $G$ không giao hoán.
3. Cho $k \ge 2$, và cho $p, q$ là các đa thức thuần nhất bậc $k$ theo $z, w$ với $\partial_1 p + \partial_2 q = 0$. Tìm một đa thức thuần nhất $H$ bậc $k + 1$ với $p = \partial_2 H$ và $q = -\partial_1 H$.
4. Dùng kết quả sau: các lũy thừa $(\alpha z + \beta w)^{k+1}$ sinh ra không gian các đa thức thuần nhất bậc $k + 1$. Tìm $F \in G$ với $F(z, w) = (z, w) + (p, q) + O(\lvert (z, w) \rvert^{k+1})$.
:::

::: exercise exr:hsev-lean {level=2 lean=true}
Chứng minh bằng Lean định lý đồng nhất trên một song đĩa: một hàm hai biến khả vi phức trên song đĩa và bằng 0 ở gần gốc tọa độ thì bằng 0. Hãy dùng định lý thứ nhất dưới đây cho các lát cắt.

```lean
import Mathlib.Analysis.Complex.CauchyIntegral

open Metric Topology

theorem eq_zero_on_disc {g : ℂ → ℂ} {r : ℝ}
    (hg : DifferentiableOn ℂ g (ball 0 r)) (h0 : ∀ᶠ z in 𝓝 0, g z = 0) :
    ∀ z ∈ ball (0 : ℂ) r, g z = 0 := by
  sorry

theorem eq_zero_on_bidisc {f : ℂ × ℂ → ℂ} {r s : ℝ}
    (hf : DifferentiableOn ℂ f (ball 0 r ×ˢ ball 0 s))
    (h0 : ∀ᶠ p in 𝓝 ((0 : ℂ), (0 : ℂ)), f p = 0) :
    ∀ p ∈ ball (0 : ℂ) r ×ˢ ball (0 : ℂ) s, f p = 0 := by
  sorry
```
:::

## Cùng trao đổi

- **Giảng cho một bạn cùng lớp.** Dùng hình vẽ theo $\lvert z \rvert$ và $\lvert w \rvert$ để giải thích vì sao các giá trị tại đỉnh của hình chữ nhật xác định hàm ở bên trong.
- **Thảo luận.** Một hệ phương trình vi phân có nhiều phương trình hơn hàm chưa biết thì cần một điều kiện. Bạn đã gặp ở nơi nào khác một hệ chỉ có nghiệm khi các dữ liệu khớp với nhau?
- **Dự án.** Tính tích phân Cauchy trên một hình xuyến cho một hàm do bạn chọn. Bạn cần bao nhiêu điểm để có sáu chữ số đúng khi hình xuyến đến gần một cực điểm?
