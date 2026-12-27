---
title: "Không có bất biến địa phương"
source: content/G16-symplectic-geometry/08-contact-manifolds/04-cntc-darboux.md
source_hash: "9023702a"
translator: agent
reviewed_by: ""
---

Những ánh xạ nào giữ nguyên một cấu trúc tiếp xúc? Dòng của một trường Reeb làm điều đó, nhưng còn nhiều ánh xạ khác. Mục này tìm mọi trường vectơ có dòng giữ nguyên $\xi$. Với mỗi hàm có một trường như vậy. Sau đó mục này chứng tỏ rằng mọi dạng tiếp xúc có cùng số chiều trông giống nhau ở gần một điểm.

::: definition def:cntc-contactomorphism (Vi phôi tiếp xúc) {lean="none: Mathlib has no differential forms on manifolds"}
Cho $\xi = \ker\alpha$ và $\xi' = \ker\alpha'$ là các cấu trúc tiếp xúc trên $N$ và $N'$. Một **vi phôi tiếp xúc** là một vi phôi $\varphi \colon N \to N'$ với $d\varphi(\xi) = \xi'$. Một cách tương đương, $\varphi^*\alpha' = f\alpha$ với một hàm $f$ không có không điểm.
:::

## Các hàm Hamilton tiếp xúc

::: proposition prop:cntc-hamiltonian (Các hàm Hamilton tiếp xúc) {lean="none: Mathlib has no flows of vector fields on manifolds"}
Cho $\alpha$ là một dạng tiếp xúc trên $N$ với trường Reeb $R$.

1. Với mỗi hàm trơn $h$ trên $N$ có đúng một trường vectơ $X_h$ với
$$ \alpha(X_h) = h , \qquad i_{X_h}d\alpha = dh(R)\,\alpha - dh . $$ {#eq:cntc-hamiltonian}
2. Ở nơi mà dòng $\varphi_t$ của $X_h$ được xác định, nó thỏa mãn
$$ \varphi_t^*\alpha = \exp\Big(\int_0^t dh(R) \circ \varphi_s \, ds\Big)\,\alpha . $$ {#eq:cntc-factor}
Vậy nó giữ nguyên $\xi$.
3. Nếu dòng của một trường vectơ $X$ giữ nguyên $\xi$ thì $X = X_h$ với $h = \alpha(X)$.
:::

::: proof
*Phần 1.* Một trường với $\alpha(X) = h$ có dạng $X = hR + Y$ với $Y \in \xi$, và khi đó $i_Xd\alpha = i_Yd\alpha$. Vì $d\alpha$ không suy biến trên $\xi$, có đúng một $Y \in \xi$ sao cho $i_Yd\alpha$ và $-dh$ trùng nhau trên $\xi$. Nó trơn. Trên $\xi$, phương trình thứ hai của @eq:cntc-hamiltonian nói đúng điều này. Trên $R$ cả hai vế đều bằng $0$, vì $\alpha(R) = 1$. Vậy phương trình đúng trên toàn bộ không gian tiếp xúc.

*Phần 2.* Theo công thức Cartan, $L_{X_h}\alpha = dh + i_{X_h}d\alpha = dh(R)\,\alpha$. Vậy
$$ \frac{d}{dt}\varphi_t^*\alpha = \varphi_t^*L_{X_h}\alpha = \big(dh(R) \circ \varphi_t\big)\,\varphi_t^*\alpha . $$
Tại một điểm cố định, đây là một phương trình vi phân tuyến tính trong một không gian đối tiếp xúc, và @eq:cntc-factor là nghiệm của nó.

*Phần 3.* Nếu $\varphi_t^*\alpha = g_t\alpha$ với mọi $t$ nhỏ thì đạo hàm tại $t = 0$ là $L_X\alpha = g\alpha$ với một hàm $g$. Với $h = \alpha(X)$, điều này nói rằng $dh + i_Xd\alpha = g\alpha$. Giá trị trên $R$ cho $g = dh(R)$. Vậy $X$ thỏa mãn @eq:cntc-hamiltonian.
:::

Hàm $h$ là *hàm Hamilton tiếp xúc* của trường. Nó phụ thuộc vào dạng $\alpha$, không chỉ vào $\xi$. Với $h = 1$, trường là $R$. Dòng giữ nguyên chính dạng $\alpha$ đúng khi $dh(R) = 0$, tức là khi $h$ là hằng dọc theo các quỹ đạo Reeb. Khác với một dòng symplectic, một dòng tiếp xúc không nhất thiết giữ nguyên $h$: đạo hàm của $h$ dọc theo $X_h$ là $dh(R)\,h$.

Mệnh đề này cho trường Reeb của $f\alpha$ với một hàm $f$ không có không điểm. Dòng của trường này giữ nguyên $\xi$, và $\alpha$ có giá trị $1/f$ trên nó. Vậy nó là trường $X_{1/f}$ của $\alpha$. Bây giờ @eq:cntc-hamiltonian cho thấy đạo hàm của $f$ xoay trường Reeb như thế nào.

Với $\alpha_0 = dz - p \, dq$ trên $\mathbb{R}^3$, các phương trình của $X_h$ là
$$ q' = -\frac{\partial h}{\partial p} , \qquad p' = \frac{\partial h}{\partial q} + p\,\frac{\partial h}{\partial z} , \qquad z' = h - p\,\frac{\partial h}{\partial p} . $$ {#eq:cntc-hamilton-coordinates}
Thật vậy $z' - pq' = h$, và $q' \, dp - p' \, dq$ là vế phải của @eq:cntc-hamiltonian. Trong số chiều cao hơn, các công thức cũng như vậy với các tổng. Lấy $h = -H(q, p)$, không có $z$. Khi đó $q' = H_p$ và $p' = -H_q$ là các phương trình Hamilton, và $z' = pq' - H$. Vậy $z$ tăng thêm một lượng bằng tác dụng $\int p \, dq - H \, dt$, và dòng giữ nguyên $\alpha_0$. Sự phụ thuộc vào $z$ cho các chuyển động mới. Với $h = z$, dòng là $(q, p, z) \mapsto (q, e^tp, e^tz)$. Nó giữ nguyên các mặt phẳng và nhân $\alpha_0$ với $e^t$. @exr:cntc-friction xét một con lắc có ma sát theo cách này.

## Định lý Darboux

::: theorem thm:cntc-darboux (Định lý Darboux cho các dạng tiếp xúc) {lean="none: Mathlib has no Darboux theorem"}
Cho $\alpha$ là một dạng tiếp xúc trên một đa tạp $N$ có số chiều $2n + 1$, và cho $x \in N$. Có một bản đồ $(q_1, \dots, q_n, p_1, \dots, p_n, z)$ quanh $x$, với $x$ ở gốc tọa độ, mà trong đó
$$ \alpha = dz - \sum_{i=1}^n p_i \, dq_i . $$
:::

::: proof
*Bước 1: một hộp dòng.* Trường Reeb không có không điểm. Theo @thm:vff-flow-box có một bản đồ $(s, w)$ quanh $x$, với giá trị trong $(-\varepsilon, \varepsilon) \times W$ với một hình cầu mở $W \subset \mathbb{R}^{2n}$ quanh $0$, mà trong đó $R = \partial_s$. Khi đó $\alpha(\partial_s) = 1$. Vì $L_{\partial_s}\alpha = 0$, các hệ số của $\alpha$ không phụ thuộc vào $s$. Vậy $\alpha = ds + \beta$ với một 1-dạng $\beta$ trên $W$. Với $n = 0$ thì không có $\beta$, và $z = s$ là bản đồ cần tìm.

*Bước 2: các tọa độ trên lát.* Ta có $d\alpha = d\beta$. Phép chiếu lên $W$ ánh xạ mỗi siêu phẳng của $\ker\alpha$ đẳng cấu lên không gian tiếp xúc của $W$, vì hạt nhân của nó là đường thẳng của $R$. Vậy dạng đóng $d\beta$ không suy biến trên $W$. Theo @thm:darb-darboux có các tọa độ $(q, p)$ quanh $0 \in W$ với $d\beta = \sum_i dq_i \wedge dp_i$. Ta thu nhỏ $W$ để nó là một hình cầu trong các tọa độ này.

*Bước 3: tọa độ cuối cùng.* Dạng $\beta + \sum_i p_i \, dq_i$ là đóng, vì $d(\sum_i p_i \, dq_i) = -\sum_i dq_i \wedge dp_i$. Trên một hình cầu, nó là $df$ với một hàm $f$ có $f(0) = 0$ (@thm:drc-poincare-lemma). Đặt $z = s + f$. Khi đó $(q, p, z)$ là một bản đồ, và $\alpha = ds + df - \sum_i p_i \, dq_i = dz - \sum_i p_i \, dq_i$.
:::

Vậy bản thân dạng này không có bất biến địa phương, chứ không chỉ các siêu phẳng của nó. Ở gần mỗi điểm, trường Reeb là $\partial_z$. Những gì có thể khác nhau giữa hai dạng tiếp xúc là toàn cục, như các quỹ đạo đóng của mục trước.

::: example ex:cntc-skate-darboux (Chiếc giày trượt trong các tọa độ chuẩn)
Với dạng của chiếc giày trượt @eq:cntc-skate-form, có các tọa độ chuẩn trên toàn bộ $\mathbb{R}^3$:
$$ q = \theta , \qquad z = x\sin\theta - y\cos\theta , \qquad p = x\cos\theta + y\sin\theta . $$ {#eq:cntc-skate-darboux}
Đạo hàm của $z$ là $\sin\theta \, dx - \cos\theta \, dy + p \, d\theta$, nên $\alpha = dz - p \, dq$. Các số này có ý nghĩa. Nhìn từ chiếc giày, điểm xuất phát $0$ của mặt phẳng nằm cách đường thẳng của lưỡi giày một khoảng $\lvert z\rvert$, và $\lvert p\rvert$ là khoảng cách dọc theo đường thẳng này. Xoay tại chỗ là một chuyển động theo $q$ với $z' = pq'$.
:::

::: check chk:cntc-darboux
1. Tính dòng của $X_h$ với $h = q$ và với $h = p$ trên $(\mathbb{R}^3, dz - p \, dq)$.
2. Cho $h$ là hằng dọc theo các quỹ đạo Reeb. Chứng tỏ rằng $X_h$ và $R$ có các dòng giao hoán.
3. Có dạng tiếp xúc nào mà trường Reeb của nó có một không điểm không?
:::
