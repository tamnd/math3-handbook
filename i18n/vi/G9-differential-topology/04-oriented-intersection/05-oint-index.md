---
title: "Không điểm của một trường vectơ"
source: content/G9-differential-topology/04-oriented-intersection/05-oint-index.md
source_hash: "b78ac7ef"
translator: agent
reviewed_by: ""
---

Một trường vectơ trên một đa tạp là một ánh xạ vào một không gian thay đổi theo từng điểm. Ở gần một không điểm, ta dùng một bản đồ, và trường trở thành một ánh xạ vào $\mathbb{R}^m$. Hướng của nó trên một mặt cầu nhỏ có một bậc.

## Chỉ số

::: definition def:oint-index (Chỉ số của một không điểm) {lean="none: Mathlib không có bậc của ánh xạ giữa các mặt cầu có số chiều cao hơn"}
Cho $V$ là một trường vectơ liên tục trên một đa tạp $M$ có số chiều $m \geq 1$. Cho $p \in M \setminus \partial M$ là một không điểm cô lập của $V$. Trong một bản đồ tại $p$, trường là một ánh xạ $v$ từ một tập con mở của $\mathbb{R}^m$ vào $\mathbb{R}^m$. Cho $B$ là một quả cầu đóng quanh ảnh của $p$ mà trong đó $v$ không có không điểm nào khác. **Chỉ số của không điểm cô lập** $p$ là
$$ \operatorname{ind}_p(V) = \deg \Bigl( \frac{v}{|v|} \colon \partial B \to S^{m-1} \Bigr) . $$ {#eq:oint-index}
Một không điểm là *không suy biến* nếu $V$ trơn ở gần $p$ và đạo hàm $dv$ tại điểm đó khả nghịch. Trên một đa tạp có số chiều $0$, mỗi điểm là một không điểm, và nó có chỉ số $1$.
:::

Bán kính không quan trọng, theo phần 1 của @lem:oint-direction. Với $m = 1$, mặt cầu $S^0$ gồm hai điểm. Chỉ số là $1$ nếu $v$ đổi từ âm sang dương, là $-1$ nếu $v$ đổi từ dương sang âm, và là $0$ nếu $v$ không đổi dấu. Ta không cần một định hướng của $M$. Nếu ta lấy phản xạ của bản đồ thì cả mặt cầu $\partial B$ và đích $S^{m-1}$ đều bị phản xạ, và bậc giữ nguyên. Nhưng một phép đổi bản đồ không nhất thiết là tuyến tính, nên điều này cần một chứng minh.

::: lemma lem:oint-index-diffeo (Chỉ số không phụ thuộc vào bản đồ) {lean="none: Mathlib không có bậc của ánh xạ giữa các mặt cầu có số chiều cao hơn"}
Cho $p$ là một không điểm cô lập của một trường liên tục $V$ trên một tập mở $U \subseteq \mathbb{R}^m$, $m \geq 1$.

1. Nếu $p$ không suy biến thì $\operatorname{ind}_p(V)$ là dấu của $\det dV_p$.
2. Cho $\phi \colon U \to U'$ là một vi phôi lên một tập mở của $\mathbb{R}^m$, và cho $\phi_*V$ là trường thỏa mãn $(\phi_*V)(\phi(x)) = d\phi_x(V(x))$. Khi đó $\operatorname{ind}_{\phi(p)}(\phi_*V) = \operatorname{ind}_p(V)$, kể cả khi $\phi$ đảo ngược định hướng.
:::

::: proof
Phần 1 là phần 2 của @lem:oint-direction. Với phần 2, trước hết giả sử $p$ không suy biến. Lấy đạo hàm của $(\phi_*V) \circ \phi = d\phi(V)$ tại $p$. Số hạng có các đạo hàm bậc hai của $\phi$ chứa thừa số $V(p) = \mathbf{0}$. Vậy
$$ d(\phi_*V)_{\phi(p)} = d\phi_p \circ dV_p \circ d\phi_p^{-1} . $$ {#eq:oint-conjugate}
Hai đạo hàm có cùng định thức, và phần 1 cho ta khẳng định.

Trong trường hợp tổng quát, cho $B \subset U$ là một quả cầu đóng quanh $p$ không chứa không điểm nào khác, và cho $\delta > 0$ là giá trị nhỏ nhất của $|V|$ trên $\partial B$. Chọn một ánh xạ trơn $G$ ở gần $B$ với $|G - V| < \delta$ trên $B$ và có $\mathbf{0}$ là giá trị chính quy: hãy xấp xỉ $V$, rồi trừ đi một giá trị chính quy nhỏ (@thm:pou-sard). Cho $p_1, \dots, p_r$ là các không điểm của $G$ trong $B$. Chúng nằm trong phần trong và không suy biến. Các trường $(1 - t)V + tG$ không có không điểm trên $\partial B$. Vậy theo @lem:oint-direction
$$ \operatorname{ind}_p(V) = \sum_i \operatorname{sign} \det dG_{p_i} . $$ {#eq:oint-split}
Bây giờ chuyển tất cả sang $U'$. Tập $\phi(B)$ là một đa tạp compact có biên trong $\mathbb{R}^m$. Các trường $\phi_*((1 - t)V + tG)$ không có không điểm trên $\partial \phi(B)$. Theo phần 1 của @lem:oint-direction, hướng của $\phi_*V$ trên $\partial \phi(B)$ có bậc $\operatorname{ind}_{\phi(p)}(\phi_*V)$. Theo đồng luân trên và phần 2 của bổ đề đó, bậc này là tổng các dấu của $\det d(\phi_*G)$ tại các điểm $\phi(p_i)$. Theo @eq:oint-conjugate, tổng đó chính là tổng trong @eq:oint-split.
:::

::: example ex:oint-powers (Các trường trong mặt phẳng)
Trên $\mathbb{C} = \mathbb{R}^2$, cho $k \geq 1$. Trường $z^k$ bằng $e^{iks}$ tại điểm $e^{is}$ của đường tròn đơn vị, nên nó có chỉ số $k$ tại $0$. Trường liên hợp $\bar{z}^k$ có chỉ số $-k$. Trường $(x^2, y)$ có một không điểm cô lập tại $\mathbf{0}$. Trường này không bao giờ có hướng $(-1, 0)$, nên chỉ số của nó là $0$. @fig:oint-indices cho thấy sáu trường loại này. Để đọc chỉ số từ một hình vẽ, hãy theo dõi mũi tên trong khi điểm chạy một vòng quanh đường tròn.
:::

::: figure fig:oint-indices {fig=g9-oint-indices width=0.95}
Sáu trường có một không điểm cô lập ở tâm, với các chỉ số từ $-2$ đến $3$. Trong khi gốc của mũi tên chạy một vòng ngược chiều kim đồng hồ quanh đường tròn, mũi tên quay ngược chiều kim đồng hồ một số vòng bằng chỉ số.
:::

::: example ex:oint-height (Trường gradient của độ cao)
Cho $f$ là một hàm trơn trên một đa tạp Riemann, và cho $p$ là một điểm tới hạn có ma trận Hesse $H$ khả nghịch. Trong tọa độ, gradient là $v = g^{-1} \nabla f$, với $g$ là ma trận xác định dương của mêtric. Vậy $dv_p = g^{-1}H$, và chỉ số là dấu của $\det H$. Dấu này bằng $(-1)^\lambda$, với $\lambda$ là số giá trị riêng âm.

*Mặt cầu.* Độ cao trên $S^2$ có một điểm cực đại với $\lambda = 2$ và một điểm cực tiểu với $\lambda = 0$. Các chỉ số là $1$ và $1$, có tổng $2$.

*Mặt xuyến.* Mặt xuyến dựng đứng có độ cao $f(s, t) = (2 + \cos t) \cos s$. Các điểm tới hạn là $s, t \in \{0, \pi\}$. Tại đó ma trận Hesse là ma trận chéo với các phần tử $-(2 + \cos t)\cos s$ và $-\cos t \cos s$. Định thức của nó là $(2 + \cos t) \cos t$, bằng $3$ khi $t = 0$ và bằng $-1$ khi $t = \pi$. Vậy điểm cao nhất và điểm thấp nhất có chỉ số $1$, và hai điểm yên ngựa có chỉ số $-1$. Tổng là $0$.
:::

## Tổng các chỉ số

Một không điểm suy biến có thể tách ra. Với $\varepsilon > 0$, trường $(x^2 - \varepsilon, y)$ có hai không điểm với các chỉ số $1$ và $-1$, còn với $\varepsilon < 0$ thì không có không điểm nào. Tổng luôn bằng chỉ số $0$ của $(x^2, y)$. Định lý sau là dạng tổng quát của điều này. Nó cho phép cả các đa tạp không định hướng được.

::: theorem thm:oint-index-sum (Tổng các chỉ số) {lean="none: Mathlib không có chỉ số của không điểm của một trường vectơ"}
Cho $M$ là một đa tạp compact có biên hoặc không có biên. Cho $V_0$ và $V_1$ là các trường vectơ liên tục trên $M$ với $V_0 = V_1$ trên $\partial M$. Giả sử chúng không có không điểm trên $\partial M$ và có hữu hạn không điểm trong $M$. Khi đó
$$ \sum_{p} \operatorname{ind}_p(V_0) = \sum_{p} \operatorname{ind}_p(V_1) . $$ {#eq:oint-index-sum}
:::

Với $m = 0$, cả hai tổng đều là số điểm. Cho $m \geq 1$, và cố định một chuẩn trên các không gian $T_xM$ lấy từ một mêtric Riemann.

::: proof (Bước 1. Các trường trơn có không điểm không suy biến)
Đặt $V_t = (1 - t)V_0 + tV_1$. Tập các không điểm của $V_t$ với mọi $t \in [0, 1]$ là một tập compact trong $M \times [0, 1]$, và nó không gặp $\partial M \times [0, 1]$. Vậy có một tập compact $K \subset M \setminus \partial M$ mà phần trong của nó chứa mọi không điểm này và chứa cả các quả cầu đóng nhỏ rời nhau $B_i$ quanh các không điểm của $V_0$, và tương tự đối với $V_1$. Lấy $\delta > 0$ nhỏ hơn $|V_t|$ ở bên ngoài phần trong của $K$, nhỏ hơn $|V_0|$ ở bên ngoài phần trong của các quả cầu của nó, và nhỏ hơn $|V_1|$ ở bên ngoài phần trong của các quả cầu của nó.

Hãy xấp xỉ $V_0$ trong các bản đồ và ghép các mảnh lại bằng một phân hoạch đơn vị. Ta được một trường trơn $W$ với $|W - V_0| < \delta/2$. Trong một bản đồ quanh $B_i$, cho $c$ là một giá trị chính quy nhỏ của $W$, và cho $\beta$ là một hàm bướu bằng $1$ ở gần $B_i$ và bằng $0$ ở bên ngoài một quả cầu lớn hơn một chút. Ở đó hãy thay $W$ bằng $W - \beta c$, với mỗi $i$. Nếu các giá trị $c$ nhỏ thì trường mới $W_0$ thỏa mãn $|W_0 - V_0| < \delta$. Các không điểm của nó nằm bên trong các quả cầu $B_i$, và chúng không suy biến. Theo đồng luân $(1 - t)V_0 + tW_0$ trên $\partial B_i$ và @lem:oint-direction, các chỉ số của $W_0$ trong $B_i$ có tổng bằng chỉ số của $V_0$ tại tâm. Bằng cách tương tự, ta được $W_1$ từ $V_1$. Ở bên ngoài phần trong của $K$, trường $W_t = (1 - t)W_0 + tW_1$ khác $V_t$ một lượng nhỏ hơn $\delta$, nên nó không có không điểm ở đó.
:::

::: proof (Bước 2. Các không điểm của một đồng luân tạo thành một đường cong)
Đặt $U = M \setminus \partial M$ và $X = U \times [0, 1]$. Nhờ một phủ hữu hạn của $K$ bằng các bản đồ, có các trường trơn $w_1, \dots, w_r$ có giá compact trong $U$ và sinh ra $T_xM$ tại mỗi $x \in K$. Với $s$ trong một quả cầu nhỏ $S \subset \mathbb{R}^r$ quanh $\mathbf{0}$, đặt
$$ F(x, t, s) = W_t(x) + t(1 - t) \sum_i s_i w_i(x) \in T_xM . $$ {#eq:oint-field-family}
Khi $S$ đủ nhỏ, các không điểm của $F$ có $x \in K$. Một không điểm của một trường là một điểm tại đó trường, xem như một ánh xạ vào $TU$, gặp lát cắt không. Không điểm này không suy biến khi và chỉ khi trường hoành với lát cắt không tại đó. Vậy $F$ hoành với lát cắt không khi $t = 0$ và khi $t = 1$. Khi $0 < t < 1$, nó cũng hoành, vì các đạo hàm theo các hướng $s_i$ sinh ra $T_xM$. Theo @thm:trnv-parametric, có một $s$ sao cho $F_s = F(\cdot, \cdot, s) \colon X \to TU$ hoành với lát cắt không, trên $X$ và trên $\partial X$. Theo @thm:trnv-preimage-boundary, tập không điểm $L$ của nó là một đa tạp có số chiều $1$ với $\partial L = L \cap \partial X$. Tập này là một tập con đóng của $K \times [0, 1]$, nên nó compact.
:::

::: proof (Bước 3. Dấu mà không cần định hướng của $M$)
Cho $q = (x, t) \in L$. Trong một bản đồ, đạo hàm của $F_s$ tại $q$ là một ánh xạ $D$ từ $T_xM \oplus \mathbb{R} \partial_t$ lên $T_xM$ với hạt nhân $T_qL$. Nó không phụ thuộc vào bản đồ vì $F_s(q) = \mathbf{0}$. Chọn một định hướng của $T_xM$. Như trong @def:oint-preimage-orientation, $D$ định hướng mỗi phần bù $H$ của $T_qL$, và ta định hướng $T_qL$ bằng $H \oplus T_qL = T_xM \oplus \mathbb{R}\partial_t$. Định hướng kia của $T_xM$ làm đổi định hướng của $H$ và định hướng của tổng, nên định hướng của $T_qL$ giữ nguyên. Đây là lý do $M$ không cần định hướng được. Vậy $L$ là một đa tạp compact có định hướng, có số chiều $1$.

Tại một điểm đầu mút $q$ của $L$, cho $A$ là đạo hàm của $W_1$ hoặc $W_0$ tại $x$, và cho $e$ là một vectơ dương của $T_qL$. Ta có thể lấy $H = T_xM$ với $D|_H = A$. Vậy $H$ có định hướng của $T_xM$ khi và chỉ khi $\det A > 0$, và $dt(e)$ có dấu của $\det A$, tức là chỉ số của $x$. Tại $t = 1$ vectơ $\partial_t$ hướng ra ngoài $X$, và tại $t = 0$ nó hướng vào trong $X$. Vậy $q$ có dấu $\operatorname{ind}_x(W_1)$ hoặc $-\operatorname{ind}_x(W_0)$ khi xem nó là một điểm của $\partial L$. Theo @eq:oint-sum-zero, hai tổng các chỉ số bằng nhau, và Bước 1 cho ta khẳng định đối với $V_0$ và $V_1$.
:::

Nếu $M$ không có biên thì tổng là như nhau với mọi trường có hữu hạn không điểm. Đó là một số gắn với $M$. Các ví dụ gợi ý đó là số nào: $2$ với mặt cầu và $0$ với mặt xuyến. Nếu $M$ là một miền compact trong $\mathbb{R}^m$ thì theo @lem:oint-direction, tổng là bậc của $V/|V|$ trên $\partial M$.

::: check chk:oint-index
1. Chỉ số của không điểm của $-V$ là gì nếu $V$ có chỉ số $i$ trên một đa tạp có số chiều $m$?
2. Một trường trên đĩa đóng bằng $z^3$ trên đường tròn đơn vị và chỉ có các không điểm không suy biến. Số không điểm nhỏ nhất có thể là bao nhiêu? Hãy cho một ví dụ.
3. Trường $z^2$ trên $\mathbb{C}$ được viết theo tọa độ $w = 1/z$ ở gần $z = \infty$. Ta được trường nào, và trường đó có không điểm tại $w = 0$ không? Ở đây một trường $a(z)\partial_z$ trở thành $-w^2 a(1/w) \partial_w$.
:::
