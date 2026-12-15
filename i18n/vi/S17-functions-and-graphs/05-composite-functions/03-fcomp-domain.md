---
title: "Tập xác định và tập giá trị của hàm hợp"
source: content/S17-functions-and-graphs/05-composite-functions/03-fcomp-domain.md
source_hash: "cd92b168"
translator: agent
reviewed_by: ""
---

Một dãy cỗ máy chỉ làm việc được khi mỗi cỗ máy nhận được đầu vào của nó. Đầu ra của cỗ máy thứ nhất có thể là một số mà cỗ máy thứ hai từ chối. Trong mục này ta tìm tập xác định của một hàm hợp, rồi tìm tập giá trị của nó.

## Tập xác định

Theo @def:fcomp-composition, tập xác định của $g \circ f$ gồm các $x$ thuộc tập xác định của $f$ mà $f(x)$ thuộc tập xác định của $g$. Ta tìm nó theo hai bước. Trước hết ta viết tập xác định của $f$. Rồi ta thêm điều kiện $f(x)$ là một đầu vào tốt cho $g$.

::: example ex:fcomp-domain-root (Căn của một biểu thức bậc hai)
Cho $f(x) = x^2 - 4$ và $g(u) = \sqrt u$. Tìm $g \circ f$ và tập xác định của nó.

Quy tắc là $(g \circ f)(x) = \sqrt{x^2 - 4}$. Tập xác định của $f$ là $\mathbb{R}$, và tập xác định của $g$ là $[0, \infty)$. Vậy ta cần $x^2 - 4 \ge 0$, tức là $x^2 \ge 4$, hay $|x| \ge 2$. Tập xác định là $(-\infty, -2] \cup [2, \infty)$. @fig:fcomp-domain cho thấy đồ thị. Không có đồ thị giữa $-2$ và 2, vì ở đó parabol $y = x^2 - 4$ nằm dưới trục $x$.
:::

::: figure fig:fcomp-domain {fig=s17-fcomp-domain width=0.7}
Parabol $y = x^2 - 4$ (nét chấm) và đồ thị của $y = \sqrt{x^2 - 4}$ (nét liền). Hàm hợp chỉ tồn tại ở nơi parabol nằm trên hoặc phía trên trục $x$, tức là với $|x| \ge 2$.
:::

Tập xác định này là tập xác định tự nhiên của công thức $\sqrt{x^2 - 4}$, theo nghĩa của @def:dom-natural. Nói chung, tập xác định tự nhiên của một công thức là tập xác định của hàm hợp mà công thức đó mô tả. Cách làm hai bước tìm ra nó.

## Một công thức có thể che giấu tập xác định

Sau khi ta rút gọn một công thức của $g \circ f$, công thức đã rút gọn có thể có tập xác định tự nhiên lớn hơn. Tập xác định của $g \circ f$ không thay đổi khi ta rút gọn. Vậy ta phải tìm tập xác định trước khi rút gọn, và giữ nó lại.

::: example ex:fcomp-simplify (Một đường thẳng có đầu mút)
Cho $f(x) = \sqrt x$ và $g(x) = x^2 - 4$. Tìm $g \circ f$ và tập xác định của nó.

Tập xác định của $f$ là $[0, \infty)$, và $g$ nhận mọi đầu vào thực. Vậy tập xác định của $g \circ f$ là $[0, \infty)$. Với $x \ge 0$ ta có $(\sqrt x)^2 = x$, nên
$$ (g \circ f)(x) = (\sqrt x)^2 - 4 = x - 4 \quad \text{với } x \ge 0. $$
Đồ thị không phải là toàn bộ đường thẳng $y = x - 4$. Nó là nửa đường thẳng bắt đầu tại điểm $(0, -4)$, như trong @fig:fcomp-simplify. Theo thứ tự kia, $(f \circ g)(x) = \sqrt{x^2 - 4}$, hàm số của @ex:fcomp-domain-root.
:::

::: figure fig:fcomp-simplify {fig=s17-fcomp-simplify width=0.7}
Đồ thị của $y = (\sqrt x)^2 - 4$ là nửa đường thẳng của $y = x - 4$ với $x \ge 0$ (nét liền), có đầu mút $(0, -4)$. Phần còn lại của đường thẳng (nét chấm) không thuộc đồ thị.
:::

::: pitfall pit:fcomp-root-square (Hai hàm hợp khác nhau)
Các hàm số $(\sqrt x)^2$ và $\sqrt{x^2}$ là khác nhau. Hàm thứ nhất là hàm hợp “lấy căn, rồi bình phương”. Tập xác định của nó là $[0, \infty)$, và trên đó nó bằng $x$. Hàm thứ hai là “bình phương, rồi lấy căn”. Tập xác định của nó là $\mathbb{R}$, và theo @prop:surd-sqrt-square nó bằng $|x|$. Với $x = -3$, hàm thứ nhất không xác định, còn hàm thứ hai bằng 3.
:::

## Tập giá trị

Để tìm tập giá trị của $g \circ f$, trước hết ta tìm các đầu ra của $f$. Rồi ta xem $g$ cho những giá trị nào trên các đầu ra này.

::: proposition prop:fcomp-range (Tập giá trị của một hàm hợp)
Gọi $R$ là tập giá trị của $f$. Tập giá trị của $g \circ f$ là tập tất cả các giá trị $g(u)$, trong đó $u$ thuộc $R$ và thuộc tập xác định của $g$.
:::

::: proof
Cho $y$ thuộc tập giá trị của $g \circ f$. Khi đó $y = g(f(x))$ với một $x$ nào đó thuộc tập xác định của $g \circ f$. Đặt $u = f(x)$. Khi đó $u$ thuộc $R$, $u$ thuộc tập xác định của $g$, và $y = g(u)$.

Ngược lại, cho $u$ thuộc $R$ và thuộc tập xác định của $g$. Khi đó $u = f(x)$ với một $x$ nào đó thuộc tập xác định của $f$. Số $x$ này thuộc tập xác định của $g \circ f$, vì $f(x) = u$ thuộc tập xác định của $g$. Vậy $g(u) = (g \circ f)(x)$ thuộc tập giá trị của $g \circ f$.
:::

Vậy tập giá trị của một hàm hợp cần hai bước. Trước hết tìm các đầu ra $u$ của hàm số bên trong. Rồi tìm các giá trị của hàm số bên ngoài chỉ trên các $u$ này.

::: example ex:fcomp-range-two (Hai tập giá trị)
(a) Tìm tập giá trị của $F(x) = \frac{1}{x^2 + 1}$.

Hàm số bên trong $u = x^2 + 1$ có tập giá trị $[1, \infty)$, theo @prop:dom-quadratic-range. Với $u \ge 1$ ta có $0 < \frac1u \le 1$. Mỗi $y$ với $0 < y \le 1$ là một giá trị: lấy $u = \frac1y$, khi đó $u \ge 1$ và $\frac1u = y$. Vậy tập giá trị của $F$ là $(0, 1]$. @fig:fcomp-range (a) cho thấy đồ thị. Nó nằm giữa các đường thẳng $y = 0$ và $y = 1$, và nó chỉ chạm tới $y = 1$ tại $x = 0$.

(b) Tìm tập giá trị của $G(x) = \sqrt{4 - x^2}$.

Hàm số bên trong $u = 4 - x^2$ có tập giá trị $(-\infty, 4]$. Phép lấy căn chỉ nhận các đầu vào $u \ge 0$, nên các đầu ra dùng được là $0 \le u \le 4$. Trên các đầu ra này, $\sqrt u$ nhận mọi giá trị từ 0 tới 2. Vậy tập giá trị của $G$ là $[0, 2]$. Đồ thị trong @fig:fcomp-range (b) là nửa trên của đường tròn có tâm $(0, 0)$ và bán kính 2: một điểm $(x, y)$ với $y = \sqrt{4 - x^2}$ có $y \ge 0$ và $x^2 + y^2 = 4$.
:::

::: figure fig:fcomp-range {fig=s17-fcomp-range width=1}
(a) Đồ thị của $y = \frac{1}{x^2 + 1}$, với tập giá trị $(0, 1]$. (b) Đồ thị của $y = \sqrt{4 - x^2}$, nửa trên của một đường tròn, với tập giá trị $[0, 2]$.
:::

::: pitfall pit:fcomp-range-vertex (Đỉnh có thể nằm ngoài tầm với)
Tìm tập giá trị của $H(x) = x^4 + 2x^2$. Ở đây $H = g \circ f$ với $f(x) = x^2$ và $g(u) = u^2 + 2u = (u + 1)^2 - 1$. Tập giá trị của $g$ trên toàn bộ $\mathbb{R}$ là $[-1, \infty)$, nhưng đây không phải là tập giá trị của $H$. Hàm số bên trong chỉ cho $u \ge 0$, và đỉnh $u = -1$ của $g$ không nằm trong số đó. Với $u \ge 0$, $g(u) = u(u + 2) \ge 0$. Mỗi $y \ge 0$ là một giá trị: số $u = \sqrt{1 + y} - 1$ không nhỏ hơn 0, và $g(u) = (u + 1)^2 - 1 = y$. Vậy tập giá trị của $H$ là $[0, \infty)$.
:::

::: check chk:fcomp-domain
1. Tìm tập xác định của $\sqrt{9 - x^2}$ và của $\frac{1}{x^2 - 9}$.
2. Cho $f(x) = \sqrt{x - 1}$ và $g(x) = x^2 + 1$. Tìm $g \circ f$ cùng với tập xác định của nó, và vẽ đồ thị của nó.
3. Tìm tập giá trị của $\sqrt{x^2 + 16}$ và của $x^4 - 2x^2$.
:::
