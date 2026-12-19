---
title: "Lời giải"
source: content/C4-optimization/03-optimality-kkt/solutions.md
source_hash: "eb820d68"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:kkt-problems
Cực tiểu hóa $-xy$ với điều kiện $x + y - 4 \le 0$, $-x \le 0$ và $-y \le 0$. Tập chấp nhận được là một tam giác đóng, nên một điểm cực tiểu tồn tại theo @prop:kkt-existence; đó là $(2, 2)$. Hàm mục tiêu $-xy$ có ma trận Hesse với các hàng $(0, -1)$ và $(-1, 0)$, là ma trận không xác định, nên bài toán không phải là một quy hoạch lồi. Bài toán thứ hai cực tiểu hóa $-\log x - \log y$, là hàm lồi trên góc phần tư mở, với một ràng buộc afin. Vậy nó là một quy hoạch lồi trên tập đó, với cùng điểm cực tiểu.
:::

::: answer chk:kkt-unconstrained
Gradient $(3x^2 - 3, \ 2y)$ bằng không tại $(1, 0)$ và $(-1, 0)$. Ma trận Hesse là ma trận đường chéo với các phần tử $6x$ và $2$. Tại $(1, 0)$ các trị riêng $6$ và $2$ đều dương, nên đây là một điểm cực tiểu địa phương chặt. Tại $(-1, 0)$ chúng là $-6$ và $2$, nên đây là một điểm yên ngựa. Điểm cực tiểu địa phương không phải là toàn cục, vì $f(x, 0) \to -\infty$ khi $x \to -\infty$.
:::

::: answer chk:kkt-convex-set
Cắt $(2, -1, 0)$ vào hộp cho $(1, 0, 0)$. Tại đó $\nabla f = (-2, 2, 0)$. Tọa độ thứ nhất ở cận trên của nó với $-\partial_1 f = 2 \ge 0$, tọa độ thứ hai ở cận dưới của nó với $-\partial_2 f = -2 \le 0$, và tọa độ thứ ba ở cận dưới của nó với $-\partial_3 f = 0 \le 0$. Vậy $-\nabla f \in N_C(x)$, và $(1, 0, 0)$ là điểm cực tiểu.
:::

::: answer chk:kkt-theorem
Ràng buộc là $g = 2 - x - y \le 0$. Điều kiện dừng là $(2x, 2y) + \lambda (-1, -1) = 0$. Với $\lambda = 0$ điểm đó là $(0, 0)$, không chấp nhận được. Với ràng buộc tích cực, $x = y = \lambda / 2$ và $x + y = 2$, nên $x = y = 1$ và $\lambda = 2 \ge 0$. Điểm cực tiểu là $(1, 1)$.
:::

::: answer chk:kkt-second-order
Điều kiện dừng tại $(0, 0)$ là $(0, 2) + \nu (0, -c) = 0$, nên $\nu^* = 2/c$. Ma trận Hesse của hàm Lagrange là ma trận đường chéo với các phần tử $-2 + 2\nu^* = -2 + 4/c$ và $2$. Không gian tiếp tuyến của ràng buộc được sinh bởi $(1, 0)$, nên ma trận Hesse rút gọn là $-2 + 4/c$. Nó dương khi $c < 2$, và khi đó gốc tọa độ là một điểm cực tiểu địa phương chặt. Trên ràng buộc $y = x^2/c$, nên $f = x^4/c^2 + (2/c - 1) x^2$. Với $c = 2$ hàm này là $x^4/4$, nên gốc tọa độ vẫn là một điểm cực tiểu chặt, dù phép thử không cho kết luận. Với $c > 2$ nó không phải là một điểm cực tiểu.
:::

::: answer chk:kkt-convex
Mọi $x$ với $2 < x < 4$, chẳng hạn $x = 3$, là một điểm Slater. Tại $x^* = 2$, điều kiện dừng là $2 \cdot 2 + \lambda (2 \cdot 2 - 6) = 0$, nên $\lambda^* = 2$. Khi đó $x^2 + 1 + 2 (x - 2)(x - 4) = 3x^2 - 12x + 17 = 3 (x - 2)^2 + 5$, với giá trị nhỏ nhất $5$ tại $x = 2$.
:::

::: answer chk:kkt-worked
Theo tính đối xứng $(x, y) \mapsto (y, x)$ của tam giác, điểm gần $(-1, 3)$ nhất là $(0, 1)$, với nhân tử $3$ cho $x \ge 0$, $0$ cho $y \ge 0$ và $2$ cho $x + y \le 1$. Với tổng công suất $6$ cả ba kênh đều được dùng: $3\nu - 7 = 6$ cho $\nu = \frac{13}{3} > 4$, và các công suất là $(\frac{10}{3}, \frac73, \frac13)$.
:::

## Bài tập

::: solution exr:kkt-disc-linear
Điều kiện dừng là $(1, 1) + 2 \lambda (x, y) = 0$, nên $\lambda \ne 0$, ràng buộc tích cực và $x = y = -1/(2\lambda)$. Khi đó $x^2 + y^2 = 1$ cho $x = y = -1/\sqrt2$ và $\lambda = 1/\sqrt2$. Điểm $(1, 1)/\sqrt2$ sẽ cần $\lambda = -1/\sqrt2 < 0$. Hình tròn là compact, nên một điểm cực tiểu tồn tại. LICQ đúng tại mọi điểm, nên điểm cực tiểu là một điểm KKT, và đó là $-(1, 1)/\sqrt2$.
:::

::: solution exr:kkt-half-disc-active
Viết $g_1 = x^2 + y^2 - 1$ và $g_2 = -y$. Tại $(1, 0)$ cả hai đều tích cực, với các gradient $(2, 0)$ và $(0, -1)$. Tại $(0, 1)$ chỉ $g_1$ tích cực, với gradient $(0, 2)$. Tại $(0, 0)$ chỉ $g_2$ tích cực, với gradient $(0, -1)$. Trong mỗi trường hợp các gradient tích cực độc lập tuyến tính, nên LICQ đúng.
:::

::: solution exr:kkt-saddle-line
Có. Trên đường thẳng $y = 0$, $f = x^2 \ge 0$, nên $(0, 0)$ thậm chí là một điểm cực tiểu toàn cục chặt. Ma trận Hesse của $f$ là ma trận đường chéo với các phần tử $2$ và $-2$, là ma trận không xác định. Nhưng $\nabla f(0, 0) = 0$ cho $\nu^* = 0$, nên $H$ là ma trận Hesse của $f$, và nón tới hạn là đường thẳng $d_2 = 0$. Trên đó $d^{\mathsf T} H d = 2 d_1^2 > 0$ với $d \ne 0$, và phần 2 của @thm:kkt-second-order áp dụng được.
:::

::: solution exr:kkt-triangle
Cực tiểu hóa $\frac12 (x - 2)^2 + \frac12 (y - 1)^2$ với $g_1 = -x$, $g_2 = -y$ và $g_3 = x + y - 1$. Thử $(1, 0)$: $g_1$ không tích cực, nên $\lambda_1 = 0$, và điều kiện dừng là $(-1, -1) + \lambda_2 (0, -1) + \lambda_3 (1, 1) = 0$. Vậy $\lambda_3 = 1$ và $\lambda_2 = 0$. Bài toán là lồi, nên $(1, 0)$ là điểm cực tiểu. Ràng buộc $y \ge 0$ tích cực với nhân tử bằng không: điểm đó là hình chiếu lên đường thẳng $x + y = 1$, và hình chiếu này tình cờ rơi vào góc.
:::

::: solution exr:kkt-water-three
Điều kiện dừng là $-1/(\alpha_i + p_i) - \lambda_i + \eta = 0$ với $\eta = 1/\nu = \frac13$. Với $i = 1, 2$, $\alpha_i + p_i = 3$ và $\lambda_i = 0$. Với $i = 3$, $p_3 = 0$ và $\lambda_3 = \frac13 - \frac14 = \frac1{12} \ge 0$. Tổng các công suất là $3$, và $\lambda_3 p_3 = 0$. Kênh thứ ba nhận công suất khi $\nu > 4$, tức là khi tổng công suất lớn hơn $(4 - 1) + (4 - 2) = 5$.
:::

::: solution exr:kkt-price
Góc là $(x_\varepsilon, 1 + \varepsilon)$ với $x_\varepsilon = \sqrt{5 - (1 + \varepsilon)^2}$. Tại đó $(1, 2) = \lambda_1 (2x_\varepsilon, 2 + 2\varepsilon) + \lambda_2 (0, 1)$ cho $\lambda_1 = 1/(2 x_\varepsilon)$ và $\lambda_2 = 2 - (1 + \varepsilon)/x_\varepsilon$, cả hai đều dương khi $\varepsilon$ nhỏ. Vậy góc là điểm cực tiểu, với giá trị $f(\varepsilon) = -x_\varepsilon - 2 (1 + \varepsilon)$. Đạo hàm của nó là $(1 + \varepsilon)/x_\varepsilon - 2$, bằng $\frac12 - 2 = -\frac32$ tại $\varepsilon = 0$.
:::

::: solution exr:kkt-no-multiplier
Hai hình tròn bán kính $1$ chỉ chạm nhau tại gốc tọa độ, nên tập chấp nhận được là $\{ (0, 0) \}$ và gốc tọa độ là điểm cực tiểu. Không có điểm nào có cả hai $g_i < 0$, nên điều kiện Slater không đúng. Tại gốc tọa độ, $\nabla g_1 = (-2, 0)$ và $\nabla g_2 = (2, 0)$, và điều kiện dừng $(1, 1) + \lambda_1 (-2, 0) + \lambda_2 (2, 0) = 0$ không đúng ở tọa độ thứ hai.
:::

::: solution exr:kkt-mfcq-not-licq
Ba gradient $(-1, 0)$, $(0, -1)$ và $(-1, -1)$ nằm trong $\mathbb{R}^2$, nên chúng phụ thuộc tuyến tính, và LICQ không đúng. Hướng $d = (1, 1)$ cho các tích vô hướng $-1$, $-1$ và $-2$, nên MFCQ đúng. Trên góc phần tư $f = x + 2y \ge 0 = f(0, 0)$, nên gốc tọa độ là một điểm cực tiểu. Điều kiện dừng là $(1, 2) = \lambda_1 (1, 0) + \lambda_2 (0, 1) + \lambda_3 (1, 1)$. Các nghiệm của nó với $\lambda \ge 0$ là $\lambda = (1 - t, 2 - t, t)$ với $0 \le t \le 1$, một đoạn thẳng các nhân tử.
:::

::: solution exr:kkt-entropy
Với các nhân tử $\eta$ và $\beta$ của hai phương trình, điều kiện dừng là $\log p_i + 1 + \eta + \beta a_i = 0$, nên $p_i = e^{-1 - \eta} e^{-\beta a_i}$, và $\sum_i p_i = 1$ cho $p_i = e^{-\beta a_i} / Z(\beta)$. Trung bình $m(\beta) = \sum_i a_i p_i$ có đạo hàm $-\sum_i (a_i - m(\beta))^2 p_i < 0$, vì các $a_i$ không bằng nhau hết. Nó dần tới $\max a_i$ khi $\beta \to -\infty$ và tới $\min a_i$ khi $\beta \to +\infty$, nên $m(\beta) = m$ với đúng một $\beta$. Hàm mục tiêu lồi ngặt trên $p > 0$ và các ràng buộc là afin, nên điểm KKT này là điểm cực tiểu duy nhất.
:::

::: solution exr:kkt-portfolio-compute
Viết $-w_i \le 0$ với nhân tử $\lambda_i$. Khi không có ràng buộc dấu nào tích cực, công thức của @prop:kkt-markowitz cho $w \approx (-0.116, 0.483, 0.634)$, không chấp nhận được. Với $w_1 = 0$ tích cực, $w = (0, 0.25, 0.75)$ và $\lambda_1 \approx 0.108 \ge 0$, nên đây là điểm cực tiểu, với $\sigma \approx 0.320$. Với $w_2 = 0$, $w = (0.125, 0, 0.875)$ chấp nhận được nhưng $\lambda_2 \approx -0.112 < 0$. Với $w_3 = 0$, $w = (-0.75, 1.75, 0)$ không chấp nhận được. Với hai hoặc ba ràng buộc dấu tích cực, bốn hoặc năm hàng ràng buộc nằm trong $\mathbb{R}^3$, nên chúng phụ thuộc tuyến tính và hệ suy biến với mọi $r$. Dù sao thì một danh mục chỉ có một tài sản cũng không thể có lợi suất $0.13$.
:::

::: solution exr:kkt-frontier-compute
Khi cho phép bán khống, các rủi ro nằm trên hypebol $\sigma^2 = (A r^2 - 2Br + C)/D$. Với $w \ge 0$ hai biên trùng nhau tại các điểm lưới giữa $0.0661$ và $0.1223$, là các lợi suất tại đó $w_3$ và $w_1$ của @prop:kkt-markowitz đổi dấu. Ở ngoài khoảng đó, biên có ràng buộc dấu nằm hẳn về bên phải: nó dùng tài sản 1 và 2 dưới $0.0661$ và tài sản 2 và 3 trên $0.1223$.
:::

::: solution exr:kkt-lean-fermat
```lean
import Mathlib

theorem deriv_zero_of_isLocalMin (f : ℝ → ℝ) (a : ℝ) (h : IsLocalMin f a) :
    deriv f a = 0 :=
  h.deriv_eq_zero
```

Nếu `f` khả vi tại `a`, Mathlib chứng minh khẳng định bằng lập luận của quy tắc Fermat. Nếu không, `deriv f a` bằng $0$ theo định nghĩa.
:::

::: solution exr:kkt-variational-proof
Cho $x_k = x^* + t_k d_k \in S$ với $t_k \to 0$, $t_k > 0$ và $d_k \to d$. Khi đó $x_k \to x^*$, nên $f(x_k) \ge f(x^*)$ với $k$ lớn. Tính khả vi cho $f(x_k) - f(x^*) = t_k \langle \nabla f(x^*), d_k \rangle + o(t_k) \ge 0$. Chia cho $t_k$ và cho $k \to \infty$ để được $\langle \nabla f(x^*), d \rangle \ge 0$.
:::

::: solution exr:kkt-licq-proof
Theo LICQ các hàng $\nabla g_i(x)$, $i \in \mathcal{A}(x)$, và $\nabla h_j(x)$ có hạng đầy đủ, nên $u$ tồn tại. Nếu $d = 0$ thì không có gì phải chứng minh. Cho $\varepsilon > 0$ và $v = d + \varepsilon u$. Khi đó $\langle \nabla h_j(x), v \rangle = 0$, nên @lem:lag-tangent-curves cho một đường cong $C^1$ $\gamma$ với $h(\gamma(t)) = 0$, $\gamma(0) = x$ và $\gamma'(0) = v$; với $p = 0$ lấy $\gamma(t) = x + tv$. Với $i$ tích cực, $g_i(\gamma(t)) = t \langle \nabla g_i(x), v \rangle + o(t) \le -\varepsilon t + o(t) < 0$ với $t > 0$ nhỏ, và các $g_i$ không tích cực vẫn âm. Vậy $\gamma(t) \in S$, và $x_k = \gamma(1/k)$ chứng tỏ $v \in T_S(x)$. Vì $T_S(x)$ đóng, $d = \lim_{\varepsilon \to 0} v$ nằm trong nó.
:::

::: solution exr:kkt-second-order-proof
Cho $d \in \mathcal{C}(x^*, \lambda^*)$, $d \ne 0$, và cho $E$ là tập các $i$ tích cực với $\langle \nabla g_i(x^*), d \rangle = 0$. Theo LICQ các gradient của $g_i$, $i \in E$, và của mọi $h_j$ là độc lập tuyến tính, và $d$ trực giao với chúng, nên @lem:lag-tangent-curves cho đường cong $\gamma$. Các $g_i$ tích cực còn lại có $\langle \nabla g_i(x^*), d \rangle < 0$, nên chúng âm trên $\gamma(t)$ với $t > 0$ nhỏ, và các ràng buộc không tích cực cũng vậy. Vậy $\gamma(t) \in S$. Nếu $\lambda^*_i > 0$ thì $i \in E$ theo định nghĩa của nón tới hạn, nên $\lambda^*_i g_i(\gamma(t)) = 0$ với mọi $i$, và $f(\gamma(t)) = \mathcal{L}(\gamma(t))$. Vì $\nabla_x \mathcal{L}(x^*) = 0$, công thức Taylor cho $\mathcal{L}(y) = \mathcal{L}(x^*) + \frac12 (y - x^*)^{\mathsf T} H (y - x^*) + o(\lVert y - x^* \rVert^2)$. Với $y = \gamma(t)$ và $(\gamma(t) - x^*)/t \to d$,
$$ 0 \le f(\gamma(t)) - f(x^*) = \tfrac12 t^2 d^{\mathsf T} H d + o(t^2) , $$
nên $d^{\mathsf T} H d \ge 0$.
:::

::: solution exr:kkt-slater-equality
Tập $\mathcal{G}$ của các bộ ba là lồi, vì $g$ và $f$ lồi và $Ax - b$ là afin, và nó không chứa các điểm $(0, 0, t)$ với $t < p^*$. Theo @prop:cvxs-disjoint-separation có $(\lambda, \nu, \mu) \ne 0$ với $\langle \lambda, u \rangle + \langle \nu, v \rangle + \mu t \ge \mu p^*$ trên $\mathcal{G}$. Tăng $u$ và $t$ cho thấy $\lambda \ge 0$ và $\mu \ge 0$. Giả sử $\mu = 0$. Khi đó $\langle \lambda, g(x) \rangle + \langle \nu, Ax - b \rangle \ge 0$ với mọi $x$. Tại điểm Slater điều này cho $\lambda = 0$. Khi đó hàm afin $\langle \nu, Ax - b \rangle$ không âm trên $\mathbb{R}^n$, nên $A^{\mathsf T} \nu = 0$ và $\nu = 0$ do các hàng độc lập tuyến tính, mâu thuẫn. Vậy $\mu > 0$. Chia cho $\mu$ để được $f(x) + \langle \lambda, g(x) \rangle + \langle \nu, Ax - b \rangle \ge p^*$ với mọi $x$, và kết thúc như ở bước 4 của chứng minh của @thm:kkt-convex-slater.
:::

::: solution exr:kkt-karush
1. Cho $\gamma$ là đường cong ứng với $d$. Khi đó $x_k = \gamma(1/k)$ nằm trong $S$, và $k(x_k - x^*) \to d$, nên $d \in T_S(x^*)$. Cùng với @prop:kkt-tangent-linearized điều này cho $\mathcal{F}(x^*) = T_S(x^*)$. Các bước 1 đến 4 của chứng minh của @thm:kkt-licq chỉ dùng LICQ qua đẳng thức này, trừ tính duy nhất của các nhân tử.
2. Tại gốc tọa độ cả $g_1 = -y$ và $g_2 = y - x^3$ đều tích cực, với các gradient $(0, -1)$ và $(0, 1)$. Vậy $\mathcal{F}(0) = \{ d : d_2 = 0 \}$ chứa $(-1, 0)$. Một đường cong với vận tốc này có $x < 0$ với $t > 0$ nhỏ, nhưng $x^3 \ge y \ge 0$ trên $S$, nên $x \ge 0$ ở đó.
:::

::: solution exr:kkt-kuhn-tucker
Cực tiểu hóa $-g(x)$ với điều kiện $-F_k(x) \le 0$ với các nhân tử $u_k$ và $-x_i \le 0$ với các nhân tử $s_i$. Điều kiện dừng là $-\nabla g(x) - \sum_k u_k \nabla F_k(x) - s = 0$, nên $s = -\nabla_x \varphi$. Dấu $s \ge 0$ trở thành $\nabla_x \varphi \le 0$. Điều kiện bù $s_i x_i = 0$ nói rằng mỗi số hạng của $\langle x, \nabla_x \varphi \rangle$ bằng không; mỗi số hạng đều $\le 0$, nên điều này tương đương với việc tổng bằng $0$. Vì $\nabla_u \varphi = F(x)$, các điều kiện còn lại là tính chấp nhận được $F(x) \ge 0$, dấu $u \ge 0$ và điều kiện bù $\langle u, F(x) \rangle = 0$, ở đó mỗi số hạng lại có cùng một dấu.
:::
