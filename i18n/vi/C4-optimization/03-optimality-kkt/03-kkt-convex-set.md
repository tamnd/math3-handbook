---
title: "Cực tiểu hóa trên một tập lồi"
source: content/C4-optimization/03-optimality-kkt/03-kkt-convex-set.md
source_hash: "eac895b3"
translator: agent
reviewed_by: ""
---

Trước khi các ràng buộc được viết thành các hàm, hãy xét một tập chấp nhận được $C$ như một tổng thể. Tại một điểm cực tiểu trên biên, gradient không nhất thiết bằng không. Điều đúng là $f$ không giảm theo hướng nào ở lại trong $C$. Mục này làm chính xác khái niệm hướng đó.

## Nón tiếp xúc và nón pháp tuyến

::: definition def:kkt-tangent-cone (Nón tiếp xúc)
Cho $C \subseteq \mathbb{R}^n$ và $x \in C$. Một vectơ $d$ là một **hướng tiếp tuyến** của $C$ tại $x$ nếu có các điểm $x_k \in C$ và các số $t_k > 0$ với $x_k \to x$, $t_k \to 0$ và $(x_k - x)/t_k \to d$. Tập $T_C(x)$ của các vectơ này là **nón tiếp xúc** của $C$ tại $x$.
:::

::: lean def:kkt-tangent-cone
:::

Vectơ $0$ luôn là tiếp tuyến, với $x_k = x$. Nếu $d$ là tiếp tuyến, thì $s d$ cũng vậy với $s > 0$: thay $t_k$ bằng $t_k / s$. Vậy $T_C(x)$ là một nón. Nó cũng đóng. Cho $d^{(l)} \in T_C(x)$ dần tới $d$. Với mỗi $l$, chọn $k_l$ sao cho $t_{k_l} < \frac1l$ và $\lVert d^{(l)}_{k_l} - d^{(l)} \rVert < \frac1l$, trong đó $t_k$ và $d_k$ thuộc về $d^{(l)}$. Các bước và các hướng này cho thấy $d$ là tiếp tuyến. Tại một điểm trong của $C$, nón là toàn bộ $\mathbb{R}^n$. Tại một điểm của một đường cong trơn, nón là đường tiếp tuyến, và tại một điểm trên biên của một miền trơn, nón là một nửa không gian. @fig:kkt-tangent-cone cho thấy trường hợp thứ nhất và thứ ba với miền mở đầu, cùng một trường hợp mới tại góc.

::: figure fig:kkt-tangent-cone {fig=c4-kkt-tangent-cone width=0.75}
Các nón tiếp xúc của miền @eq:kkt-running tại ba điểm, mỗi nón được tô màu tại điểm của nó. Tại điểm trong $(-1, -\frac12)$, nón là cả mặt phẳng. Tại $(-1, -2)$ trên đường tròn, nón là nửa mặt phẳng phía trên đường tiếp tuyến, và tại góc $(2, 1)$, nón là phần nằm giữa tiếp tuyến của đường tròn và đường thẳng $y = 1$.
:::

Với một tập lồi, nón tiếp xúc có một mô tả đơn giản. Cho $C$ lồi và $x \in C$. Với $y \in C$, các điểm $x_k = x + \frac1k (y - x)$ nằm trong $C$, nên $y - x$ là tiếp tuyến với $t_k = \frac1k$. Vì $T_C(x)$ là một nón đóng, nó chứa bao đóng của nón gồm các vectơ $s(y - x)$ với $y \in C$ và $s \ge 0$. Ngược lại, mỗi thương $(x_k - x)/t_k$ nằm trong nón đó, nên giới hạn của nó nằm trong bao đóng. Vậy
$$ T_C(x) = \overline{ \{ s (y - x) : y \in C , \ s \ge 0 \} } \qquad \text{với tập lồi } C . $$ {#eq:kkt-tangent-convex}

::: definition def:kkt-normal-cone (Nón pháp tuyến)
Cho $C \subseteq \mathbb{R}^n$ lồi và $x \in C$. **Nón pháp tuyến** của $C$ tại $x$ là
$$ N_C(x) = \{ g \in \mathbb{R}^n : \langle g, y - x \rangle \le 0 \text{ với mọi } y \in C \} . $$
:::

::: lean def:kkt-normal-cone
:::

Đây là tập @eq:cvxf-normal-cone của Chương 2, ở đó nó xuất hiện như dưới vi phân của hàm chỉ. Một vectơ $g$ là pháp tuyến tại $x$ khi $x$ cực đại hóa hàm tuyến tính $\langle g, \cdot \rangle$ trên $C$. Theo @eq:kkt-tangent-convex, $g \in N_C(x)$ khi và chỉ khi $\langle g, d \rangle \le 0$ với mọi $d \in T_C(x)$. Theo ngôn ngữ của Chương 1, $N_C(x) = -T_C(x)^*$, là đối của nón đối ngẫu (@def:cvxs-dual-cone). Nón pháp tuyến là một nón lồi đóng. Nó là $\{ 0 \}$ tại một điểm trong, và nó lớn dần khi biên càng nhọn, như trong @fig:kkt-normal-cone.

::: figure fig:kkt-normal-cone {fig=c4-kkt-normal-cone width=0.7}
Các nón pháp tuyến của một ngũ giác, được vẽ tại các điểm của chúng. Tại một điểm nằm trong một cạnh, nón là tia theo pháp tuyến hướng ra ngoài của cạnh. Tại một đỉnh, nón là hình quạt được tô màu nằm giữa các pháp tuyến của hai cạnh gặp nhau ở đó. Các hình quạt và các dải do các tia của các cạnh quét ra phủ kín mặt phẳng bên ngoài ngũ giác, vì mỗi điểm $z$ bên ngoài nằm trong $x + N_C(x)$ với hình chiếu $x = P_C(z)$ của nó.
:::

::: proposition prop:kkt-normal-cone-examples (Ba nón pháp tuyến) {lean="none: ba phép tính nón pháp tuyến không có trong Mathlib và cần các lập luận tọa độ dài"}
1. Với hộp $C = \{ x : l \le x \le u \}$ với $l_i < u_i$, một vectơ $g$ thuộc $N_C(x)$ khi và chỉ khi $g_i \le 0$ ở những chỗ $x_i = l_i$, $g_i \ge 0$ ở những chỗ $x_i = u_i$, và $g_i = 0$ ở những chỗ $l_i < x_i < u_i$.
2. Với quả cầu $C = \{ x : \lVert x \rVert \le r \}$ và $\lVert x \rVert = r$, $N_C(x) = \{ s x : s \ge 0 \}$.
3. Với đơn hình chuẩn $\Delta_n$, một vectơ $g$ thuộc $N_{\Delta_n}(x)$ khi và chỉ khi có một số $s$ sao cho $g_i = s$ ở những chỗ $x_i > 0$ và $g_i \le s$ ở những chỗ $x_i = 0$.
:::

::: proof
1. Tổng $\langle g, y - x \rangle = \sum_i g_i (y_i - x_i)$ tách thành các số hạng, và mỗi $y_i$ chạy trên $[l_i, u_i]$ một cách độc lập. Vậy tổng không vượt quá $0$ với mọi $y \in C$ khi và chỉ khi mỗi số hạng cũng vậy. Số hạng $g_i (y_i - x_i)$ không vượt quá $0$ với mọi $y_i \in [l_i, u_i]$ khi và chỉ khi điều kiện về dấu đã nêu thỏa mãn.
2. Theo bất đẳng thức Cauchy-Schwarz, $\langle g, y \rangle \le r \lVert g \rVert$ trên $C$, với dấu bằng chỉ tại $y = r g / \lVert g \rVert$ khi $g \ne 0$. Vậy một $g \ne 0$ là pháp tuyến tại $x$ khi và chỉ khi $x = r g / \lVert g \rVert$, tức là $g = s x$ với $s = \lVert g \rVert / r > 0$.
3. Một hàm tuyến tính trên $\Delta_n$ đạt giá trị lớn nhất tại một đỉnh $e_i$, nên $\max_{y \in \Delta_n} \langle g, y \rangle = \max_i g_i = s$. Do đó $g$ là pháp tuyến tại $x$ khi và chỉ khi $\sum_i g_i x_i = s$. Vì $x \ge 0$ và $\sum_i x_i = 1$, điều này đúng khi và chỉ khi $g_i = s$ với mỗi $i$ mà $x_i > 0$.
:::

## Điều kiện bậc một

::: theorem thm:kkt-variational (Điều kiện bậc một trên một tập)
Cho $f \colon \mathbb{R}^n \to \mathbb{R}$ khả vi và $x^* \in S \subseteq \mathbb{R}^n$.

1. Nếu $x^*$ là một điểm cực tiểu địa phương của $f$ trên $S$, thì $\langle \nabla f(x^*), d \rangle \ge 0$ với mọi $d \in T_S(x^*)$.
2. Nếu $S = C$ lồi và $x^*$ là một điểm cực tiểu địa phương, thì
$$ \langle \nabla f(x^*), y - x^* \rangle \ge 0 \quad \text{với mọi } y \in C , \qquad \text{tức là} \qquad -\nabla f(x^*) \in N_C(x^*) . $$ {#eq:kkt-variational}
3. Nếu $C$ và $f$ lồi và @eq:kkt-variational đúng, thì $x^*$ là một điểm cực tiểu toàn cục của $f$ trên $C$.
:::

::: proof
Phần 1 là @exr:kkt-variational-proof: viết $x_k = x^* + t_k d_k$ với $d_k \to d$, và khai triển $f(x_k) \ge f(x^*)$ đến bậc một. Phần 2 suy ra từ phần 1, vì $y - x^* \in T_C(x^*)$ với $y \in C$. Với phần 3, @thm:cvxf-first-order cho $f(y) \ge f(x^*) + \langle \nabla f(x^*), y - x^* \rangle \ge f(x^*)$ với $y \in C$.
:::

::: lean thm:kkt-variational
:::

Tại một điểm trong, $N_C(x^*) = \{ 0 \}$, và định lý là quy tắc Fermat. Trên biên, $-\nabla f(x^*)$ hướng ra ngoài $C$, vào trong nón pháp tuyến: mọi hướng đi vào $C$ đều đi lên dốc. Kết hợp với @prop:kkt-normal-cone-examples, định lý cho các điều kiện trên ba tập.

- Hộp: $\partial f / \partial x_i (x^*)$ là $\ge 0$ ở những chỗ $x^*_i = l_i$, là $\le 0$ ở những chỗ $x^*_i = u_i$, và bằng $0$ ở giữa.
- Quả cầu: $\nabla f(x^*) = 0$ ở bên trong, và $\nabla f(x^*) = -s x^*$ với $s \ge 0$ trên mặt cầu.
- Đơn hình: các đạo hàm riêng $\partial f / \partial x_i (x^*)$ bằng cùng một số $c$ ở những chỗ $x^*_i > 0$, và ít nhất bằng $c$ ở những chỗ $x^*_i = 0$.

Điều kiện cuối là quy tắc chi phí biên bằng nhau. Một ngân sách chia cho nhiều mục đích là tốt nhất khi không thể giảm chi phí bằng cách chuyển một lượng nhỏ từ mục đích này sang mục đích khác.

## Một điểm bất động của phép chiếu

Điều kiện @eq:kkt-variational có dạng của tiêu chuẩn @eq:cvxs-obtuse cho phép chiếu $P_C$ của Chương 1. Điều này cho một phép thử mà một chương trình có thể chạy.

::: proposition prop:kkt-fixed-point (Điều kiện dưới dạng một điểm bất động)
Cho $C$ khác rỗng, đóng và lồi, cho $f$ khả vi, $x^* \in C$ và $t > 0$. Khi đó @eq:kkt-variational đúng khi và chỉ khi
$$ x^* = P_C \big( x^* - t \nabla f(x^*) \big) . $$ {#eq:kkt-fixed-point}
:::

::: proof
Theo @thm:cvxs-projection, $x^* = P_C(z)$ khi và chỉ khi $\langle z - x^*, y - x^* \rangle \le 0$ với mọi $y \in C$. Với $z = x^* - t \nabla f(x^*)$, điều này thành $-t \langle \nabla f(x^*), y - x^* \rangle \le 0$, chính là @eq:kkt-variational vì $t > 0$.
:::

::: lean prop:kkt-fixed-point
:::

Ánh xạ $x \mapsto P_C(x - t \nabla f(x))$ đi một bước xuống dốc rồi trở về $C$. Các điểm bất động của nó là các điểm thỏa mãn điều kiện bậc một. Chương 6 lặp ánh xạ này thành phương pháp gradient chiếu. Khoảng cách $\lVert x - P_C(x - t \nabla f(x)) \rVert$ đo xem $x$ cách một điểm như vậy bao xa, và nó bằng không đúng tại các điểm đó.

::: check chk:kkt-convex-set
Cực tiểu hóa $f(x) = (x_1 - 2)^2 + (x_2 + 1)^2 + x_3^2$ trên hộp $[0, 1]^3$. Đoán điểm cực tiểu bằng cách cắt các tọa độ vào khoảng, và kiểm tra các điều kiện cho hộp ở trên.
:::
