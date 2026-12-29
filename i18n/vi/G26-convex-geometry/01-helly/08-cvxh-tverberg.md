---
title: "Màu sắc và định lý Tverberg"
source: content/G26-convex-geometry/01-helly/08-cvxh-tverberg.md
source_hash: "68b877fb"
translator: agent
reviewed_by: ""
---

Định lý Radon cắt $n + 2$ điểm thành hai phần có các bao lồi cắt nhau. Định lý Tverberg cắt nhiều điểm hơn thành $r$ phần. Ta chứng minh nó bằng một dạng tô màu của định lý Carathéodory.

## Định lý Carathéodory tô màu

Tô các điểm của $A_0, \dots, A_n \subseteq \mathbb{R}^n$ bằng $n + 1$ màu. Một tập cầu vồng có đúng một điểm của mỗi màu. Trong @fig:cvxh-colourful, bao lồi của mỗi lớp ba điểm cùng màu chứa gốc tọa độ. Trong $27$ tam giác cầu vồng, có đúng $9$ tam giác chứa gốc tọa độ.

::: figure fig:cvxh-colourful {fig=g26-cvxh-colourful width=0.6}
Ba tam giác có ba màu, mỗi tam giác chứa gốc tọa độ ở bên trong. Tam giác cầu vồng nét đậm chứa gốc tọa độ, còn tam giác nét đứt thì không.
:::

::: theorem thm:cvxh-colourful (Định lý Carathéodory tô màu) {lean="none: chúng tôi không tìm thấy dạng nào của nó trong Mathlib"}
Cho $A_0, \dots, A_n \subseteq \mathbb{R}^n$, và cho $q \in \operatorname{conv} A_i$ với mỗi $i$. Khi đó có các điểm $a_i \in A_i$ với $q \in \operatorname{conv}\{a_0, \dots, a_n\}$.
:::

Đây là **định lý Carathéodory tô màu**. Với $A_0 = \dots = A_n = A$, nó cho @thm:cvxh-caratheodory trong $\mathbb{R}^n$.

::: proof
Dời $q$ về $0$. Theo @thm:cvxh-caratheodory có các tập hữu hạn $B_i \subseteq A_i$ với $0 \in \operatorname{conv} B_i$. Có hữu hạn cách chọn $b_0 \in B_0, \dots, b_n \in B_n$. Mỗi cách chọn cho một tập cầu vồng $R = \{b_0, \dots, b_n\}$, và một số $b_i$ có thể trùng nhau. Mỗi $\operatorname{conv} R$ là tập compact theo @cor:cvxh-hull-compact. Lấy một cách chọn có khoảng cách $\delta$ từ $0$ đến $\operatorname{conv} R$ nhỏ nhất, và giả sử $\delta > 0$.

Gọi $p$ là điểm của $\operatorname{conv} R$ gần $0$ nhất. Theo @prop:cvxh-nearest, $\langle p, y \rangle \ge |p|^2$ với mọi $y \in \operatorname{conv} R$. Viết $p = \sum_i \lambda_i b_i$ với $\lambda_i \ge 0$ và $\sum_i \lambda_i = 1$. Trung bình của các số $\langle p, b_i \rangle$ với các trọng số $\lambda_i$ là $|p|^2$, và không số nào nhỏ hơn $|p|^2$. Vậy mỗi $b_i$ với $\lambda_i > 0$ nằm trong siêu phẳng $H = \{x : \langle p, x \rangle = |p|^2\}$. Khi đó $p \in \operatorname{conv}(R \cap H)$, và $\operatorname{aff}(R \cap H)$ có số chiều nhiều nhất là $n - 1$. Theo @thm:cvxh-caratheodory, $p$ là một tổ hợp lồi của nhiều nhất $n$ điểm của $R$. Với mỗi điểm trong số này, ta cố định một chỉ số $i$ với $b_i$ bằng điểm đó. Còn lại ít nhất một chỉ số $j$, và $p \in \operatorname{conv}\{b_i : i \ne j\}$.

Vì $0 \in \operatorname{conv} B_j$ và $\langle p, 0 \rangle = 0$, có một $b \in B_j$ với $\langle p, b \rangle \le 0$. Đặt $b$ vào chỗ của $b_j$. Bao lồi của tập cầu vồng mới chứa $p$ và $b$. Với $0 < t \le 1$,
$$|p + t(b - p)|^2 = |p|^2 + 2t\langle p, b - p \rangle + t^2|b - p|^2,$$
và $\langle p, b - p \rangle \le -|p|^2 < 0$. Với $t$ nhỏ, giá trị này nhỏ hơn $\delta^2$, điều này mâu thuẫn với tính nhỏ nhất của khoảng cách. Vậy $\delta = 0$, và $0 \in \operatorname{conv} R$ vì bao lồi này là tập đóng.
:::

## Định lý Tverberg

Một phân hoạch của các điểm $x_1, \dots, x_N$ thành $r$ phần là một phân hoạch Tverberg nếu các bao lồi của các phần có một điểm chung. Bảy điểm
$$x_1 = (1, 5),\ x_2 = (2, 2),\ x_3 = (4, 1),\ x_4 = (6, 1),\ x_5 = (6, 4),\ x_6 = (5, 6),\ x_7 = (4, 7)$$
của @fig:cvxh-tverberg có các phần $\{x_1, x_4, x_6\}$, $\{x_2, x_5\}$ và $\{x_3, x_7\}$. Điểm $(4, 3)$ nằm trong cả ba bao lồi:
$$(4, 3) = \tfrac{1}{2}x_2 + \tfrac{1}{2}x_5 = \tfrac{2}{3}x_3 + \tfrac{1}{3}x_7 = \tfrac{1}{21}(8x_1 + 11x_4 + 2x_6).$$
Với tổng cuối, $8 + 66 + 10 = 84 = 4 \cdot 21$ và $40 + 11 + 12 = 63 = 3 \cdot 21$.

::: figure fig:cvxh-tverberg {fig=g26-cvxh-tverberg width=0.5}
Bảy điểm của mặt phẳng chia thành ba phần: một tam giác và hai đoạn thẳng. Ba bao lồi cắt nhau tại điểm $(4, 3)$.
:::

::: theorem thm:cvxh-tverberg (Định lý Tverberg) {lean="none: chúng tôi không tìm thấy dạng nào của nó trong Mathlib"}
Cho $r \ge 1$ và $N = (r - 1)(n + 1) + 1$. Mọi bộ điểm $x_1, \dots, x_N$ của $\mathbb{R}^n$, cho phép lặp lại, có một phân hoạch của các chỉ số thành $r$ phần khác rỗng $I_1, \dots, I_r$ sao cho các tập $\operatorname{conv}\{x_i : i \in I_j\}$ có một điểm chung.
:::

Đây là **định lý Tverberg**. Với $r = 1$ định lý là hiển nhiên, và với $r = 2$ nó là @thm:cvxh-radon, vì $N = n + 2$.

Chứng minh có bốn bước.

1. Nâng mỗi $x_i$ thành $y_i = (x_i, 1)$ trong $\mathbb{R}^{n + 1}$.
2. Chọn $r$ vectơ $w_j$ trong $\mathbb{R}^{r - 1}$ sao cho các hệ thức tuyến tính duy nhất giữa chúng có các hệ số bằng nhau.
3. Áp dụng @thm:cvxh-colourful cho $N$ lớp $\{y_i \otimes w_j : 1 \le j \le r\}$.
4. Đọc các phần và điểm chung từ cách chọn theo màu.

::: proof
Cho $r \ge 2$. Với $y \in \mathbb{R}^{n + 1}$ và $w \in \mathbb{R}^{r - 1}$, gọi $y \otimes w$ là ma trận có các phần tử $y_k w_l$. Ta xem các ma trận này là các điểm của $\mathbb{R}^m$ với $m = (n + 1)(r - 1) = N - 1$. Ánh xạ $(y, w) \mapsto y \otimes w$ tuyến tính theo từng biến. Gọi $e_1, \dots, e_{r - 1}$ là cơ sở chính tắc, $w_j = e_j$ với $j < r$ và $w_r = -(e_1 + \dots + e_{r - 1})$. Nếu $\sum_j c_j w_j = 0$, thì $\sum_{j < r}(c_j - c_r)e_j = 0$, nên mọi $c_j$ bằng nhau.

Đặt $A_i = \{y_i \otimes w_j : 1 \le j \le r\}$ với $i = 1, \dots, N$. Vì $\sum_j w_j = 0$, trung bình cộng của $A_i$ là $y_i \otimes 0 = 0$, nên $0 \in \operatorname{conv} A_i$. Đây là $m + 1$ tập trong $\mathbb{R}^m$. Theo @thm:cvxh-colourful có các chỉ số $j(i)$ và các số $\lambda_i \ge 0$ với $\sum_i \lambda_i = 1$ và
$$0 = \sum_{i = 1}^{N} \lambda_i\, y_i \otimes w_{j(i)} = \sum_{j = 1}^{r} z_j \otimes w_j, \quad z_j = \sum_{i \in I_j} \lambda_i y_i,$$
trong đó $I_j = \{i : j(i) = j\}$. Với mỗi hàng $k$, đẳng thức này nói rằng $\sum_j (z_j)_k w_j = 0$, nên các số $(z_j)_k$ không phụ thuộc vào $j$. Do đó $z_1 = \dots = z_r$.

Tọa độ cuối của $z_j$ là $s = \sum_{i \in I_j} \lambda_i$, như nhau với mọi $j$. Tổng theo $j$ là $rs = 1$, nên $s = 1/r > 0$. Vậy không có phần $I_j$ nào rỗng. $n$ tọa độ đầu của $r z_j$ cho cùng một điểm
$$p = \sum_{i \in I_j} r\lambda_i\, x_i \in \operatorname{conv}\{x_i : i \in I_j\}$$
với mọi $j$, vì các trọng số $r\lambda_i$ với $i \in I_j$ có tổng bằng $1$.
:::

Trong ví dụ, $n = 2$, $r = 3$ và $N = 7$. Hàm `Tverberg` trong `examples/G26/helly/helly.go` thử lần lượt các phân hoạch và kiểm tra các đỉnh của phần chung. Nó tìm được phân hoạch ở trên. Với chỉ sáu điểm đầu, nó không tìm được phân hoạch nào thành ba phần.

Một điểm chung $p$ của $r$ bao lồi có độ sâu ít nhất là $r$. Thật vậy, một nửa không gian đóng $H$ với $p \in H$ cắt mọi phần, vì nếu không thì nửa không gian mở bên ngoài $H$ chứa bao lồi của phần đó và chứa $p$. Với $N$ điểm, số $r = \lceil N/(n + 1) \rceil$ thỏa $(r - 1)(n + 1) + 1 \le N$. Áp dụng định lý Tverberg cho $(r - 1)(n + 1) + 1$ điểm trong số đó, và đặt các điểm còn lại vào các phần tùy ý. Các bao lồi chỉ lớn lên, nên chúng vẫn có một điểm chung. Điều này cho một chứng minh thứ hai của @thm:cvxh-centerpoint.

::: check chk:cvxh-tverberg

1. Cắt các số $1, 2, 3, 4, 5$ trên đường thẳng thành ba phần có các bao lồi có một điểm chung.
2. Cho $A_0 = \{-2, 1\}$ và $A_1 = \{-1, 3\}$ trong $\mathbb{R}$. Những cặp cầu vồng nào có bao lồi chứa $0$?
3. Trong chứng minh, vì sao điều kiện $s > 0$ là quan trọng?
:::
