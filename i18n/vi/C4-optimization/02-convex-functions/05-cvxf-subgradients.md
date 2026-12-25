---
title: "Dưới gradient"
source: content/C4-optimization/02-convex-functions/05-cvxf-subgradients.md
source_hash: "b835da23"
translator: agent
reviewed_by: ""
---

Hàm $\lvert x \rvert$ lồi nhưng không có đạo hàm tại $0$. Tuy vậy, tại $0$ có nhiều đường thẳng nằm dưới đồ thị của nó và chạm vào đồ thị: mọi đường thẳng $y = gx$ với $-1 \le g \le 1$. Một dưới gradient là độ dốc của một đường thẳng như vậy. Dưới gradient thay thế gradient tại các góc của một hàm lồi.

Trong mục này $f \colon \mathbb{R}^n \to \mathbb{R} \cup \{ +\infty \}$ lồi và chính thường.

::: theorem thm:cvxf-continuity (Hàm lồi là liên tục)
Một hàm lồi $f$ liên tục trên phần trong của $\operatorname{dom} f$. Chính xác hơn, mỗi điểm trong $x$ có một quả cầu $B(x, 2r)$ nằm trong miền xác định, trên đó $f \le M$, và $f$ là Lipschitz với hằng số $2 (M - f(x)) / r$ trên $B(x, r)$.
:::

::: lean thm:cvxf-continuity
:::

Chứng minh có ba bước, và @exr:cvxf-continuity-proof yêu cầu các bước đó. Thứ nhất, $f$ bị chặn trên trong đa diện chéo có các đỉnh $x \pm \delta e_i$ nằm trong miền xác định, nhờ các giá trị của nó tại các đỉnh và bất đẳng thức Jensen, và do đó bị chặn trên trong một quả cầu nằm trong đa diện chéo đó. Thứ hai, $f$ bị chặn dưới trên quả cầu, vì $f(x) \le \frac12 f(x + h) + \frac12 f(x - h)$. Thứ ba, độ dốc của $f$ dọc theo mỗi đoạn thẳng trong $B(x, r)$ được kiểm soát bởi hai cận chia cho khoảng cách $r$ đến biên của $B(x, 2r)$. Trên biên của miền xác định, tính liên tục có thể không còn: hàm bằng $0$ trên $(0, 1)$ và bằng $1$ tại $0$ và $1$ là lồi trên $[0, 1]$.

::: definition def:cvxf-subgradient (Dưới gradient và dưới vi phân)
Cho $x \in \operatorname{dom} f$. Một vectơ $g \in \mathbb{R}^n$ là một **dưới gradient** của $f$ tại $x$ khi
$$ f(y) \ge f(x) + \langle g, y - x \rangle \qquad \text{với mọi } y \in \mathbb{R}^n . $$ {#eq:cvxf-subgradient}
Tập $\partial f(x)$ của mọi dưới gradient của $f$ tại $x$ là **dưới vi phân** của $f$ tại $x$.
:::

::: lean def:cvxf-subgradient
:::

Theo ngôn ngữ của Chương 1, $g$ là một dưới gradient tại $x$ khi siêu phẳng $\{ (y, s) : s = f(x) + \langle g, y - x \rangle \}$ tựa vào tập trên đồ thị của $f$ tại $(x, f(x))$, với tập trên đồ thị nằm phía trên nó. @fig:cvxf-subgradients vẽ các đường thẳng có độ dốc $g \in [-1, 1]$ nằm dưới $\lvert x \rvert$, và các đường thẳng nằm dưới một hàm trơn, nơi chỉ có một đường như vậy.

::: figure fig:cvxf-subgradients {fig=c4-cvxf-subgradients width=0.95}
(a) Tại $0$, hàm $\lvert x \rvert$ có dưới vi phân $[-1, 1]$: mỗi đường thẳng qua gốc tọa độ với độ dốc trong khoảng này nằm dưới đồ thị. Năm đường trong số đó được vẽ. (b) Tại $x = 1$, hàm $\frac12 x^2$ chỉ có một đường thẳng nằm dưới đồ thị và chạm vào nó, đó là tiếp tuyến, và $\partial f(1) = \{ 1 \}$.
:::

Dưới vi phân $\partial f(x)$ là giao của các nửa không gian đóng của $\mathbb{R}^n$, mỗi nửa không gian ứng với một $y$, nên nó đóng và lồi. Nó có thể rỗng tại một điểm của miền xác định: hàm $f(x) = -\sqrt{x}$ với $x \ge 0$ và $+\infty$ với $x < 0$ không có dưới gradient tại $0$, vì $-\sqrt{x} \ge gx$ sai với $x > 0$ nhỏ.

::: theorem thm:cvxf-subgradient-exists (Dưới gradient tồn tại tại các điểm trong) {lean="none: Mathlib không có kết quả về sự tồn tại của dưới gradient của hàm lồi"}
Cho $x$ là một điểm trong của $\operatorname{dom} f$. Khi đó $\partial f(x)$ khác rỗng và bị chặn.
:::

::: proof
Trên đồ thị $E$ là lồi (@prop:cvxf-epigraph-convex), và $(x, f(x))$ là một điểm biên của nó, vì $(x, f(x) - \varepsilon) \notin E$ với mỗi $\varepsilon > 0$. Theo @thm:cvxs-supporting, tồn tại $(a, \alpha) \ne (0, 0)$ với
$$ \langle a, y \rangle + \alpha s \le \langle a, x \rangle + \alpha f(x) \qquad \text{với mọi } (y, s) \in E . $$
Lấy $y = x$ và cho $s \to \infty$ ta được $\alpha \le 0$. Nếu $\alpha = 0$ thì $\langle a, y - x \rangle \le 0$ với mọi $y$ trong một quả cầu quanh $x$, nên $a = 0$, điều này không thể xảy ra. Vậy $\alpha < 0$, và $g = -a / \alpha$ thỏa mãn $f(y) \ge f(x) + \langle g, y - x \rangle$ với $y \in \operatorname{dom} f$. Với $y \notin \operatorname{dom} f$ điều này là hiển nhiên, nên $g \in \partial f(x)$. Để có cận, cho $f \le M$ trên một quả cầu $B(x, r) \subseteq \operatorname{dom} f$, như trong @thm:cvxf-continuity. Với $g \in \partial f(x)$ và $g \ne 0$, lấy $y = x + \frac{r}{2} g / \lVert g \rVert$. Khi đó $M \ge f(x) + \frac{r}{2} \lVert g \rVert$, nên $\lVert g \rVert \le 2 (M - f(x)) / r$.
:::

## Dưới gradient và gradient

::: proposition prop:cvxf-subgradient-gradient (Dưới gradient của một hàm khả vi)
Cho $f$ khả vi tại một điểm trong $x$ của $\operatorname{dom} f$. Khi đó $\partial f(x) = \{ \nabla f(x) \}$.
:::

::: proof
Với $y \in \operatorname{dom} f$ và $0 < t \le 1$, tính lồi cho $\frac1t (f(x + t(y - x)) - f(x)) \le f(y) - f(x)$, và vế trái dần tới $\langle \nabla f(x), y - x \rangle$ khi $t \to 0$. Vậy $\nabla f(x)$ là một dưới gradient. Cho $g$ là một dưới gradient, và cho $v \in \mathbb{R}^n$. Với $t > 0$ nhỏ, $f(x + tv) - f(x) \ge t \langle g, v \rangle$. Chia cho $t$ và cho $t \to 0$: $\langle \nabla f(x), v \rangle \ge \langle g, v \rangle$. Với $v = g - \nabla f(x)$, điều này cho $\lVert g - \nabla f(x) \rVert^2 \le 0$.
:::

::: lean prop:cvxf-subgradient-gradient
:::

Quy tắc Fermat cho hàm lồi không cần đạo hàm.

::: proposition prop:cvxf-optimality-subgradient (Tính tối ưu qua dưới gradient)
Một điểm $x^*$ cực tiểu hóa $f$ khi và chỉ khi $0 \in \partial f(x^*)$.
:::

::: proof
Với $g = 0$, @eq:cvxf-subgradient trở thành $f(y) \ge f(x^*)$ với mọi $y$.
:::

::: lean prop:cvxf-optimality-subgradient
:::

Đây là dạng của các điều kiện tối ưu mà các Chương 3 và 10 dùng. Để cực tiểu hóa một hàm lồi khả vi $f \colon \mathbb{R}^n \to \mathbb{R}$ trên một tập lồi đóng $C$, áp dụng nó cho $f + \iota_C$. Vì $f$ hữu hạn khắp nơi, dưới vi phân tại $x \in C$ là $\nabla f(x) + N_C(x)$ [@rockafellar1970, Theorem 23.8], trong đó
$$ N_C(x) = \partial \iota_C(x) = \{ g : \langle g, y - x \rangle \le 0 \text{ với mọi } y \in C \} $$ {#eq:cvxf-normal-cone}
là nón pháp tuyến của $C$ tại $x$, mà Chương 3 nghiên cứu (@exr:cvxf-normal-cone). Vậy $x^*$ cực tiểu hóa $f$ trên $C$ khi và chỉ khi $-\nabla f(x^*) \in N_C(x^*)$, tức là $\langle \nabla f(x^*), y - x^* \rangle \ge 0$ với mọi $y \in C$. Với $f(x) = \frac12 \lVert x - z \rVert^2$, đó là @eq:cvxs-obtuse, tiêu chuẩn cho hình chiếu của $z$ lên $C$ trong @thm:cvxs-projection. Tại một điểm trong của $C$, nón pháp tuyến là $\{ 0 \}$, và điều kiện là $\nabla f(x^*) = 0$. Tại một góc của một đa giác, nó là nón nằm giữa các pháp tuyến hướng ra ngoài của hai cạnh.

## Phép tính dưới vi phân

::: proposition prop:cvxf-subdifferential-rules (Các quy tắc cho dưới vi phân) {lean="none: quy tắc tổng cần một lập luận tách cho dưới vi phân mà Mathlib không có"}
Cho $f_1, f_2$ lồi và hữu hạn trên toàn bộ $\mathbb{R}^n$, và cho $c > 0$.

1. $\partial (c f_1)(x) = c \, \partial f_1(x)$.
2. $\partial (f_1 + f_2)(x) = \partial f_1(x) + \partial f_2(x)$, tổng Minkowski.
3. Với $f = \max(f_1, f_2)$ và $f_1(x) = f_2(x)$, dưới vi phân $\partial f(x)$ là bao lồi của $\partial f_1(x) \cup \partial f_2(x)$. Nếu $f_1(x) > f_2(x)$ thì $\partial f(x) = \partial f_1(x)$. Với cực đại của hữu hạn hàm, lấy bao lồi trên các hàm có giá trị lớn nhất tại $x$.
4. Với một hàm lồi $\phi$ hữu hạn trên $\mathbb{R}^m$, một ma trận $A$ cỡ $m \times n$, $b \in \mathbb{R}^m$ và $h(x) = \phi(Ax + b)$, ta có $\partial h(x) = A^{\mathsf T} \partial \phi(Ax + b)$.
:::

Các bao hàm $\supseteq$ trong 2 và 4 và việc bao lồi nằm trong $\partial f(x)$ trong 3 suy ra từ @eq:cvxf-subgradient bằng cách cộng hoặc hợp các bất đẳng thức, và @exr:cvxf-subdifferential-sum yêu cầu chứng minh chúng. Các bao hàm ngược lại sâu hơn. Chứng minh của chúng dùng định lý tách của Chương 1, và ta lấy chúng từ [@rockafellar1970, Theorems 23.8 and 23.9] và [@hiriarturruty1993, Section VI.4]. Quy tắc 2 có thể sai với các hàm nhận giá trị $+\infty$ khi các miền xác định chỉ gặp nhau tại biên của chúng.

::: example
Chuẩn 1 $\lVert x \rVert_1 = \sum_i \lvert x_i \rvert$ là một tổng của các hàm, mỗi hàm theo một tọa độ. Theo quy tắc 2 và quy tắc 4, dưới vi phân của nó tại $x$ là hộp gồm các vectơ $g$ với
$$ g_i = \operatorname{sign}(x_i) \text{ nếu } x_i \ne 0 , \qquad g_i \in [-1, 1] \text{ nếu } x_i = 0 . $$ {#eq:cvxf-l1-subdifferential}
Tại $x = (2, 0, -1)$ nó là $\{ (1, t, -1) : -1 \le t \le 1 \}$, một đoạn thẳng.
:::

::: example
Chuẩn Euclid có $\partial \lVert \cdot \rVert (x) = \{ x / \lVert x \rVert \}$ với $x \ne 0$, theo @prop:cvxf-subgradient-gradient. Tại $0$, $g$ là một dưới gradient khi $\lVert y \rVert \ge \langle g, y \rangle$ với mọi $y$, điều này đúng khi và chỉ khi $\lVert g \rVert \le 1$ theo bất đẳng thức Cauchy-Schwarz. Vậy $\partial \lVert \cdot \rVert (0)$ là quả cầu đơn vị đóng.
:::

::: example
Hàm $f(x) = \max(x_1, x_2)$ trên $\mathbb{R}^2$ có $\partial f(x) = \{ (1, 0) \}$ khi $x_1 > x_2$, $\{ (0, 1) \}$ khi $x_1 < x_2$, và đoạn thẳng $[(1, 0), (0, 1)]$ khi $x_1 = x_2$, theo quy tắc 3. @fig:cvxf-subdifferential vẽ dưới vi phân của cực đại của ba hàm afin tại điểm mà cả ba bằng nhau, một tam giác.
:::

::: figure fig:cvxf-subdifferential {fig=c4-cvxf-subdifferential width=0.95}
(a) Các tập mức của $f(x) = \max(x_1 + x_2, \ x_1 - x_2, \ -2x_1)$, một hàm tạo bởi ba mặt phẳng gặp nhau tại gốc tọa độ. (b) Dưới vi phân của nó tại gốc tọa độ: tam giác với các đỉnh $(1, 1)$, $(1, -1)$ và $(-2, 0)$, là gradient của ba mặt phẳng. Nó chứa $0$, nên gốc tọa độ là điểm cực tiểu, và $f(0) = 0$.
:::

::: check chk:cvxf-subgradients
Hãy tìm $\partial f(0)$ với $f(x) = \lvert x \rvert + x^2$ và với $f(x) = \max(x, 2x, 0)$ trên $\mathbb{R}$. Trong mỗi trường hợp, $0$ có là điểm cực tiểu không?
:::
