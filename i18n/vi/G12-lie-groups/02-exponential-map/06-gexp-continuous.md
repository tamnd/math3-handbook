---
title: "Các đồng cấu liên tục"
source: content/G12-lie-groups/02-exponential-map/06-gexp-continuous.md
source_hash: "0cd85c6b"
translator: agent
reviewed_by: ""
---

Một ánh xạ liên tục $f \colon \mathbb{R} \to \mathbb{R}$ có thể không có đạo hàm tại điểm nào cả. Nếu thêm $f(s + t) = f(s) + f(t)$ thì $f(t) = f(1) t$: trước hết điều này đúng với $t$ hữu tỉ, rồi đúng với mọi $t$ do tính liên tục. Điều tương tự xảy ra với mọi nhóm Lie. Tích biến tính liên tục thành tính trơn.

::: theorem thm:gexp-continuous-smooth (Các đồng cấu liên tục thì trơn) {lean="none: chứng minh cần ánh xạ mũ của một nhóm Lie, mà Mathlib không có"}
Cho $F \colon G \to H$ là một đồng cấu liên tục giữa các nhóm Lie. Khi đó $F$ trơn.
:::

::: proof
*Bước 1: căn bậc hai trong $H$.* Lấy một chuẩn trên đại số Lie $\mathfrak{h}$ của $H$ và $\rho > 0$ sao cho $\exp$ là một phép đồng phôi từ quả cầu mở $B_{2\rho}$ lên một tập mở. Cho $V = \exp B_\rho$. Ta khẳng định rằng mỗi $\exp X$ với $X \in B_\rho$ có đúng một căn bậc hai trong $V$, là $\exp \frac{1}{2} X$. Cho $\exp K$ với $K \in B_\rho$ là một căn bậc hai. Khi đó $\exp 2K = \exp X$, và cả $2K$ và $X$ nằm trong $B_{2\rho}$. Vậy $2K = X$.

*Bước 2: trường hợp $G = \mathbb{R}$.* Cho $\gamma \colon \mathbb{R} \to H$ là một đồng cấu liên tục. Chọn $t_0 > 0$ với $\gamma(t) \in V$ khi $|t| \le t_0$, và cho $\gamma(t_0) = \exp(t_0 X)$ với $t_0 X \in B_\rho$. Phần tử $\gamma(t_0/2)$ nằm trong $V$ và là một căn bậc hai của $\gamma(t_0)$, nên nó là $\exp(t_0 X/2)$. Theo quy nạp, $\gamma(t_0/2^m) = \exp(t_0 X/2^m)$, và do đó $\gamma(t) = \exp(tX)$ với mọi $t = t_0 k/2^m$ có $k \in \mathbb{Z}$ và $m \ge 0$. Các số này trù mật trong $\mathbb{R}$. Do tính liên tục, $\gamma(t) = \exp(tX)$ với mọi $t$.

*Bước 3: trường hợp tổng quát.* Cho $E_1, \dots, E_n$ là một cơ sở của $\mathfrak{g}$. Theo Bước 2 có $Y_i \in \mathfrak{h}$ với $F(\exp tE_i) = \exp(tY_i)$ với mọi $t$. Vậy
$$ F\big( \exp(x_1 E_1) \cdots \exp(x_n E_n) \big) = \exp(x_1 Y_1) \cdots \exp(x_n Y_n) . $$ {#eq:gexp-second-kind-hom}
Vế phải trơn theo $x$. Theo @prop:gexp-coordinates, các $x_i$ là tọa độ trên một lân cận $U$ của $e$, nên $F$ trơn trên $U$. Với $g \in G$ và $u \in U$, $F(gu) = F(g) F(u)$, nên $F$ trơn trên $gU$.
:::

::: example ex:gexp-circle-homs (Các đồng cấu của đường tròn)
Cho $F \colon S^1 \to S^1$ là một đồng cấu liên tục. Khi đó $t \mapsto F(e^{it})$ là một đồng cấu liên tục $\mathbb{R} \to S^1$, nên nó là $e^{ict}$ với một $c \in \mathbb{R}$ nào đó. Giá trị của nó tại $2\pi$ là $1$, nên $c \in \mathbb{Z}$. Các đồng cấu liên tục $S^1 \to S^1$ là các lũy thừa $z \mapsto z^c$ với $c \in \mathbb{Z}$.
:::

::: corollary cor:gexp-unique-smooth (Một cấu trúc trơn) {lean="none: chứng minh cần ánh xạ mũ của một nhóm Lie, mà Mathlib không có"}
Một [[topological-group|nhóm tôpô]] có nhiều nhất một cấu trúc trơn làm cho nó thành một nhóm Lie với tôpô đã cho.
:::

::: proof
Cho $G_1$ và $G_2$ là các nhóm Lie ứng với hai cấu trúc như vậy. Ánh xạ đồng nhất $G_1 \to G_2$ là một đồng cấu, và nó liên tục theo cả hai chiều. Theo định lý, nó là một vi phôi.
:::

Với các đa tạp không có tích, điều này sai: đường thẳng có các cấu trúc trơn khác, chẳng hạn với bản đồ $t^3$ (@prop:smf-cube-root). Trong cấu trúc đó, phép cộng không trơn tại $(0, 0)$, vì nó trở thành $(u^{1/3} + v^{1/3})^3$. Trong hệ quả, tôpô phải được cho trước. Xem như các nhóm không có tôpô, $\mathbb{R}$ và $\mathbb{R}^2$ đẳng cấu: theo tiên đề chọn, cả hai là các không gian vectơ trên $\mathbb{Q}$ với các cơ sở có cùng lực lượng.

::: pitfall pit:gexp-abstract-homs (Các đồng cấu không liên tục)
Một đồng cấu giữa các nhóm trừu tượng nằm dưới không nhất thiết liên tục. Một cơ sở của $\mathbb{R}$ trên $\mathbb{Q}$ cho các ánh xạ cộng tính $\mathbb{R} \to \mathbb{R}$ không có dạng $t \mapsto ct$. @exr:gexp-borel chứng minh rằng không ánh xạ nào như vậy đo được Borel.
:::

::: check chk:gexp-continuous
1. Tìm mọi đồng cấu liên tục từ $\mathbb{R}$ đến nhóm $\mathbb{R}_{>0}$ các số dương với phép nhân.
2. Bước 2 dùng tính liên tục của $\gamma$ ở đâu? Hãy nêu hai chỗ.
3. Có phải mỗi đồng cấu liên tục $\mathbb{R}^2 \to S^1$ đều trơn không? Hãy liệt kê chúng.
:::
