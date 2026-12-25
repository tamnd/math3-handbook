---
title: Dạng chính tắc gần một điểm chính quy
source: content/G4-manifolds/05-vector-fields-flows/07-vff-canonical.md
source_hash: "75e81f72"
translator: agent
reviewed_by: ""
---

Một điểm $p$ với $X_p \ne 0$ là một điểm chính quy của trường $X$, và một điểm với $X_p = 0$ là một điểm kỳ dị. Gần một điểm chính quy, mọi trường đều trông giống nhau: sau một phép đổi bản đồ, nó là trường hằng $\partial/\partial x^1$. Các đường cong tích phân trở thành các đường thẳng song song $x^2, \dots, x^n$ bằng hằng số, như trong @fig:vff-flow-box.

::: theorem thm:vff-flow-box (Định lý hộp dòng) {lean="none: chứng minh cần định lý hàm ngược cho đa tạp, mà Mathlib không có"}
Cho $X$ là một trường vectơ trơn trên $M$ và $p \in M$ với $X_p \ne 0$. Có một bản đồ trơn $(U, (x^i))$ tại $p$ mà trong đó $X = \partial/\partial x^1$ trên $U$.
:::

::: proof
Lấy một bản đồ $(V, (y^i))$ với $y(p) = \mathbf{0}$. Sau một phép đổi tọa độ tuyến tính, ta có thể giả sử $X_p = \partial/\partial y^1|_p$. Cho $\theta$ là dòng của $X$. Theo @thm:vff-fundamental-flows, có một $\varepsilon > 0$ và một tập mở $W \ni \mathbf{0}$ của $\mathbb{R}^{n - 1}$ sao cho
$$ \psi(t, u^2, \dots, u^n) = \theta_t\big( y^{-1}(0, u^2, \dots, u^n) \big) $$
xác định và trơn trên $(-\varepsilon, \varepsilon) \times W$. Đường cong $t \mapsto \psi(t, \mathbf{u})$ là một đường cong tích phân, nên
$$ d\psi_{(t, \mathbf{u})}\Big( \frac{\partial}{\partial t} \Big) = X_{\psi(t, \mathbf{u})} . $$ {#eq:vff-flow-box}
Tại gốc tọa độ, $\psi(0, \mathbf{u}) = y^{-1}(0, \mathbf{u})$ cho $d\psi(\partial/\partial u^j) = \partial/\partial y^j|_p$ với $j \ge 2$, và @eq:vff-flow-box cho $d\psi(\partial/\partial t) = X_p = \partial/\partial y^1|_p$. Vậy $d\psi_{\mathbf{0}}$ khả nghịch. Theo @thm:tgt-inverse-function, $\psi$ là một vi phôi từ một lân cận $N$ của $\mathbf{0}$ lên một tập mở $U \ni p$. Đặt $x = \psi^{-1} \colon U \to N$, với $x^1 = t$. Khi đó $\psi$ là ánh xạ ngược của bản đồ $x$, và $d\psi(\partial/\partial t) = \partial/\partial x^1$ theo định nghĩa của các trường tọa độ. Cùng với @eq:vff-flow-box, ta có $X = \partial/\partial x^1$ trên $U$.
:::

Bản đồ này là một **hộp dòng**: tọa độ $x^1$ là thời gian dọc theo các đường cong, đo từ lát cắt $x^1 = 0$, còn các tọa độ khác cho biết một điểm nằm trên đường cong nào. Định lý này còn được gọi là định lý nắn thẳng. Nó không có tương tự tại một điểm kỳ dị, nơi đường cong là hằng.

::: example ex:vff-polar (Một hộp dòng của trường quay)
Trên $\mathbb{R}^2 \setminus \{\mathbf{0}\}$, lấy trường quay $X = -y \, \partial/\partial x + x \, \partial/\partial y$ và $p = (1, 0)$. Dùng lát cắt $\{ (s, 0) : s > 0 \}$ qua $p$. Cách dựng cho
$$ \psi(t, s) = \theta_t(s, 0) = (s\cos t, \ s\sin t) , $$
tức là tọa độ cực. Định thức Jacobi của nó có độ lớn $s$, nên $\psi$ là một vi phôi từ $(-\pi, \pi) \times (0, \infty)$ lên mặt phẳng bỏ đi tia $x \le 0$, $y = 0$. Trong bản đồ $(t, s)$ trường là $\partial/\partial t$, trường thường được viết là $\partial/\partial\theta$. @fig:vff-flow-box vẽ hộp $|t| \le 0.6$, $0.6 \le s \le 1.4$.
:::

::: figure fig:vff-flow-box {fig=g4-vff-flow-box width=1.0}
(a) Một hộp dòng của trường quay gần $p = (1, 0)$: các cung tròn là các đường cong tích phân, và các tia là các đường cong $t$ bằng hằng số. (b) Cùng hộp đó trong bản đồ $(t, s)$, hình chữ nhật $\lvert t \rvert \le 0.6$, $0.6 \le s \le 1.4$, nơi trường là $\partial/\partial t$ và các đường cong của nó là các đường nằm ngang.
:::

## Nhiều trường cùng lúc

Có thể nắn thẳng nhiều trường cùng lúc không? Các trường tọa độ giao hoán, vì $[\partial/\partial x^i, \partial/\partial x^j] = 0$, và chúng độc lập tại mỗi điểm. Vậy hai trường $X$ và $Y$ với $[X, Y] \ne 0$ không bao giờ là hai trường tọa độ đầu tiên của một bản đồ. Các trường $\partial/\partial x$ và $x \, \partial/\partial y$ của @sec:vff-bracket độc lập tại mỗi điểm có $x \ne 0$, nhưng không thể nắn thẳng chúng cùng lúc gần một điểm như vậy. Điều ngược lại cũng đúng: nếu $X_1, \dots, X_k$ giao hoán và độc lập tại $p$ thì có một bản đồ tại $p$ với $X_i = \partial/\partial x^i$ với $i \le k$. Chương 11 chứng minh điều này bằng định lý Frobenius, dùng các dòng giao hoán của @thm:vff-commuting-flows.

## Điểm kỳ dị

Tại một điểm kỳ dị, định lý hộp dòng không nói gì, và các đường cong có thể có nhiều dáng điệu khác nhau. Các trường tuyến tính trên $\mathbb{R}^2$ cho thấy các trường hợp chính. Với một ma trận $2 \times 2$ $A$, trường $X(\mathbf{x}) = A\mathbf{x}$ có dòng $\theta_t(\mathbf{x}) = e^{tA}\mathbf{x}$, với hàm mũ ma trận, và không điểm duy nhất của nó là $\mathbf{0}$ khi $A$ khả nghịch.

- Một điểm đẩy, $A = I$: các đường cong $e^t \mathbf{x}$ chạy ra xa theo các tia.
- Một điểm hút, $A = -I$: các đường cong $e^{-t}\mathbf{x}$ chạy vào gốc tọa độ.
- Một điểm yên ngựa, $A = \operatorname{diag}(1, -1)$: các đường cong $(e^t x, e^{-t} y)$ là các hyperbol $xy = \text{hằng số}$ và hai trục.
- Một tâm, ma trận quay $A = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$: các đường cong là các đường tròn.

@fig:vff-singular-points vẽ chúng. Các cực của trường quay của $S^2$ là các tâm, và cực nam trở thành gốc tọa độ của mặt phẳng trong @eq:vff-stereographic-rotation.

::: figure fig:vff-singular-points {fig=g4-vff-singular-points width=1.0}
Bốn trường tuyến tính $A\mathbf{x}$ gần không điểm của chúng tại gốc tọa độ, cùng một số đường cong tích phân $e^{tA}\mathbf{x}_0$: một điểm đẩy ($A = I$), một điểm hút ($A = -I$), một điểm yên ngựa ($A = \operatorname{diag}(1, -1)$) và một tâm (phép quay một góc vuông).
:::

Với một trường trên một đa tạp có $X_p = 0$, phần tuyến tính tại $p$ là ma trận $A = D\hat{X}(\hat{p})$ trong một bản đồ. Theo @exr:vff-linear-part, nó thay đổi bằng phép liên hợp khi đổi bản đồ, nên các trị riêng của nó không phụ thuộc vào bản đồ. Khi không có trị riêng nào có phần thực bằng $0$, định lý Hartman-Grobman nói rằng các đường cong gần $p$ trông giống các đường cong của trường tuyến tính, sai khác một đồng phôi. N4 và N10 nghiên cứu các câu hỏi này.

::: check chk:vff-canonical
1. Tìm một bản đồ hộp dòng cho $X = \partial/\partial x + \partial/\partial y$ trên $\mathbb{R}^2$.
2. Trong bốn hình của @fig:vff-singular-points, hình nào có một trường với các đường cong tích phân đầy đủ và đều đóng?
3. Trường $x \, \partial/\partial x$ trên $\mathbb{R}$ có một điểm kỳ dị tại $0$. Tìm một bản đồ hộp dòng gần $x = 1$.
:::
