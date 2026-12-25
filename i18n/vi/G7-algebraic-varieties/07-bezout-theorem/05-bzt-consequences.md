---
title: "Những hệ quả đầu tiên"
source: content/G7-algebraic-varieties/07-bezout-theorem/05-bzt-consequences.md
source_hash: "6c73455f"
translator: agent
reviewed_by: ""
---


## Các đường cong trơn là bất khả quy

Chương 6 chứng minh kết quả tiếp theo bằng số chiều (@exr:pcrv-product).

::: corollary cor:bzt-smooth-irreducible (Các đường cong trơn là bất khả quy) {lean="none: Mathlib has no Bezout's theorem for plane curves, which shows that two components meet in a singular point"}
Cho $F$ là một dạng bậc ít nhất $1$ với $m_p(F) = 1$ tại mọi điểm $p$ của $V(F)$. Khi đó dạng $F$ bất khả quy, và đa tạp $V(F)$ cũng vậy. Đặc số là bất kỳ.
:::

::: proof
Giả sử $F = GH$ với các dạng bậc ít nhất $1$. Các đường cong $G$ và $H$ có một điểm chung $p$: theo @thm:bzt-bezout nếu chúng không có nhân tử chung, còn nếu có thì mọi điểm của một thành phần chung là một điểm như thế. Khi đó $m_p(F) = m_p(G) + m_p(H) \ge 2$ (@exr:pcrv-product), trái với giả thiết. Vậy $F$ bất khả quy, và $V(F)$ bất khả quy theo @eq:pcrv-ideal.
:::

Trong mặt phẳng afin điều này sai: đường cong $y(y - 1) = 0$ là trơn, và hai đường thẳng của nó gặp nhau ở vô cực.

## Số điểm kỳ dị

Một điểm $p$ có giá $\frac{1}{2}m_p(m_p - 1)$: số này là $1$ với một điểm kép và $3$ với một điểm bội ba.

::: proposition prop:bzt-singular-bound (Cận cho các điểm kỳ dị) {lean="none: Mathlib has no Bezout's theorem and no count of the conditions of multiple points, which this bound needs"}
Cho $F$ là một đường cong bất khả quy bậc $d$, trong đặc số bất kỳ, và viết $m_p = m_p(F)$. Khi đó
$$ \sum_{p \in V(F)} \tfrac{1}{2}m_p(m_p - 1) \;\le\; \tfrac{1}{2}(d - 1)(d - 2) . $$
:::

::: proof
Với $d = 1$ cả hai vế bằng $0$. Cho $d \ge 2$ và cho $N$ là vế trái, một tổng hữu hạn theo @prop:pcrv-finite-singular. Ta cắt $F$ bằng hai đường cong bậc $d - 1$. Đường thứ nhất cho một cận thô cho $N$, và cận này cho phép ta chọn đường thứ hai.

*Một đạo hàm.* Ít nhất một trong ba đạo hàm cấp một của $F$ khác $0$. Nếu không thì đặc số $c$ của $k$ là dương, và mọi số mũ trong $F$ chia hết cho $c$. Khi đó $F$ là một lũy thừa bậc $c$, vì mỗi hệ số có một căn bậc $c$ trong $k$. Vậy $F$ không bất khả quy. Cho $F' \ne 0$ là một đạo hàm cấp một. Nó có bậc $d - 1$, vậy đa thức bất khả quy $F$ không chia hết nó, và chúng không có nhân tử chung. Tại mỗi điểm $p$ ta có $m_p(F') \ge m_p - 1$. Với $p = [a : b : 1]$ điều này đúng cho $\partial F/\partial x$ và $\partial F/\partial y$ nhờ khai triển Taylor của $f$ tại $p$. Với $\partial F/\partial z$ nó suy ra từ đồng nhất thức Euler tại $z = 1$. Theo @thm:bzt-bezout và @prop:bzt-multiplicities
$$ d(d - 1) = \sum_p i_p(F, F') \ge \sum_p m_p(m_p - 1) = 2N . $$

*Một đường cong tốt hơn.* Đặt $n = \frac{1}{2}(d - 1)(d + 2) - N$. Khi đó $n \ge \frac{1}{2}(d - 1)(d + 2) - \frac{1}{2}d(d - 1) = d - 1 \ge 1$. Chọn $n$ điểm trơn $q_1, \dots, q_n$ của $F$. Điều này làm được vì $V(F)$ vô hạn và có hữu hạn điểm kỳ dị. Xét các dạng $G$ bậc $d - 1$ với
$$ m_p(G) \ge m_p - 1 \ \text{ tại các điểm kỳ dị } p \text{ của } F , \qquad G(q_1) = \dots = G(q_n) = 0 . $$
Theo @prop:pcrv-conditions đây là nhiều nhất $N + n = \frac{1}{2}(d - 1)(d + 2)$ điều kiện tuyến tính, và $\dim S_{d - 1} = \frac{1}{2}d(d + 1) = N + n + 1$. Vậy có một dạng $G \ne 0$ như thế. Bậc của nó nhỏ hơn $d$, vậy nó lại không có nhân tử chung với $F$. Bây giờ
$$ d(d - 1) = \sum_p i_p(F, G) \ge \sum_p m_p(m_p - 1) + n = 2N + n = N + \tfrac{1}{2}(d - 1)(d + 2) . $$
Do đó $N \le d(d - 1) - \frac{1}{2}(d - 1)(d + 2) = \frac{1}{2}(d - 1)(d - 2)$.
:::

Chứng minh dùng hai lần việc $F$ bất khả quy: một đường cong có bậc nhỏ hơn không thể chứa một phần của $F$. Nói chung cận này sai. Ba đường thẳng cắt nhau từng đôi tại ba điểm khác nhau có $N = 3$ và $\frac{1}{2}(d - 1)(d - 2) = 1$. @exr:bzt-reducible-bound tìm cận đúng cho những đường cong như vậy. Với các đường cong bất khả quy đẳng thức có xảy ra, chẳng hạn với một điểm bội $d - 1$ (@prop:pcrv-monoid). Trong Chương 9 hiệu của hai vế sẽ là giống của một đường cong có các điểm bội thường.

## Đếm các điểm uốn

Theo Chương 6 các điểm uốn là các điểm chung của một đường cong và Hesse của nó. Vậy ta có thể đếm chúng.

::: corollary cor:bzt-flexes (Số điểm uốn) {lean="none: Mathlib has no Bezout's theorem and no intersection numbers of a curve with its Hessian, so the count of flexes has no statement there"}
Cho $\operatorname{char} k = 0$, và cho $F$ là một đường cong trơn bậc $d \ge 2$. Với $p \in V(F)$ cho $T_p$ là tiếp tuyến. Khi đó $i_p(F, h_F) = i_p(F, T_p) - 2$ với mỗi $p \in V(F)$, và
$$ \sum_{p \in V(F)} \bigl(i_p(F, T_p) - 2\bigr) = 3d(d - 2) . $$
Vậy $F$ có $3d(d - 2)$ điểm uốn, nếu một điểm uốn $p$ được đếm $i_p(F, T_p) - 2$ lần.
:::

Với $d = 1$ công thức sẽ cho $-3$, và mọi điểm của một đường thẳng là một điểm uốn theo định nghĩa.

::: proof
Theo @cor:bzt-smooth-irreducible $F$ bất khả quy, vậy $T_p$ không phải là một thành phần và $n = i_p(F, T_p)$ hữu hạn. Theo @eq:pcrv-hessian-change ta có thể chọn tọa độ với $p = [0 : 0 : 1]$ và $T_p : y = 0$. Đặt $f = F(x, y, 1)$, và viết $f_x$, $f_{xy}$ và tương tự cho các đạo hàm của nó.

*Hesse trên đường cong.* Lấy $H(F)$ tại $z = 1$. Cộng $x$ lần hàng thứ nhất và $y$ lần hàng thứ hai vào hàng thứ ba, rồi làm tương tự với các cột. Theo các đồng nhất thức Euler cho $F$ và các đạo hàm cấp một của nó, ta được
$$ h_F(x, y, 1) = \det \begin{pmatrix} f_{xx} & f_{xy} & (d - 1)f_x \\ f_{xy} & f_{yy} & (d - 1)f_y \\ (d - 1)f_x & (d - 1)f_y & d(d - 1)f \end{pmatrix} . $$
Vậy trên đường cong, nơi $f = 0$,
$$ h_F(x, y, 1) = -(d - 1)^2\bigl(f_{xx}f_y^2 - 2f_{xy}f_xf_y + f_{yy}f_x^2\bigr) . $$ {#eq:bzt-hessian-affine}

*Cấp.* Đường thẳng $x = 0$ không phải là tiếp tuyến, vậy $x$ là một phần tử đơn trị hóa tại $p$. Theo @prop:tspc-power-series vành địa phương $\mathcal{O}_{V(F), p}$ nhúng vào $k[[x]]$. Cho $\varphi \in k[[x]]$ là ảnh của $y$. Phép nhúng giữ nguyên cấp, vậy $\varphi$ có cấp $n$. Bây giờ lấy đạo hàm của $f(x, \varphi(x)) = 0$ hai lần:
$$ f_x + f_y\varphi' = 0 , \qquad f_{xx} + 2f_{xy}\varphi' + f_{yy}\varphi'^2 + f_y\varphi'' = 0 . $$
Ta nhân phương trình thứ hai với $f_y^2$ và dùng phương trình thứ nhất. Dấu ngoặc trong @eq:bzt-hessian-affine trở thành $-f_y^3\varphi''$, vậy $h_F(x, \varphi, 1) = (d - 1)^2f_y^3\varphi''$. Ở đây $f_y(0, 0) \ne 0$ vì $p$ trơn với tiếp tuyến $y = 0$. Trong đặc số $0$ cấp của $\varphi''$ là $n - 2$. Vậy $\operatorname{ord}_p(h_F) = n - 2$, và đây là $i_p(F, h_F)$ theo @prop:bzt-order.

*Tổng.* Nói riêng, $h_F$ không bằng $0$ trên $V(F)$. Với $d = 2$ nó là một hằng số khác không, và cả hai vế của công thức bằng $0$. Với $d \ge 3$ nó là một dạng bậc $3(d - 2)$ mà $F$ không chia hết, và @thm:bzt-bezout cho tổng $3d(d - 2)$.
:::

Một đường bậc ba gặp tiếp tuyến của nó với $i_p(F, T_p) \le 3$. Vậy một đường bậc ba trơn trong đặc số $0$ có đúng chín điểm uốn khác nhau, như đường cong của @ex:pcrv-fermat. Một đường bậc bốn trơn có $24$ điểm uốn, đếm cả bội. Với $x^4 + y^4 + z^4$ Hesse là một hằng số nhân với $x^2y^2z^2$. Nó gặp đường bậc bốn tại $12$ điểm, và mỗi điểm được đếm hai lần. Đường bậc bốn của @fig:bzt-flexes có $24$ điểm uốn khác nhau.

::: figure fig:bzt-flexes {fig=g7-bzt-flexes width=0.95}
Bên trái là các điểm thực của đường bậc bốn $(x^2 + 4y^2 - 4z^2)(4x^2 + y^2 - 4z^2) = -\frac{1}{2}z^4$ trong phần $z = 1$, với $8$ điểm uốn thực của nó. Bên phải là sáu giá trị của $x^2$ tại $24$ điểm uốn, mỗi giá trị ứng với bốn điểm uốn $[\pm x : \pm y : 1]$. Bốn giá trị vẽ rỗng không thực, vậy hình bên trái bỏ qua $16$ điểm uốn.
:::

::: check chk:bzt-consequences
1. Một đường bậc năm bất khả quy có một điểm bội ba. Nó có thể có nhiều nhất bao nhiêu điểm kép?
2. Chứng minh của @cor:bzt-flexes dùng đặc số $0$ ở đâu? Hãy xem $yz^3 = x^2z^2 + x^4$ trong đặc số $3$.
3. Một đường bậc năm trơn trên $\mathbb{C}$ có bao nhiêu điểm uốn, đếm cả bội?
:::
