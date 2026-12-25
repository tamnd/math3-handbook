---
title: "Câu trả lời cho câu hỏi của Hilbert"
source: content/N11-elliptic-equations/09-de-giorgi-nash-moser/06-edg-hilbert.md
source_hash: "b7f6ea8c"
translator: agent
reviewed_by: ""
---

## Từ một ma trận bị chặn đến một hàm trơn

Ta trở lại @sec:edg-opening. Mật độ năng lượng $G$ trơn và thỏa mãn @eq:edg-convex. Theo định lý giá trị trung bình, $|\nabla G(p)| \le |\nabla G(0)| + a_1 |p|$. Vậy với $u \in H^1(U)$ trên một tập bị chặn $U$, trường $\nabla G(\nabla u)$ thuộc $L^2(U)$, và @eq:edg-euler có một nghĩa yếu: $\int_U \nabla G(\nabla u) \cdot \nabla \varphi \, dx = 0$ với mọi $\varphi \in H_0^1(U)$.

::: theorem thm:edg-smooth (Nghiệm yếu của các bài toán biến phân là trơn)
Cho $U \subset \mathbb{R}^n$ mở và bị chặn, và cho $G \in C^\infty(\mathbb{R}^n)$ thỏa mãn @eq:edg-convex. Nếu $u \in H^1(U)$ là một nghiệm yếu của $\operatorname{div} \nabla G(\nabla u) = 0$ trong $U$, thì $u \in C^\infty(U)$.
:::

::: proof
*Kế hoạch.* Ta chưa được phép lấy đạo hàm của phương trình. Vì thế ta lấy các tỉ sai phân. Chúng là nghiệm của các phương trình tuyến tính với các hằng số $a_0$ và $a_1$, và @thm:edg-holder cho thấy chúng liên tục Hölder với các hằng số không phụ thuộc vào bước $h$. Ở giới hạn, $\nabla u$ liên tục Hölder. Khi đó @eq:edg-linearized là một phương trình có hệ số liên tục Hölder, và Chương 6 làm phần còn lại.

*Phương trình của một tỉ sai phân.* Cho $B_{4\rho} \Subset U$ là một hình cầu, cho $h \ne 0$ nhỏ và đặt $v_h = D_k^h u$. Với hầu hết $x \in B_{4\rho}$, đặt
$$ A_h(x) = \int_0^1 D^2 G \big( (1 - s) \nabla u(x) + s \nabla u(x + h e_k) \big) \, ds . $$
Theo định lý cơ bản của giải tích, $\nabla G(\nabla u(x + h e_k)) - \nabla G(\nabla u(x)) = h \, A_h(x) \nabla v_h(x)$. Hàm $u(\cdot + h e_k)$ là nghiệm của cùng phương trình với $u$. Ta trừ hai phương trình và chia cho $h$:
$$ \operatorname{div} (A_h \nabla v_h) = 0 \quad \text{trong } B_{4\rho} . $$ {#eq:edg-quotient-equation}
Ma trận $A_h$ đối xứng và đo được, và nó thỏa mãn @eq:ewk-elliptic với $a_0$ và $a_1$ với mỗi $h$.

*Tính liên tục Hölder.* Theo @prop:edq-quotients, $\lVert v_h \rVert_{L^2(B_{4\rho})} \le \lVert \nabla u \rVert$. Vậy @thm:edg-bounded và @thm:edg-holder cho một cận của $|v_h|$ và của nửa chuẩn Hölder của nó với số mũ $\gamma$ trong $B_{2\rho}$, và cả hai cận đều không phụ thuộc vào $h$. Theo @thm:asc-arzela-ascoli, một dãy $v_{h_j}$ với $h_j \to 0$ hội tụ đều trong $B_\rho$. Với $\varphi \in C_c^\infty(B_\rho)$, ta có $\int v_h \varphi \, dx = - \int u \, D_k^{-h} \varphi \, dx \to - \int u \, \partial_k \varphi \, dx$. Vậy giới hạn là $\partial_k u$, và $\nabla u \in C^{0,\gamma}(\bar B_\rho)$.

*Phương trình tuyến tính.* Theo @prop:edq-caccioppoli áp dụng cho @eq:edg-quotient-equation, các gradient $\nabla v_h$ bị chặn trong $L^2(B_\rho)$. Vậy $v = \partial_k u$ thuộc $H^1(B_\rho)$, và với một dãy con, $\nabla v_h \rightharpoonup \nabla v$ yếu trong $L^2(B_\rho)$. Hàm $\nabla u$ liên tục, nên $A_h \to A = D^2 G(\nabla u)$ đều trong $B_\rho$. Giới hạn của @eq:edg-quotient-equation là $\operatorname{div} (A \nabla v) = 0$ trong $B_\rho$.

*Các đạo hàm cấp cao.* Ma trận $A = D^2 G(\nabla u)$ liên tục Hölder, vì $D^2 G$ trơn và $\nabla u$ bị chặn và liên tục Hölder trong $B_\rho$. Theo @thm:esc-divergence, đổi tỉ lệ sang $B_\rho$, $v \in C^{1,\gamma}(\bar B_{\rho/2})$. Điều này đúng với mỗi $k$ và mỗi hình cầu, nên $u \in C^2(U)$, và gần mỗi điểm $D^2 u$ liên tục Hölder. Bây giờ ta có thể lấy đạo hàm trong @eq:edg-euler:
$$ \sum_{i,j=1}^n \partial_{ij} G(\nabla u) \, \partial_{ij} u = 0 \quad \text{trong } U . $$ {#eq:edg-nondivergence}
Cho $m \ge 1$, và giả sử $\nabla u$ thuộc $C^{m,\gamma}(\bar V)$ với mỗi tập mở $V \Subset U$. Với $m = 1$, ta đã biết điều này. Khi đó các hệ số trong @eq:edg-nondivergence có cùng tính chất đó. @thm:esc-higher với $k = m$ cho $u \in C^{m+2,\gamma}(\bar V)$, nên $\nabla u$ thuộc $C^{m+1,\gamma}(\bar V)$. Bằng quy nạp, $u \in C^\infty(U)$.
:::

Hilbert hỏi về các nghiệm giải tích. Nếu $G$ giải tích, thì $u$ cũng giải tích. Năm 1904, Bernstein chứng minh điều này cho các nghiệm trong mặt phẳng có ba đạo hàm liên tục [@bernstein1904]. Khoảng trống cuối cùng, trong mọi số chiều, là khoảng trống giữa $\nabla u \in L^2$ và $\nabla u \in C^{0,\gamma}$. Phần ghi chú ở cuối chương kể lại câu chuyện này.

::: example ex:edg-material (Một vật dẫn bão hòa)
Cho $G(p) = \frac12 |p|^2 + \frac12 \sqrt{1 + |p|^2}$. Thông lượng ứng với gradient nhiệt độ $p$ là
$$ \nabla G(p) = \Big( 1 + \frac{1}{2 \sqrt{1 + |p|^2}} \Big) \, p . $$
Độ dẫn nhiệt giảm từ $1.5$ xuống $1$ khi gradient tăng. Ma trận $D^2 G(p)$ có trị riêng $1 + \frac12 (1 + |p|^2)^{-3/2}$ theo hướng $p$ và $1 + \frac12 (1 + |p|^2)^{-1/2}$ theo các hướng vuông góc. Vậy @eq:edg-convex đúng với $a_0 = 1$ và $a_1 = \frac32$, và mỗi nghiệm yếu đều trơn.
:::

::: example ex:edg-area (Diện tích)
Cho $G(p) = \sqrt{1 + |p|^2}$, khi đó $\int_U G(\nabla u) \, dx$ là diện tích của đồ thị của $u$. Các trị riêng của $D^2 G(p)$ là $(1 + |p|^2)^{-3/2}$ và $(1 + |p|^2)^{-1/2}$. Chúng không có cận dưới dương, và @thm:edg-smooth không áp dụng được. Giả sử ta biết rằng $|\nabla u| \le M$. Ta chỉ sửa $G$ khi $|p| > M$. Đặt $\tilde G(p) = h(|p|)$, trong đó $h(0) = 1$, $h'(0) = 0$, và $h''(r) = (1 + r^2)^{-3/2}$ với $r \le M$. Với $r \ge M$, kéo dài $h''$ thành một hàm trơn có giá trị nằm giữa hai hằng số dương. Các trị riêng của $D^2 \tilde G$ là $h''(r)$ và $\frac{h'(r)}{r}$, số sau là một trung bình của $h''$. Vậy $\tilde G$ thỏa mãn @eq:edg-convex, và $u$ là nghiệm của phương trình ứng với $\tilde G$. Một nghiệm Lipschitz của phương trình mặt cực tiểu là trơn. Chương 11 tìm cận $M$.
:::

Ở đây điều cốt yếu là chỉ có một phương trình. Với một hệ phương trình có nhiều hàm chưa biết, phát biểu tương tự của @thm:edg-holder là sai khi $n \ge 3$. Chương 12 có một ví dụ do chính De Giorgi tìm ra.

::: check chk:edg-hilbert
1. Vì sao chứng minh của @thm:edg-smooth không dùng $\partial_k u$ ngay từ đầu?
2. Chứng minh của @thm:edg-smooth sẽ hỏng ở chỗ nào nếu $A_h$ có các hằng số eliptic phụ thuộc vào $h$?
3. Hàm $u = |x|$ trong $B_1$ có là nghiệm yếu của @eq:edg-euler với một $G$ nào đó thỏa mãn @eq:edg-convex không?
4. Chỉ giả sử $G \in C^{2}$. Chứng minh vẫn còn cho điều gì?
:::

## Các hàm cực tiểu không có phương trình {#sec:edg-minimizers}

Phần này là tùy chọn, và phần còn lại của cuốn sách không phụ thuộc vào nó. Nó dẫn tới N17 về phép tính biến phân.

N17 bắt đầu từ một năng lượng $\int_U G(x, u, \nabla u) \, dx$ và tìm các hàm làm cực tiểu nó. Sự tồn tại của một hàm cực tiểu trong $W^{1,p}(U)$ suy ra từ tính compact yếu, nếu $G$ lồi theo biến cuối cùng. Hàm cực tiểu là một hàm trong một không gian Sobolev, và @thm:edg-smooth là cầu nối từ nó tới một hàm mà ta có thể lấy đạo hàm.

Phương pháp của De Giorgi làm được nhiều hơn những gì chứng minh ở trên cho thấy. Các chứng minh của ta cho @thm:edg-bounded và @thm:edg-holder chỉ dùng các bất đẳng thức mức cho $u$ và $-u$. Một hàm cực tiểu thỏa mãn chúng một cách trực tiếp. So sánh năng lượng của $u$ với năng lượng của $u - \eta (u - k)_+$, với một hàm $\eta$ mà $\eta = 1$ trên $B_\rho$ và $\eta = 0$ ngoài $B_r$. Nếu $a_0 |p|^2 \le G \le a_1 |p|^2$, thì phép so sánh cho
$$ \int_{B_\rho} |\nabla (u - k)_+|^2 \, dx \le C \int_{B_r \setminus B_\rho} |\nabla (u - k)_+|^2 \, dx + \frac{C}{(r - \rho)^2} \int_{B_r} (u - k)_+^2 \, dx , $$ {#eq:edg-minimizer}
và việc lấp lỗ hổng như trong @exr:edq-hole cho một bất đẳng thức thuộc loại @eq:edg-levels. Vậy một hàm cực tiểu liên tục Hölder ngay cả khi $G$ không có đạo hàm, tức là khi không có phương trình nào. N17 cũng xét các năng lượng với $|p|^m$ thay cho $|p|^2$, khi đó phương trình suy biến ở nơi $\nabla u = 0$.
