---
title: "Hàm lồi và tập trên đồ thị của chúng"
source: content/C4-optimization/02-convex-functions/01-cvxf-definition.md
source_hash: "012f10ea"
translator: agent
reviewed_by: ""
---

Nhắc lại từ N2 rằng một hàm $f \colon C \to \mathbb{R}$ trên một tập lồi $C \subseteq \mathbb{R}^n$ là [[convex-function-rn|lồi]] khi
$$ f((1 - t) x + t y) \le (1 - t) f(x) + t f(y) \qquad \text{với mọi } x, y \in C \text{ và } 0 \le t \le 1 $$ {#eq:cvxf-convex}
(@def:convex-function-rn). Dây cung nối hai điểm của đồ thị nằm trên hoặc phía trên đồ thị. Một hàm $f$ là lõm khi $-f$ là lồi. Trong trường hợp một biến, đây là [[convex-function|hàm lồi]] của N1, và N1 đã chứng minh bất đẳng thức Jensen cho nó (@prop:jensen-finite).

## Giá trị trong đường thẳng thực mở rộng

Một bài toán tối ưu thường có ràng buộc: cực tiểu hóa $f(x)$ trên các điểm $x$ của một tập lồi $C$. Viết một bài toán như vậy thành một hàm trên toàn bộ $\mathbb{R}^n$ là có ích. Để làm vậy, ta cho phép giá trị $+\infty$, với các quy tắc $a + \infty = \infty$ với $a$ thực, $t \cdot \infty = \infty$ với $t > 0$ và $0 \cdot \infty = 0$.

::: definition def:cvxf-extended (Hàm lồi nhận giá trị mở rộng)
Một hàm $f \colon \mathbb{R}^n \to \mathbb{R} \cup \{ +\infty \}$ là lồi khi @eq:cvxf-convex đúng với mọi $x, y \in \mathbb{R}^n$. Miền xác định của nó là tập $\operatorname{dom} f = \{ x : f(x) < \infty \}$. Hàm là chính thường khi miền xác định của nó khác rỗng.
:::

::: lean def:cvxf-extended
:::

Miền xác định của một hàm lồi là một tập lồi: nếu $f(x)$ và $f(y)$ hữu hạn thì vế phải của @eq:cvxf-convex hữu hạn. Một hàm lồi $f$ trên một tập lồi $C$ trở thành một hàm trên $\mathbb{R}^n$ nhận giá trị $+\infty$ ngoài $C$. Trường hợp đơn giản nhất là hàm bằng 0 trên $C$.

::: definition def:cvxf-indicator (Hàm chỉ của một tập)
**Hàm chỉ của một tập** $C \subseteq \mathbb{R}^n$ là $\iota_C(x) = 0$ với $x \in C$ và $\iota_C(x) = +\infty$ với $x \notin C$.
:::

::: lean def:cvxf-indicator
:::

Hàm $\iota_C$ lồi khi và chỉ khi $C$ lồi. Bài toán cực tiểu hóa $f$ trên $C$ là bài toán cực tiểu hóa $f + \iota_C$ trên $\mathbb{R}^n$, không có ràng buộc. Chương 10 dùng dạng này.

## Trên đồ thị

::: definition def:cvxf-epigraph (Trên đồ thị)
**Trên đồ thị** của $f \colon \mathbb{R}^n \to \mathbb{R} \cup \{ +\infty \}$ là tập
$$ \operatorname{epi} f = \{ (x, s) \in \mathbb{R}^n \times \mathbb{R} : f(x) \le s \} . $$
:::

::: lean def:cvxf-epigraph
:::

::: proposition prop:cvxf-epigraph-convex (Một hàm là lồi khi và chỉ khi tập trên đồ thị của nó là lồi)
Một hàm $f \colon \mathbb{R}^n \to \mathbb{R} \cup \{ +\infty \}$ là lồi khi và chỉ khi $\operatorname{epi} f$ là một tập con lồi của $\mathbb{R}^{n+1}$.
:::

::: proof
Cho $f$ lồi, và cho $(x, s)$ và $(y, r)$ thuộc $\operatorname{epi} f$. Với $0 \le t \le 1$,
$$ f((1 - t) x + t y) \le (1 - t) f(x) + t f(y) \le (1 - t) s + t r , $$
nên $(1 - t)(x, s) + t (y, r)$ thuộc $\operatorname{epi} f$. Ngược lại, cho $\operatorname{epi} f$ lồi, cho $x, y \in \operatorname{dom} f$, và cho $0 \le t \le 1$. Các điểm $(x, f(x))$ và $(y, f(y))$ thuộc $\operatorname{epi} f$, nên tổ hợp của chúng $((1 - t) x + t y, (1 - t) f(x) + t f(y))$ cũng thuộc nó. Đây là @eq:cvxf-convex. Nếu $x$ hoặc $y$ nằm ngoài $\operatorname{dom} f$ và $0 < t < 1$ thì vế phải của @eq:cvxf-convex là $+\infty$ và không có gì phải chứng minh; với $t = 0$ hoặc $t = 1$ hai vế bằng nhau.
:::

::: lean prop:cvxf-epigraph-convex
:::

@fig:cvxf-epigraph vẽ tập trên đồ thị của một hàm lồi và tập trên đồ thị của một hàm không lồi. Qua tập trên đồ thị, mỗi mệnh đề về tập lồi cho một mệnh đề về hàm lồi. Có ngay hai mệnh đề như vậy.

::: figure fig:cvxf-epigraph {fig=c4-cvxf-epigraph width=0.9}
(a) Tập trên đồ thị của hàm lồi $f(x) = \frac12 x^2 + \frac12$ là một miền lồi phía trên một parabol. (b) Tập trên đồ thị của $g(x) = (x^2 - 1)^2$ có một chỗ khuyết giữa $-1$ và $1$: đoạn thẳng từ $(-1, 0)$ đến $(1, 0)$ có cả hai đầu mút trong nó, nhưng trung điểm $(0, 0)$ của đoạn nằm dưới đồ thị, vì $g(0) = 1$.
:::

Bất đẳng thức Jensen trong $\mathbb{R}^n$ suy ra từ @lem:cvxs-combinations. Cho $f$ lồi, cho $x_1, \dots, x_k \in \operatorname{dom} f$, và cho $\lambda_1, \dots, \lambda_k \ge 0$ có tổng bằng 1. Các điểm $(x_i, f(x_i))$ thuộc tập lồi $\operatorname{epi} f$, nên tổ hợp lồi của chúng cũng thuộc nó:
$$ f\Big( \sum_{i=1}^k \lambda_i x_i \Big) \le \sum_{i=1}^k \lambda_i f(x_i) . $$ {#eq:cvxf-jensen}

Hệ quả thứ hai nói về các điểm tại đó $f$ nhỏ.

::: definition def:cvxf-sublevel-set (Tập mức dưới)
**Tập mức dưới** của $f$ tại mức $\alpha \in \mathbb{R}$ là $\{ x : f(x) \le \alpha \}$.
:::

::: lean def:cvxf-sublevel-set
:::

Nếu $f$ lồi và $f(x), f(y) \le \alpha$ thì $f((1 - t) x + t y) \le (1 - t) \alpha + t \alpha = \alpha$. Vậy mỗi tập mức dưới của một hàm lồi là lồi. Chiều ngược lại sai: $f(x) = x^3$ trên $\mathbb{R}$ có các tập mức dưới $(-\infty, \alpha^{1/3}]$, là các tập lồi, nhưng $f$ không lồi. @sec:cvxf-quasiconvex nghiên cứu các hàm có tập mức dưới lồi. Tập các điểm cực tiểu của một hàm lồi $f$ là tập mức dưới tại mức $\min f$, nên nó cũng lồi.

## Ví dụ

Đây là các hàm lồi mà phần còn lại của cuốn sách dùng nhiều nhất. Các chứng minh hoặc kiểm tra trực tiếp @eq:cvxf-convex, hoặc dùng các phép thử của @sec:cvxf-first-order.

1. Một hàm afin $f(x) = \langle a, x \rangle + b$ vừa lồi vừa lõm, với dấu bằng trong @eq:cvxf-convex.
2. Mỗi chuẩn là lồi. Theo bất đẳng thức tam giác và tính thuần nhất, $\lVert (1 - t) x + t y \rVert \le (1 - t) \lVert x \rVert + t \lVert y \rVert$.
3. Với một ma trận $A$ và một vectơ $b$, hàm $f(x) = \lVert Ax - b \rVert^2$ là lồi. Ma trận Hesse $2 A^{\mathsf T} A$ của nó nửa xác định dương, nên @prop:ext-convex-hessian áp dụng được. Đây là hàm mục tiêu bình phương tối thiểu.
4. Cực đại của các hàm afin $f(x) = \max_i \, (\langle a_i, x \rangle + b_i)$ là lồi. Trên đồ thị của nó là giao của các nửa không gian $\{ (x, s) : \langle a_i, x \rangle + b_i \le s \}$, một tập đa diện.
5. Hàm $f(x) = -\log x$ trên $(0, \infty)$ là lồi, vì $f''(x) = 1/x^2 > 0$.
6. Entropy âm $f(x) = \sum_i x_i \log x_i$ trên $x > 0$ là lồi. Ma trận Hesse của nó là ma trận đường chéo với các phần tử $1/x_i > 0$. Với quy ước $0 \log 0 = 0$, nó mở rộng thành một hàm lồi liên tục trên $x \ge 0$.
7. Hàm $f(X) = -\log \det X$ trên các ma trận xác định dương của $\mathbb{S}^n$ là lồi. Chỉ cần chứng minh hạn chế của nó lên mỗi đường thẳng là lồi. Cho $X$ xác định dương, cho $V \in \mathbb{S}^n$, và cho $\mu_1, \dots, \mu_n$ là các trị riêng của $X^{-1/2} V X^{-1/2}$, với căn bậc hai xác định dương của A1. Khi đó $-\log \det (X + tV) = -\log \det X - \sum_i \log (1 + t \mu_i)$, một tổng của các hàm lồi theo $t$.

## Log-sum-exp

Hàm này xuất hiện trong thống kê và trong Chương 9.

::: definition def:cvxf-log-sum-exp (Log-sum-exp)
Hàm **log-sum-exp** là $\operatorname{lse}(x) = \log (e^{x_1} + \dots + e^{x_n})$ với $x \in \mathbb{R}^n$.
:::

::: lean def:cvxf-log-sum-exp
:::

Đặt $m = \max_i x_i$. Tổng $e^{x_1} + \dots + e^{x_n}$ nằm giữa $e^m$ và $n e^m$, nên
$$ \max_i x_i \le \operatorname{lse}(x) \le \max_i x_i + \log n . $$ {#eq:cvxf-lse-bounds}
Vậy log-sum-exp là một hàm trơn cách cực đại không quá $\log n$. Các chương trình tính nó bằng $m + \log \sum_i e^{x_i - m}$: mỗi số hạng $e^{x_i - m}$ không vượt quá 1, và tổng không thể tràn số.

::: proposition prop:cvxf-log-sum-exp (Log-sum-exp là lồi)
Cho $p = p(x)$ là vectơ với các phần tử $p_i = e^{x_i} / \sum_j e^{x_j}$. Khi đó $\nabla \operatorname{lse}(x) = p$ và $\nabla^2 \operatorname{lse}(x) = \operatorname{diag}(p) - p p^{\mathsf T}$, và ma trận này nửa xác định dương. Vậy $\operatorname{lse}$ là lồi.
:::

::: proof
Công thức thứ nhất là quy tắc dây chuyền, và công thức thứ hai suy ra từ $\partial p_i / \partial x_j = p_i \delta_{ij} - p_i p_j$. Với $v \in \mathbb{R}^n$,
$$ v^{\mathsf T} (\operatorname{diag}(p) - p p^{\mathsf T}) v = \sum_i p_i v_i^2 - \Big( \sum_i p_i v_i \Big)^2 \ge 0 , $$
theo bất đẳng thức Jensen @eq:cvxf-jensen cho hàm lồi $u \mapsto u^2$ với các trọng số $p_i > 0$ có tổng bằng 1. Theo @prop:ext-convex-hessian, $\operatorname{lse}$ là lồi.
:::

::: lean prop:cvxf-log-sum-exp
:::

Vectơ $p(x)$ là softmax của $x$. Dạng toàn phương trong chứng minh là phương sai của một biến ngẫu nhiên nhận giá trị $v_i$ với xác suất $p_i$. Nó bằng 0 khi và chỉ khi $v$ là một bội của $(1, \dots, 1)$: trên đường thẳng đó $\operatorname{lse}(x + t \mathbf{1}) = \operatorname{lse}(x) + t$, nên lse lồi nhưng không lồi ngặt.

::: check chk:cvxf-definition
Hàm $f(x, y) = \max(x + y, \, 2x - y, \, 0)$ có lồi không? Hãy tìm tập mức dưới của nó tại mức 0, và nói vì sao tập đó lồi.
:::
