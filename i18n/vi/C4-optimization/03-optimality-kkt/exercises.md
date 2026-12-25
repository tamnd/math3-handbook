---
title: "Bài tập"
source: content/C4-optimization/03-optimality-kkt/exercises.md
source_hash: "117166aa"
translator: agent
reviewed_by: ""
---

::: exercise exr:kkt-disc-linear {level=1}
Tìm mọi điểm KKT của bài toán "cực tiểu hóa $x + y$ với ràng buộc $x^2 + y^2 \le 1$". Điểm nào là điểm cực tiểu? Tại sao $(1, 1)/\sqrt2$ không là một điểm KKT?
:::

::: exercise exr:kkt-half-disc-active {level=1}
Cho $S$ là nửa hình tròn $x^2 + y^2 \le 1$, $y \ge 0$. Tìm các ràng buộc tích cực tại $(1, 0)$, $(0, 1)$ và $(0, 0)$, và kiểm tra LICQ tại mỗi điểm.
:::

::: exercise exr:kkt-saddle-line {level=1}
$(0, 0)$ có là một điểm cực tiểu của $x^2 - y^2$ với ràng buộc $y = 0$ không? So sánh ma trận Hesse của $f$ với phép thử của @thm:kkt-second-order.
:::

::: exercise exr:kkt-triangle {level=2}
Tìm điểm của tam giác $x \ge 0$, $y \ge 0$, $x + y \le 1$ gần $(2, 1)$ nhất bằng các điều kiện KKT. Ràng buộc nào tích cực với nhân tử bằng không?
:::

::: exercise exr:kkt-water-three {level=2}
Với các đáy $1, 2, 4$ và tổng công suất $3$, kiểm tra rằng $\nu = 3$ và $p = (2, 1, 0)$ thỏa mãn các điều kiện KKT, cùng với mọi nhân tử. Tổng công suất phải lớn đến mức nào thì kênh thứ ba mới nhận được công suất?
:::

::: exercise exr:kkt-price {level=2}
Trong bài toán mở đầu, thay nhát cắt bằng $y \le 1 + \varepsilon$. Tìm chính xác góc mới và giá trị nhỏ nhất mới, và kiểm tra rằng đạo hàm của nó tại $\varepsilon = 0$ là $-\frac32 = -\lambda_2$.
:::

::: exercise exr:kkt-no-multiplier {level=2}
Cực tiểu hóa $x + y$ với ràng buộc $(x - 1)^2 + y^2 \le 1$ và $(x + 1)^2 + y^2 \le 1$. Chứng minh rằng quy hoạch lồi này có điểm cực tiểu $(0, 0)$, rằng điều kiện Slater không thỏa, và rằng không có nhân tử nào tồn tại.
:::

::: exercise exr:kkt-mfcq-not-licq {level=2}
Lấy các ràng buộc $-x \le 0$, $-y \le 0$ và $-x - y \le 0$ và điểm $(0, 0)$. Chứng minh rằng LICQ không thỏa và MFCQ đúng. Với $f(x, y) = x + 2y$, tìm mọi nhân tử tại $(0, 0)$.
:::

::: exercise exr:kkt-entropy {level=2}
Cho $a_1, \dots, a_n$ là các số không bằng nhau hết, và cho $\min a_i < m < \max a_i$. Cực tiểu hóa $\sum_i p_i \log p_i$ với ràng buộc $\sum_i p_i = 1$ và $\sum_i a_i p_i = m$, trên tập mở $p > 0$. Chứng minh rằng điểm cực tiểu là phân phối Gibbs $p_i = e^{-\beta a_i} / Z(\beta)$ với $Z(\beta) = \sum_k e^{-\beta a_k}$, với đúng một $\beta$.
:::

::: exercise exr:kkt-portfolio-compute {level=2 compute=true}
Với ba tài sản của @sec:kkt-worked với $w \ge 0$ và $r = 0.13$, viết hệ KKT cho mỗi phỏng đoán trong 8 phỏng đoán về tập tích cực của các ràng buộc dấu. Giải mỗi hệ, và giữ lại hệ có nghiệm chấp nhận được với các nhân tử không âm. So sánh với `Portfolio`.
:::

::: exercise exr:kkt-frontier-compute {level=2 compute=true}
Dùng `Portfolio` để vẽ cả hai biên của @fig:kkt-markowitz với 50 lợi suất trong $[0.06, 0.14]$. Tìm chỗ hai biên tách nhau, và so sánh với $0.0661$ và $0.1223$.
:::

::: exercise exr:kkt-lean-fermat {level=2 lean=true}
Mathlib viết `IsLocalMin f a` cho một cực tiểu địa phương của `f` tại `a`, và `deriv f a` cho đạo hàm, đạo hàm này bằng $0$ khi `f` không khả vi tại `a`. Hãy chứng minh quy tắc Fermat cho một biến bằng `IsLocalMin.deriv_eq_zero`.

```lean
import Mathlib

theorem deriv_zero_of_isLocalMin (f : ℝ → ℝ) (a : ℝ) (h : IsLocalMin f a) :
    deriv f a = 0 := by
  sorry
```
:::

::: lean exr:kkt-lean-fermat
:::

::: exercise exr:kkt-variational-proof {level=3}
Chứng minh phần 1 của @thm:kkt-variational. Lấy $d \in T_S(x^*)$ với $x_k = x^* + t_k d_k \in S$, và khai triển $f(x_k) - f(x^*) \ge 0$ đến bậc một.
:::

::: exercise exr:kkt-licq-proof {level=3}
Chứng minh khẳng định thứ hai của @prop:kkt-tangent-linearized. Cho $d \in \mathcal{F}(x)$. Chọn $u$ với $\langle \nabla g_i(x), u \rangle = -1$ với $i \in \mathcal{A}(x)$ và $\langle \nabla h_j(x), u \rangle = 0$. Dùng @lem:lag-tangent-curves cho các phương trình $h_j = 0$ với vận tốc $d + \varepsilon u$ với $\varepsilon > 0$. Sau đó cho $\varepsilon \to 0$, vì $T_S(x)$ đóng.
:::

::: exercise exr:kkt-second-order-proof {level=3}
Chứng minh phần 1 của @thm:kkt-second-order. Với $d \in \mathcal{C}(x^*, \lambda^*)$, dùng @lem:lag-tangent-curves dựng một đường cong $\gamma$ với $\gamma(0) = x^*$ và $\gamma'(0) = d$, trên đó mọi $h_j$ và các $g_i$ tích cực với $\langle \nabla g_i(x^*), d \rangle = 0$ luôn bằng không. Chứng minh rằng $\gamma(t) \in S$ với $t \ge 0$ nhỏ và $f(\gamma(t)) = \mathcal{L}(\gamma(t), \lambda^*, \nu^*)$. Sau đó khai triển $\mathcal{L}$ đến bậc hai tại $x^*$.
:::

::: exercise exr:kkt-slater-equality {level=3}
Mở rộng @thm:kkt-convex-slater cho các ràng buộc $g_i(x) \le 0$ và $Ax = b$, trong đó $p^*$ hữu hạn, các hàng của $A$ độc lập tuyến tính, và có một $x$ thỏa $Ax = b$ sao cho mọi $g_i(x) < 0$. Tách tập các bộ ba $(u, v, t)$ với $g(x) \le u$, $Ax - b = v$ và $f(x) \le t$ với một $x$ nào đó khỏi các điểm $(0, 0, t)$ với $t < p^*$.
:::

::: exercise exr:kkt-karush {level=4 source=karush1939}
W. Karush, trong luận văn năm 1939 của ông, giả thiết rằng mỗi $d \in \mathcal{F}(x^*)$ là vận tốc tại $t = 0$ của một đường cong nằm trong $S$ với $t \ge 0$ nhỏ.

1. Chứng minh rằng giả thiết của ông cho $\mathcal{F}(x^*) = T_S(x^*)$, nên chứng minh của @thm:kkt-licq vẫn đúng.
2. Chứng minh rằng tập có điểm lùi $0 \le y \le x^3$ vi phạm giả thiết của ông tại gốc tọa độ.
:::

::: exercise exr:kkt-kuhn-tucker {level=4 source=kuhn1951}
H. Kuhn và A. Tucker xét bài toán "cực đại hóa $g(x)$ với ràng buộc $F_k(x) \ge 0$ với mọi $k$ và $x \ge 0$", với $\varphi(x, u) = g(x) + \sum_k u_k F_k(x)$. Hãy suy ra các điều kiện của họ từ @eq:kkt-conditions bằng cách khử các nhân tử của $x \ge 0$:
$$ \nabla_x \varphi \le 0 , \quad \langle x, \nabla_x \varphi \rangle = 0 , \quad x \ge 0 , \qquad \nabla_u \varphi \ge 0 , \quad \langle u, \nabla_u \varphi \rangle = 0 , \quad u \ge 0 . $$
:::
