---
title: Định lý Fubini trên một hộp
source: content/N2-multivariable-calculus/10-multiple-integrals/04-mult-fubini.md
source_hash: "375de7e7"
translator: agent
reviewed_by: ""
---

Để tìm thể tích của một ổ bánh mì, ta cắt nó thành các lát mỏng và cộng diện tích các lát, mỗi diện tích nhân với độ dày của lát. @fig:mult-fubini-slices minh họa điều này cho khối nằm dưới một đồ thị trên một hình chữ nhật. Lát tại một $x$ cố định là miền nằm dưới đường cong $y \mapsto f(x, y)$, nên diện tích của nó là tích phân một biến $A(x) = \int_c^d f(x, y) \, dy$. Thể tích phải là $\int_a^b A(x) \, dx$, lại là một tích phân một biến. Định lý Fubini nói rằng điều này đúng.

::: figure fig:mult-fubini-slices {fig=n2-fubini-slices width=0.95}
(a) Khối nằm dưới đồ thị của $f(x, y) = 1.2 + 0.4x - 0.6y^2$ trên $[0, 2] \times [0, 1]$, với lát cắt tại $x = 1.2$. (b) Diện tích của lát cắt tại $x$ là $A(x) = \int_0^1 f(x, y) \, dy = 1 + 0.4x$. Thể tích của khối là $\int_0^2 A(x) \, dx = 2.8$, diện tích dưới đường thẳng trong (b).
:::

Ta viết một điểm của $\mathbb{R}^{m+k}$ dưới dạng $(\mathbf{x}, \mathbf{y})$ với $\mathbf{x}$ thuộc $\mathbb{R}^m$ và $\mathbf{y}$ thuộc $\mathbb{R}^k$. Nếu $A$ là một hộp trong $\mathbb{R}^m$ và $B$ là một hộp trong $\mathbb{R}^k$, thì $A \times B$ là một hộp trong $\mathbb{R}^{m+k}$, và $v(A \times B) = v(A) \, v(B)$. Một phân hoạch $P_A$ của $A$ và một phân hoạch $P_B$ của $B$ cùng nhau tạo thành một phân hoạch $P$ của $A \times B$. Các hộp con của nó là các tích $S \times T$ của một hộp con $S$ của $P_A$ và một hộp con $T$ của $P_B$. Mọi phân hoạch của $A \times B$ đều có dạng này.

::: theorem thm:fubini-box (Định lý Fubini trên một hộp)
Cho $A \subseteq \mathbb{R}^m$ và $B \subseteq \mathbb{R}^k$ là các hộp, và $f \colon A \times B \to \mathbb{R}$ khả tích. Giả sử với mỗi $\mathbf{x}$ thuộc $A$, hàm $\mathbf{y} \mapsto f(\mathbf{x}, \mathbf{y})$ khả tích trên $B$, và đặt
$$ F(\mathbf{x}) = \int_B f(\mathbf{x}, \mathbf{y}) \, d\mathbf{y} . $$
Khi đó $F$ khả tích trên $A$, và
$$ \int_{A \times B} f = \int_A F = \int_A \Big( \int_B f(\mathbf{x}, \mathbf{y}) \, d\mathbf{y} \Big) d\mathbf{x} . $$ {#eq:mult-fubini}
Nếu $f$ liên tục, thì các giả thiết được thỏa mãn, $F$ liên tục, và điều tương tự đúng khi đổi vai trò của $\mathbf{x}$ và $\mathbf{y}$:
$$ \int_A \Big( \int_B f(\mathbf{x}, \mathbf{y}) \, d\mathbf{y} \Big) d\mathbf{x} = \int_B \Big( \int_A f(\mathbf{x}, \mathbf{y}) \, d\mathbf{x} \Big) d\mathbf{y} . $$
:::

::: proof
Cho $P$ là một phân hoạch của $A \times B$ tạo bởi $P_A$ và $P_B$. Cố định một hộp con $S$ của $P_A$ và một điểm $\mathbf{x}$ thuộc $S$. Với mỗi hộp con $T$ của $P_B$ và mỗi $\mathbf{y}$ thuộc $T$, điểm $(\mathbf{x}, \mathbf{y})$ nằm trong $S \times T$, nên $f(\mathbf{x}, \mathbf{y}) \ge m_{S \times T}(f)$. Do đó cận dưới đúng của $\mathbf{y} \mapsto f(\mathbf{x}, \mathbf{y})$ trên $T$ không nhỏ hơn $m_{S \times T}(f)$, và
$$ F(\mathbf{x}) \ge L\big(f(\mathbf{x}, \cdot), P_B\big) \ge \sum_T m_{S \times T}(f) \, v(T) . $$
Vế phải không phụ thuộc vào $\mathbf{x}$, nên nó cũng là một cận dưới của $m_S(F)$. Nhân với $v(S)$ và cộng theo $S$:
$$ L(F, P_A) = \sum_S m_S(F) \, v(S) \ge \sum_S \sum_T m_{S \times T}(f) \, v(S) \, v(T) = L(f, P) . $$
Tương tự, $U(F, P_A) \le U(f, P)$. Gộp lại,
$$ L(f, P) \le L(F, P_A) \le U(F, P_A) \le U(f, P) . $$ {#eq:mult-fubini-chain}
Vì $f$ khả tích, với mỗi $\varepsilon > 0$ có một phân hoạch $P$ với $U(f, P) - L(f, P) < \varepsilon$, và khi đó $U(F, P_A) - L(F, P_A) < \varepsilon$. Vậy $F$ khả tích theo @prop:mult-riemann-criterion. Cả $\int_A F$ và $\int_{A \times B} f$ đều nằm giữa $L(f, P)$ và $U(f, P)$, nên chúng khác nhau ít hơn $\varepsilon$, và chúng bằng nhau.

Bây giờ cho $f$ liên tục. Khi đó $f$ khả tích trên $A \times B$, và mỗi hàm $\mathbf{y} \mapsto f(\mathbf{x}, \mathbf{y})$ liên tục trên $B$, nên khả tích, theo @thm:continuous-integrable-box. Theo @thm:uniform-continuity-rn, với mỗi $\varepsilon > 0$ có một $\delta > 0$ với $|f(\mathbf{x}, \mathbf{y}) - f(\mathbf{x}', \mathbf{y})| < \varepsilon$ khi $\lVert \mathbf{x} - \mathbf{x}' \rVert < \delta$, vì hai điểm cách nhau một khoảng $\lVert \mathbf{x} - \mathbf{x}' \rVert$. Khi đó $|F(\mathbf{x}) - F(\mathbf{x}')| \le \varepsilon \, v(B)$ theo @thm:mult-integral-properties, nên $F$ liên tục. Chứng minh cho thứ tự kia cũng vậy, với vai trò của $\mathbf{x}$ và $\mathbf{y}$ đổi cho nhau.
:::

::: lean thm:fubini-box
:::

Các tích phân ở vế phải của @eq:mult-fubini là các **tích phân lặp**. Ta thường bỏ ngoặc và viết $\int_a^b \int_c^d f(x, y) \, dy \, dx$; tích phân bên trong thuộc về cặp bên trong $\int_c^d \dots dy$. Áp dụng lặp đi lặp lại, định lý đưa mỗi tích phân của một hàm liên tục trên một hộp về $n$ tích phân một biến.

::: corollary cor:mult-iterated (Tích phân lặp) {lean="none: phát biểu có n tích phân lồng nhau, còn thư viện này chỉ phát biểu định lý Fubini cho một hộp tách thành hai thừa số"}
Cho $f$ liên tục trên $Q = [a_1, b_1] \times \dots \times [a_n, b_n]$. Khi đó
$$ \int_Q f = \int_{a_1}^{b_1} \Big( \int_{a_2}^{b_2} \cdots \Big( \int_{a_n}^{b_n} f(x_1, \dots, x_n) \, dx_n \Big) \cdots dx_2 \Big) dx_1 , $$
và $n$ tích phân có thể lấy theo bất kỳ thứ tự nào.
:::

::: proof
Quy nạp theo $n$. Với $n = 1$ không có gì phải chứng minh. Với $n \ge 2$, áp dụng @thm:fubini-box với $\mathbf{x} = (x_1, \dots, x_{n-1})$ và $y = x_n$. Hàm $F(\mathbf{x}) = \int_{a_n}^{b_n} f(\mathbf{x}, x_n) \, dx_n$ liên tục trên một hộp trong $\mathbb{R}^{n-1}$, nên giả thiết quy nạp áp dụng được cho nó. Một hộp, các phân hoạch của nó và thể tích của nó không thay đổi khi ta liệt kê các tọa độ theo thứ tự khác, nên cùng lập luận đó đúng với mọi thứ tự.
:::

::: example ex:mult-fubini-exp (Thứ tự làm thay đổi khối lượng công việc)
Ta tính $\iint_Q x e^{xy} \, dA$ trên $Q = [0, 2] \times [0, 1]$. Với $y$ ở bên trong, tích phân trong dễ tính, vì $x$ là một thừa số hằng:
$$ \int_0^1 x e^{xy} \, dy = \big[ e^{xy} \big]_{y=0}^{y=1} = e^x - 1 , \qquad \int_0^2 (e^x - 1) \, dx = e^2 - 3 \approx 4.389 . $$
Với $x$ ở bên trong, tích phân trong cần tích phân từng phần, và nó cho $\frac{2e^{2y}}{y} - \frac{e^{2y} - 1}{y^2}$ với $y > 0$. Đây là đạo hàm của $(e^{2y} - 1)/y$, nên tích phân ngoài bằng $(e^2 - 1) - 2 = e^2 - 3$, vì giới hạn tại $y = 0$ bằng 2. Cả hai thứ tự cho cùng một số, như định lý khẳng định, nhưng một thứ tự ngắn hơn nhiều.
:::

::: example ex:mult-product (Tích)
Nếu $f(x, y) = g(x) h(y)$ với $g$ liên tục trên $[a, b]$ và $h$ liên tục trên $[c, d]$, thì $g(x)$ là một thừa số hằng trong tích phân trong, và
$$ \iint_{[a,b] \times [c,d]} g(x) h(y) \, dA = \int_a^b g(x) \Big( \int_c^d h(y) \, dy \Big) dx = \Big( \int_a^b g \Big) \Big( \int_c^d h \Big) . $$
Vậy $\iint_{[0,1]^2} e^{x+y} \, dA = \big( \int_0^1 e^x \, dx \big)^2 = (e - 1)^2$, giá trị đã dùng trong @ex:mult-midpoint-sum.
:::

::: pitfall pit:mult-fubini-unbounded
Định lý cần một hàm khả tích bị chặn, và thiếu điều đó, hai tích phân lặp có thể khác nhau. Cho
$$ f(x, y) = \frac{x^2 - y^2}{(x^2 + y^2)^2} $$
trên hình vuông đơn vị bỏ đi gốc tọa độ. Đạo hàm của $y/(x^2 + y^2)$ theo $y$ là $f(x, y)$, nên với $x > 0$
$$ \int_0^1 f(x, y) \, dy = \frac{1}{1 + x^2} , \qquad \int_0^1 \frac{dx}{1 + x^2} = \arctan 1 = \frac{\pi}{4} . $$
Nhưng $f(y, x) = -f(x, y)$, nên theo thứ tự kia, cùng phép tính đó cho $-\pi/4$. @fig:mult-fubini-failure cho thấy lý do. Hàm dương bên dưới đường chéo và âm bên trên nó, và gần gốc tọa độ nó nhận những giá trị rất lớn với cả hai dấu: $f(x, 0) = 1/x^2$. Nó không bị chặn, nên không khả tích trên hình vuông, và định lý không nói gì cả.
:::

::: figure fig:mult-fubini-failure {fig=n2-fubini-failure width=0.95}
(a) Các đường mức $f = \pm 1, \pm 2, \pm 4, \pm 8$ của $f(x, y) = (x^2 - y^2)/(x^2 + y^2)^2$ trong hình vuông đơn vị. Chúng là các vòng đi qua gốc tọa độ, và $f$ không bị chặn gần gốc. (b) Các tích phân trong: $\int_0^1 f(t, y) \, dy = 1/(1 + t^2)$ và $\int_0^1 f(x, t) \, dx = -1/(1 + t^2)$. Tích phân của chúng trên $[0, 1]$ là $\pi/4$ và $-\pi/4$.
:::

::: check chk:mult-fubini
1. Tính $\iint_{[0,1] \times [1,2]} (x^2 + y) \, dA$ theo cả hai thứ tự.
2. Tính $\iiint_{[0,1]^3} xyz \, dV$ và $\iiint_{[0,1]^3} (x + yz) \, dV$.
:::
