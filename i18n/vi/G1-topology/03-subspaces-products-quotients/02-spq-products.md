---
title: Tích
source: content/G1-topology/03-subspaces-products-quotients/02-spq-products.md
source_hash: "4f409d68"
translator: agent
reviewed_by: ""
---

Mặt phẳng là tích $\mathbb{R} \times \mathbb{R}$, và các tập mở của nó là các hợp của những hình chữ nhật mở. Tổng quát, với các không gian $X$ và $Y$, các tập $U \times V$ với $U$ mở trong $X$ và $V$ mở trong $Y$ tạo thành một cơ sở trên $X \times Y$ theo @thm:tsp-basis-criterion, vì chúng phủ $X \times Y$ và
$$ (U \times V) \cap (U' \times V') = (U \cap U') \times (V \cap V') . $$
Tôpô mà chúng sinh ra là tôpô tích của $X \times Y$. Với một họ các nhân tử, ta định nghĩa nó qua các phép chiếu.

::: definition def:spq-product (Tôpô tích)
Cho $(X_i)_{i \in I}$ là một họ các không gian tôpô, cho $\prod_{i \in I} X_i$ là tập các họ $x = (x_i)_{i \in I}$ với $x_i \in X_i$, và cho $p_j(x) = x_j$ là các phép chiếu. **Tôpô tích** là tôpô đầu của các phép chiếu $p_j$. Tiền cơ sở của nó là họ các tập $p_j^{-1}(U_j)$ với $U_j$ mở trong $X_j$.
:::

::: lean def:spq-product
:::

Một giao hữu hạn của các tập trong tiền cơ sở là một tập $\prod_i U_i$ trong đó mỗi $U_i$ là mở và $U_i = X_i$ với mọi $i$ trừ hữu hạn chỉ số. Các tập này tạo thành một cơ sở. Vậy một tập mở cơ sở ràng buộc hữu hạn tọa độ và để các tọa độ còn lại tự do, như trong @fig:spq-product-basis (b). Với hai nhân tử, cơ sở là họ các tập $U \times V$, nên định nghĩa này khớp với định nghĩa ở trên.

::: figure fig:spq-product-basis {fig=g1-spq-product-basis width=0.95}
(a) Trong mặt phẳng, một hình chữ nhật mở $U \times V$ quanh $p$ nằm trong một hình tròn quanh $p$ và chứa một hình tròn nhỏ hơn, nên hình chữ nhật và hình tròn cho cùng các tập mở. (b) Một điểm $x$ của $\mathbb{R}^\omega$, vẽ thành một chấm trên mỗi bản sao của $\mathbb{R}$. Một tập mở cơ sở quanh $x$ ràng buộc các tọa độ $1$, $2$ và $4$ vào các khoảng và để các tọa độ còn lại tự do.
:::

Với các không gian mêtric, tôpô tích là tôpô của mêtric tích. Quả cầu của $d_\infty$ trong $X \times Y$ (@def:ms-product-metric) là tích của hai quả cầu, $B(x, r) \times B(y, r)$. Vậy mỗi tập mở của $d_\infty$ là một hợp của các tập cơ sở $U \times V$. Ngược lại, mỗi $U \times V$ là mở đối với $d_\infty$. Do đó $\mathbb{R}^n$ với tôpô thông thường của nó là tích của $n$ bản sao của $\mathbb{R}$.

Các phép chiếu là liên tục theo định nghĩa, và tôpô đầu có tính chất phổ dụng của @thm:tmap-initial-universal.

::: theorem thm:spq-product-universal (Ánh xạ vào một tích)
Một ánh xạ $f \colon Z \to \prod_i X_i$ là liên tục đúng khi mỗi tọa độ $f_i = p_i \circ f$ là liên tục.
:::

::: lean thm:spq-product-universal
:::

Vậy một ánh xạ vào $\mathbb{R}^n$ là liên tục khi $n$ tọa độ của nó liên tục. Nếu $f \colon Z \to X$ và $g \colon Z \to Y$ liên tục thì $z \mapsto (f(z), g(z))$ cũng vậy. Nếu $f \colon X \to X'$ và $g \colon Y \to Y'$ liên tục thì $f \times g \colon (x, y) \mapsto (f(x), g(y))$ cũng vậy, vì các tọa độ của nó là $f \circ p_1$ và $g \circ p_2$. Ánh xạ đường chéo $X \to X \times X$, $x \mapsto (x, x)$, là một phép nhúng: nghịch đảo của nó trên ảnh là thu hẹp của $p_1$.

Bao đóng và phép chiếu cũng hành xử tốt.

::: proposition prop:spq-product-closure (Bao đóng trong một tích)
Với các tập con $A_i \subseteq X_i$, bao đóng của $\prod_i A_i$ trong tích là $\prod_i \overline{A_i}$. Nói riêng, một tích của các tập đóng là đóng.
:::

::: lean prop:spq-product-closure
:::

@exr:spq-product-closure chứng minh điều này. Các phép chiếu gửi tập mở thành tập mở.

::: proposition prop:spq-projection-open (Phép chiếu là ánh xạ mở)
Mỗi phép chiếu $p_j \colon \prod_i X_i \to X_j$ là một ánh xạ mở.
:::

::: proof
Ảnh giữ nguyên các hợp, nên chỉ cần xét một tập mở cơ sở $W = \prod_i U_i$. Nếu có $U_i$ rỗng thì $W$ rỗng. Nếu không, $p_j(W) = U_j$, là một tập mở.
:::

::: lean prop:spq-projection-open
:::

Các phép chiếu không nhất thiết là ánh xạ đóng: phép chiếu của tập đóng $\{ xy = 1 \}$ của mặt phẳng là $\mathbb{R} \setminus \{ 0 \}$ (@ex:tmap-projection). Một tôpô thứ hai trên một tích cũng tự nhiên.

::: definition def:spq-box (Tôpô hộp)
**Tôpô hộp** trên $\prod_i X_i$ là tôpô có cơ sở gồm mọi tập $\prod_i U_i$ với mỗi $U_i$ mở trong $X_i$.
:::

::: lean def:spq-box
:::

Tôpô hộp mịn hơn tôpô tích, và hai tôpô trùng nhau khi $I$ hữu hạn. Với các tích vô hạn, tôpô hộp có quá nhiều tập mở, và tính chất phổ dụng không còn đúng. Cho $\mathbb{R}^\omega$ là tích của đếm được bản sao của $\mathbb{R}$, tức tập các dãy số thực.

::: proposition prop:spq-box-fails (Ánh xạ đường chéo và tôpô hộp)
Ánh xạ $d \colon \mathbb{R} \to \mathbb{R}^\omega$, $d(t) = (t, t, t, \dots)$, liên tục đối với tôpô tích nhưng không liên tục đối với tôpô hộp.
:::

::: proof
Mỗi tọa độ của $d$ là ánh xạ đồng nhất, nên $d$ liên tục đối với tôpô tích theo @thm:spq-product-universal. Hộp $B = \prod_{n \ge 1} (-1/n, 1/n)$ mở trong tôpô hộp và chứa $d(0)$. Với $t \ne 0$, lấy $n > 1/|t|$; khi đó $t \notin (-1/n, 1/n)$, nên $d(t) \notin B$, như trong @fig:spq-box. Do đó $d^{-1}(B) = \{ 0 \}$, tập này không mở trong $\mathbb{R}$.
:::

::: figure fig:spq-box {fig=g1-spq-box width=0.95}
Hộp $\prod_n (-1/n, 1/n)$ của $\mathbb{R}^\omega$, mỗi tọa độ $n$ một khoảng. Điểm $d(0.3) = (0.3, 0.3, \dots)$ nằm trong ba khoảng đầu tiên và ra khỏi hộp tại $n = 4$. Mỗi $d(t)$ với $t \ne 0$ ra khỏi hộp tại một $n$ nào đó.
:::

Các tọa độ của $d$ là liên tục, nên tôpô hộp không có tính chất phổ dụng. Đây là lý do tôpô tích là tôpô đúng, dù tôpô hộp trông đơn giản hơn. Chương 9 thêm một lý do thứ hai: tích của các không gian compact là compact trong tôpô tích.

::: check chk:spq-products
1. Mô tả các tập mở cơ sở của tích $S \times S$, trong đó $S$ là không gian Sierpiński với các tập mở $\varnothing$, $\{ 1 \}$ và $\{ 0, 1 \}$.
2. Chứng tỏ rằng phép cộng $\mathbb{R} \times \mathbb{R} \to \mathbb{R}$ liên tục đối với tôpô tích.
3. Tập $\{ (x_n) \in \mathbb{R}^\omega : |x_n| < 1 \text{ với mọi } n \}$ có mở trong tôpô tích không? Trong tôpô hộp thì sao?
:::
