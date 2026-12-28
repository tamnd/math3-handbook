---
title: "Bài tập"
source: content/G14-cohomology-of-schemes/09-hilbert-polynomials/exercises.md
source_hash: "628fef28"
translator: agent
reviewed_by: ""
---

Trong các bài tập này, $k$ là một trường. Các tọa độ là $x, y, z$ trên $\mathbb{P}^2_k$ và $x, y, z, w$ trên $\mathbb{P}^3_k$.

::: exercise exr:hpol-conic {level=1}
Chỉ ra rằng một đường conic trơn trong một mặt phẳng của $\mathbb{P}^3_k$ và đường thẳng kép $V_+(z, y^2)$ có cùng một đa thức Hilbert. Đưa ra một họ phẳng trên $\mathbb{A}^1_k$ có đường thẳng kép này và một đường conic trơn là các thớ.
:::

::: exercise exr:hpol-veronese {level=1}
Nhúng $\mathbb{P}^2_k$ vào $\mathbb{P}^5_k$ bằng sáu đơn thức bậc hai. Tìm đa thức Hilbert và bậc của ảnh.
:::

::: exercise exr:hpol-quintic {level=1}
Một lược đồ con đóng có đa thức Hilbert $5m - 1$. Tìm số chiều, bậc, $p_a$ và số Gotzmann của nó.
:::

::: exercise exr:hpol-pair {level=1}
Hai điểm của $\mathbb{A}^2_k$ chập lại với nhau: $(0, 0)$ và $(t, t^2)$, hoặc $(0, 0)$ và $(t^2, t)$. Tìm các iđêan của hai giới hạn phẳng tại $t = 0$.
:::

::: exercise exr:hpol-segre {level=2}
Cho $X = \mathbb{P}^1 \times \mathbb{P}^1 \times \mathbb{P}^1$ trên $k$ và $\mathcal{L} = \mathcal{O}(a, b, c)$. Tính $\chi(\mathcal{L})$ và $(\mathcal{L}^3)$. Tìm $a, b, c$ sao cho $(\mathcal{L}^3) > 0$ nhưng $\mathcal{L}$ không dồi dào. Đa tạp con nào cho thấy điều này?
:::

::: exercise exr:hpol-double {level=2}
Với $e \geq 0$, cho $X_e \subset \mathbb{P}^3_k$ được xác định bởi $x^2, xy, y^2, xz^e - yw^e$. Chỉ ra rằng $P_{X_e}(m) = 2m + 1 + e$. Điều này nói gì về các cận dưới của $p_a$?
:::

::: exercise exr:hpol-lines {level=2}
Với $t \in \mathbb{A}^1_k$, đặt $L = V_+(x, y)$ và $L_t = V_+(x - tz, y - tw)$ trong $\mathbb{P}^3_k$. Tìm giới hạn phẳng của $L \cup L_t$ tại $t = 0$, và kiểm tra câu trả lời của bạn bằng @cor:hpol-limit.
:::

::: exercise exr:hpol-three-limits {level=2}
Giả sử $\operatorname{char} k \neq 2$. Chỉ ra rằng các lược đồ con của $\mathbb{A}^2_k$ với các iđêan $(x^2, xy, y^2)$ và $(x^2 - y, xy, y^2)$ là các giới hạn phẳng của ba điểm khác nhau không thẳng hàng. Chỉ ra rằng hai lược đồ con này không đẳng cấu với nhau.
:::

::: exercise exr:hpol-type-ab {level=2}
Cho $C \subset \mathbb{P}^3_k$ là một ước hữu hiệu kiểu $(a, b)$, $a, b > 0$, trên mặt bậc hai $\mathbb{P}^1 \times \mathbb{P}^1$. Chỉ ra rằng $P_C(m) = (a + b)m + a + b - ab$. Những kiểu nào với $a + b = d$ có $p_a$ lớn nhất?
:::

::: exercise exr:hpol-ample {level=2}
Cho $X$ là một lược đồ xạ ảnh trên $k$, $\mathcal{L}$ là một phân thớ đường dồi dào, và $Z \subseteq X$ là một lược đồ con đóng nguyên có số chiều $d \geq 1$. Chỉ ra rằng $(\mathcal{L}^d \cdot Z) > 0$.
:::

::: exercise exr:hpol-from-point {level=2}
Cho $k$ đóng đại số, $X \subset \mathbb{P}^n_k$ là một đường cong nguyên bậc $d \geq 2$, và $x \in X$ là một điểm đóng mà tại đó $X$ trơn. Chỉ ra rằng phép chiếu từ $x$ thác triển được thành một cấu xạ $\pi : X \to \mathbb{P}^{n-1}_k$. Gọi $X'$ là ảnh của nó. Chỉ ra rằng $d - 1 = \deg\pi \cdot \deg X'$. Ta được gì đối với một đường conic và đối với đường bậc ba xoắn?
:::

::: exercise exr:hpol-table {level=2 compute=true}
Hãy dùng gói `examples/G14/hilbert`, hoặc chương trình của riêng bạn. Với mỗi iđêan, tìm đa thức Hilbert, số $m$ đầu tiên mà kể từ đó đa thức này bằng hàm Hilbert, và số Gotzmann. Trong $\mathbb{P}^3$: $(x, y)$, $(xz, xw, yz, yw)$, $(xz, xw, yw)$, $(x^2, xy, y^2)$, $(x, y^4)$, $(x^2, y^2)$, $(xy)$. Trong $\mathbb{P}^2$: $(xy, xz, yz)$, $(x^2, xy)$, $(x^2, xy, xz)$. Đối với iđêan nào thì số $m$ đầu tiên lớn hơn số Gotzmann trừ $1$, và vì sao điều này có thể xảy ra?
:::

::: exercise exr:hpol-surface {level=3}
Không dùng @thm:hpol-macaulay, chỉ ra rằng không có lược đồ con đóng nào của một không gian xạ ảnh có đa thức $m^2 + 1$. Giả sử $k$ vô hạn, cắt hai lần bằng các siêu phẳng tránh các điểm liên kết, và tìm các ước lượng dưới cho các hàm Hilbert.
:::

::: exercise exr:hpol-nonreduced {level=3}
Cho $A$ là một vành Artin địa phương có độ dài $\ell$ với trường thặng dư $\kappa$, cho $\mathcal{F}$ là một bó mạch lạc trên $\mathbb{P}^n_A$, và gọi $P_0$ là đa thức Hilbert của thu hẹp của nó lên $\mathbb{P}^n_\kappa$. Chỉ ra rằng $A$-môđun $H^0(\mathcal{F}(m))$ có độ dài nhiều nhất là $\ell P_0(m)$ với mọi $m$ đủ lớn. Chỉ ra rằng đẳng thức xảy ra với mọi $m$ đủ lớn khi và chỉ khi $\mathcal{F}$ phẳng trên $A$.
:::

::: exercise exr:hpol-points {level=3}
Cho $k$ vô hạn, và cho $\Gamma \subset \mathbb{P}^n_k$ là một lược đồ con đóng hữu hạn có độ dài $r \geq 3$. Chỉ ra rằng $H_\Gamma$ tăng nghiêm ngặt cho đến khi đạt giá trị $r$. Suy ra rằng $\mathcal{I}_\Gamma$ là $r$-chính quy, và nó là $(r - 1)$-chính quy khi và chỉ khi $\Gamma$ không nằm trên một đường thẳng.
:::

::: exercise exr:hpol-genus-equality {level=3}
Cho $X \subseteq \mathbb{P}^n_k$ như trong @thm:hpol-genus-bound với $d \geq 2$ và $p_a(X) = \frac{(d-1)(d-2)}{2}$. Chỉ ra rằng $X$ nằm trong một mặt phẳng.
:::

::: exercise exr:hpol-castelnuovo {level=4}
Cho $X \subset \mathbb{P}^3_k$ là một đường cong nguyên bậc $d \geq 3$ trên một trường đóng đại số. Giả sử với một mặt phẳng $H$ nào đó, lược đồ $X \cap H$ gồm $d$ điểm rút gọn, trong đó không có ba điểm nào thẳng hàng. Chứng minh cận Castelnuovo
$$ p_a(X) \leq \begin{cases} (e - 1)^2 & d = 2e , \\ e(e - 1) & d = 2e + 1 . \end{cases} $$
Chỉ ra rằng các đường cong kiểu $(e, e)$ và $(e, e + 1)$ trên một mặt bậc hai đạt cận này.
:::

::: exercise exr:hpol-lean {level=2 lean=true}
Một đa thức có bậc nhiều nhất là $2$ với các giá trị nguyên tại $0, 1, 2, \dots$ là một tổ hợp nguyên của $1$, $x$ và $\binom{x}{2}$. Chứng minh trường hợp này của @lem:hpol-numerical trong Lean.

```lean
import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

theorem exists_int_coefficients (a b c : ℚ)
    (h : ∀ n : ℕ, ∃ z : ℤ, a * (n : ℚ) ^ 2 + b * n + c = z) :
    ∃ u v w : ℤ, ∀ x : ℚ, a * x ^ 2 + b * x + c = u + v * x + w * (x * (x - 1) / 2) := by
  sorry
```
:::

## Cùng trao đổi

1. Đa thức Hilbert không đổi trong một họ phẳng, còn hàm Hilbert thì không. Bạn sẽ dùng cái nào trong hai cái để so sánh hai lược đồ, và cái nào để mô tả một iđêan?
2. Một số chứng minh của chương này cắt bằng một siêu phẳng. Trong mỗi chứng minh đó, siêu phẳng phải tránh những gì, và vì sao một trường nhỏ không gây hại gì?
3. Bạn sẽ giải thích một điểm nhúng của một giới hạn phẳng như thế nào cho một người chỉ biết đến các hình vẽ?

Dự án: liệt kê mọi iđêan đơn thức bão hòa theo ba biến mà lược đồ con tương ứng có đa thức hằng $4$. Những iđêan nào trong số đó là iđêan khởi đầu của bốn điểm ở vị trí tổng quát? Mở rộng gói Go để nó tìm ra danh sách này.
