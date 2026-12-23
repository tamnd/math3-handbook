---
title: "Các dạng bậc cao hơn"
source: content/G8-riemannian-geometry/12-bochner-method/07-boch-forms.md
source_hash: "50eba1d7"
translator: agent
reviewed_by: ""
---

Với các $1$-dạng, số hạng độ cong là $\operatorname{Ric}$. Với các $k$-dạng, cái gì thay thế nó? Chính chứng minh trên cho một câu trả lời, và toán tử độ cong của Mục 4.4 làm cho câu trả lời này dễ đọc.

## Số hạng độ cong

Mỗi $\Xi \in \Lambda^2 T_pM$ tác động lên $T_pM$ như một ánh xạ phản đối xứng, và tác động lên các dạng theo quy tắc tích:
$$ (x \wedge y) w = \langle y, w \rangle x - \langle x, w \rangle y , \qquad (\Xi\omega)(Y_1, \dots, Y_k) = -\sum_j \omega(Y_1, \dots, \Xi Y_j, \dots, Y_k) . $$ {#eq:boch-action}
Khi đó $\langle \Xi w, z \rangle = \langle \Xi, z \wedge w \rangle$. Vậy @eq:rcur-operator nói rằng $R(x, y) = \hat{R}(x \wedge y)$, xem như các ánh xạ của $T_pM$ và của các dạng. Trên các dạng, $\Xi$ cũng phản đối xứng, và
$$ (e_a \wedge e_b) \omega = e^a \wedge i_{e_b}\omega - e^b \wedge i_{e_a}\omega , $$ {#eq:boch-basis-action}
vì cả hai vế đều thỏa mãn quy tắc tích và trùng nhau trên các $1$-dạng.

::: proposition prop:boch-forms (Công thức Weitzenböck cho các $k$-dạng)
Với mỗi $k$-dạng $\omega$, ta có
$$ \Delta_H\omega = \nabla^*\nabla\omega + \mathcal{R}(\omega) , \qquad \mathcal{R}(\omega) = \sum_{i,j} e^i \wedge i_{e_j} \big( R(e_j, e_i)\omega \big) . $$ {#eq:boch-forms}
Cho $\Xi_\alpha$ là một cơ sở trực chuẩn của $\Lambda^2 T_pM$ với $\hat{R} \, \Xi_\alpha = \lambda_\alpha \Xi_\alpha$. Khi đó tại $p$, ta có
$$ \langle \mathcal{R}(\omega), \omega \rangle = \sum_\alpha \lambda_\alpha \, |\Xi_\alpha\omega|^2 . $$ {#eq:boch-operator-term}
:::

::: proof
Lấy một khung song song tại $p$. Theo @lem:boch-d và @eq:boch-codifferential, ta có
$$ d\delta\omega = -\sum_{i,j} e^i \wedge i_{e_j} \nabla^2_{ij}\omega , \qquad \delta d\omega = -\sum_{i,j} i_{e_j} \big( e^i \wedge \nabla^2_{ji}\omega \big) . $$
Vì $i_{e_j}(e^i \wedge \beta) = \delta_{ij}\beta - e^i \wedge i_{e_j}\beta$, nên tổng thứ hai là $\nabla^*\nabla\omega + \sum e^i \wedge i_{e_j} \nabla^2_{ji}\omega$. Theo @eq:boch-commute, tổng của cả hai chính là @eq:boch-forms.

Trong $\mathcal{R}(\omega)$, hoán đổi $i$ và $j$ rồi lấy trung bình. Theo @eq:boch-basis-action, ta có
$$ \mathcal{R}(\omega) = \tfrac12 \sum_{i,j} (e_i \wedge e_j) \hat{R}(e_j \wedge e_i) \omega = -\sum_{i<j} (e_i \wedge e_j) \hat{R}(e_i \wedge e_j) \omega = -\sum_\alpha \Xi_\alpha \hat{R}(\Xi_\alpha) \omega . $$ {#eq:boch-casimir}
Bước cuối đúng vì tổng trên một cơ sở trực chuẩn của $\Lambda^2 T_pM$ không phụ thuộc vào cơ sở. Vậy $\langle \mathcal{R}(\omega), \omega \rangle = -\sum \lambda_\alpha \langle \Xi_\alpha\Xi_\alpha\omega, \omega \rangle$, và $\Xi_\alpha$ phản đối xứng.
:::

Với $k = 1$, @eq:boch-forms chính là @eq:boch-weitzenbock, theo @eq:boch-ricci-term. Trên mặt cầu đơn vị, $\hat{R} = 1$. Khi đó @eq:boch-casimir có một giá trị đơn giản. Áp dụng $e_a \wedge e_b$ hai lần lên $e^1 \wedge \dots \wedge e^k$. Nếu có đúng một trong hai số $a, b$ nằm trong $1, \dots, k$, thì kết quả là $-e^1 \wedge \dots \wedge e^k$. Nếu không, kết quả là $0$. Có $k(n-k)$ cặp thuộc loại thứ nhất, nên
$$ -\sum_\alpha \Xi_\alpha\Xi_\alpha\omega = k(n-k) \, \omega , \qquad \sum_\alpha |\Xi_\alpha\omega|^2 = k(n-k) \, |\omega|^2 $$ {#eq:boch-sphere-term}
với mọi $k$-dạng. Vậy $\mathcal{R}(\omega) = k(n-k)\omega$ trên $S^n$. Với $k = 1$, đây là $\operatorname{Ric} = n - 1$.

## Toán tử độ cong dương

::: theorem thm:boch-meyer (Meyer; Gallot và Meyer)
Cho $M$ là một đa tạp Riemann compact liên thông có số chiều $n$, và toán tử độ cong của nó không có trị riêng âm tại bất kỳ điểm nào.

1. Mỗi dạng điều hòa là song song. Vậy $\dim \mathcal{H}^k(M) \le \binom{n}{k}$ và $b_k(M) \le \binom{n}{k}$.
2. Nếu mọi trị riêng đều dương tại một điểm, thì $\mathcal{H}^k(M) = 0$ và $b_k(M) = 0$ với $0 < k < n$.
:::

Cũng như trước, các khẳng định về $b_k$ dùng phần chỉ được phát biểu của @thm:boch-hodge.

::: proof
Giả sử $\Delta_H\omega = 0$. Lấy tích trong của @eq:boch-forms với $\omega$ rồi lấy tích phân. Theo @prop:boch-rough và @eq:boch-operator-term, ta có
$$ \int_M |\nabla\omega|^2 \, dV_g + \int_M \sum_\alpha \lambda_\alpha |\Xi_\alpha\omega|^2 \, dV_g = 0 . $$ {#eq:boch-meyer}
Cả hai hàm dưới dấu tích phân đều $\ge 0$, nên $\omega$ song song và hàm thứ hai bằng $0$ khắp nơi. Giá trị tại một điểm xác định một dạng song song. Tại điểm của phần 2, mọi $\lambda_\alpha > 0$, nên mọi $\Xi_\alpha\omega = 0$. Theo @eq:boch-sphere-term, $k(n-k)|\omega|^2 = 0$ ở đó. Vậy $\omega = 0$ tại điểm này, và do đó khắp nơi.
:::

Điều kiện này mạnh hơn một điều kiện về dấu của $K$. Với $x, y$ trực chuẩn, ta có $K(x, y) = \langle \hat{R}(x \wedge y), x \wedge y \rangle$. Vậy $\hat{R} > 0$ kéo theo $K > 0$. Điều ngược lại là sai, và không gian xạ ảnh phức cho thấy $K > 0$ không đủ cho phần 2.

::: example ex:boch-cpn (Không gian xạ ảnh phức)
Cho $J$ là phép nhân với $i$ trên các không gian tiếp xúc của $\mathbb{C}P^n$, $n \ge 2$, với $1 \le K \le 4$. Với một cơ sở trực chuẩn $e_1, Je_1, \dots, e_n, Je_n$, đặt $\Omega = \sum e_j \wedge Je_j$ và $J(x \wedge y) = Jx \wedge Jy$. Toán tử độ cong là
$$ \hat{R}(\xi) = \xi + J\xi + 2 \langle \xi, \Omega \rangle \Omega . $$ {#eq:boch-cpn}
Thật vậy, $\langle x \wedge y, \Omega \rangle = \langle Jx, y \rangle$, nên vế phải cho $K = 1 + \langle Jx, y \rangle^2 + 2\langle Jx, y \rangle^2$, như trong @cor:rcur-cpn. Với $a_{xy} = \langle Jx, y \rangle$, hai số hạng cuối cho $a_{xz}a_{yw} - a_{xw}a_{yz} + 2a_{xy}a_{zw}$, và tổng của biểu thức này trên các hoán vị vòng quanh của $x, y, w$ bằng $0$. Vậy đồng nhất thức Bianchi thứ nhất đúng, và @prop:rcur-sectional-determines cho đẳng thức.

Trên $\Lambda^2$, ta có $J^2 = 1$. Do đó $\hat{R}$ bằng $0$ ở những chỗ $J\xi = -\xi$, chẳng hạn với $\xi = e_1 \wedge e_2 - Je_1 \wedge Je_2$. Nó bằng $2$ ở những chỗ $J\xi = \xi$ và $\xi \perp \Omega$, và bằng $2n + 2$ trên $\Omega$. Với $\mathbb{C}P^2$, các trị riêng là $0, 0, 2, 2, 2, 6$. Vậy $\hat{R}$ chỉ không âm, mặc dù $K \ge 1$.

Có một $2$-dạng song song, là $\omega(X, Y) = \langle JX, Y \rangle$. Ánh xạ $[z_0 : z'] \mapsto [z_0 : -z']$ là một phép đẳng cự có một điểm bất động $p$, nó bảo toàn $\omega$, và nó tác động lên $T_p$ như $-1$. Vậy $(\nabla\omega)_p$, một dạng theo ba vectơ, bằng $-(\nabla\omega)_p$, và do đó bằng $0$. Nhóm đẳng cự tác động bắc cầu, nên $\nabla\omega = 0$. Các lũy thừa $\omega, \omega \wedge \omega, \dots, \omega^n$ song song, nên chúng điều hòa, và $\omega^n \ne 0$. Do đó $b_{2j}(\mathbb{C}P^n) \ge 1$ với $0 \le j \le n$, theo @prop:boch-shortest. Kết hợp với @thm:boch-meyer, ta thấy không có mêtric nào trên $\mathbb{C}P^n$, $n \ge 2$, có một toán tử độ cong không âm khắp nơi và dương tại một điểm.
:::

Vậy không thể làm yếu giả thiết trong phần 2 thành $K > 0$. Nhưng có thể làm yếu nó theo một cách khác. Petersen và Wink chứng minh rằng $b_k = 0$ với $1 \le k \le \frac{n}{2}$ nếu tổng của $n - k$ trị riêng nhỏ nhất là dương (@exr:boch-lowest).

::: check chk:boch-forms
1. Tìm $\mathcal{R}(\omega)$ với $k = n$. Dùng @eq:boch-operator-term.
2. Tìm các $2$-dạng điều hòa của $S^2 \times S^2$. So sánh với cận của @thm:boch-meyer.
3. Trên $S^1 \times S^3$ có thể có một mêtric như trong phần 2 của @thm:boch-meyer không?
:::
