---
title: "Các phép toán giữ tính lồi"
source: content/C4-optimization/02-convex-functions/02-cvxf-operations.md
source_hash: "072f58e4"
translator: agent
reviewed_by: ""
---

Kiểm tra trực tiếp @eq:cvxf-convex cho mỗi hàm mới là chậm. Như với tập lồi trong @sec:cvxs-sets, xây dựng hàm lồi từ các hàm đơn giản bằng các phép toán giữ tính lồi thì nhanh hơn. Trong mục này mọi hàm nhận giá trị trong $\mathbb{R} \cup \{ +\infty \}$.

## Tổng, phép nhân với hằng số và ánh xạ afin

::: proposition prop:cvxf-operations (Tổng và phép thế afin)
1. Nếu $f_1, \dots, f_k$ lồi và $w_1, \dots, w_k \ge 0$ thì $w_1 f_1 + \dots + w_k f_k$ lồi.
2. Nếu $f \colon \mathbb{R}^m \to \mathbb{R} \cup \{ +\infty \}$ lồi, $A$ là một ma trận $m \times n$ và $b \in \mathbb{R}^m$ thì $g(x) = f(Ax + b)$ lồi trên $\mathbb{R}^n$.
:::

::: proof
1. Nhân bất đẳng thức @eq:cvxf-convex cho $f_i$ với $w_i \ge 0$ rồi cộng lại.
2. Ánh xạ $x \mapsto Ax + b$ biến $(1 - t) x + t y$ thành $(1 - t)(Ax + b) + t (Ay + b)$. Vậy $g((1 - t) x + t y) = f((1 - t)(Ax + b) + t(Ay + b)) \le (1 - t) g(x) + t g(y)$.
:::

::: lean prop:cvxf-operations
:::

Vậy $\lVert Ax - b \rVert$, $\lVert Ax - b \rVert^2 + \lambda \lVert x \rVert^2$ với $\lambda \ge 0$ và $\operatorname{lse}(Ax + b)$ là lồi. Hàm thứ hai là bình phương tối thiểu với hàm phạt ridge của thống kê, và nó trở lại trong @sec:cvxf-strong-smooth.

## Cực đại và cận trên đúng

::: proposition prop:cvxf-supremum (Cận trên đúng của các hàm lồi là lồi) {lean="none: Lean chỉ có các hàm giá trị thực có cận trên đúng hữu hạn tại mỗi điểm của một tập lồi, không có trường hợp với giá trị +vô cùng"}
Cho $f_i$ lồi với mỗi $i$ trong một tập $I$, có thể vô hạn. Khi đó $f(x) = \sup_{i \in I} f_i(x)$ là lồi.
:::

::: proof
Tập trên đồ thị của $f$ là giao của các tập trên đồ thị: $f(x) \le s$ khi và chỉ khi $f_i(x) \le s$ với mỗi $i$. Giao của các tập lồi là lồi, nên @prop:cvxf-epigraph-convex áp dụng được.
:::

Do đó cận trên đúng của các hàm afin là lồi. @fig:cvxf-max-affine vẽ trường hợp năm hàm afin trên $\mathbb{R}$. Chương 1 cho một chiều ngược lại: theo @prop:cvxs-intersection-halfspaces, một tập lồi đóng là giao của các nửa không gian chứa nó, và @sec:cvxf-conjugate áp dụng điều này cho tập trên đồ thị.

::: figure fig:cvxf-max-affine {fig=c4-cvxf-max-affine width=0.8}
Cực đại của năm hàm afin $-2x - 3$, $-x - 1$, $\frac12$, $x - 1$ và $2x - 4$ là một hàm lồi tuyến tính từng khúc. Đồ thị của nó có các góc $(-2, 1)$, $(-\frac32, \frac12)$, $(\frac32, \frac12)$ và $(3, 2)$, tại đó mảnh tích cực thay đổi. Các độ dốc $-2$, $-1$, $0$, $1$, $2$ tăng từ trái sang phải.
:::

Hai cận trên đúng khó xử lý bằng đạo hàm:

1. Giá trị riêng lớn nhất của một ma trận đối xứng. Theo định lý Courant-Fischer của A2 (@thm:man-courant-fischer), $\lambda_{\max}(X) = \max_{\lVert v \rVert = 1} v^{\mathsf T} X v$. Với mỗi $v$ cố định, ánh xạ $X \mapsto v^{\mathsf T} X v$ là tuyến tính trên $\mathbb{S}^n$. Vậy $\lambda_{\max}$ lồi trên $\mathbb{S}^n$.
2. Hàm tựa của một tập $S$, $\sigma_S(y) = \sup_{x \in S} \langle y, x \rangle$, là lồi, vì nó là cận trên đúng của các hàm tuyến tính theo $y$.

## Cực tiểu hóa riêng phần

Cực tiểu của các hàm lồi thường không lồi: $\min(x^2, (x - 2)^2)$ có hai thung lũng. Nhưng cực tiểu theo một khối biến của một hàm lồi đồng thời theo mọi biến thì lồi.

::: proposition prop:cvxf-partial-min (Cực tiểu hóa riêng phần)
Cho $f(x, y)$ lồi trên $\mathbb{R}^n \times \mathbb{R}^m$, và cho $g(x) = \inf_y f(x, y)$. Nếu $g(x) > -\infty$ với mọi $x$ thì $g$ lồi.
:::

::: proof
Cho $x_1, x_2 \in \operatorname{dom} g$, cho $0 \le t \le 1$ và cho $\varepsilon > 0$. Chọn $y_1, y_2$ với $f(x_i, y_i) \le g(x_i) + \varepsilon$. Khi đó
$$ \begin{aligned} g((1 - t) x_1 + t x_2) &\le f((1 - t)(x_1, y_1) + t (x_2, y_2)) \\ &\le (1 - t) f(x_1, y_1) + t f(x_2, y_2) \\ &\le (1 - t) g(x_1) + t g(x_2) + \varepsilon . \end{aligned} $$
Vì $\varepsilon > 0$ tùy ý, $g$ thỏa mãn @eq:cvxf-convex. Nếu $x_1$ hoặc $x_2$ không thuộc $\operatorname{dom} g$ thì bất đẳng thức là hiển nhiên.
:::

::: lean prop:cvxf-partial-min
:::

Khoảng cách đến một tập lồi khác rỗng $C$ là một ví dụ. Hàm $f(x, y) = \lVert x - y \rVert + \iota_C(y)$ lồi đồng thời theo $(x, y)$, và cận dưới đúng của nó theo $y$ là $d(x, C) = \inf_{y \in C} \lVert x - y \rVert$. Vậy $d(\cdot, C)$ lồi. Khi $C$ đóng, cận dưới đúng đạt được tại hình chiếu $P_C(x)$ của @thm:cvxs-projection.

## Phối cảnh

::: proposition prop:cvxf-perspective (Phối cảnh của một hàm lồi) {lean="none: Lean chỉ có một hàm lồi giá trị thực trên toàn không gian, không có hàm với giá trị +vô cùng"}
Cho $f \colon \mathbb{R}^n \to \mathbb{R} \cup \{ +\infty \}$ lồi. Khi đó phối cảnh của nó $g(x, s) = s f(x / s)$, với $s > 0$, lồi trên $\mathbb{R}^n \times (0, \infty)$.
:::

::: proof
Cho $(x, s)$ và $(y, r)$ với $s, r > 0$, cho $0 \le t \le 1$, và đặt $\sigma = (1 - t) s + t r > 0$. Các trọng số $\alpha = (1 - t) s / \sigma$ và $\beta = t r / \sigma$ không âm và có tổng bằng 1, và $((1 - t) x + t y) / \sigma = \alpha (x / s) + \beta (y / r)$. Vậy
$$ g((1 - t)(x, s) + t (y, r)) = \sigma f(\alpha (x / s) + \beta (y / r)) \le \sigma \alpha f(x / s) + \sigma \beta f(y / r) = (1 - t) g(x, s) + t g(y, r) . $$
:::

Phối cảnh của $f(x) = x^{\mathsf T} x$ là $x^{\mathsf T} x / s$, lồi trên $s > 0$. Phối cảnh của $-\log x$ là $s \log (s / x)$, entropy tương đối, lồi theo cặp $(x, s)$.

## Phép hợp

Hợp của các hàm lồi không nhất thiết lồi: $e^{-x}$ lồi, nhưng $e^{-(x^2)}$ thì không. Quy tắc cần một điều kiện về chiều đơn điệu.

::: proposition prop:cvxf-composition (Các quy tắc hợp)
Cho $g \colon \mathbb{R}^n \to \mathbb{R}$ và $h \colon \mathbb{R} \to \mathbb{R}$, và cho $f = h \circ g$.

1. Nếu $g$ lồi và $h$ lồi và không giảm thì $f$ lồi.
2. Nếu $g$ lõm và $h$ lồi và không tăng thì $f$ lồi.
:::

::: proof
1. Theo tính lồi của $g$, $g((1 - t) x + t y) \le (1 - t) g(x) + t g(y)$. Vì $h$ không giảm và lồi,
$$ h(g((1 - t) x + t y)) \le h((1 - t) g(x) + t g(y)) \le (1 - t) h(g(x)) + t h(g(y)) . $$
2. Ở đây $g((1 - t) x + t y) \ge (1 - t) g(x) + t g(y)$, và $h$ không tăng, nên bất đẳng thức thứ nhất của phần 1 lại đúng.
:::

::: lean prop:cvxf-composition
:::

Vậy $e^{g(x)}$ lồi với $g$ lồi, và $1 / g(x)$ lồi tại nơi một hàm lõm $g$ dương, vì $1/u$ lồi và giảm trên $u > 0$. Cùng chứng minh đó đúng cho $h$ nhiều biến, không giảm theo mỗi đối số có $g_i$ lồi và không tăng theo mỗi đối số có $g_i$ lõm. Với $h = \operatorname{lse}$, nó cho thấy $\log \sum_i e^{g_i(x)}$ lồi với các $g_i$ lồi.

::: check chk:cvxf-operations
Hãy dùng các quy tắc của mục này để chứng minh rằng $f(x) = \max(\lVert x \rVert, \, 1 - x_1) + (x_1 + x_2)^2$ lồi trên $\mathbb{R}^2$.
:::
