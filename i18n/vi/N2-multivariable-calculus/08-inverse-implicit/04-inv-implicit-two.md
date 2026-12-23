---
title: Hàm ẩn một biến
source: content/N2-multivariable-calculus/08-inverse-implicit/04-inv-implicit-two.md
source_hash: "4f6bffb3"
translator: agent
reviewed_by: ""
---

Một phương trình $F(x, y) = 0$ mô tả một đường cong trong mặt phẳng. Khi nào thì đường cong này, gần một điểm của nó, là đồ thị của một hàm $y = \varphi(x)$? Với một vài phương trình, bạn có thể giải ra $y$. Với hầu hết các phương trình, chẳng hạn $x^2 y + y^3 = 2$ hay $y^5 + y = x$, không có công thức thuận tiện nào, vậy mà mỗi $x$ cho đúng một $y$. Trong mục này ta chứng minh định lý cho hai biến bằng một hình vẽ và định lý giá trị trung gian. Mục sau chứng minh định lý tổng quát từ định lý hàm ngược.

## Định lý

Đường tròn $F(x, y) = x^2 + y^2 - 1 = 0$ cho thấy điều nên chờ đợi. Gần điểm $(0.6, 0.8)$, đường tròn là đồ thị của $\varphi(x) = \sqrt{1 - x^2}$. Gần $(1, 0)$, nó không là đồ thị của một hàm của $x$: mỗi hộp quanh $(1, 0)$ chứa hai điểm của đường tròn phía trên một $x < 1$ nào đó, và không chứa điểm nào phía trên $x > 1$. Tại $(1, 0)$, tiếp tuyến thẳng đứng, và đạo hàm riêng $F_y = 2y$ bằng không. @fig:inv-implicit-curve cho thấy hai tình huống này.

::: theorem thm:implicit-function-two-variables (Định lý hàm ẩn cho hai biến)
Cho $U \subseteq \mathbb{R}^2$ mở, cho $F \colon U \to \mathbb{R}$ thuộc lớp $C^1$, và cho $(a, b)$ là một điểm của $U$ với
$$ F(a, b) = 0 \qquad \text{và} \qquad F_y(a, b) \ne 0 . $$
Khi đó có các khoảng mở $I$ với $a \in I$ và $J$ với $b \in J$, với $I \times J \subseteq U$, và một hàm $\varphi \colon I \to J$ thuộc lớp $C^1$, sao cho với mọi $(x, y)$ thuộc $I \times J$:
$$ F(x, y) = 0 \iff y = \varphi(x) . $$
Đạo hàm của $\varphi$ là
$$ \varphi'(x) = -\frac{F_x\big(x, \varphi(x)\big)}{F_y\big(x, \varphi(x)\big)} \quad \text{với mọi } x \in I . $$ {#eq:inv-implicit-derivative}
:::

::: lean thm:implicit-function-two-variables
:::

::: figure fig:inv-implicit-curve {fig=n2-implicit-curve width=0.95}
(a) Đường tròn đơn vị. Trong một hộp nhỏ quanh $(0.6, 0.8)$ hay $(0.6, -0.8)$, đường tròn là đồ thị của một hàm của $x$. Trong mỗi hộp quanh $(1, 0)$ thì không, vì cung tròn quay ngược lại. (b) Chứng minh của @thm:implicit-function-two-variables. Trên hộp, $F_y > 0$, nên $F$ tăng trên mỗi đoạn thẳng đứng. Nó âm trên cạnh dưới và dương trên cạnh trên, nên nó bằng không tại đúng một điểm của mỗi đoạn thẳng đứng.
:::

::: proof
Thay $F$ bằng $-F$ nếu cần, ta có thể giả sử $F_y(a, b) > 0$.

*Hộp.* Vì $F_y$ liên tục và $U$ mở, có các số $\delta > 0$ và $K > 0$ sao cho hộp đóng $Q = [a - \delta, a + \delta] \times [b - K, b + K]$ nằm trong $U$ và $F_y > 0$ trên $Q$. Trên mỗi đoạn thẳng đứng của $Q$, hàm $y \mapsto F(x, y)$ có đạo hàm dương, nên nó tăng ngặt. Đặc biệt $F(a, b - K) < 0 < F(a, b + K)$, vì $F(a, b) = 0$. Các hàm $x \mapsto F(x, b - K)$ và $x \mapsto F(x, b + K)$ liên tục, nên có một số $D$ với $0 < D \le \delta$ sao cho
$$ F(x, b - K) < 0 < F(x, b + K) \quad \text{với } |x - a| < D . $$
Đặt $I = (a - D, a + D)$ và $J = (b - K, b + K)$.

*Hàm số.* Cho $x \in I$. Hàm $y \mapsto F(x, y)$ liên tục trên $[b - K, b + K]$, âm ở đầu dưới và dương ở đầu trên. Theo định lý giá trị trung gian (@thm:intermediate-value), nó có một không điểm trong $J$, và vì nó tăng ngặt nên nó chỉ có một không điểm. Gọi không điểm này là $\varphi(x)$. Khi đó các điểm của $I \times J$ với $F = 0$ chính là các điểm $(x, \varphi(x))$.

*Tính liên tục.* Cho $x_0 \in I$, và cho $\varepsilon > 0$ đủ nhỏ để $[\varphi(x_0) - \varepsilon, \varphi(x_0) + \varepsilon] \subseteq J$. Vì $F(x_0, \cdot)$ tăng ngặt với không điểm $\varphi(x_0)$,
$$ F\big(x_0, \varphi(x_0) - \varepsilon\big) < 0 < F\big(x_0, \varphi(x_0) + \varepsilon\big) . $$
Do $F$ liên tục theo $x$, hai bất đẳng thức đó cũng đúng với mọi $x$ thuộc $I$ gần $x_0$. Với những $x$ này, không điểm $\varphi(x)$ của $F(x, \cdot)$ nằm giữa $\varphi(x_0) - \varepsilon$ và $\varphi(x_0) + \varepsilon$. Vậy $\varphi$ liên tục tại $x_0$.

*Đạo hàm.* Cho $x$ và $x + h$ thuộc $I$ với $h \ne 0$, và đặt $k = \varphi(x + h) - \varphi(x)$. Hộp $I \times J$ lồi, nên đoạn thẳng từ $(x, \varphi(x))$ tới $(x + h, \varphi(x) + k)$ nằm trong nó. Cả hai đầu mút đều là không điểm của $F$. Theo định lý giá trị trung bình cho nhiều biến (@prop:chain-mvt-scalar), có một điểm $\mathbf{c}$ trên đoạn thẳng với
$$ 0 = F\big(x + h, \varphi(x) + k\big) - F\big(x, \varphi(x)\big) = F_x(\mathbf{c}) \, h + F_y(\mathbf{c}) \, k . $$
Vậy $k/h = -F_x(\mathbf{c})/F_y(\mathbf{c})$. Khi $h \to 0$, do $\varphi$ liên tục cũng có $k \to 0$, nên $\mathbf{c} \to (x, \varphi(x))$. Các đạo hàm riêng liên tục, và $F_y \ne 0$ trên hộp, nên $k/h$ dần tới vế phải của @eq:inv-implicit-derivative. Vế phải này là một hàm liên tục của $x$, nên $\varphi$ thuộc lớp $C^1$.
:::

Hàm $\varphi$ là **hàm ẩn** xác định bởi phương trình $F(x, y) = 0$ gần $(a, b)$. Định lý không cho công thức của nó, nhưng cho đạo hàm của nó theo $F$. Bạn cũng có thể tìm công thức @eq:inv-implicit-derivative mà không cần định lý, một khi đã biết $\varphi$ khả vi. Lấy đạo hàm đồng nhất thức $F(x, \varphi(x)) = 0$ theo quy tắc dây chuyền, như trong @eq:chain-implicit:
$$ F_x\big(x, \varphi(x)\big) + F_y\big(x, \varphi(x)\big) \, \varphi'(x) = 0 . $$
Định lý bảo đảm rằng $\varphi$ tồn tại và khả vi, nên phép tính này hợp lệ.

Vai trò của $x$ và $y$ có thể đổi cho nhau. Nếu $F_x(a, b) \ne 0$, cùng định lý đó với các biến đổi chỗ cho nhau nói rằng gần $(a, b)$ đường cong là đồ thị của một hàm $x = \psi(y)$. Vậy gần một điểm mà $\nabla F \ne \mathbf{0}$, tập không điểm là đồ thị của một hàm của $x$ hoặc của một hàm của $y$.

## Các ví dụ

::: example ex:inv-circle (Đường tròn)
Với $F(x, y) = x^2 + y^2 - 1$ ta có $F_x = 2x$ và $F_y = 2y$. Tại $(0.6, 0.8)$, $F_y = 1.6 \ne 0$. Định lý cho $\varphi$ với $\varphi(0.6) = 0.8$, chính là $\sqrt{1 - x^2}$, và
$$ \varphi'(0.6) = -\frac{2 \cdot 0.6}{2 \cdot 0.8} = -0.75 . $$
Công thức $\varphi'(x) = -x/\sqrt{1 - x^2}$ cho cùng giá trị. Tại $(1, 0)$, $F_y = 0$ và định lý không áp dụng được cho $y$. Nhưng $F_x = 2 \ne 0$, nên gần $(1, 0)$ đường tròn là đồ thị của một hàm của $y$, cụ thể là $x = \sqrt{1 - y^2}$. Chỉ tại những điểm mà cả hai đạo hàm riêng đều bằng không thì định lý mới không áp dụng được theo cả hai hướng, và đường tròn không có điểm nào như vậy.
:::

::: example ex:inv-cubic-curve (Một đường cong không có công thức)
Cho $F(x, y) = x^2 y + y^3 - 2$. Khi đó
$$ F_x = 2xy, \qquad F_y = x^2 + 3y^2 . $$
Tại $(1, 1)$, $F = 0$ và $F_y = 4 \ne 0$. Vậy gần $(1, 1)$, đường cong là đồ thị của một hàm $\varphi$ thuộc lớp $C^1$ với $\varphi(1) = 1$, và
$$ \varphi'(1) = -\frac{F_x(1, 1)}{F_y(1, 1)} = -\frac{2}{4} = -\frac12 . $$
Tiếp tuyến là $y = 1 - \tfrac12(x - 1)$, như trong @fig:inv-implicit-slope, và nó ước lượng $\varphi(1.1) \approx 0.95$. Phương trình bậc ba $y^3 + 1.21 y = 2$ có nghiệm $0.94824$. Ở đây $\varphi$ xác định trên toàn bộ đường thẳng. Với mỗi $x$, hàm $y \mapsto y^3 + x^2 y$ tăng ngặt và dần tới $\pm\infty$, nên nó nhận giá trị $2$ đúng một lần. Chẳng hạn $\varphi(0) = 2^{1/3}$.
:::

::: figure fig:inv-implicit-slope {fig=n2-implicit-slope width=0.6}
Đường cong $x^2 y + y^3 = 2$, đồ thị của một hàm ẩn $\varphi$. Tại $(1, 1)$, gradient $(F_x, F_y) = (2, 4)$ pháp tuyến với đường cong, và tiếp tuyến có hệ số góc $-F_x/F_y = -\tfrac12$.
:::

Gradient $\nabla F(1, 1) = (2, 4)$ trong hình vẽ trực giao với hướng tiếp tuyến $(1, -\tfrac12)$. Đây là sự kiện của Chương 5 rằng gradient trực giao với đường mức (@prop:chain-gradient-level-set). Công thức @eq:inv-implicit-derivative nói cùng điều đó: hướng tiếp tuyến $(1, \varphi'(x))$ thỏa mãn $F_x \cdot 1 + F_y \cdot \varphi'(x) = 0$.

::: pitfall pit:inv-vertical-tangent
Điều kiện $F_y(a, b) \ne 0$ là đủ, nhưng không cần. Với $F(x, y) = y^3 - x$ tại $(0, 0)$, $F_y = 3y^2 = 0$, nhưng đường cong là đồ thị của $\varphi(x) = x^{1/3}$, một hàm liên tục và không khả vi tại $0$. Với $F(x, y) = (y - x)^2$, cũng có $F_y(0, 0) = 0$, và tập không điểm là đồ thị của $\varphi(x) = x$, một hàm khả vi. Khi $F_y(a, b) = 0$, định lý không quyết định được. Bạn phải tự nghiên cứu phương trình. Với $F(x, y) = x^2 - y^2$ tại gốc tọa độ, tập không điểm là cặp đường thẳng $y = \pm x$, và gần $(0, 0)$ nó không là đồ thị theo trục nào cả.
:::

::: check chk:inv-implicit-two
1. Chứng tỏ rằng phương trình $y^5 + y = x$ xác định $y$ như một hàm $\varphi$ thuộc lớp $C^1$ của $x$ trên toàn bộ $\mathbb{R}$, và tìm $\varphi'(2)$, với $\varphi(2) = 1$.
2. Phương trình $e^{y} + xy = 1$ đúng tại $(0, 0)$. Tìm hệ số góc của đường cong tại đó.
:::
