---
title: Định lý gradient
source: content/N2-multivariable-calculus/12-line-integrals/04-li-gradient.md
source_hash: "2b19ae4f"
translator: agent
reviewed_by: ""
---

Định lý cơ bản của giải tích nói rằng $\int_a^b g'(t) \, dt = g(b) - g(a)$. Để lấy tích phân một đạo hàm, ta chỉ cần các giá trị tại hai đầu. Điều này cũng đúng với tích phân đường: nếu trường là một gradient, tích phân đường chỉ phụ thuộc vào điểm đầu và điểm cuối của đường cong. Đây là **định lý gradient**, còn được gọi là định lý cơ bản của tích phân đường.

::: theorem thm:gradient-theorem (Định lý gradient)
Cho $U \subseteq \mathbb{R}^n$ mở, cho $f \colon U \to \mathbb{R}$ thuộc lớp $C^1$, và cho $\boldsymbol{\gamma} \colon [a, b] \to U$ là một đường cong trơn từng khúc. Khi đó
$$ \int_{\boldsymbol{\gamma}} \nabla f \cdot d\mathbf{r} = f(\boldsymbol{\gamma}(b)) - f(\boldsymbol{\gamma}(a)) . $$ {#eq:li-gradient-theorem}
Nói riêng, tích phân đường của $\nabla f$ dọc theo mỗi đường cong đóng trơn từng khúc trong $U$ bằng 0.
:::

::: proof
Trước hết cho $\boldsymbol{\gamma}$ thuộc lớp $C^1$ trên $[a, b]$. Đặt $g(t) = f(\boldsymbol{\gamma}(t))$. Theo quy tắc dây chuyền (@thm:chain-rule-rn), $g$ khả vi và
$$ g'(t) = \nabla f(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t) . $$
Vế phải liên tục theo $t$, vì $\nabla f$, $\boldsymbol{\gamma}$ và $\boldsymbol{\gamma}'$ liên tục. Vậy $g$ thuộc lớp $C^1$, và theo định lý cơ bản thứ hai (@thm:ftc-second)
$$ \int_{\boldsymbol{\gamma}} \nabla f \cdot d\mathbf{r} = \int_a^b g'(t) \, dt = g(b) - g(a) = f(\boldsymbol{\gamma}(b)) - f(\boldsymbol{\gamma}(a)) . $$
Tại hai đầu của khoảng, đạo hàm của $\boldsymbol{\gamma}$ là đạo hàm một phía, và đạo hàm của $g$ cũng vậy. Điều này không làm thay đổi lập luận.

Bây giờ cho $\boldsymbol{\gamma}$ trơn từng khúc với phân hoạch $t_0 < t_1 < \dots < t_k$. Áp dụng trường hợp thứ nhất cho mỗi khúc rồi cộng lại:
$$ \int_{\boldsymbol{\gamma}} \nabla f \cdot d\mathbf{r} = \sum_{i=1}^k \big( f(\boldsymbol{\gamma}(t_i)) - f(\boldsymbol{\gamma}(t_{i-1})) \big) = f(\boldsymbol{\gamma}(t_k)) - f(\boldsymbol{\gamma}(t_0)) . $$
Tổng này rút gọn liên tiếp: mỗi giá trị ở giữa được cộng một lần và trừ đi một lần. Nếu $\boldsymbol{\gamma}$ đóng, hai đầu bằng nhau, và kết quả bằng 0.
:::

::: lean thm:gradient-theorem
:::

@fig:li-gradient-contours cho thấy định lý hoạt động như thế nào. Gradient trực giao với các đường mức của $f$ và chỉ về phía các giá trị cao hơn. Trong mỗi khoảng thời gian ngắn, một đường cong nhận thêm $\nabla f \cdot \boldsymbol{\gamma}' \, dt$, đó là độ thay đổi của $f$ dọc theo khúc ngắn đó. Tổng lượng nhận thêm là độ thay đổi của $f$ từ điểm đầu đến điểm cuối, và nó không phụ thuộc vào đường đi giữa hai điểm đó.

::: figure fig:li-gradient-contours {fig=n2-gradient-field-contours width=0.85}
Trường gradient của $f(x, y) = \frac{x^2}{2} + y^2$ cùng với các đường mức của $f$. Hai đường cong chạy từ $A = (1, 0)$, nơi $f = 0.5$, đến $B = (-1, \sqrt{1.5})$, nơi $f = 2$. Các mũi tên của $\nabla f$ cắt các đường mức theo góc vuông. Dọc theo mỗi đường cong, tích phân đường của $\nabla f$ bằng $f(B) - f(A) = 1.5$.
:::

::: example ex:li-gradient-check (Dùng một hàm thế)
Cho $\mathbf{F}(x, y) = (2xy, \, x^2 + 3y^2)$ và cho $\boldsymbol{\gamma}(t) = (\cos t, \, t^2)$ với $0 \le t \le \pi$. Một phép tính trực tiếp cần tích phân của $-2t^2 \cos t \sin t + 2t(\cos^2 t + 3t^4)$, việc này dài. Nhưng $\mathbf{F} = \nabla f$ với $f(x, y) = x^2 y + y^3$, vì $\partial f / \partial x = 2xy$ và $\partial f / \partial y = x^2 + 3y^2$. Đường cong bắt đầu tại $(1, 0)$ và kết thúc tại $(-1, \pi^2)$, nên
$$ \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} = f(-1, \pi^2) - f(1, 0) = \pi^2 + \pi^6 \approx 971.2 . $$
:::

Để tìm $f$ trong một ví dụ như vậy, ta lấy tích phân thành phần thứ nhất theo $x$: $\int 2xy \, dx = x^2 y + h(y)$, trong đó $h$ là một hàm chỉ của $y$. Rồi lấy đạo hàm theo $y$ và so sánh với thành phần thứ hai: $x^2 + h'(y) = x^2 + 3y^2$, nên $h(y) = y^3$ cộng một hằng số. @sec:li-conservative giải thích khi nào phương pháp này dùng được.

## Công của một lực xuyên tâm

Một trường lực $\mathbf{F}$ trên $\mathbb{R}^3 \setminus \{\mathbf{0}\}$ là một trường xuyên tâm nếu $\mathbf{F}(\mathbf{x}) = g(\lVert \mathbf{x} \rVert) \, \mathbf{x} / \lVert \mathbf{x} \rVert$ với một hàm liên tục $g$ trên $(0, \infty)$. Nó hướng dọc theo đường thẳng qua gốc tọa độ, và độ lớn của nó chỉ phụ thuộc vào khoảng cách $r = \lVert \mathbf{x} \rVert$. Trường hấp dẫn của @ex:li-gravity là một trường xuyên tâm với $g(r) = -GMm/r^2$.

::: proposition prop:li-central (Trường xuyên tâm có hàm thế)
Cho $g$ liên tục trên $(0, \infty)$, cho $h$ là một nguyên hàm của $g$, và cho $\mathbf{F}(\mathbf{x}) = g(\lVert \mathbf{x} \rVert) \, \mathbf{x} / \lVert \mathbf{x} \rVert$ trên $\mathbb{R}^n \setminus \{\mathbf{0}\}$. Khi đó $\mathbf{F} = \nabla f$ với $f(\mathbf{x}) = h(\lVert \mathbf{x} \rVert)$. Vậy công của $\mathbf{F}$ dọc theo một đường cong trơn từng khúc từ $\mathbf{p}$ đến $\mathbf{q}$ không đi qua $\mathbf{0}$ là $h(\lVert \mathbf{q} \rVert) - h(\lVert \mathbf{p} \rVert)$.
:::

::: proof
Hàm $r(\mathbf{x}) = \lVert \mathbf{x} \rVert = \sqrt{x_1^2 + \dots + x_n^2}$ thuộc lớp $C^1$ trên $\mathbb{R}^n \setminus \{\mathbf{0}\}$ với $\partial r / \partial x_i = x_i / r$, nên $\nabla r = \mathbf{x} / \lVert \mathbf{x} \rVert$. Theo quy tắc dây chuyền, $\nabla (h \circ r) = h'(r) \, \nabla r = g(\lVert \mathbf{x} \rVert) \, \mathbf{x} / \lVert \mathbf{x} \rVert = \mathbf{F}$. Gradient này liên tục, nên $f$ thuộc lớp $C^1$, và @thm:gradient-theorem cho công.
:::

Với lực hấp dẫn, $g(r) = -GMm/r^2$ và $h(r) = GMm/r$. Một vật khối lượng $m$ di chuyển từ khoảng cách $r_1$ đến khoảng cách $r_2$ tính từ tâm Trái Đất nhận công $GMm(1/r_2 - 1/r_1)$, dọc theo mọi đường đi. Nếu $r_2 < r_1$, công dương: vật rơi xuống và tăng tốc. Hàm $-h(r) = -GMm/r$ là thế năng trong vật lý. Các nhà vật lý đặt một dấu trừ trước thế, để lực chỉ về phía thế năng thấp hơn.

::: remark rem:li-energy (Bảo toàn năng lượng)
Cho một hạt khối lượng $m$ chuyển động dọc theo một đường cong $\boldsymbol{\gamma}$ thuộc lớp $C^2$ dưới tác dụng của một lực $\mathbf{F} = \nabla f$, sao cho định luật Newton $m \boldsymbol{\gamma}'' = \nabla f(\boldsymbol{\gamma})$ được thỏa mãn. Công từ thời điểm $a$ đến thời điểm $b$ là
$$ \int_a^b m \boldsymbol{\gamma}''(t) \cdot \boldsymbol{\gamma}'(t) \, dt = \int_a^b \frac{d}{dt} \Big( \frac{m}{2} \lVert \boldsymbol{\gamma}'(t) \rVert^2 \Big) dt = \frac{m}{2} \lVert \boldsymbol{\gamma}'(b) \rVert^2 - \frac{m}{2} \lVert \boldsymbol{\gamma}'(a) \rVert^2 . $$
Theo @thm:gradient-theorem, nó cũng bằng $f(\boldsymbol{\gamma}(b)) - f(\boldsymbol{\gamma}(a))$. Vậy tổng $\frac{m}{2} \lVert \boldsymbol{\gamma}' \rVert^2 - f(\boldsymbol{\gamma})$ của động năng và thế năng có cùng một giá trị tại mọi thời điểm. Đây là lý do một trường có hàm thế được gọi là bảo toàn.
:::

::: pitfall pit:li-gradient-ends
Định lý gradient cần một hàm thế trên một tập mở chứa toàn bộ đường cong. Trường góc của @sec:li-winding là gradient của góc cực $\theta$ trên mặt phẳng bỏ đi nửa âm của trục $x$. Một đường cong cắt nửa đường thẳng này thì rời khỏi tập mà trên đó $\theta$ là một hàm thế, và công thức $\theta(\text{cuối}) - \theta(\text{đầu})$ cho một kết quả sai với đường cong đó.
:::

::: check chk:li-gradient
1. Tính $\int_{\boldsymbol{\gamma}} y \, dx + x \, dy$ dọc theo một đường cong bất kỳ từ $(1, 2)$ đến $(3, 4)$.
2. Cho $f(x, y, z) = xyz$. Công của $\nabla f$ quanh đường tròn $(\cos t, \sin t, 1)$, $0 \le t \le 2\pi$, bằng bao nhiêu?
3. Với hằng số $c$ nào thì $(x^2 + c y, \, x)$ là một trường gradient?
:::
