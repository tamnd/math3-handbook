---
title: Định lý hàm ngược trên đa tạp
source: content/G4-manifolds/02-tangent-spaces/06-tgt-inverse.md
source_hash: "fa5e6b6c"
translator: agent
reviewed_by: ""
---

N2 đã chứng minh định lý hàm ngược cho các ánh xạ giữa các tập mở của $\mathbb{R}^n$. Vì trong bản đồ đa tạp trông giống các tập mở của $\mathbb{R}^n$, định lý chuyển sang đa tạp mà không cần làm gì thêm. Mục này phát biểu định lý, áp dụng nó cho mặt phẳng xạ ảnh, và thực hiện hai lời hứa của Chương 1.

## Định lý

::: theorem thm:tgt-inverse-function (Định lý hàm ngược cho đa tạp) {lean="none: Mathlib chỉ có định lý hàm ngược cho các ánh xạ giữa các không gian định chuẩn"}
Cho $F \colon M \to N$ là một ánh xạ trơn giữa hai đa tạp có cùng số chiều $n$, và cho $p \in M$. Nếu $dF_p \colon T_pM \to T_{F(p)}N$ là một đẳng cấu thì có các tập mở $U \ni p$ và $V \ni F(p)$ sao cho $F|_U \colon U \to V$ là một vi phôi.
:::

::: proof
Lấy các bản đồ $(U_0, \varphi)$ tại $p$ và $(V_0, \psi)$ tại $F(p)$ với $F(U_0) \subseteq V_0$, và đặt $\hat{F} = \psi \circ F \circ \varphi^{-1}$. Theo @eq:tgt-differential-coordinates, ma trận Jacobi $D\hat{F}(\varphi(p))$ là ma trận của $dF_p$, nên nó khả nghịch. Theo định lý hàm ngược của N2 (@thm:inverse-function), có các tập mở $W \ni \varphi(p)$ và $W' \ni \psi(F(p))$ sao cho $\hat{F} \colon W \to W'$ là một song ánh có ánh xạ ngược trơn. Đặt $U = \varphi^{-1}(W)$ và $V = \psi^{-1}(W')$. Khi đó $F|_U = \psi^{-1} \circ \hat{F} \circ \varphi$ là hợp của các vi phôi $U \to W \to W' \to V$.
:::

Một ánh xạ trơn $F$ là một [[local-diffeomorphism|vi phôi địa phương]] khi mỗi điểm của $M$ có một lân cận mở $U$ sao cho $F(U)$ mở và $F|_U \colon U \to F(U)$ là một vi phôi. Đây là khái niệm của N2, với đa tạp thay cho tập mở. Theo @thm:tgt-inverse-function và quy tắc dây chuyền, $F$ là một vi phôi địa phương khi và chỉ khi $dF_p$ là một đẳng cấu tại mọi điểm $p$. Một vi phôi địa phương là một ánh xạ mở, vì nó biến mỗi tập mở nhỏ thành một tập mở.

Một vi phôi địa phương không nhất thiết là đơn ánh. Ánh xạ $\theta \mapsto (\cos\theta, \sin\theta)$ từ $\mathbb{R}$ vào $S^1$ là một vi phôi địa phương, và nó quấn đường thẳng quanh đường tròn vô hạn lần. Một vi phôi địa phương song ánh là một vi phôi, vì ánh xạ ngược của nó trơn gần mỗi điểm.

## Phủ kép của mặt phẳng xạ ảnh

::: proposition prop:tgt-double-cover (Mặt cầu phủ mặt phẳng xạ ảnh hai lần) {lean="none: phát biểu dùng cấu trúc trơn của mặt phẳng xạ ảnh, mà thư viện này chưa định nghĩa"}
Ánh xạ thương $\pi \colon S^2 \to \mathbb{R}P^2$ là một vi phôi địa phương. Mỗi điểm $[\mathbf{x}]$ có đúng hai nghịch ảnh $\pm\mathbf{x}/\lVert \mathbf{x} \rVert$. Mỗi miền bản đồ afin $U_i = \{ x^i \ne 0 \}$ có nghịch ảnh $\{ x^i > 0 \} \cup \{ x^i < 0 \}$ gồm hai bán cầu mở, và $\pi$ biến mỗi bán cầu một cách vi phôi lên $U_i$.
:::

::: proof
Hai nghịch ảnh đến từ @def:smf-real-projective-space. Lấy $i = 3$, nên $U_3 = \{ z \ne 0 \}$ với bản đồ $\varphi_3[x : y : z] = (x/z, y/z)$. Trên bán cầu trên mở $H_+ = \{ z > 0 \}$, ánh xạ $\varphi_3 \circ \pi$ là $(x, y, z) \mapsto (x/z, y/z)$, một ánh xạ trơn. Ánh xạ ngược của nó là $\mathbf{a} \mapsto (\mathbf{a}, 1)/\sqrt{1 + \lVert \mathbf{a} \rVert^2}$, điểm của $H_+$ nằm trên đường thẳng qua $(\mathbf{a}, 1)$. Ánh xạ ngược này trơn khi xem là ánh xạ vào $\mathbb{R}^3$, do đó trơn khi xem là ánh xạ vào $S^2$ trong mỗi bản đồ chiếu nổi. Vậy $\pi|_{H_+} \colon H_+ \to U_3$ là một vi phôi. Điều tương tự đúng cho $H_- = \{ z < 0 \}$, với ánh xạ ngược $\mathbf{a} \mapsto -(\mathbf{a}, 1)/\sqrt{1 + \lVert \mathbf{a} \rVert^2}$. Các bản đồ afin khác cũng làm như vậy, và sáu bán cầu mở phủ $S^2$.
:::

Ta cũng có thể thấy điều này qua biểu diễn địa phương @eq:tgt-quotient-local, $\hat{\pi}(\mathbf{u}) = 2\mathbf{u}/(s - 1)$ với $s = \lVert \mathbf{u} \rVert^2$. Ma trận Jacobi của nó là
$$ D\hat{\pi}(\mathbf{u}) = \frac{2}{s - 1} \, I - \frac{4}{(s - 1)^2} \, \mathbf{u}\mathbf{u}^{\mathsf T} . $$
Vectơ $\mathbf{u}$ là một vectơ riêng với trị riêng $2/(s - 1) - 4s/(s - 1)^2 = -2(s + 1)/(s - 1)^2$, và một vectơ trực giao với $\mathbf{u}$ có trị riêng $2/(s - 1)$. Vậy
$$ \det D\hat{\pi}(\mathbf{u}) = -\frac{4(s + 1)}{(s - 1)^3} , $$ {#eq:tgt-double-cover-det}
không bao giờ bằng không khi $s \ne 1$. Tại $\mathbf{u} = (2, 0)$ nó bằng $-20/27$, và tại $\mathbf{u} = (0.5, 0)$ nó bằng $320/27$. Gói `examples/G4/tangent` tính ma trận Jacobi bằng @alg:tgt-pushforward và tìm được $-0.740741$ và $11.851852$, cùng các giá trị đó tới sáu chữ số thập phân.

Dấu của định thức đổi giữa hai bán cầu $s < 1$ và $s > 1$ của bản đồ $\varphi_N$, tức là bán cầu nam và bán cầu bắc. Ánh xạ xuyên tâm đối biến bán cầu này thành bán cầu kia, và $\pi$ không phân biệt được chúng. Chương 9 biến điều này thành chứng minh rằng $\mathbb{R}P^2$ không định hướng được. @fig:tgt-double-cover cho thấy hai đĩa nhỏ quanh $\mathbf{p}$ và $-\mathbf{p}$ cùng được biến lên một đĩa của $\mathbb{R}P^2$.

::: figure fig:tgt-double-cover {fig=g4-tgt-double-cover width=1.0}
Phủ kép $S^2 \to \mathbb{R}P^2$. (a) Hai đĩa nhỏ trên $S^2$ quanh hai điểm xuyên tâm đối $\mathbf{p}$ và $-\mathbf{p}$, mỗi đĩa có một hướng được đánh dấu. (b) Ảnh chung của chúng trong bản đồ afin $\varphi_3$ của $\mathbb{R}P^2$. Hai hướng được đánh dấu đến nơi bị quay theo hai chiều ngược nhau, vì ánh xạ xuyên tâm đối đảo hướng của mặt cầu.
:::

## Tính bất biến của số chiều và của biên

Chương 1 đã dùng hai sự kiện mà nó không chứng minh. Sự kiện thứ nhất là số chiều của một đa tạp trơn được xác định tốt. Sự kiện thứ hai là không có điểm nào của một đa tạp có biên vừa là điểm trong vừa là điểm biên. Cả hai đều suy ra từ đại số tuyến tính của vi phân.

::: theorem thm:tgt-invariance (Tính bất biến của số chiều và của biên) {lean="none: thư viện này chưa phát biểu kết quả này"}
1. Nếu một tập mở khác rỗng của $\mathbb{R}^m$ vi phôi với một tập mở của $\mathbb{R}^n$ thì $m = n$. Vậy một đa tạp trơn khác rỗng có một số chiều duy nhất.
2. Cho $M$ là một đa tạp trơn có biên. Không có điểm nào của $M$ vừa là điểm trong vừa là điểm biên. Vậy $M$ là hợp rời của $\operatorname{Int} M$ và $\partial M$.
:::

::: proof
1. Cho $F \colon U \to V$ là một vi phôi và $\mathbf{a} \in U$. Theo @thm:tgt-chain-rule, $dF_{\mathbf{a}} \colon T_{\mathbf{a}}U \to T_{F(\mathbf{a})}V$ là một đẳng cấu. Theo @thm:tgt-basis hai không gian này có số chiều $m$ và $n$, nên $m = n$. Nếu một đa tạp có các bản đồ vào $\mathbb{R}^m$ và vào $\mathbb{R}^n$ tại cùng một điểm, ánh xạ chuyển của chúng sẽ là một vi phôi giữa các tập mở khác rỗng của $\mathbb{R}^m$ và $\mathbb{R}^n$.

2. Giả sử $p$ có một bản đồ $(U, \varphi)$ với $\varphi(p)$ nằm trong tập mở $\{ x^n > 0 \}$, và một bản đồ $(V, \psi)$ với $\psi(p) \in \partial\mathbb{H}^n$. Thu nhỏ $U$ sao cho $U \subseteq V$ và $\varphi(U) \subseteq \{ x^n > 0 \}$. Khi đó $\varphi(U)$ mở trong $\mathbb{R}^n$. Ánh xạ $\tau = \psi \circ \varphi^{-1} \colon \varphi(U) \to \mathbb{H}^n$ trơn, với giá trị trong $\mathbb{H}^n$. Ánh xạ ngược $\sigma = \varphi \circ \psi^{-1}$ của nó trơn trên $\psi(U)$ theo nghĩa của Chương 1: gần $\psi(p)$, nó mở rộng được thành một ánh xạ trơn $\tilde{\sigma}$ trên một tập mở của $\mathbb{R}^n$. Từ $\tilde{\sigma} \circ \tau = \mathrm{id}$ gần $\varphi(p)$ và quy tắc dây chuyền, $D\tilde{\sigma}(\psi(p)) \, D\tau(\varphi(p)) = I_n$. Vậy ma trận vuông $D\tau(\varphi(p))$ khả nghịch. Theo @thm:inverse-function, $\tau$ biến một lân cận của $\varphi(p)$ lên một tập mở của $\mathbb{R}^n$ chứa $\psi(p)$. Mỗi tập mở của $\mathbb{R}^n$ chứa một điểm có $x^n = 0$ đều chứa các điểm có $x^n < 0$. Nhưng $\tau$ nhận giá trị trong $\mathbb{H}^n$, mâu thuẫn.
:::

Với đa tạp tôpô, cả hai khẳng định cũng đúng, nhưng khi đó không có vi phân để dùng. G5 chứng minh chúng bằng đồng điều. Các chứng minh trơn ở trên cho thấy cách dùng điển hình của vi phân: một câu hỏi về ánh xạ trở thành một câu hỏi về ánh xạ tuyến tính, và đại số tuyến tính trả lời nó.

::: check chk:tgt-inverse
1. Tại những điểm nào thì $F(x, y) = (e^x \cos y, e^x \sin y)$ là một vi phôi địa phương của $\mathbb{R}^2$? Nó có phải là một vi phôi lên ảnh của nó không?
2. Chứng minh rằng ánh xạ $S^1 \to S^1$, $z \mapsto z^2$ trong ký hiệu số phức, là một vi phôi địa phương, và đếm số nghịch ảnh của mỗi điểm.
3. Phần 1 của @thm:tgt-invariance nói về vi phôi. Tại sao chứng minh của nó không dùng được cho các phép đồng phôi giữa các tập mở của $\mathbb{R}^m$ và $\mathbb{R}^n$?
:::
