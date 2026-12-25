---
title: Đa tạp con nhúng
source: content/G4-manifolds/03-submersions-immersions/04-sie-submanifolds.md
source_hash: "b26fde05"
translator: agent
reviewed_by: ""
---

Một tập con của một đa tạp có thể tự nó là một đa tạp theo hai cách. Nó có thể mang một cấu trúc trơn mà với cấu trúc đó phép bao hàm là một phép nhúng, hoặc nó có thể trông giống một mảnh phẳng $\mathbb{R}^k \times 0$ của $\mathbb{R}^m$ trong các bản đồ thích hợp của đa tạp lớn. Định lý chính của mục này nói rằng hai cách nhìn này trùng nhau, và cấu trúc trơn là duy nhất.

## Bản đồ lát cắt

Cho $M$ là một đa tạp có số chiều $m$ và cho $0 \le k \le m$. Ký hiệu $\pi \colon \mathbb{R}^m \to \mathbb{R}^k$ là phép chiếu lên $k$ tọa độ đầu, và $\mathbb{R}^k \times 0$ là tập các điểm có $m - k$ tọa độ cuối bằng $0$.

::: definition def:sie-slice-chart (Bản đồ lát cắt)
Cho $S \subseteq M$. Một **bản đồ lát cắt** cho $S$, có số chiều $k$, là một bản đồ $(U, \varphi)$ của $M$ với
$$ \varphi(U \cap S) = \varphi(U) \cap (\mathbb{R}^k \times 0) . $$ {#eq:sie-slice}
:::

::: lean def:sie-slice-chart
:::

Trong một bản đồ lát cắt, $S$ là tập mà trên đó $m - k$ tọa độ cuối triệt tiêu. Đường tròn đơn vị $S^1 \subseteq \mathbb{R}^2$ có bản đồ lát cắt $\varphi(x, y) = (\theta, r - 1)$ trên mặt phẳng bỏ đi tia $\{(x, 0) : x \le 0\}$, trong đó $(r, \theta)$ là tọa độ cực với $-\pi < \theta < \pi$. Đường tròn là tập $r - 1 = 0$. @fig:sie-slice vẽ bản đồ này.

::: figure fig:sie-slice {fig=g4-sie-slice width=1.0}
Một bản đồ lát cắt cho đường tròn. (a) Lưới tọa độ cực trên một hình vành khăn quanh $S^1$, với đường tròn in đậm. (b) Bản đồ $\varphi = (\theta, r - 1)$ biến nó thành một hình chữ nhật, và biến đường tròn thành đoạn thẳng trên trục $r - 1 = 0$.
:::

::: definition def:sie-embedded-submanifold (Đa tạp con nhúng)
Một **đa tạp con nhúng** của $M$ có số chiều $k$ là một tập con $S \subseteq M$, với tôpô con và một cấu trúc trơn có số chiều $k$, sao cho phép bao hàm $\iota \colon S \to M$ là một phép nhúng trơn. Đối chiều của nó là $m - k$.
:::

::: lean def:sie-embedded-submanifold
:::

Các sách khác gọi chúng là đa tạp con chính quy. Tôpô con là một phần của định nghĩa, nên phép bao hàm tự động là một phép đồng phôi lên ảnh của nó, và điều kiện còn lại là $\iota$ là một phép dìm.

## Định lý bản đồ lát cắt

::: theorem thm:sie-slice-chart (Bản đồ lát cắt) {lean="none: chứng minh cần định lý hàm ngược cho đa tạp, mà Mathlib không có"}
Cho $M$ là một đa tạp có số chiều $m$, cho $S \subseteq M$, và cho $0 \le k \le m$.

1. Nếu $S$ là một đa tạp con nhúng có số chiều $k$ thì mỗi điểm của $S$ nằm trong miền của một bản đồ lát cắt cho $S$ có số chiều $k$.
2. Giả sử mỗi điểm của $S$ nằm trong miền của một bản đồ lát cắt có số chiều $k$. Khi đó $S$, với tôpô con, có đúng một cấu trúc trơn làm cho nó là một đa tạp con nhúng có số chiều $k$. Các bản đồ của nó bao gồm các ánh xạ $\pi \circ \varphi|_{U \cap S}$ với $(U, \varphi)$ là các bản đồ lát cắt.
:::

::: proof
*Phần 1.* Cho $p \in S$. Phép bao hàm $\iota$ là một phép dìm, nên theo @cor:sie-local-forms có một bản đồ $(U_0, \varphi_0)$ của $S$ tại $p$ và một bản đồ $(V, \psi)$ của $M$ tại $p$ với $U_0 \subseteq V$ và $\psi \circ \varphi_0^{-1}(\mathbf{x}) = (\mathbf{x}, \mathbf{0})$ với $\mathbf{x} \in A = \varphi_0(U_0)$. Vì $S$ có tôpô con, $U_0 = W \cap S$ với một tập mở $W$ nào đó của $M$. Đặt $V' = V \cap W \cap \psi^{-1}(A \times \mathbb{R}^{m-k})$. Một điểm $q \in V' \cap S$ nằm trong $W \cap S = U_0$, nên $\psi(q) = (\varphi_0(q), \mathbf{0}) \in \mathbb{R}^k \times 0$. Ngược lại, nếu $(\mathbf{x}, \mathbf{0}) \in \psi(V')$ thì $\mathbf{x} \in A$ và $\psi^{-1}(\mathbf{x}, \mathbf{0}) = \varphi_0^{-1}(\mathbf{x}) \in S$. Vậy $(V', \psi|_{V'})$ là một bản đồ lát cắt.

*Phần 2, sự tồn tại.* Cho $S$ tôpô con. Nó là Hausdorff và đếm được thứ hai, vì $M$ như vậy. Với một bản đồ lát cắt $(U, \varphi)$, ánh xạ $\hat\varphi = \pi \circ \varphi|_{U \cap S}$ là một song ánh từ tập mở $U \cap S$ của $S$ lên tập $\hat{A} = \{ \mathbf{x} : (\mathbf{x}, \mathbf{0}) \in \varphi(U) \}$, là tập mở trong $\mathbb{R}^k$. Nó liên tục, và ánh xạ ngược $\mathbf{x} \mapsto \varphi^{-1}(\mathbf{x}, \mathbf{0})$ của nó liên tục, nên nó là một phép đồng phôi. Với hai bản đồ lát cắt, ánh xạ chuyển là
$$ \hat\psi \circ \hat\varphi^{-1}(\mathbf{x}) = \pi \circ \psi \circ \varphi^{-1}(\mathbf{x}, \mathbf{0}) , $$
một hợp của các ánh xạ trơn. Vậy các ánh xạ $\hat\varphi$ tạo thành một tập bản đồ trơn, nằm trong một tập bản đồ tối đại theo @thm:smf-maximal-atlas. Trong các bản đồ $\hat\varphi$ và $\varphi$, phép bao hàm có biểu diễn địa phương $\mathbf{x} \mapsto (\mathbf{x}, \mathbf{0})$, có hạng $k$. Vậy $\iota$ là một phép dìm, và là một phép đồng phôi lên ảnh của nó, nên là một phép nhúng trơn.

*Phần 2, tính duy nhất.* Cho $\mathcal{A}$ là một cấu trúc trơn trên $S$, với tôpô con, làm cho $\iota$ là một phép nhúng có số chiều $k$. Cho $(U, \varphi)$ là một bản đồ lát cắt. Ánh xạ $\hat\varphi = \pi \circ \varphi \circ \iota$ trên $U \cap S$ trơn đối với $\mathcal{A}$, vì là hợp của các ánh xạ trơn. Vi phân của nó tại một điểm $q$ là $d\pi \circ d\varphi_q \circ d\iota_q$. Ở đây $d\iota_q$ là đơn ánh, và $d\varphi_q$ cũng vậy. Ảnh của $d(\varphi \circ \iota)_q$ nằm trong $\mathbb{R}^k \times 0$, vì $\varphi \circ \iota$ nhận giá trị trong $\mathbb{R}^k \times 0$, và $\pi$ là đơn ánh trên đó. Vậy $d\hat\varphi_q$ là một đẳng cấu giữa các không gian $k$ chiều. Theo định lý hàm ngược (@thm:tgt-inverse-function), $\hat\varphi$ là một vi phôi địa phương. Nó cũng là một phép đồng phôi lên $\hat{A}$, nên ánh xạ ngược của nó trơn, và $\hat\varphi$ là một bản đồ của $\mathcal{A}$. Vậy $\mathcal{A}$ chứa tập bản đồ của phần tồn tại, và hai tập bản đồ tối đại bằng nhau.
:::

Vậy “đa tạp con nhúng” là một tính chất của tập con, không phải dữ liệu thêm vào: có nhiều nhất một cấu trúc. Ta nói một tập con $S$ là một đa tạp con nhúng khi nó có các bản đồ lát cắt, và ta dùng cấu trúc duy nhất đó. Trong cấu trúc này, một ánh xạ $G \colon P \to S$ trơn khi và chỉ khi $\iota \circ G$ trơn như một ánh xạ vào $M$, theo @thm:sie-immersed-smooth ở phần sau. Các bản đồ lát cắt cũng cho thấy $S$ đóng địa phương: trong miền $U$ của một bản đồ lát cắt $(U, \varphi)$, nó là tập $\varphi^{-1}(\mathbb{R}^k \times 0)$, một tập đóng trong $U$.

## Ví dụ

Ảnh của các phép nhúng là các ví dụ cơ bản. Cho $F \colon P \to M$ là một phép nhúng trơn. Khi đó $F(P)$ là một đa tạp con nhúng của $M$, có cùng số chiều với $P$, và $F$ là một vi phôi từ $P$ lên $F(P)$. Để thấy điều này, ta chuyển cấu trúc của $P$ sang $F(P)$ qua phép đồng phôi $F$. Trong cấu trúc này, $F \colon P \to F(P)$ là một vi phôi, và phép bao hàm của $F(P)$ là $F$ hợp với vi phôi ngược, nên nó là một phép dìm và một phép đồng phôi lên ảnh của nó. Theo @thm:sie-proper-embedding, mặt xuyến $X(S^1 \times S^1) \subseteq \mathbb{R}^3$ của @sec:sie-embeddings là một đa tạp con nhúng.

::: proposition prop:sie-graph (Đồ thị là đa tạp con nhúng) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $U \subseteq \mathbb{R}^m$ mở và $f \colon U \to \mathbb{R}^n$ trơn. Đồ thị $\Gamma(f) = \{ (\mathbf{x}, f(\mathbf{x})) : \mathbf{x} \in U \}$ là một đa tạp con nhúng của $\mathbb{R}^{m+n}$ có số chiều $m$.
:::

::: proof
Ánh xạ $\varphi(\mathbf{x}, \mathbf{y}) = (\mathbf{x}, \mathbf{y} - f(\mathbf{x}))$ là một vi phôi từ $U \times \mathbb{R}^n$ lên chính nó, với ánh xạ ngược $(\mathbf{x}, \mathbf{z}) \mapsto (\mathbf{x}, \mathbf{z} + f(\mathbf{x}))$. Nó biến $\Gamma(f)$ lên $U \times \{\mathbf{0}\}$. Vậy nó là một bản đồ lát cắt phủ toàn bộ $\Gamma(f)$, và @thm:sie-slice-chart áp dụng được.
:::

Bản đồ $\hat\varphi$ của đồ thị là phép chiếu $(\mathbf{x}, f(\mathbf{x})) \mapsto \mathbf{x}$, tức bản đồ của @prop:smf-graph-charts. Vậy cấu trúc của Chương 1 là cấu trúc nhúng duy nhất. Điều tương tự đúng cho mặt cầu. Bán cầu trên $\{ z > 0 \}$ của $S^2$ là đồ thị của $\sqrt{1 - x^2 - y^2}$ trên đĩa mở, nên mỗi điểm của $S^2$ có một bản đồ lát cắt, và cấu trúc của @thm:smf-sphere là cấu trúc nhúng.

Các tập con mở là các đa tạp con nhúng có đối chiều $0$, với các bản đồ đồng nhất làm bản đồ lát cắt. Một điểm là một đa tạp con nhúng có số chiều $0$, với một bản đồ có tâm tại điểm đó. Hình số tám $E$ của @prop:sie-figure-eight không phải là một đa tạp con nhúng có số chiều $1$, với bất kỳ cấu trúc nào. @exr:sie-eight-not-submanifold yêu cầu chứng minh điều này.

## Không gian tiếp xúc của đa tạp con

Cho $S \subseteq M$ là một đa tạp con nhúng và $p \in S$. Vi phân $d\iota_p \colon T_pS \to T_pM$ là đơn ánh, và ta đồng nhất $T_pS$ với ảnh của nó, một không gian con có số chiều $k$ của $T_pM$.

::: proposition prop:sie-tangent-subspace (Không gian tiếp xúc của một đa tạp con) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $S \subseteq M$ là một đa tạp con nhúng có số chiều $k$ và $p \in S$.

1. Trong một bản đồ lát cắt $(U, \varphi) = (U, x^1, \dots, x^m)$ tại $p$, không gian con $T_pS$ được sinh bởi $\partial/\partial x^1|_p, \dots, \partial/\partial x^k|_p$.
2. Một vectơ $v \in T_pM$ nằm trong $T_pS$ khi và chỉ khi $v = \gamma'(0)$ với một đường cong trơn $\gamma \colon (-\varepsilon, \varepsilon) \to M$ nào đó thỏa $\gamma(0) = p$ và $\gamma(t) \in S$ với mọi $t$.
:::

::: proof
*Phần 1.* Trong các bản đồ $\hat\varphi$ và $\varphi$, phép bao hàm là $\mathbf{x} \mapsto (\mathbf{x}, \mathbf{0})$. Theo @prop:tgt-jacobian, $d\iota_p$ biến vectơ tọa độ $\partial/\partial \hat{x}^i|_p$ của $\hat\varphi$ thành $\partial/\partial x^i|_p$ với $i \le k$.

*Phần 2.* Nếu $\gamma$ là một đường cong trơn trong $M$ nhận giá trị trong $S$ thì với $t$ nhỏ, điểm $\gamma(t)$ nằm trong $U \cap S$, nên $m - k$ thành phần cuối của $\varphi \circ \gamma$ triệt tiêu. Theo @def:tgt-velocity, $\gamma'(0) = \sum_i (x^i \circ \gamma)'(0) \, \partial/\partial x^i|_p$, và các số hạng với $i > k$ triệt tiêu, nên $\gamma'(0) \in T_pS$ theo phần 1. Ngược lại, với $v = \sum_{i \le k} a^i \, \partial/\partial x^i|_p$, đường cong $\gamma(t) = \varphi^{-1}\big( \varphi(p) + t(a^1, \dots, a^k, 0, \dots, 0) \big)$ nhận giá trị trong $S$ theo @eq:sie-slice, với $t$ nhỏ, và $\gamma'(0) = v$.
:::

Với $S^2 \subseteq \mathbb{R}^3$, phần thứ hai cho lại mặt phẳng tiếp xúc của @ex:tgt-sphere-velocities: vận tốc của các đường cong trên mặt cầu tại $p$ là các vectơ trực giao với $p$. @sec:sie-level-sets cho một mô tả thứ ba, dưới dạng một hạt nhân.

::: check chk:sie-submanifolds
1. Cho một bản đồ lát cắt cho trục $x$ trong $\mathbb{R}^2$ tại mỗi điểm. Các bản đồ $\hat\varphi$ là gì?
2. Nửa đường thẳng đóng $\{ (x, 0) : x \ge 0 \}$ có phải là một đa tạp con nhúng của $\mathbb{R}^2$ không?
3. Cho $S$ là parabol $y = x^2$. Những vectơ nào tại $(1, 1)$ nằm trong $T_{(1,1)}S$?
:::
