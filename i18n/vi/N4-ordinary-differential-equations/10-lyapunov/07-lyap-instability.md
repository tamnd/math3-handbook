---
title: "Tính không ổn định và việc tìm hàm Lyapunov"
source: content/N4-ordinary-differential-equations/10-lyapunov/07-lyap-instability.md
source_hash: "9e76f750"
translator: agent
reviewed_by: ""
---

Một hàm Lyapunov chứng minh tính ổn định. Để chứng minh tính không ổn định, ta cần một hàm tăng dọc theo các nghiệm gần $\mathbf{p}$, ít nhất là trong một miền mà các nghiệm có thể đi vào từ những điểm gần $\mathbf{p}$ tùy ý. Định lý Chetaev phát biểu chính xác điều này. Phần cuối của mục so sánh các miền nằm trong miền hút mà các phương pháp của chương này cho ta với một phép tính trực tiếp.

## Định lý Chetaev

::: theorem thm:lyap-chetaev (Định lý không ổn định của Chetaev)
Cho $\mathbf{p}$ là một điểm cân bằng, cho $B_r$ là một hình cầu tâm $\mathbf{p}$ với $\overline{B}_r \subseteq W$, và cho $V \colon B_r \to \mathbb{R}$ thuộc lớp $C^1$. Giả sử $G \subseteq B_r$ là một tập mở sao cho

1. mọi hình cầu tâm $\mathbf{p}$ đều giao với $G$,
2. $V > 0$ và $\dot V > 0$ trên $G$,
3. $V = 0$ tại mỗi điểm biên của $G$ trong $B_r$.

Khi đó $\mathbf{p}$ không ổn định.
:::

::: proof
Kế hoạch: một nghiệm xuất phát trong $G$ không thể rời $G$ qua biên của nó, và nó không thể ở lại trong một phần compact của $G$, vì ở đó $V$ tăng không bị chặn.

Cố định $\varepsilon$ với $0 < \varepsilon < r$. Ta chứng tỏ rằng mọi hình cầu $B_\delta$ tâm $\mathbf{p}$ đều chứa một điểm có nghiệm rời khỏi $\overline{B}_\varepsilon$. Chọn $\boldsymbol{\xi} \in G \cap B_\delta$ theo điều kiện 1, và cho $a = V(\boldsymbol{\xi}) > 0$. Giả sử $\mathbf{x}(t) = \varphi_t(\boldsymbol{\xi})$ ở lại trong $\overline{B}_\varepsilon$ với mọi $t \ge 0$ trong khoảng của nó. Khi đó theo @thm:exu-blowup nó tồn tại với mọi $t \ge 0$.

Nghiệm ở lại trong $G$. Nếu không, cho $t_1$ là thời điểm đầu tiên với $\mathbf{x}(t_1) \notin G$. Trên $[0, t_1)$ nghiệm nằm trong $G$, nơi $\dot V > 0$, nên $V(\mathbf{x}(t)) \ge a$ ở đó và $V(\mathbf{x}(t_1)) \ge a$ do tính liên tục. Nhưng $\mathbf{x}(t_1)$ là một điểm biên của $G$ trong $B_r$, nên $V(\mathbf{x}(t_1)) = 0$ theo điều kiện 3. Đây là một mâu thuẫn.

Vậy $V(\mathbf{x}(t)) \ge a$ với mọi $t \ge 0$, và $\mathbf{x}(t)$ nằm trong tập $K = \{ \mathbf{x} \in \overline{G} \cap \overline{B}_\varepsilon : V(\mathbf{x}) \ge a \}$. Tập này compact. Theo điều kiện 3, nó không chứa điểm biên nào của $G$, nên $K \subseteq G$ và $\dot V > 0$ trên $K$. Cho $m > 0$ là giá trị nhỏ nhất của $\dot V$ trên $K$. Theo @eq:lyap-chain, $V(\mathbf{x}(t)) \ge a + mt$, dần tới $\infty$. Nhưng $V$ bị chặn trên tập compact $K$. Mâu thuẫn này chứng tỏ nghiệm rời khỏi $\overline{B}_\varepsilon$, và $\mathbf{p}$ không ổn định.
:::

Trường hợp đơn giản nhất lấy $G = \{ \mathbf{x} \in B_r : V(\mathbf{x}) > 0 \}$. Khi đó điều kiện 3 đúng do tính liên tục. Vậy $\mathbf{p}$ không ổn định khi $V(\mathbf{p}) = 0$, $V$ nhận giá trị dương tại những điểm gần $\mathbf{p}$ tùy ý, và $\dot V > 0$ trên $B_r$ trừ tại $\mathbf{p}$. Đây chính là định lý không ổn định của Lyapunov. Nó bao gồm trường hợp điểm nguồn, khi mọi trị riêng của tuyến tính hóa có phần thực dương (@exr:lyap-source).

::: example ex:lyap-cubic-unstable (Các số hạng bậc ba đẩy ra ngoài)
Xét $x_1' = -x_2 + x_1^3$, $x_2' = x_1 + x_2^3$. Với $V = x_1^2 + x_2^2$,
$$ \dot V = 2 x_1 (-x_2 + x_1^3) + 2 x_2 (x_1 + x_2^3) = 2 (x_1^4 + x_2^4) , $$
là số dương trừ tại $\mathbf{0}$. Vậy $\mathbf{0}$ không ổn định. So sánh với @ex:lyap-cubic-pair, có cùng tuyến tính hóa, một tâm, và có gốc tọa độ ổn định tiệm cận. Ở đây $V$ tăng dọc theo mọi nghiệm khác $\mathbf{0}$, và @exr:lyap-cubic-blowup chỉ ra rằng các nghiệm thậm chí đi ra vô cùng trong thời gian hữu hạn.
:::

::: example ex:lyap-inverted-pendulum (Con lắc ngược)
Đo góc $u$ của con lắc từ vị trí thẳng đứng hướng lên, và cho $v = u'$. Vì $\sin(u + \pi) = -\sin u$, phương trình con lắc trở thành $u' = v$, $v' = \sin u$. Năng lượng vô dụng ở đây, vì vị trí thẳng đứng hướng lên là một điểm yên ngựa của năng lượng chứ không phải một cực trị. Thay vào đó, lấy $V = uv$. Khi đó
$$ \dot V = v \cdot v + u \sin u = v^2 + u \sin u , $$
là số dương với $0 < \lVert (u, v) \rVert < \pi$, vì $u \sin u > 0$ khi $0 < |u| < \pi$. Cho $r = 1.2$ và $G = \{ (u, v) \in B_r : uv > 0 \}$. Mọi hình cầu tâm $\mathbf{0}$ đều giao với $G$, $V > 0$ và $\dot V > 0$ trên $G$, và biên của $G$ trong $B_r$ nằm trên các trục, nơi $V = 0$. Theo @thm:lyap-chetaev, vị trí thẳng đứng hướng lên không ổn định. @fig:lyap-chetaev cho thấy miền này. Ở đây $V$ nhận giá trị âm gần $\mathbf{0}$, trong góc phần tư thứ hai và thứ tư, nên trường hợp đơn giản nhất của Lyapunov không áp dụng được. Miền $G$ là điều Chetaev bổ sung.
:::

::: figure fig:lyap-chetaev {fig=n4-lyap-chetaev width=1.0}
Con lắc ngược $u' = v$, $v' = \sin u$ với $V = uv$. Miền $G$ (tô bóng) gồm các điểm của góc phần tư thứ nhất và thứ ba nằm bên trong đường tròn nét đứt bán kính $1.2$, nơi $V > 0$. Ở đó $\dot V = v^2 + u \sin u > 0$. Các quỹ đạo xuất phát trong $G$ gần gốc tọa độ rời khỏi đường tròn, và các quỹ đạo từ hai góc phần tư còn lại đi vào $G$ hoặc đi ngang qua.
:::

::: pitfall pit:lyap-chetaev-boundary (Điều kiện biên)
Điều kiện 3 của @thm:lyap-chetaev là cần thiết. Với hệ ổn định tiệm cận $x_1' = -x_1$, $x_2' = -x_2$, lấy $V = 1 - x_1^2 - x_2^2$ và $G = \{ \mathbf{x} \in B_1 : x_1 > 0 \}$. Khi đó $V > 0$ và $\dot V = 2(x_1^2 + x_2^2) > 0$ trên $G$, và mọi hình cầu tâm $\mathbf{0}$ đều giao với $G$. Điều kiện 3 không thỏa mãn, vì $V = 1 - x_2^2 > 0$ tại các điểm biên $(0, x_2)$, và gốc tọa độ vẫn ổn định.
:::

## Tìm một hàm Lyapunov

Không có phương pháp tổng quát nào tìm được một hàm Lyapunov. Trong thực hành, ta thử các ứng viên từ ba nguồn. Nguồn thứ nhất là năng lượng hoặc một tích phân đầu của một hệ gần đó. Nguồn thứ hai là một dạng toàn phương từ phương trình Lyapunov của tuyến tính hóa (@cor:lyap-linearization). Nguồn thứ ba là một tổng các số hạng với các hệ số tự do, được chọn sao cho $\dot V$ có dấu xác định, như trong @ex:lyap-find-quadratic. Mỗi ứng viên cho một miền nằm trong miền hút, và các miền này có thể khác nhau nhiều.

Với con lắc tắt dần $x_1' = x_2$, $x_2' = -\sin x_1 - \frac12 x_2$, ta có ba câu trả lời.

1. Dạng toàn phương của @ex:lyap-pendulum-quadratic cho một ellipse $V \le c_1$ nằm trong miền hút. Hàm `LargestLevel` tìm được $c_1 \approx 9.28$, và ellipse có diện tích $\pi c_1 / \sqrt{\det P} \approx 14.14$.
2. Năng lượng cùng với nguyên lý LaSalle (@ex:lyap-damped-pendulum) cho miền $|x_1| < \pi$, $|x_2| < 2 \cos(x_1/2)$, nơi $E < 2$. Diện tích của nó là $\int_{-\pi}^{\pi} 4 \cos(x_1/2) \, dx_1 = 16$.
3. @alg:lyap-basin trên một lưới $201 \times 129$ điểm trong hình chữ nhật $[-2\pi, 2\pi] \times [-4, 4]$, với $T = 200$, đánh dấu $47\%$ hình chữ nhật là bị hút về $\mathbf{0}$, tức diện tích khoảng $47.3$.

Hai câu trả lời đầu là chứng minh, và câu trả lời thứ ba là một phép tính có thể sai gần biên của miền hút. Miền hút lớn hơn nhiều so với cả hai miền đã được chứng minh: nó chứa những dải dài gồm các điểm vung qua đỉnh một hoặc nhiều lần trước khi ổn định lại. Một hàm Lyapunov chỉ thấy được một miền giới hạn bởi một trong các tập mức của nó, và miền hút thực sự không nhất thiết có hình dạng như vậy.

::: check chk:lyap-instability
1. Dùng $V = x^2$ để chứng tỏ $0$ không ổn định đối với $x' = x^3$.
2. Với điểm yên ngựa $x_1' = x_1$, $x_2' = -x_2$, tính $\dot V$ với $V = x_1^2 - x_2^2$, và tìm một miền $G$ cho @thm:lyap-chetaev.
3. Vì sao @ex:lyap-inverted-pendulum không lấy $G$ là toàn bộ hình cầu $B_r$ bỏ đi tâm?
:::
