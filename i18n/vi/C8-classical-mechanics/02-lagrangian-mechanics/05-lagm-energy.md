---
title: "Năng lượng"
source: content/C8-classical-mechanics/02-lagrangian-mechanics/05-lagm-energy.md
source_hash: "53fed447"
translator: agent
reviewed_by: ""
---

Chương 1 đã chứng minh rằng $T + U$ là hằng số khi các lực có một thế năng. Một hệ Lagrangian chỉ có một hàm $L$. Mục này tìm năng lượng bên trong $L$.

## Hàm năng lượng

::: definition def:lagm-energy-function (Hàm năng lượng) {lean="none: math3-lean có định nghĩa này cho không gian cấu hình là một tập mở của một không gian vectơ, chưa cho mọi đa tạp"}
Hàm năng lượng của một Lagrangian $L$ là hàm $E$ trên $TQ$ (hoặc trên $TQ \times J$) với
$$ E(q, v, t) = \sum_{i=1}^n v^i\frac{\partial L}{\partial v^i}(q, v, t) - L(q, v, t) $$ {#eq:lagm-energy}
trong mỗi bản đồ tự nhiên.
:::

Tổng là đạo hàm của $s \mapsto L(p, sv, t)$ tại $s = 1$. Trong đó không có tọa độ nào, nên $E$ là cùng một hàm trong mọi bản đồ.

::: theorem thm:lagm-energy (Sự bảo toàn năng lượng) {lean="none: math3-lean chứng minh điều này cho không gian cấu hình là một tập mở của một không gian vectơ, chưa cho mọi đa tạp"}
Dọc theo mỗi chuyển động của $(Q, L)$,
$$ \frac{d}{dt}E(q, q', t) = -\frac{\partial L}{\partial t}(q, q', t) . $$ {#eq:lagm-energy-rate}
Vậy nếu $L$ không phụ thuộc vào $t$, thì $E$ là hằng số dọc theo mỗi chuyển động. Nếu thêm nữa ma trận $W$ khả nghịch trên $TQ$, thì $E$ là một [[first-integral|tích phân đầu]] của trường $Z$ của @prop:lagm-second-order-field.
:::

::: proof
Dọc theo một chuyển động, quy tắc tích và quy tắc dây chuyền cho
$$ \frac{dE}{dt} = \sum_i (q^i)''\frac{\partial L}{\partial v^i} + \sum_i (q^i)'\frac{d}{dt}\frac{\partial L}{\partial v^i} - \sum_i\frac{\partial L}{\partial q^i}(q^i)' - \sum_i\frac{\partial L}{\partial v^i}(q^i)'' - \frac{\partial L}{\partial t} . $$
Tổng thứ nhất và tổng thứ tư triệt tiêu nhau. Tổng thứ hai và tổng thứ ba triệt tiêu nhau theo các phương trình Lagrange. Mỗi đường cong tích phân của $Z$ là đường nâng của một chuyển động, nên $E$ là hằng số dọc theo nó.
:::

::: example ex:lagm-natural-energy (Các hệ tự nhiên)
Cho $L = T - U$ với $T = \frac12\sum g_{ij}(q)v^i v^j$. Khi đó $\sum_i v^i\,\partial T/\partial v^i = 2T$, vì $T(q, sv) = s^2T(q, v)$. Vậy $E = 2T - (T - U) = T + U$, năng lượng toàn phần của Chương 1. Vì $T \ge 0$, một chuyển động với năng lượng $E$ ở lại nơi $U \le E$. Con lắc kép của @fig:lagm-opening xuất phát từ trạng thái nghỉ, nên năng lượng của nó là $E = -2\cos 2.5 - \cos 2 = 2.018434$. Thế năng có giá trị lớn nhất $3$, nơi cả hai thanh dựng đứng. Vậy chuyển động không bao giờ đến gần vị trí đó.
:::

::: example ex:lagm-one-degree (Một bậc tự do)
Cho $n = 1$ và $L = \frac12 a(q)v^2 - U(q)$ với $a > 0$. Năng lượng cho toàn bộ chuyển động: $\frac12 a(q)q'^2 = E - U(q)$. Nơi $q' > 0$, thời gian từ $q_1$ đến $q_2$ là
$$ t_2 - t_1 = \int_{q_1}^{q_2}\sqrt{\frac{a(q)}{2(E - U(q))}} \, dq . $$ {#eq:lagm-quadrature}
Với $a = m$ đây là tích phân của Chương 1.
:::

::: pitfall pit:lagm-energy-not-t-plus-u (Hàm năng lượng không nhất thiết là $T + U$)
Với hạt cườm trên vòng quay, @eq:lagm-hoop cho
$$ E = \tfrac12 mR^2\bigl( q'^2 - \Omega^2\sin^2 q \bigr) - mgR\cos q = (T + U) - mR^2\Omega^2\sin^2 q . $$ {#eq:lagm-hoop-energy}
Hàm $L$ không phụ thuộc vào $t$, nên $E$ là hằng số. Nhưng $T + U = E + mR^2\Omega^2\sin^2 q$ thay đổi theo $q$. Động cơ sinh công trên hạt cườm, như @pit:lagm-moving-constraint nói. Công thức $E = T + U$ cần một động năng bậc hai theo $v$.
:::

::: check chk:lagm-energy
1. Tìm hàm năng lượng của $L = \frac12 v^2 + a(q)v - U(q)$ trên $\mathbb{R}$.
2. Một con lắc có độ dài $\ell(t)$, do một bàn tay thay đổi. Tính $\partial L/\partial t$ cho $L = \frac12 m(\ell^2v^2 + \ell'^2) + mg\ell\cos q$ tại một thời điểm với $\ell'' = 0$. Khi nào $E$ tăng?
3. Lagrangian $L = \sqrt{1 + v^2}$ trên $\mathbb{R}$ không có dạng $T - U$. Tính $E$, và kết luận rằng $q'$ là hằng số.
:::
