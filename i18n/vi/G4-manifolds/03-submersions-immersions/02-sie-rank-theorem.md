---
title: Định lý hạng
source: content/G4-manifolds/03-submersions-immersions/02-sie-rank-theorem.md
source_hash: "b0620836"
translator: agent
reviewed_by: ""
---

Một ánh xạ tuyến tính có hạng $r$, trong các cơ sở thích hợp, là ánh xạ $(x^1, \dots, x^m) \mapsto (x^1, \dots, x^r, 0, \dots, 0)$. Định lý hạng nói điều tương tự cho một ánh xạ trơn có hạng không đổi $r$, với bản đồ thay cho cơ sở. Chứng minh của nó là định lý hàm ngược của N2, dùng hai lần.

## Phát biểu

::: theorem thm:sie-rank-theorem (Định lý hạng) {lean="none: Mathlib không có định lý hạng hằng"}
Cho $F \colon M \to N$ là một ánh xạ trơn giữa các đa tạp có số chiều $m$ và $n$, có hạng không đổi $r$ trên một lân cận của một điểm $p$. Khi đó có một bản đồ $(U, \varphi)$ của $M$ tại $p$ và một bản đồ $(V, \psi)$ của $N$ tại $F(p)$ với $F(U) \subseteq V$ và
$$ \psi \circ F \circ \varphi^{-1}(x^1, \dots, x^r, x^{r+1}, \dots, x^m) = (x^1, \dots, x^r, 0, \dots, 0) . $$ {#eq:sie-rank-form}
:::

Định lý này là **định lý hạng**, còn gọi là định lý hạng không đổi. Trong các bản đồ của @eq:sie-rank-form, các tập mức của $F$ gần $p$ là các lát cắt mà trên đó $x^1, \dots, x^r$ cố định, và ảnh của $U$ là lát cắt mà trên đó $n - r$ tọa độ cuối triệt tiêu. Giả thiết hạng không đổi là cần thiết. Ánh xạ $F(x, y) = (x^2, y)$ của @chk:sie-rank có hạng $1$ trên đường thẳng $x = 0$ và hạng $2$ ở những chỗ khác. Ảnh của mỗi lân cận của $(0, 0)$ nằm trong nửa mặt phẳng $x \ge 0$ và chứa các điểm có $x > 0$ gần $(0, 0)$, nên nó không phải là một mảnh của một đường thẳng và cũng không phải là một tập mở. Vậy không có bản đồ nào cho dạng @eq:sie-rank-form với $r = 1$ hay với $r = 2$.

## Chứng minh

Kế hoạch có bốn bước. Trước hết ta làm việc trong bản đồ và sắp xếp lại các tọa độ, sao cho một khối $r \times r$ của ma trận Jacobi khả nghịch. Sau đó một phép đổi tọa độ trong $M$, có từ định lý hàm ngược, làm cho $r$ thành phần đầu của $F$ bằng $x^1, \dots, x^r$. Tiếp theo, hạng không đổi buộc các thành phần còn lại chỉ phụ thuộc vào $x^1, \dots, x^r$. Cuối cùng, một phép đổi tọa độ trong $N$ khử chúng đi.

::: proof
*Bước 1: đưa về $\mathbb{R}^m$ và $\mathbb{R}^n$.* Lấy các bản đồ tại $p$ và $F(p)$ và thay $F$ bằng biểu diễn địa phương của nó. Vậy $F$ là một ánh xạ trơn từ một tập mở $W_0 \subseteq \mathbb{R}^m$ vào $\mathbb{R}^n$, với $p = \mathbf{0}$, $F(\mathbf{0}) = \mathbf{0}$ và $\operatorname{rank} DF = r$ trên $W_0$. Ma trận $DF(\mathbf{0})$ có một ma trận con $r \times r$ khả nghịch. Sau khi sắp xếp lại các tọa độ của $\mathbb{R}^m$ và của $\mathbb{R}^n$, vốn là các bản đồ tuyến tính, nó là khối góc trên bên trái. Viết các điểm của $\mathbb{R}^m$ dưới dạng $(\mathbf{x}, \mathbf{y})$ với $\mathbf{x} \in \mathbb{R}^r$ và $\mathbf{y} \in \mathbb{R}^{m-r}$, và viết $F = (Q, R)$ với $Q$ gồm $r$ thành phần đầu. Khi đó ma trận $\partial Q / \partial \mathbf{x}$ khả nghịch tại $\mathbf{0}$.

*Bước 2: làm thẳng $Q$.* Đặt $\varphi(\mathbf{x}, \mathbf{y}) = \big( Q(\mathbf{x}, \mathbf{y}), \mathbf{y} \big)$ trên $W_0$. Ma trận Jacobi của nó tại $\mathbf{0}$ là
$$ D\varphi(\mathbf{0}) = \begin{pmatrix} \partial Q / \partial \mathbf{x} & \partial Q / \partial \mathbf{y} \\ 0 & I_{m-r} \end{pmatrix} , $$
một ma trận khả nghịch. Theo định lý hàm ngược (@thm:inverse-function), $\varphi$ biến một tập mở $U_0 \ni \mathbf{0}$ một cách vi phôi lên một tập mở $W \ni \mathbf{0}$. Vậy $\varphi$ là một bản đồ của $\mathbb{R}^m$ gần $\mathbf{0}$. Ánh xạ ngược của nó có dạng $\varphi^{-1}(\mathbf{u}, \mathbf{y}) = \big( A(\mathbf{u}, \mathbf{y}), \mathbf{y} \big)$ với $Q\big( A(\mathbf{u}, \mathbf{y}), \mathbf{y} \big) = \mathbf{u}$. Do đó
$$ F \circ \varphi^{-1}(\mathbf{u}, \mathbf{y}) = \big( \mathbf{u}, \tilde{R}(\mathbf{u}, \mathbf{y}) \big) , \qquad \tilde{R}(\mathbf{u}, \mathbf{y}) = R\big( A(\mathbf{u}, \mathbf{y}), \mathbf{y} \big) . $$

*Bước 3: dùng hạng không đổi.* Ma trận Jacobi của $F \circ \varphi^{-1}$ là
$$ \begin{pmatrix} I_r & 0 \\ \partial \tilde{R} / \partial \mathbf{u} & \partial \tilde{R} / \partial \mathbf{y} \end{pmatrix} . $$
Theo quy tắc dây chuyền, nó bằng $DF$ nhân với ma trận khả nghịch $D\varphi^{-1}$, nên hạng của nó bằng $r$ trên $W$. Các phép biến đổi hàng dùng $r$ hàng đầu khử khối $\partial \tilde{R} / \partial \mathbf{u}$ và không làm thay đổi hạng. Vậy hạng bằng $r + \operatorname{rank}(\partial \tilde{R} / \partial \mathbf{y})$, và $\partial \tilde{R} / \partial \mathbf{y} = 0$ trên $W$. Thu nhỏ $W$ thành một tích $W' \times W''$ của các hình cầu mở tâm $\mathbf{0}$. Dọc theo mỗi đoạn thẳng theo các hướng $\mathbf{y}$, $\tilde{R}$ không đổi, nên $\tilde{R}(\mathbf{u}, \mathbf{y}) = S(\mathbf{u})$ với $S(\mathbf{u}) = \tilde{R}(\mathbf{u}, \mathbf{0})$, một ánh xạ trơn trên $W'$.

*Bước 4: làm thẳng $S$.* Đặt $\psi(\mathbf{v}, \mathbf{w}) = \big( \mathbf{v}, \mathbf{w} - S(\mathbf{v}) \big)$ trên tập mở $V = W' \times \mathbb{R}^{n-r}$ của $\mathbb{R}^n$. Nó là một vi phôi từ $V$ lên chính nó, với ánh xạ ngược $(\mathbf{v}, \mathbf{w}) \mapsto \big( \mathbf{v}, \mathbf{w} + S(\mathbf{v}) \big)$, nên nó là một bản đồ. Với $(\mathbf{u}, \mathbf{y}) \in W' \times W''$, điểm $F \circ \varphi^{-1}(\mathbf{u}, \mathbf{y}) = \big( \mathbf{u}, S(\mathbf{u}) \big)$ nằm trong $V$, và
$$ \psi \circ F \circ \varphi^{-1}(\mathbf{u}, \mathbf{y}) = \big( \mathbf{u}, S(\mathbf{u}) - S(\mathbf{u}) \big) = (\mathbf{u}, \mathbf{0}) . $$
Cho $Z \subseteq \mathbb{R}^n$ là ảnh của bản đồ của $N$ tại $F(p)$ ở Bước 1. Các điểm $F \circ \varphi^{-1}(\mathbf{u}, \mathbf{y})$ nằm trong $V \cap Z$, và $\psi$ thu hẹp trên tập mở $V \cap Z$ vẫn là một bản đồ. Với $U = \varphi^{-1}(W' \times W'')$, hợp với các bản đồ ban đầu, đây chính là @eq:sie-rank-form.
:::

## Phép dìm và phép ngập

Một phép dìm có hạng không đổi $m$, và một phép ngập có hạng không đổi $n$. Vậy định lý áp dụng cho chúng mà không cần thêm giả thiết nào, và cho ta các dạng địa phương của chúng.

::: corollary cor:sie-local-forms (Dạng địa phương của phép dìm và phép ngập) {lean="none: chứng minh cần định lý hàm ngược cho đa tạp, mà Mathlib không có"}
Cho $F \colon M \to N$ trơn, với $m = \dim M$ và $n = \dim N$, và cho $p \in M$.

1. Nếu $F$ là một phép dìm tại $p$ thì có các bản đồ tại $p$ và $F(p)$ trong đó $F$ là $(x^1, \dots, x^m) \mapsto (x^1, \dots, x^m, 0, \dots, 0)$.
2. Nếu $F$ là một phép ngập tại $p$ thì có các bản đồ tại $p$ và $F(p)$ trong đó $F$ là $(x^1, \dots, x^m) \mapsto (x^1, \dots, x^n)$.
:::

::: proof
Theo @prop:sie-rank-semicontinuous, $F$ có hạng $m$, hoặc $n$, trên một lân cận của $p$, là hạng lớn nhất có thể. Áp dụng @thm:sie-rank-theorem với $r = m$, hoặc $r = n$. Với $r = n$ thì không có số không nào cần thêm vào.
:::

@fig:sie-normal-forms vẽ cả hai dạng. Bên trái là một đường cong $c(s) = (s, 0.5\sin 1.5s)$ trong mặt phẳng, cùng bản đồ $\psi(x, y) = \big( x, y - 0.5\sin(1.5x) \big)$ của Bước 4, biến đường cong thành trục $y = 0$. Bên phải là phép ngập $F(x, y) = y - 0.4x^2$, có các đường mức là các parabol, cùng bản đồ $\varphi(x, y) = (x, y - 0.4x^2)$ của Bước 2, trong đó $F$ là phép chiếu $(u, v) \mapsto v$ và các đường mức là các đường thẳng nằm ngang.

::: figure fig:sie-normal-forms {fig=g4-sie-normal-forms width=1.0}
Các dạng địa phương của @cor:sie-local-forms. (a) Phép dìm $c(s) = (s, 0.5\sin 1.5s)$ với một lưới của bản đồ $\psi$, có các đường nằm ngang đi theo đường cong. (b) Cũng lưới đó sau $\psi$: đường cong là trục. (c) Các đường mức của phép ngập $F(x, y) = y - 0.4x^2$, với $F = 0$ in đậm. (d) Sau bản đồ $\varphi$, các đường mức là các đường thẳng nằm ngang.
:::

Với $m = n$, cả hai trường hợp đều là định lý hàm ngược: một phép dìm hoặc một phép ngập giữa hai đa tạp cùng số chiều là một vi phôi địa phương. Định lý hạng cũng cho một định lý tập mức cho các ánh xạ có hạng không đổi. Nếu $F$ có hạng không đổi $r$ trên $M$ thì trong các bản đồ của @eq:sie-rank-form, mỗi tập mức $F^{-1}(q)$ cắt $U$ theo một lát cắt có số chiều $m - r$. @sec:sie-level-sets dùng điều này với $r = n$.

::: check chk:sie-rank-theorem
1. Viết $F(x, y) = x + y^2$ trên $\mathbb{R}^2$ dưới dạng $(u, v) \mapsto u$ bằng một bản đồ dạng $\varphi(x, y) = (x + y^2, y)$. $\varphi^{-1}$ là gì?
2. Ánh xạ $F(x, y) = (x + y, (x + y)^2)$ có hạng không đổi $1$. Tìm ánh xạ $S$ của Bước 3 tại điểm $(0, 0)$.
3. Tại sao định lý không đúng cho $F(x) = x^3$ tại $0$, với $m = n = 1$?
:::
