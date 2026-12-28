---
title: "Bài tập"
source: content/N15-several-complex-variables/06-levi-problem/exercises.md
source_hash: "39864c98"
translator: agent
reviewed_by: ""
---

::: exercise exr:lvpb-five {level=1}
Trong các tập con sau của $\mathbb{C}^2$, tập nào là miền chỉnh hình? Ở đây $B$ là hình cầu đơn vị.

1. $B \setminus \{ z = 0 \}$
2. $B \setminus \{ (0, 0) \}$
3. $\{ \lvert w \rvert < \lvert e^z \rvert \}$
4. $\{ 1 < \lvert z \rvert^2 + \lvert w \rvert^2 < 4 \}$
5. $\{ \lvert z \rvert < 1 \text{ hoặc } \lvert w \rvert < 1 \}$
:::

::: exercise exr:lvpb-ball-point {level=1}
Cho $K$ là hình cầu đơn vị đóng trong $\mathbb{C}^n$ và $\lvert a \rvert > 1$. Với mỗi $\varepsilon > 0$, tìm một đa thức $F$ với $F(a) = 1$ và $\lvert F \rvert \le \varepsilon$ trên $K$. Đa thức $F$ của bạn có bậc bao nhiêu khi $\lvert a \rvert = 2$ và $\varepsilon = 0.001$?
:::

::: exercise exr:lvpb-integer-poles {level=1}
Viết yêu cầu “tìm một hàm trên $\mathbb{C}$ có phần chính $\frac{1}{z - n}$ tại mỗi $n \in \mathbb{Z}$” thành một bài toán Cousin thứ nhất, với một phủ mở. Đưa ra một nghiệm, rồi đưa ra mọi nghiệm.
:::

::: exercise exr:lvpb-plane-pairs {level=1}
Cặp nào sau đây là cặp miền Runge trong $\mathbb{C}$?

1. $\{ \lvert z \rvert < 1 \}$ và $\{ \lvert z \rvert < 2 \}$
2. $\{ 1 < \lvert z \rvert < 2 \}$ và $\mathbb{C} \setminus \{ 0 \}$
3. $\{ 1 < \lvert z \rvert < 2 \}$ và $\{ \lvert z \rvert < 2 \}$
:::

::: exercise exr:lvpb-convex-hull {level=2}
Cho $\Omega \subseteq \mathbb{C}^n$ là tập lồi và mở, và cho $K \subset \Omega$ là tập compact khác rỗng. Chỉ ra rằng $\hat K_\Omega$ là bao đa thức $\hat K$. Vậy $\hat K_\Omega$ không phụ thuộc vào $\Omega$.
:::

::: exercise exr:lvpb-two-functions {level=2}
Cho $\Omega$ là miền giả lồi, và cho $f_1, f_2 \in \mathcal{O}(\Omega)$ không có không điểm chung. Tìm $a_1, a_2 \in \mathcal{O}(\Omega)$ với $a_1 f_1 + a_2 f_2 = 1$. Gợi ý: đặt $\phi_j = \bar f_j / (\lvert f_1 \rvert^2 + \lvert f_2 \rvert^2)$ và tìm $a_1 = \phi_1 - u f_2$ và $a_2 = \phi_2 + u f_1$.
:::

::: exercise exr:lvpb-two-sets {level=2}
Cho $\Omega$ là miền giả lồi. Gọi $Z$ là tập các không điểm chung của $f_1, \ldots, f_k \in \mathcal{O}(\Omega)$ và $Z'$ là tập các không điểm chung của $g_1, \ldots, g_l \in \mathcal{O}(\Omega)$, với $Z \cap Z' = \emptyset$. Tìm $F \in \mathcal{O}(\Omega)$ với $F = 0$ trên $Z$ và $F = 1$ trên $Z'$. Bạn có thể dùng @exr:lvpb-more-functions.
:::

::: exercise exr:lvpb-two-balls {level=2}
Cho $K_1, K_2 \subset \mathbb{C}^n$ là hai tập lồi compact rời nhau, chẳng hạn hai hình cầu đóng. Chỉ ra rằng $K_1 \cup K_2$ lồi đa thức. Gợi ý: tìm một hàm tuyến tính phức $\ell$ sao cho $\ell(K_1)$ và $\ell(K_2)$ rời nhau, và dùng @cor:lvpb-runge-plane trong mặt phẳng của $\ell$.
:::

::: exercise exr:lvpb-cousin-ball {level=2}
Cho $\Omega \subseteq \mathbb{C}^n$ là miền giả lồi và đồng phôi với $\mathbb{R}^{2n}$, chẳng hạn một hình cầu. Chỉ ra rằng mỗi bài toán Cousin thứ hai trên $\Omega$ đều có nghiệm.

1. Làm việc trên $\mathbb{R}^{2n}$ với một phủ mở $(U_i)$ và các hàm liên tục $g_{ij}$ không có không điểm, và giả sử $g_{ij} \, g_{jk} = g_{ik}$ trên $U_i \cap U_j \cap U_k$. Chỉ ra rằng @eq:lvpb-two có nghiệm liên tục trên một hình hộp đóng là tập con của một $U_k$.
2. Cho một hình hộp được cắt thành hai hình hộp bởi một siêu phẳng, và giả sử có nghiệm trên cả hai phần. Thay đổi một trong hai nghiệm để chúng trùng nhau trên mặt chung. Từ đó suy ra rằng có một nghiệm trên mỗi hình lập phương $[-m, m]^{2n}$.
3. Đi từ các hình lập phương đến $\mathbb{R}^{2n}$.
:::

::: exercise exr:lvpb-logarithm {level=2}
Cho $\Omega \subseteq \mathbb{C}^n$ là tập mở liên thông, và giả sử mỗi đường cong kín trong $\Omega$ đồng luân với một đường cong hằng, với các đầu mút cố định. Cho $f \in \mathcal{O}(\Omega)$ không có không điểm. Chỉ ra rằng $f = e^h$ với $h \in \mathcal{O}(\Omega)$. Bạn có cần giả thiết $\Omega$ giả lồi không?
:::

::: exercise exr:lvpb-arc {level=2 compute=true}
Viết một chương trình tính các số $E_m(\alpha)$ của @ex:lvpb-arc.

1. Chỉ ra rằng $E_m(\alpha)$ là giá trị nhỏ nhất của $\max_{K_\alpha} \lvert 1 - z P(z) \rvert$ trên mọi $P$ có bậc không quá $m$. Cho $w \ge 0$ là một trọng trên $K_\alpha$ có tích phân bằng 1. Chỉ ra rằng $E_m(\alpha)^2$ ít nhất bằng giá trị nhỏ nhất của $\int_{K_\alpha} \lvert 1 - z P(z) \rvert^2 w$.
2. Bắt đầu với $w$ là hằng số trên một lưới. Trong mỗi bước, giải bài toán bình phương tối thiểu, nhân $w$ với độ lớn của sai số rồi chia cho tổng. So sánh sai số lớn nhất với cận dưới của phần 1.
:::

::: exercise exr:lvpb-more-functions {level=3}
Cho $\Omega \subseteq \mathbb{C}^n$ là miền giả lồi, và cho $f_1, \ldots, f_m \in \mathcal{O}(\Omega)$ không có không điểm chung. Chỉ ra rằng mỗi $f \in \mathcal{O}(\Omega)$ có dạng $\sum_j h_j f_j$ với $h_j \in \mathcal{O}(\Omega)$.

Gọi $L_{p,q}$ là tập mọi tổng $g = \sum_J e_J \, g_J$ lấy trên các tập $J \subseteq \{ 1, \ldots, m \}$ có $p$ phần tử. Ở đây $e_1, \ldots, e_m$ là cơ sở chính tắc của $\mathbb{C}^m$, $e_J \in \Lambda^p \mathbb{C}^m$ là tích của các $e_j$ với $j \in J$, và các $g_J$ là các dạng kiểu $(0, q)$ có hệ số trong $L^2_{\mathrm{loc}}(\Omega)$. Ánh xạ $\iota \colon L_{p+1,q} \to L_{p,q}$ tuyến tính đối với các dạng và có $\iota(e_{j_0} \wedge \cdots \wedge e_{j_p}) = \sum_s (-1)^s f_{j_s} \, e_{j_0} \wedge \cdots \wedge e_{j_{s-1}} \wedge e_{j_{s+1}} \wedge \cdots \wedge e_{j_p}$. Toán tử $\bar\partial$ tác động lên các $g_J$.

1. Đặt $\phi = \sum_j \phi_j e_j$ với $\phi_j = \bar f_j / \sum_k \lvert f_k \rvert^2$. Chỉ ra rằng $\iota(\phi \wedge g) = g$ nếu $\iota g = 0$.
2. Chỉ ra bằng quy nạp lùi từ $q = n + 1$ xuống $q = 0$: nếu $g \in L_{p,q}$, $\bar\partial g = 0$ và $\iota g = 0$ thì có $h \in L_{p+1,q}$ với $\bar\partial h = 0$ và $\iota h = g$.
3. Lấy $p = q = 0$.
:::

::: exercise exr:lvpb-peak {level=3}
Cho $\Omega \subset \mathbb{C}^n$ là một miền giả lồi mạnh và $p \in \partial\Omega$. Chỉ ra rằng có một hàm $F$, chỉnh hình trên một lân cận của $\overline\Omega$, với $F(p) = 1$ và $\lvert F \rvert < 1$ trên $\overline\Omega \setminus \{ p \}$.

1. Tìm một lân cận $U$ của $p$ và $h \in \mathcal{O}(U)$ với $h(p) = 0$ và $\operatorname{Re} h < 0$ trên $\overline\Omega \cap U \setminus \{ p \}$.
2. Chỉ ra rằng mỗi lân cận của $\overline\Omega$ chứa một lân cận giả lồi của $\overline\Omega$.
3. Hiệu chỉnh $\chi / h$ thành một hàm $G$ chỉnh hình ở gần $\overline\Omega \setminus \{ p \}$, với $\operatorname{Re} G \le M$. Sau đó dùng $\exp \frac{1}{G - M - 1}$.
:::

::: exercise exr:lvpb-converse-n {level=3}
Cho $\Omega \subseteq \mathbb{C}^n$ là tập mở, $n \ge 2$. Với $1 \le q \le n - 1$, giả sử mỗi dạng trơn $f$ kiểu $(0, q)$ trên $\Omega$ có $\bar\partial f = 0$ đều là $\bar\partial u$ với một $u$ trơn. Chỉ ra rằng $\Omega$ là một miền chỉnh hình.

1. Cho $n \ge 3$ và gọi $\omega$ là lát cắt của $\Omega$. Thác triển một dạng đóng kiểu $(0, q)$, $0 \le q \le n - 2$, từ $\omega$ thành một dạng đóng trên $\Omega$, như trong @thm:lvpb-hyperplane. Từ đó suy ra rằng $\omega \subseteq \mathbb{C}^{n-1}$ thỏa mãn giả thiết với $n - 1$ thay cho $n$.
2. Chỉ ra rằng với mỗi đường thẳng phức $L$, mỗi hàm chỉnh hình trên $\Omega \cap L$ thác triển được lên $\Omega$.
3. Kết thúc như đối với @prop:lvpb-converse.
:::

::: exercise exr:lvpb-cousin-domain {level=3}
Cho $\Omega \subseteq \mathbb{C}^2$ là một tập mở mà trên đó mỗi bài toán Cousin thứ nhất đều có nghiệm. Chỉ ra rằng $\Omega$ là một miền chỉnh hình. Gợi ý: với $f$ trên lát cắt $w = 0$, hãy xét các dữ kiện $f(z)/w$ và 0.
:::

::: exercise exr:lvpb-division {level=3}
Cho $\Omega \subseteq \mathbb{C}^n$ là miền giả lồi, cho $g_1, g_2 \in \mathcal{O}(\Omega)$ không có không điểm chung, và đặt $\lvert g \rvert^2 = \lvert g_1 \rvert^2 + \lvert g_2 \rvert^2$. Cho $\alpha > 1$, và cho $\psi \in C^\infty(\Omega)$ là hàm đa điều hòa dưới. Chỉ ra rằng với mỗi $f \in \mathcal{O}(\Omega)$ mà vế phải hữu hạn, có $h_1, h_2 \in \mathcal{O}(\Omega)$ với $f = h_1 g_1 + h_2 g_2$ và cận @eq:lvpb-skoda, trong đó $q = 1$.

1. Đặt $\eta = g_2 \, \partial g_1 - g_1 \, \partial g_2$. Chỉ ra rằng dạng Levi của $\log \lvert g \rvert^2$ là $\lvert \eta(w) \rvert^2 / \lvert g \rvert^4$, và $\theta = \bar\eta / \lvert g \rvert^4$ là dạng của @exr:lvpb-two-functions.
2. Giải $\bar\partial u = f \theta$ bằng @cor:dbar-degenerate và trọng $\psi + (\alpha - 1) \log \lvert g \rvert^2$.
3. Chỉ ra rằng $h = f \bar g / \lvert g \rvert^2 + u \, (-g_2, g_1)$ thỏa mãn $\lvert h \rvert^2 = \lvert f \rvert^2 \lvert g \rvert^{-2} + \lvert u \rvert^2 \lvert g \rvert^2$, và cộng các tích phân.
:::

::: exercise exr:lvpb-three {level=4}
Cho $\Omega = \mathbb{C}^3 \setminus \{ (0, 0, 0) \}$ và $U_j = \{ z \in \mathbb{C}^3 : z_j \ne 0 \}$ với $j = 1, 2, 3$. Chỉ ra rằng $\Omega$ không là miền chỉnh hình, mặc dù mỗi bài toán Cousin thứ nhất trên $\Omega$ đều có nghiệm và $\Omega$ thỏa mãn điều kiện (D).

1. Với $i \ne j$, cho $g_{ij} \in \mathcal{O}(U_i \cap U_j)$ với $g_{ij} = - g_{ji}$ và $g_{12} + g_{23} + g_{31} = 0$ trên $U_1 \cap U_2 \cap U_3$. Những số mũ $\nu \in \mathbb{Z}^3$ nào có thể xuất hiện trong chuỗi Laurent của $g_{12}$? Chỉ ra rằng có nhiều nhất một $\nu_j$ âm.
2. Tìm $a_j \in \mathcal{O}(U_j)$ với $a_i - a_j = g_{ij}$. Chỉ ra rằng các chuỗi của bạn hội tụ.
3. Giải một bài toán Cousin thứ nhất cho trước trên mỗi $U_j$ và dùng phần 2. Làm tương tự cho $\bar\partial u = f$.
:::

::: exercise exr:lvpb-lean {level=2 lean=true}
Chứng minh trong Lean rằng không thể xấp xỉ bằng đa thức một hàm có cực điểm trong một lỗ. Tập $U$ là một lỗ của $K$: tập này mở và bị chặn, và có biên là tập con của $K$. Định lý `Complex.norm_le_of_forall_mem_frontier_norm_le` là nguyên lý cực đại. Áp dụng định lý này cho $1 - (z - a) P(z)$.

```lean
import Mathlib.Analysis.Complex.AbsMax
import Mathlib.Analysis.Calculus.Deriv.Polynomial

open Polynomial

theorem pole_in_hole {K U : Set ℂ} (hK : IsCompact K) (hU : IsOpen U)
    (hb : Bornology.IsBounded U) (hUK : frontier U ⊆ K) {a : ℂ} (ha : a ∈ U) :
    ∃ ε > 0, ∀ P : ℂ[X], ∃ z ∈ K, ε ≤ ‖(z - a)⁻¹ - P.eval z‖ := by
  sorry
```
:::

## Cùng trao đổi

- Trong những chứng minh nào của chương này trọng được tự do chọn, và trong những chứng minh nào trọng là công cụ chính? Trong mỗi trường hợp, trọng làm gì?
- Một người bạn nói: “Bài toán Cousin thứ hai là bài toán thứ nhất đối với các lôgarit, nên bài toán này có nghiệm trên mỗi miền giả lồi.” Sai lầm ở đâu?
- Nghiệm $u$ của $\bar\partial u = f$ không duy nhất. Ở đâu điều đó giúp ta, và ở đâu điều đó gây khó khăn?
