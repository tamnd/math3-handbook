---
title: "Định lý"
source: content/G9-differential-topology/01-sard-theorem/04-msrd-theorem.md
source_hash: "1ced40a2"
translator: agent
reviewed_by: ""
---

::: theorem thm:msrd-morse-sard (Định lý Morse-Sard) {lean="none: Mathlib chỉ có định lý cho trường hợp hai số chiều bằng nhau (MeasureTheory.addHaar_image_eq_zero_of_det_fderivWithin_eq_zero)"}
Cho $M$ và $N$ là các đa tạp trơn có số chiều $m$ và $n$. Cho $f \colon M \to N$ là một ánh xạ thuộc lớp $C^k$ với một số nguyên $k \geq \max(m - n + 1, 1)$. Khi đó tập các giá trị tới hạn của $f$ có độ đo không trong $N$.
:::

Đây là **định lý Morse-Sard**. A. P. Morse chứng minh định lý cho các hàm và Sard chứng minh cho mọi $n$ [@morse1939; @sard1942]. Với các số chiều nhỏ, định lý cần các lớp sau.

| $m$ | $n = 1$ | $n = 2$ | $n = 3$ |
| --- | --- | --- | --- |
| $1$ | $C^1$ | $C^1$ | $C^1$ |
| $2$ | $C^2$ | $C^1$ | $C^1$ |
| $3$ | $C^3$ | $C^2$ | $C^1$ |
| $4$ | $C^4$ | $C^3$ | $C^2$ |

Hạng của $df_p$ tại một điểm tới hạn có thể là một số bất kỳ $r < n$ với $r \leq m$. Ta bắt đầu với $r = 0$ rồi đưa các hạng khác về trường hợp này.

## Các điểm có hạng không

::: proposition prop:msrd-rank-zero (Các điểm có vi phân bằng không) {lean="none: Mathlib không có định lý Morse-Sard cho hai số chiều khác nhau"}
Cho $m \geq n \geq 1$ và $k \geq m - n + 1$. Cho $U \subseteq \mathbb{R}^m$ là một tập mở, $f \colon U \to \mathbb{R}^n$ thuộc lớp $C^k$, và gọi $A$ là tập các điểm $p \in U$ với $Df(p) = 0$. Khi đó $f(A)$ có độ đo không.
:::

::: proof
Các đạo hàm riêng $\partial_j f^i$ thuộc lớp $C^{k-1}$ và triệt tiêu trên $A$. Áp dụng @lem:msrd-flat cho $A$ và số $k - 1 \geq 0$. Tập đếm được $A_0$ có ảnh đếm được. Cho $A_i$ là một mảnh khác cùng với phép nhúng $C^1$ $\psi \colon B \to U$ của một quả cầu có số chiều $d \leq m$. Cho $\varepsilon > 0$. Với hữu hạn hàm $\partial_j f^i$ có một $\delta > 0$ chung như trong @eq:msrd-flat. Cho $x, y \in B$ với $\psi(y) \in A_i$ và $|x - y| < \delta$. Ta lấy tích phân dọc theo đoạn thẳng từ $y$ đến $x$ như trong @eq:msrd-flat-integral, cho mỗi thành phần của $f$. Ta được
$$ |f(\psi(x)) - f(\psi(y))| \leq c \, \varepsilon |x - y|^k , $$ {#eq:msrd-rank-zero}
với một hằng số $c$ chỉ phụ thuộc vào $m$, $n$ và $\psi$. Vậy ánh xạ $f \circ \psi$ trên tập bị chặn $E = \psi^{-1}(A_i) \subseteq \mathbb{R}^d$ thỏa mãn giả thiết của @lem:msrd-cubes với số mũ $k$. Ta có
$$ kn - m \geq (m - n + 1)n - m = (m - n)(n - 1) \geq 0 . $$ {#eq:msrd-order}
Vậy $kn \geq m \geq d$, và $f(A_i) = (f \circ \psi)(E)$ có độ đo không. Chỉ có đếm được các mảnh.
:::

Với $n = 1$ tập $A$ chứa mọi điểm tới hạn, và định lý được chứng minh cho các hàm.

## Các điểm có hạng cao hơn

::: proof
Chứng minh @thm:msrd-morse-sard. Tại một điểm có hạng $r$, ta biến $r$ thành phần của $f$ thành các tọa độ và cố định chúng. Khi đó trên mỗi lát cắt hạng bằng $0$, và ta áp dụng được @prop:msrd-rank-zero.

Nếu $M$ rỗng hoặc $n = 0$ thì không có điểm tới hạn nào. Nếu $m < n$ thì $f(M)$ có độ đo không, như ta đã thấy trong @sec:msrd-small-sets. Vì vậy cho $m \geq n \geq 1$. Đa tạp $M$ được phủ bởi đếm được các bản đồ có ảnh qua $f$ nằm trong các bản đồ của $N$. Do đó ta có thể giả sử $M = U$ là tập mở trong $\mathbb{R}^m$ và $N = \mathbb{R}^n$.

Với $0 \leq r < n$, gọi $S_r$ là tập các điểm của $U$ mà tại đó $Df$ có hạng đúng bằng $r$. Tập các điểm tới hạn là hợp của các tập này. Tập $f(S_0)$ có độ đo không theo @prop:msrd-rank-zero. Cho $1 \leq r < n$ và $p \in S_r$. Sau các hoán vị tọa độ trong $\mathbb{R}^m$ và trong $\mathbb{R}^n$, ma trận $(\partial_j f^i(p))$ với $1 \leq i, j \leq r$ khả nghịch. Ánh xạ
$$ \eta(x) = \bigl( f^1(x), \dots, f^r(x), x^{r+1}, \dots, x^m \bigr) $$
thuộc lớp $C^k$ và có đạo hàm khả nghịch tại $p$. Vì vậy nó cho một song ánh từ một lân cận $V$ của $p$ lên một tập mở $V'$, và ánh xạ ngược của nó thuộc lớp $C^k$ (@thm:inverse-function, @rem:inv-ck). Viết một điểm của $V'$ dưới dạng $(u, v)$ với $u \in \mathbb{R}^r$ và $v \in \mathbb{R}^{m-r}$. Khi đó
$$ f \circ \eta^{-1}(u, v) = \bigl( u, g(u, v) \bigr) , \qquad D(f \circ \eta^{-1}) = \begin{pmatrix} 1 & 0 \\ \ast & D_v g \end{pmatrix} , $$ {#eq:msrd-normal-form}
trong đó $g \colon V' \to \mathbb{R}^{n-r}$ thuộc lớp $C^k$. Hạng của ma trận này là $r$ cộng với hạng của $D_v g$. Vậy tập $T = \eta(S_r \cap V)$ được cho bởi phương trình $D_v g = 0$. Tập này đóng trong $V'$.

Do đó $T$ là hợp đếm được của các tập compact, và $f(S_r \cap V) = (f \circ \eta^{-1})(T)$ cũng vậy. Cố định $u \in \mathbb{R}^r$. Lát cắt của $f(S_r \cap V)$ tại $u$ là tập các giá trị $g(u, v)$ với $(u, v) \in T$. Đây là các giá trị của ánh xạ $g(u, \cdot)$ tại những điểm mà đạo hàm của nó bằng $0$. Ánh xạ này đi từ một tập mở của $\mathbb{R}^{m-r}$ vào $\mathbb{R}^{n-r}$, và
$$ k \geq m - n + 1 = (m - r) - (n - r) + 1 , \qquad m - r \geq n - r \geq 1 . $$
Theo @prop:msrd-rank-zero, lát cắt có độ đo không. Theo @lem:msrd-slices, tập $f(S_r \cap V)$ có độ đo không. Có đếm được tập $V$ như trên phủ $S_r$, nên $f(S_r)$ có độ đo không.
:::

::: example ex:msrd-cusp (Một điểm lùi trong mặt phẳng)
Đặt $f(x, y) = (x, \, y^3 - 3xy)$. Ánh xạ này có dạng @eq:msrd-normal-form với $u = x$ và $g(x, y) = y^3 - 3xy$. Đạo hàm $\partial_y g = 3y^2 - 3x$ bằng $0$ trên parabol $x = y^2$. Vậy các điểm tới hạn tạo thành một đường cong trơn, và các giá trị tới hạn là các điểm
$$ f(y^2, y) = (y^2, \, -2y^3) . $$
Chúng tạo thành một đường cong có điểm lùi tại gốc tọa độ (@fig:msrd-cusp). Số nghịch ảnh của một điểm $(a, b)$ bằng số nghiệm thực của phương trình $y^3 - 3ay = b$: ba nếu $b^2 < 4a^3$, và một nếu $b^2 > 4a^3$. Với $b^2 = 4a^3$ có hai nghịch ảnh, riêng tại gốc tọa độ chỉ có một.
:::

::: figure fig:msrd-cusp {fig=g9-msrd-cusp width=0.95}
Ánh xạ $(x, y) \mapsto (x, y^3 - 3xy)$. (a) Parabol gồm các điểm tới hạn trong mặt phẳng của $(x, y)$. (b) Các giá trị tới hạn. Một điểm bên trong đường cong ở (b) có ba nghịch ảnh, và một điểm bên ngoài có một nghịch ảnh. Các con số cho biết số nghịch ảnh.
:::

Với $n \geq 1$ định lý cho nhiều giá trị chính quy, nhưng một giá trị như vậy có thể có nghịch ảnh rỗng.

::: check chk:msrd-theorem
1. Định lý cần bao nhiêu đạo hàm cho định thức $\mathbb{R}^{3 \times 3} \to \mathbb{R}$, và cho một ánh xạ từ $\mathbb{R}^9$ vào $\mathbb{R}^8$?
2. Chứng minh dùng việc $T$ là hợp đếm được của các tập compact ở bước nào?
3. Hãy tính hạng của $df$ tại gốc tọa độ cho ánh xạ trong @ex:msrd-cusp. Tại các điểm tới hạn khác, hạng là bao nhiêu?
4. Cho $f \colon \mathbb{R}^3 \to \mathbb{R}^2$ thuộc lớp $C^2$. Với các điểm có hạng $0$, số mũ $k - 1$ nào được dùng trong @lem:msrd-flat, và $kn - m$ bằng bao nhiêu?
:::
