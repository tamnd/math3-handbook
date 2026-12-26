---
title: "Đồ thị"
source: content/N20-geometric-measure-theory/11-minimizing-hypersurfaces/03-mnsr-graphs.md
source_hash: "0f1fb68b"
translator: agent
reviewed_by: ""
---

Ta viết các điểm của $\mathbb{R}^n$ dưới dạng $(z, t)$ với $z \in \mathbb{R}^{n-1}$ và $t \in \mathbb{R}$. Cho $D \subset \mathbb{R}^{n-1}$ là mở và $u \colon D \to \mathbb{R}$ là Lipschitz. Tập $\{ (z, t) : z \in D, \, t < u(z) \}$ là miền ở dưới đồ thị. Theo @prop:fper-lipschitz và @prop:arco-surfaces, chu vi của nó trong $A \times \mathbb{R}$ là
$$ \int_A \sqrt{1 + |\nabla u|^2} \, dz \qquad \text{với tập mở } A \Subset D , $$ {#eq:mnsr-graph-area}
và pháp tuyến ngoài của nó tại $(z, u(z))$ là
$$ \nu = \frac{(-\nabla u, 1)}{\sqrt{1 + |\nabla u|^2}} \qquad \text{với hầu hết mọi } z \in D . $$ {#eq:mnsr-graph-normal}
Một hàm $u \in C^2(D)$ có diện tích nhỏ nhất với các giá trị biên của nó thì thỏa mãn phương trình mặt cực tiểu của @def:eql-minimal-surface,
$$ \operatorname{div} \frac{\nabla u}{\sqrt{1 + |\nabla u|^2}} = 0 . $$ {#eq:mnsr-equation}
Ta đi từ một tập cực tiểu hóa tới phương trình, rồi đi ngược lại.

## Một biên Lipschitz là trơn

::: theorem thm:mnsr-lipschitz-smooth (Lipschitz kéo theo trơn) {lean="none: Mathlib has no sets of finite perimeter"}
Cho $E$ là một tập cực tiểu hóa trong $U$. Cho $D \subset \mathbb{R}^{n-1}$ là một hình cầu mở và $J \subset \mathbb{R}$ là một khoảng mở bị chặn với $Z = D \times J \Subset U$. Giả sử $\partial E \cap Z$ là đồ thị của một hàm Lipschitz $u \colon D \to J$. Khi đó $u \in C^\infty(D)$, và $u$ thỏa mãn @eq:mnsr-equation. Tập $E \cap Z$ là một trong hai phía của đồ thị trong $Z$, sai khác một tập có độ đo không.
:::

::: proof
*Phía.* Các phần của $Z$ ở trên và ở dưới đồ thị là liên thông, và chúng không chứa điểm nào của $\partial E$. Vậy mỗi phần nằm trong $E$ hoặc nằm ngoài $E$, sai khác một tập có độ đo không. Nếu cả hai phần nằm trong $E$, hoặc cả hai nằm ngoài, thì $D1_E = 0$ trong $Z$, và $\partial E \cap Z$ sẽ rỗng. Vậy $E$ là một phía. Một phép đối xứng $t \mapsto -t$ và việc lấy phần bù không làm khẳng định thay đổi, nên hãy cho $E$ là phần ở dưới.

*Phương trình yếu.* Cho $\varphi \in C_c^\infty(D)$. Hàm $u$ liên tục với giá trị trong $J$, nên với $|s|$ nhỏ, đồ thị của $u + s\varphi$ trên giá của $\varphi$ vẫn nằm trong một tập con compact của $Z$. Miền ở dưới đồ thị này trong $Z$, cùng với $E \setminus Z$, là một tập so sánh. Vậy hàm
$$ s \mapsto \int_D \sqrt{1 + |\nabla u + s \nabla\varphi|^2} \, dz $$
có cực tiểu tại $s = 0$. Ta được phép lấy đạo hàm dưới dấu tích phân, vì hàm dưới dấu tích phân có đạo hàm bị chặn theo $s$. Điều này cho
$$ \int_D \frac{\nabla u \cdot \nabla\varphi}{\sqrt{1 + |\nabla u|^2}} \, dz = 0 \qquad \text{với mọi } \varphi \in C_c^\infty(D) . $$ {#eq:mnsr-weak-equation}

*Tính trơn.* Hàm $G(p) = \sqrt{1 + |p|^2}$ là lồi, nhưng các giá trị riêng của $D^2G(p)$ tiến tới $0$ khi $|p| \to \infty$. Vậy @thm:edg-smooth không áp dụng được cho $G$. Cho $M$ là một cận cho $|\nabla u|$. Trong @ex:edg-area có một hàm $\tilde G \in C^\infty(\mathbb{R}^{n-1})$ với $\tilde G(p) = G(p)$ khi $|p| \le M$, và các giá trị riêng của $D^2\tilde G$ nằm giữa hai hằng số dương. Khi đó $\nabla\tilde G(\nabla u) = \nabla G(\nabla u)$ hầu khắp nơi, và $u \in H^1(D)$ là một nghiệm yếu của $\operatorname{div} \nabla\tilde G(\nabla u) = 0$. Theo @thm:edg-smooth, $u \in C^\infty(D)$. Bây giờ ta lấy tích phân từng phần trong @eq:mnsr-weak-equation và được @eq:mnsr-equation tại mỗi điểm.
:::

Chứng minh của @thm:edg-smooth chứa định lý De Giorgi, Nash và Moser (@thm:edg-holder) và các ước lượng Schauder (@thm:esc-higher). Với $n = 2$, trường hợp mà N11 bỏ qua, @eq:mnsr-weak-equation nói rằng $u'/\sqrt{1 + u'^2}$ là hằng. Vậy $u$ là affine.

## Một nghiệm cho một tập cực tiểu hóa

::: theorem thm:mnsr-graph-minimizes (Đồ thị cực tiểu có chu vi nhỏ nhất) {lean="none: Mathlib has no sets of finite perimeter"}
Cho $D \subset \mathbb{R}^{n-1}$ là mở, và cho $u \in C^2(D)$ thỏa mãn phương trình mặt cực tiểu. Khi đó $E = \{ (z, t) : z \in D, \, t < u(z) \}$ là một tập cực tiểu hóa trong $D \times \mathbb{R}$.
:::

::: proof
Pháp tuyến trong @eq:mnsr-graph-normal không chứa $t$. Vậy nó xác định một trường trên toàn bộ $D \times \mathbb{R}$,
$$ X(z, t) = \frac{(-\nabla u(z), 1)}{\sqrt{1 + |\nabla u(z)|^2}} , \qquad |X| = 1 , \qquad \operatorname{div} X = -\operatorname{div} \frac{\nabla u}{\sqrt{1 + |\nabla u|^2}} = 0 . $$ {#eq:mnsr-calibration}
Trường này thuộc lớp $C^1$, và $X = \nu_E$ trên đồ thị (@fig:mnsr-calibration). Cho $F$ là một tập so sánh trong $W$ với $P(F; W) < \infty$, và cho $A$ là bao đóng của $E \Delta F$. Lấy $\zeta \in C_c^\infty(W)$ với $0 \le \zeta \le 1$ và $\zeta = 1$ trong một lân cận của $A$. Trên $A$ ta có $\operatorname{div}(\zeta X) = \operatorname{div} X = 0$. Vậy $E$ và $F$ cho cùng một tích phân của $\operatorname{div}(\zeta X)$, và @eq:fper-normal cho
$$ \int \zeta \, d|D1_E| = \int \zeta X \cdot \nu_E \, d|D1_E| = \int \zeta X \cdot \nu_F \, d|D1_F| \le \int \zeta \, d|D1_F| . $$ {#eq:mnsr-calibrated}
Ở ngoài $A$, các độ đo của $E$ và $F$ trùng nhau, và $\zeta = 1$ trên $A$. Vậy $P(E; A) \le P(F; A)$.
:::

Tập $D$ không cần lồi, và ta không đòi hỏi gì về các giá trị của $u$ tại $\partial D$. Tập so sánh không cần là một đồ thị. Một trường có ba tính chất này được gọi là một *dạng định cỡ* của mặt: độ dài $1$, divergence $0$, và bằng pháp tuyến trên mặt. Ta đã dùng phương pháp này trong @ex:fper-two-arcs, và Chương 9 có một dạng tổng quát của nó.

::: figure fig:mnsr-calibration {fig=n20-mnsr-calibration width=0.9}
Trường pháp tuyến của một đồ thị, được dời lên và xuống. Các mũi tên không phụ thuộc vào độ cao. Với một nghiệm của phương trình mặt cực tiểu, trường này có divergence $0$. Đường nét đứt là biên của một tập so sánh, và diện tích của nó ít nhất bằng thông lượng của trường qua nó.
:::

::: example ex:mnsr-scherk (Mặt Scherk)
Đặt $Q = (-\frac\pi2, \frac\pi2)^2$ và
$$ u(x, y) = \log \frac{\cos x}{\cos y} . $$ {#eq:mnsr-scherk}
Khi đó $u_x = -\tan x$, $u_y = \tan y$, $u_{xy} = 0$, $u_{xx} = -(1 + \tan^2 x)$ và $u_{yy} = 1 + \tan^2 y$. Với hai biến, phương trình có dạng @eq:eql-lagrange, và ta có
$$ (1 + u_y^2) \, u_{xx} - 2 u_x u_y u_{xy} + (1 + u_x^2) \, u_{yy} = -(1 + \tan^2 y)(1 + \tan^2 x) + (1 + \tan^2 x)(1 + \tan^2 y) = 0 . $$
Vậy miền ở dưới đồ thị là một tập cực tiểu hóa trong $Q \times \mathbb{R}$. Công thức có nghĩa ở mọi nơi có $\cos x \cos y > 0$. Đây là tập các ô đen của một bàn cờ có các ô vuông cạnh $\pi$. Trong $Q$, hàm $u$ tiến tới $-\infty$ tại các cạnh $x = \pm\frac\pi2$ và tiến tới $+\infty$ tại các cạnh $y = \pm\frac\pi2$ (@fig:mnsr-scherk). Tại một đỉnh của hình vuông, $u$ không có giới hạn. Pháp tuyến trở nên nằm ngang tại các cạnh, vì $|\nabla u| \to \infty$. Không nghiệm nào của phương trình kéo dài $u$ qua một cạnh.
:::

::: figure fig:mnsr-scherk {fig=n20-mnsr-scherk width=0.95}
(a) Mặt Scherk trên một phần của hình vuông $Q$, được cắt ở các độ cao $\pm 2.2$. (b) Các hình vuông trong đó $\cos x \cos y > 0$, và các đường mức của $u$ trong hình vuông ở giữa. Trên hai đường chéo của nó, $u = 0$.
:::

Một nghiệm trên toàn bộ $\mathbb{R}^{n-1}$ có phải là affine không? Với $n = 3$, ta chứng minh điều này trong Mục 11.7. Chương 12 trả lời câu hỏi trong mọi số chiều.

::: check chk:mnsr-graphs
1. Vì sao chứng minh của @thm:mnsr-graph-minimizes thất bại với miền ở dưới một đồ thị nếu ta xét các tập so sánh trong $\mathbb{R}^n$ chứ không phải trong $D \times \mathbb{R}$?
2. Cho $E$ là miền ở dưới đồ thị của $|x|$ với $n = 2$. Bước nào trong chứng minh của @thm:mnsr-lipschitz-smooth cho thấy $E$ không phải là một tập cực tiểu hóa?
3. Tìm pháp tuyến đơn vị của mặt Scherk tại điểm nằm trên $(0, 0)$ và tại điểm nằm trên $(\frac\pi4, 0)$.
:::
