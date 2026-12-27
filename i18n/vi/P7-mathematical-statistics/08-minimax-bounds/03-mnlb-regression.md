---
title: "Hồi quy bằng đa thức địa phương"
source: content/P7-mathematical-statistics/08-minimax-bounds/03-mnlb-regression.md
source_hash: "de4e7f70"
translator: agent
reviewed_by: ""
---

Một ước lượng hạch là một trung bình địa phương. Với một hàm hồi quy, một đa thức địa phương tốt hơn, nhất là tại hai đầu mút của khoảng.

Các quan sát là
$$ Y_i = g(x_i) + e_i , \qquad x_i = \frac in , \qquad i = 1, \ldots, n . $$ {#eq:mnlb-regression}
Các sai số $e_i$ độc lập, có kỳ vọng $0$ và phương sai không vượt quá $\sigma^2$. Hàm $g$ trên $[0, 1]$ chưa biết.

Cho $K$ là một hạch với $0 \le K \le k_1$ và bằng $0$ ở ngoài $[-1, 1]$, và giả sử $K(u) \ge k_0 > 0$ với $\lvert u \rvert \le \frac12$. Cố định một bậc $l$, một điểm $x \in [0, 1]$ và một độ rộng băng $h$. Đặt $u_i = (x_i - x)/h$. Ta khớp một đa thức $p$ có bậc không vượt quá $l$ bằng phương pháp bình phương tối thiểu có trọng số:
$$ \text{làm cho} \quad \sum_{i=1}^n \big( Y_i - p(u_i) \big)^2 K(u_i) \quad \text{nhỏ nhất có thể.} $$ {#eq:mnlb-local-fit}
**Ước lượng đa thức địa phương** là $\hat g(x) = p(0)$. Với $l = 0$, đây là một trung bình có trọng số của các quan sát ở gần $x$, và với $l = 1$, ước lượng này được lấy từ một đường thẳng địa phương.

Đặt $U(u) = (1, u, \ldots, u^l)^{\mathsf T}$, và đặt
$$ B_x = \frac{1}{nh} \sum_{i=1}^n U(u_i) U(u_i)^{\mathsf T} K(u_i) . $$
Hệ phương trình chuẩn của phương pháp bình phương tối thiểu nói rằng vectơ $c$ gồm các hệ số của $p$ thỏa mãn $B_x c = \frac{1}{nh} \sum_i U(u_i) K(u_i) Y_i$. Vậy khi $B_x$ khả nghịch, ước lượng này tuyến tính theo các quan sát:
$$ \hat g(x) = \sum_{i=1}^n w_i Y_i , \qquad w_i = \frac{1}{nh} \, U(0)^{\mathsf T} B_x^{-1} U(u_i) K(u_i) . $$ {#eq:mnlb-weights}

::: lemma lem:mnlb-weights (Các trọng số của một đa thức địa phương) {lean="none: Mathlib không có phép khớp bằng bình phương tối thiểu có trọng số"}
Có các số dương $\lambda_0$, $c_0$ và $C$ chỉ phụ thuộc vào $l$ và $K$ sao cho với mọi $x \in [0, 1]$, $0 < h \le 1$ và $n$ thỏa mãn $nh \ge c_0$, các khẳng định sau đúng:

1. Trị riêng nhỏ nhất của $B_x$ ít nhất là $\lambda_0$.
2. Ta có $\sum_i w_i q(x_i) = q(x)$ với mỗi đa thức $q$ có bậc không vượt quá $l$.
3. Ta có $w_i = 0$ với $\lvert x_i - x \rvert > h$. Hơn nữa, $\lvert w_i \rvert \le \frac{C}{nh}$ và $\sum_i \lvert w_i \rvert \le C$.
:::

::: proof
*Phần 1.* Lấy $J = [0, \frac12]$ nếu $x \le \frac12$, và $J = [-\frac12, 0]$ nếu không. Vì $h \le 1$, các điểm $x + hu$ với $u \in J$ nằm trong $[0, 1]$. Với một vectơ đơn vị $v$, đặt $p_v(u) = v^{\mathsf T} U(u)$. Đây là một đa thức khác $0$. Số $\int_J p_v^2$ liên tục theo $v$ và dương. Vậy số này có giá trị nhỏ nhất $\lambda_* > 0$ trên mọi vectơ đơn vị $v$ và cả hai khoảng $J$.

Bây giờ ta so sánh tích phân với một tổng. Các số $u_i$ có bước $\delta = \frac{1}{nh}$. Các khoảng $[u_i - \delta, u_i]$ với $u_i \in J$ phủ $J$, trừ một đoạn ngắn hơn $\delta$ ở đầu mút bên phải của $J$. Với $\lvert u \rvert \le 1$ ta có $\lvert U(u) \rvert^2 \le l + 1$ và $\lvert U'(u) \rvert^2 \le (l + 1)^3$. Vậy $p_v^2 \le l + 1$, và đạo hàm của $p_v^2$ không vượt quá $2 (l + 1)^2$ về giá trị tuyệt đối. Có nhiều nhất $\frac{1}{2\delta} + 1$ khoảng. Với $\delta \le 1$, ta suy ra
$$ \begin{aligned} \int_J p_v^2 &\le \sum_{u_i \in J} \big( \delta p_v(u_i)^2 + 2 (l + 1)^2 \delta^2 \big) + (l + 1) \delta \\ &\le \delta \sum_{u_i \in J} p_v(u_i)^2 + 4 (l + 1)^2 \delta . \end{aligned} $$
Vì $K \ge k_0$ trên $J$, ta được $v^{\mathsf T} B_x v = \delta \sum_i p_v(u_i)^2 K(u_i) \ge k_0 \big( \lambda_* - \frac{4(l + 1)^2}{nh} \big)$. Với $c_0 = \max \big( 1, 8 (l + 1)^2/\lambda_* \big)$, số này ít nhất là $\lambda_0 = \frac12 k_0 \lambda_*$.

*Phần 2.* Viết $q(x + hu) = U(u)^{\mathsf T} c$, nên $q(x) = U(0)^{\mathsf T} c$. Khi đó
$$ \sum_i w_i q(x_i) = U(0)^{\mathsf T} B_x^{-1} \Big( \frac{1}{nh} \sum_i U(u_i) K(u_i) U(u_i)^{\mathsf T} \Big) c = U(0)^{\mathsf T} c . $$

*Phần 3.* Nếu $\lvert u_i \rvert > 1$ thì $K(u_i) = 0$. Trong trường hợp còn lại, $\lvert w_i \rvert \le \frac{1}{nh} \cdot \frac{1}{\lambda_0} \sqrt{l + 1} \, k_1$, vì $\lvert U(0) \rvert = 1$ và ma trận $B_x^{-1}$ có chuẩn không vượt quá $\frac{1}{\lambda_0}$. Có nhiều nhất $2nh + 1 \le 3nh$ điểm thiết kế với $\lvert u_i \rvert \le 1$. Vậy $C = 3 k_1 \sqrt{l + 1}/\lambda_0$ là đủ cho cả hai cận.
:::

::: theorem thm:mnlb-local-polynomial (Cận trên cho hồi quy) {lean="none: Mathlib không có phép khớp bằng bình phương tối thiểu có trọng số"}
Cho $g \in \Sigma(\beta, L)$ trên $[0, 1]$, và cho bậc $l$ là số nguyên lớn nhất nhỏ hơn $\beta$ (không bằng $\beta$). Với các số trong @lem:mnlb-weights, với mọi $x \in [0, 1]$, $h \le 1$ và $nh \ge c_0$ ta có
$$ E \big( \hat g(x) - g(x) \big)^2 \le C^2 \Big( \frac{L^2}{(l!)^2} h^{2\beta} + \frac{\sigma^2}{nh} \Big) . $$ {#eq:mnlb-local-bound}
Với $h = n^{-1/(2\beta + 1)}$, vế phải có cấp $n^{-2\beta/(2\beta + 1)}$, đều theo $g$ và $x$. Điều kiện khi đó là $n^{2\beta/(2\beta + 1)} \ge c_0$.
:::

::: proof
Gọi $q$ là đa thức Taylor bậc $l$ của $g$ tại $x$, nên $q(x) = g(x)$. Theo phần 2, độ chệch là $\sum_i w_i \big( g(x_i) - q(x_i) \big)$. Chỉ những số hạng với $\lvert x_i - x \rvert \le h$ mới có đóng góp. Theo @eq:mnlb-taylor, độ chệch không vượt quá $\frac{L}{l!} h^\beta \sum_i \lvert w_i \rvert \le \frac{CL}{l!} h^\beta$ về giá trị tuyệt đối. Phương sai không vượt quá $\sigma^2 \sum_i w_i^2 \le \sigma^2 \max_i \lvert w_i \rvert \sum_i \lvert w_i \rvert \le \frac{\sigma^2 C^2}{nh}$.
:::

Ở đây hai đầu mút không cần xét riêng. Nhưng một trung bình địa phương gặp khó khăn tại đó (@fig:mnlb-endpoint).

::: example ex:mnlb-endpoint (Đầu mút trái)
Cho $g(x) = (1 + x)^2$, nên $g(0) = 1$. Gán các trọng số bằng nhau cho các điểm trong $[0, h]$, và cho $n$ lớn đến mức có thể thay các tổng bằng tích phân. Trung bình của các quan sát tại $x = 0$ có kỳ vọng $\frac1h \int_0^h (1 + t)^2 \, dt = 1 + h + \frac{h^2}{3}$. Vậy độ chệch của nó có cấp $h$, mặc dù $g$ trơn. Đường thẳng địa phương có hàm trọng số $\frac1h (4 - 6u)$ với $u = \frac th$, vì $\int_0^1 (4 - 6u) \, du = 1$ và $\int_0^1 (4 - 6u) u \, du = 0$. Kỳ vọng tương ứng là
$$ \int_0^1 (4 - 6u)(1 + hu)^2 \, du = 1 - \frac{h^2}{6} . $$
Với $h = 0.2$, hai độ chệch là $0.2133$ và $-0.0067$. Đường thẳng cũng có cái giá của nó: $\int_0^1 (4 - 6u)^2 \, du = 4$, nên phương sai tại đầu mút gấp bốn lần phương sai của trung bình. Khi $h \to 0$, một độ chệch cấp $h^2$ xứng với cái giá này.
:::

::: figure fig:mnlb-endpoint {fig=p7-mnlb-endpoint width=0.9 panels=2}
Hai ước lượng của $g(x) = (1 + x)^2$ (nét đứt) khi các quan sát không có sai số, với $h = 0.2$ và hạch $\frac34 (1 - u^2)$. (a) Trung bình địa phương (nét liền) sai ở cả hai đầu mút. (b) Đường thẳng địa phương (nét liền) chỉ có độ chệch nhỏ, kể cả tại hai đầu mút.
:::

## Chọn độ rộng băng từ dữ liệu

Phương pháp [[cross-validation|kiểm định chéo]] dự đoán mỗi quan sát từ các quan sát khác và lấy độ rộng băng có tổng bình phương nhỏ nhất
$$ \sum_{i=1}^n \big( Y_i - \hat g_{-i}(x_i) \big)^2 . $$ {#eq:mnlb-leave-one}
Ở đây $\hat g_{-i}$ là ước lượng khi bỏ quan sát thứ $i$. Ta không cần khớp lại lần nào, vì
$$ Y_i - \hat g_{-i}(x_i) = \frac{Y_i - \hat g(x_i)}{1 - w_i(x_i)} , $$ {#eq:mnlb-shortcut}
trong đó $w_i(x_i)$ là trọng số của $Y_i$ trong $\hat g(x_i)$, nếu cả hai phép khớp đều có nghiệm duy nhất. Thật vậy, thêm quan sát $\hat g_{-i}(x_i)$ tại $x_i$ vào các quan sát khác. Phép khớp không dùng quan sát thứ $i$ không có sai số tại đó, nên vẫn là phép khớp tốt nhất. Do đó $\hat g(x_i) - w_i(x_i) Y_i + w_i(x_i) \hat g_{-i}(x_i) = \hat g_{-i}(x_i)$.

::: check chk:mnlb-regression
1. Với $l = 0$, @eq:mnlb-weights cho các trọng số nào?
2. Với những hàm $g$ nào thì đường thẳng địa phương hoàn toàn không có độ chệch?
3. Điều gì sai trong phần 1 của bổ đề nếu $h$ nhỏ đến mức chỉ có một điểm thiết kế ở gần $x$?
:::
