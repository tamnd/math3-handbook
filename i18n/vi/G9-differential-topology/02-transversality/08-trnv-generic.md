---
title: "Một ánh xạ ở vị trí tổng quát trông như thế nào"
source: content/G9-differential-topology/02-transversality/08-trnv-generic.md
source_hash: "b05f4234"
translator: agent
reviewed_by: ""
---

Sau một phép đẩy nhẹ, một ánh xạ có thể có những điểm kỳ dị nào? Nhờ định lý về jet, câu trả lời là một phép đếm số chiều, và phép đếm này bắt đầu từ các ma trận.

## Các ma trận có hạng cho trước

Các ma trận đối xứng $2 \times 2$ với các hàng $(a, b)$ và $(b, d)$ tạo thành một không gian ba chiều. Các ma trận có hạng không vượt quá $1$ thỏa mãn $ad = b^2$. Đây là một mặt nón, như @fig:trnv-rank cho thấy. Một đường cong ở vị trí tổng quát cắt mặt nón tại các điểm riêng lẻ, và nó không đi qua ma trận không.

::: figure fig:trnv-rank {fig=g9-trnv-rank width=0.8}
Mặt nón $ad = b^2$ trong không gian các ma trận đối xứng $2 \times 2$. Các điểm của nó, trừ đỉnh, là các ma trận có hạng $1$, và chúng tạo thành một mặt. Đỉnh là ma trận không. Đường cong nét liền đi qua đỉnh có thể được đẩy ra khỏi đỉnh: đường cong nét đứt là đường cong sau khi đẩy, và nó đi qua phía trước đỉnh. Đường cong còn lại cắt mặt nón theo một góc, và nó vẫn cắt mặt nón sau một phép đẩy nhẹ.
:::

Hình này chỉ cho thấy các ma trận đối xứng. Tất cả các ma trận $2 \times 2$ tạo thành một không gian bốn chiều. Ở đó tập các ma trận có hạng $1$ có số chiều $3$, và ma trận không có đối chiều $4$.

::: proposition prop:trnv-rank (Các ma trận có hạng i) {lean="none: Mathlib không có phát biểu nào nói rằng các ma trận có hạng cho trước tạo thành một đa tạp"}
Cho $0 \leq i \leq \min(m, n)$. Các ma trận $n \times m$ có hạng $i$ tạo thành một đa tạp con của $\mathbb{R}^{nm}$ có đối chiều $(m - i)(n - i)$. Các 1-jet $(x, y, L)$ với $\operatorname{rank} L = i$ tạo thành một đa tạp con $L_i(M, N)$ của $J^1(M, N)$ có cùng đối chiều.
:::

::: proof
Cho $A_0$ có hạng $i$. Sau một phép hoán vị các hàng và các cột, khối $i \times i$ ở góc trên bên trái của nó khả nghịch. Với $A$ gần $A_0$, viết $A$ thành các khối, với $P$ có cỡ $i \times i$. Ma trận thứ nhất dưới đây khả nghịch, nên $A$ có cùng hạng với tích
$$ \begin{pmatrix} I & 0 \\ -RP^{-1} & I \end{pmatrix} \begin{pmatrix} P & Q \\ R & S \end{pmatrix} = \begin{pmatrix} P & Q \\ 0 & S - RP^{-1}Q \end{pmatrix} . $$ {#eq:trnv-block}
Vì $P$ khả nghịch, hạng bằng $i$ khi và chỉ khi $S - RP^{-1}Q = 0$. Ánh xạ $A \mapsto S - RP^{-1}Q$ vào không gian các ma trận cỡ $(n - i) \times (m - i)$ là một phép ngập, vì ta có thể thay đổi $S$ một cách tự do. Vậy khẳng định suy ra từ @thm:sie-regular-level-set. Trong các bản đồ, điều kiện đặt lên $(x, y, L)$ chỉ là một điều kiện đặt lên ma trận của $L$, và một phép đổi bản đồ nhân ma trận này với các ma trận khả nghịch.
:::

## Phép dìm và điểm tới hạn

::: corollary cor:trnv-generic (Phép dìm và hàm số ở vị trí tổng quát) {lean="none: Mathlib không có tôpô nào trên các ánh xạ trơn giữa các đa tạp mà tính đến đạo hàm"}
Cho $M$ là một đa tạp compact $m$ chiều không có biên.

1. Nếu $n \geq 2m$ thì tập các phép dìm $M \to N$ mở trong tôpô $C^1$, và ở gần mỗi ánh xạ trơn, theo mọi khoảng cách $d_q$, có các phép dìm.
2. Tập các hàm $f \colon M \to \mathbb{R}$ có [[hessian-matrix|ma trận Hesse]] khả nghịch tại mỗi điểm tới hạn là một tập mở trong tôpô $C^2$, và ở gần mỗi hàm trơn, theo mọi khoảng cách $d_q$, có các hàm như vậy. Một hàm như vậy có hữu hạn điểm tới hạn.
:::

::: proof
1. Tập này mở theo @thm:trnv-stability. Với $i = m - k$ và $k \geq 1$, đối chiều của $L_i(M, N)$ là $k(n - m + k) \geq k(m + k) \geq m + 1$. Số này lớn hơn $\dim M$. Vậy một ánh xạ $g$ với $j^1 g \pitchfork L_i(M, N)$ với mọi $i < m$ không có điểm nào có hạng nhỏ hơn $m$. Theo @thm:trnv-jet, ở gần mỗi ánh xạ có các ánh xạ như vậy.

2. Với $N = \mathbb{R}$, tập $L_0(M, \mathbb{R})$ đóng và có đối chiều $m$. Trong một bản đồ, $j^1 f(x) \in L_0(M, \mathbb{R})$ có nghĩa là $\nabla f(x) = \mathbf{0}$, và ở đó $j^1 f$ hoành với $L_0(M, \mathbb{R})$ khi và chỉ khi đạo hàm của $x \mapsto \nabla f(x)$ là toàn ánh. Đạo hàm này là ma trận Hesse. Vậy cả hai khẳng định là các trường hợp riêng của @thm:trnv-jet. Theo @thm:trnv-preimage-boundary, các điểm tới hạn tạo thành một đa tạp con compact có số chiều $0$, tức là một tập hữu hạn.
:::

Hàm $f = xy$ của @sec:trnv-opening có ma trận Hesse với các hàng $(0, 1)$ và $(1, 0)$. Vậy $j^1 f \pitchfork L_0$, và đó là lý do điểm tới hạn của nó vẫn còn.

Cận $n \geq 2m$ là chặt với $m = 2$. Ánh xạ $w(x, y) = (x, xy, y^2)$ có $m = 2$ và $n = 3$. Đạo hàm của nó có các cột $(1, y, 0)$ và $(0, x, 2y)$, nên $\mathbf{0}$ là điểm duy nhất mà tại đó nó có hạng $1$. Trong @eq:trnv-block ta có $S - RP^{-1}Q = (x, 2y)$, và ánh xạ này có đạo hàm khả nghịch. Vậy $j^1 w \pitchfork L_1$ tại $\mathbf{0}$, và mỗi ánh xạ gần $w$ có một điểm như vậy ở gần $\mathbf{0}$.

## Các mặt: nếp gấp và điểm lùi

Cho $M$ và $N$ là các mặt. Đối chiều của $L_0(M, N)$ là $4$, nên một ánh xạ ở vị trí tổng quát không có điểm nào có hạng $0$. Đối chiều của $L_1(M, N)$ là $1$. Vậy các điểm có hạng $1$ tạo thành một đường cong $S(f)$ trong $M$. Tại mỗi điểm $p$ của đường cong này, $\ker df_p$ là một đường thẳng. Đường thẳng này có thể tiếp xúc với $S(f)$ hoặc không. @fig:trnv-fold-cusp cho thấy cả hai trường hợp.

::: definition def:trnv-fold-cusp (Điểm gấp và điểm lùi) {lean="none: một định nghĩa của chương này; Mathlib không có lý thuyết kỳ dị của ánh xạ trơn"}
Cho $f \colon M \to N$ là một ánh xạ trơn giữa các mặt, và cho $p \in M$ với $\operatorname{rank} df_p = 1$ và $j^1 f \pitchfork L_1(M, N)$ tại $p$. Ở gần $p$, tập $S(f)$ các điểm có hạng $1$ là một đường cong.

- Nếu $\ker df_p$ không tiếp xúc với $S(f)$ thì $p$ là một **điểm gấp**.
- Nếu $\ker df_p$ tiếp xúc với $S(f)$ thì hạn chế $f|_{S(f)}$ có vận tốc $\mathbf{0}$ tại $p$. Nếu đạo hàm cấp hai của nó tại $p$ khác $\mathbf{0}$ thì $p$ là một **điểm lùi**. Vì vận tốc bằng $\mathbf{0}$, điều kiện này không phụ thuộc vào tham số của $S(f)$ hay vào bản đồ của $N$.
:::

Một thành phần của $f$ có đạo hàm khác không tại $p$ có thể dùng làm tọa độ $x$, nên có các bản đồ với $p = \mathbf{0}$ và $f(x, y) = (x, g(x, y))$, $g(\mathbf{0}) = 0$. Trong các bản đồ đó, định nghĩa trên là một điều kiện đặt lên $g$ tại $\mathbf{0}$. Tập $S(f)$ là $\{ g_y = 0 \}$, hạt nhân là phương $y$, và tính hoành có nghĩa là $g_{xy}$ và $g_{yy}$ không cùng bằng $0$. Một điểm gấp có $g_{yy} \neq 0$. Nếu $g_{yy} = 0$ thì $S(f)$ là một đường cong $x = x(y)$ với $x'(0) = 0$ và $x''(0) = -g_{yyy}/g_{xy}$. Đạo hàm cấp hai của $f|_{S(f)}$ là $x''(0) \cdot (1, g_x)$. Vậy $p$ là một điểm lùi khi và chỉ khi $g_y = g_{yy} = 0$, $g_{xy} \neq 0$ và $g_{yyy} \neq 0$.

::: figure fig:trnv-fold-cusp {fig=g9-trnv-fold-cusp width=1.0}
Hai loại điểm kỳ dị của các ánh xạ giữa hai mặt ở vị trí tổng quát. (a) Một nếp gấp: mặt $Y = y^2$ và phép chiếu mặt đó theo phương $y$. Một điểm ở phía trên đường ảnh có hai nghịch ảnh, còn một điểm ở phía dưới không có nghịch ảnh nào. (b) Đường cong $S(f)$ của ánh xạ $f(x, y) = (x, y^3 - xy)$. (c) Ảnh của $S(f)$, cùng với số nghịch ảnh ở mỗi phía.
:::

::: example ex:trnv-cusp (Điểm lùi)
Cho $f(x, y) = (x, y^3 - xy)$, vẽ trong @fig:trnv-fold-cusp (b) và (c). Khi đó $g_y = 3y^2 - x$, nên $S(f)$ là parabol $x = 3y^2$. Ta có $g_{yy} = 6y$, $g_{xy} = -1$ và $g_{yyy} = 6$. Vì $g_{xy} \neq 0$, jet $j^1 f$ hoành với tập các jet có hạng $1$ tại mỗi điểm của $S(f)$. Vậy $\mathbf{0}$ là một điểm lùi, và mọi điểm khác của $S(f)$ là điểm gấp. Trên $S(f)$, ánh xạ là $y \mapsto (3y^2, -2y^3)$, và ảnh của nó là đường cong $4X^3 = 27Y^2$ có một điểm lùi. Các nghịch ảnh của $(X, Y)$ là các nghiệm của đa thức $y^3 - Xy - Y$. Có ba nghiệm khi $4X^3 > 27Y^2$ và một nghiệm khi $4X^3 < 27Y^2$.
:::

Các nếp gấp và các điểm lùi đã đủ chưa? Gọi một ánh xạ trơn $f$ là ổn định nếu mỗi ánh xạ gần $f$ trong tôpô $C^\infty$ có dạng $\psi \circ f \circ \varphi$ với các vi phôi $\varphi$ của $M$ và $\psi$ của $N$.

::: theorem thm:trnv-whitney-surfaces (Định lý Whitney về các ánh xạ giữa các mặt) {lean="none: Mathlib không có lý thuyết kỳ dị của ánh xạ trơn"}
Cho $M$ và $N$ là các mặt không có biên, với $M$ compact.

1. Các ánh xạ $M \to N$ mà mọi điểm có hạng nhỏ hơn $2$ đều là điểm gấp hoặc điểm lùi tạo thành một tập mở và trù mật trong tôpô $C^\infty$.
2. Ở gần một điểm gấp, có các tọa độ mà trong đó ánh xạ là $(x, y^2)$. Ở gần một điểm lùi, có các tọa độ mà trong đó ánh xạ là $(x, y^3 - xy)$.
3. Với mỗi ánh xạ ổn định $M \to N$, các điểm có hạng nhỏ hơn $2$ chỉ là điểm gấp và điểm lùi.
:::

*Khẳng định 1* chỉ được trích dẫn ở đây. Whitney đã chứng minh nó cho các ánh xạ của mặt phẳng [@whitney1955], và [@golubitsky1973, Chương VI] xét các mặt.

*Dạng của nếp gấp trong khẳng định 2* có một chứng minh ngắn. Lấy $f(x, y) = (x, g(x, y))$ như trên với $g_y = 0$ và $g_{yy} \neq 0$ tại $\mathbf{0}$. Theo định lý hàm ẩn, các nghiệm của $g_y = 0$ ở gần $\mathbf{0}$ là các điểm với $y = y_0(x)$, trong đó $y_0$ là một hàm trơn. Đặt $a(x) = g(x, y_0(x))$. Công thức Taylor theo $y$ tại điểm $y_0(x)$ cho
$$ g(x, y) = a(x) \pm (y - y_0(x))^2 \, k(x, y) $$
với một hàm trơn $k > 0$ và dấu là dấu của $g_{yy}(\mathbf{0})$. Ở nguồn, lấy các tọa độ $x' = x$ và $y' = (y - y_0(x)) \sqrt{k(x, y)}$, với $\partial y'/\partial y > 0$ tại $\mathbf{0}$. Ở đích, lấy $X' = X$ và $Y' = \pm(Y - a(X))$ với cùng dấu đó. Khi đó $f$ là ánh xạ $(x', y'^2)$.

*Dạng của điểm lùi trong khẳng định 2* suy ra từ một định lý về phép chia mà chúng tôi trích dẫn, qua phép tính của @exr:trnv-cusp-form.

*Khẳng định 3* suy ra từ khẳng định 1. Một ánh xạ ổn định $f$ có dạng $\psi \circ g \circ \varphi$, trong đó $g$ là một ánh xạ gần $f$ chỉ có các điểm gấp và điểm lùi, và các vi phôi bảo toàn các loại điểm này.

::: check chk:trnv-generic
1. Đối chiều của tập các ma trận $3 \times 3$ có hạng $1$ là bao nhiêu? Một ánh xạ $M^3 \to N^3$ ở vị trí tổng quát có điểm nào có hạng $1$ không?
2. Điểm $\mathbf{0}$ là điểm gấp, điểm lùi hay không phải cả hai đối với $(x, y^2 + xy)$, đối với $(x, y^4 + xy)$ và đối với $(x, y^3)$?
3. Phép chiếu mặt cầu đơn vị lên mặt phẳng $(x, y)$ có hạng $1$ trên xích đạo. Các điểm này thuộc loại nào?
:::
