---
title: "Định lý Carathéodory"
source: content/G26-convex-geometry/01-helly/03-cvxh-caratheodory.md
source_hash: "8657470d"
translator: agent
reviewed_by: ""
---

Lấy lục giác có các đỉnh
$$x_1 = (2, 0),\ x_2 = (1, 2),\ x_3 = (-1, 2),\ x_4 = (-2, 0),\ x_5 = (-1, -2),\ x_6 = (1, -2).$$
Gốc tọa độ là trung bình cộng của chúng, $0 = \frac16(x_1 + \dots + x_6)$. Sáu điểm thỏa hệ thức afin
$$x_1 - x_2 + x_3 - x_4 + x_5 - x_6 = 0, \qquad 1 - 1 + 1 - 1 + 1 - 1 = 0.$$
Lấy trung bình cộng trừ đi $t$ lần hệ thức này. Các hệ số trở thành $\frac16 - t$ tại $x_1, x_3, x_5$ và $\frac16 + t$ tại $x_2, x_4, x_6$, và tổng của chúng vẫn là $1$. Tại $t = \frac16$ có ba hệ số bằng $0$, và $0 = \frac13(x_2 + x_4 + x_6)$. Vậy ba đỉnh là đủ (@fig:cvxh-caratheodory). Bước này dùng được cho mọi tập điểm, và nó là chứng minh của định lý tiếp theo.

::: figure fig:cvxh-caratheodory {fig=g26-cvxh-caratheodory width=0.9}
Tâm của một lục giác được viết thành tổ hợp lồi của số đỉnh ngày càng ít. Trái: cả sáu đỉnh, mỗi đỉnh có hệ số $1/6$. Giữa: tam giác $x_2 x_4 x_6$, mỗi đỉnh có hệ số $1/3$. Phải: đoạn thẳng $x_1 x_4$, mỗi đầu mút có hệ số $1/2$.
:::

::: theorem thm:cvxh-caratheodory (Định lý Carathéodory) {lean="none: Mathlib có kết quả này dưới tên eq_pos_convex_span_of_mem_convexHull"}
Cho $A \subseteq \mathbb{R}^n$ và $x \in \operatorname{conv} A$. Khi đó $x$ là một tổ hợp lồi của các điểm độc lập afin của $A$. Vậy $x$ là một tổ hợp lồi của nhiều nhất $\dim A + 1$ điểm của $A$, và nói riêng của nhiều nhất $n + 1$ điểm.
:::

::: proof
Theo @prop:cvxh-combinations ta có thể viết $x = \lambda_1 x_1 + \dots + \lambda_m x_m$ với $x_i \in A$, $\lambda_i \ge 0$ và $\sum_i \lambda_i = 1$. Chọn một tổ hợp như vậy với $m$ nhỏ nhất có thể. Khi đó mọi $\lambda_i > 0$, vì một điểm có hệ số $0$ thì có thể bỏ đi.

Giả sử các điểm có một hệ thức afin $(\mu_i)$ với không phải mọi $\mu_i = 0$. Vì $\sum_i \mu_i = 0$, có một $\mu_i$ dương. Gọi $t$ là số nhỏ nhất trong các số $\lambda_i/\mu_i$ với $\mu_i > 0$. Khi đó
$$x = \sum_{i=1}^{m} (\lambda_i - t\mu_i) x_i, \qquad \sum_{i=1}^{m} (\lambda_i - t\mu_i) = 1.$$
Mọi hệ số mới đều không âm, và có ít nhất một hệ số bằng $0$. Điều này cho một tổ hợp có ít điểm hơn, trái với cách chọn $m$. Vậy $x_1, \dots, x_m$ độc lập afin. Chúng nằm trong $\operatorname{aff} A$, nên $m \le \dim A + 1$ theo @lem:cvxh-affine-relation.
:::

Cận này là tốt nhất. Cho $x_0, \dots, x_n$ độc lập afin, và gọi $b$ là trọng tâm của chúng. Giả sử $b = \sum_{i \ne j} \lambda_i x_i$ với một $j$ nào đó, tức là một tổ hợp lồi không có $x_j$. Đặt $\lambda_j = 0$. Khi đó các số $\frac{1}{n+1} - \lambda_i$ là một hệ thức afin của các $x_i$, và số tại $i = j$ khác $0$. Điều này không thể xảy ra, nên $b$ cần cả $n + 1$ điểm.

Cùng ý tưởng này dùng được cho nón. Bao nón $\operatorname{pos} A$ của $A \subseteq \mathbb{R}^n$ là tập mọi tổng $\sum_i \lambda_i x_i$ của hữu hạn điểm $x_i \in A$ với $\lambda_i \ge 0$. Tổng rỗng bằng $0$, nên $\operatorname{pos} \varnothing = \{0\}$.

::: corollary cor:cvxh-caratheodory-cone (Định lý Carathéodory cho nón) {lean="none: Mathlib không có dạng này"}
Cho $A \subseteq \mathbb{R}^n$ và $x \in \operatorname{pos} A$. Khi đó $x = \sum_i \lambda_i x_i$ với $\lambda_i > 0$ và các điểm $x_i \in A$ độc lập tuyến tính. Vậy nhiều nhất $n$ điểm là đủ.
:::

::: proof
Viết $x = \sum_{i=1}^{m} \lambda_i x_i$ với $x_i \in A$, $\lambda_i \ge 0$, và $m$ nhỏ nhất có thể. Với $x = 0$ ta được $m = 0$. Nếu không thì mọi $\lambda_i > 0$. Giả sử $\sum_i \mu_i x_i = 0$ với không phải mọi $\mu_i = 0$. Nếu cần, thay $\mu$ bằng $-\mu$ để có một $\mu_i > 0$. Với $t$ là số nhỏ nhất trong các số $\lambda_i/\mu_i$ với $\mu_i > 0$, tổ hợp $\sum_i (\lambda_i - t\mu_i) x_i = x$ có các hệ số không âm và có ít điểm hơn. Điều này không thể xảy ra. Vậy các $x_i$ độc lập tuyến tính, và $m \le n$ theo @thm:exchange.
:::

Chẳng hạn, $(2, 3) = 2 \cdot (1, 1) + 1 \cdot (0, 1)$ dùng hai trong ba điểm $(1, 1)$, $(0, 1)$ và $(1, 0)$. Cận $n$ là tốt nhất: điểm $(1, \dots, 1) = e_1 + \dots + e_n$ của $\operatorname{pos}\{e_1, \dots, e_n\}$ cần cả $n$ vectơ, vì các tọa độ của một vectơ trong cơ sở $e_1, \dots, e_n$ là duy nhất.

## Tập compact và tập đóng

::: corollary cor:cvxh-hull-compact (Bao lồi của một tập compact là tập compact) {lean="none: Mathlib có trường hợp hữu hạn dưới tên Set.Finite.isCompact_convexHull"}
Cho $K \subseteq \mathbb{R}^n$ là tập compact. Khi đó $\operatorname{conv} K$ là tập compact.
:::

::: proof
Nếu $K = \varnothing$, thì $\operatorname{conv} K = \varnothing$. Cho $K \ne \varnothing$, và gọi $\Delta$ là tập các $\lambda \in \mathbb{R}^{n+1}$ với $\lambda_i \ge 0$ và $\sum_i \lambda_i = 1$. Định nghĩa $F \colon K^{n+1} \times \Delta \to \mathbb{R}^n$ bởi
$$F(x_0, \dots, x_n, \lambda) = \lambda_0 x_0 + \dots + \lambda_n x_n.$$
Mỗi giá trị của $F$ nằm trong $\operatorname{conv} K$. Ngược lại, theo @thm:cvxh-caratheodory mỗi điểm của $\operatorname{conv} K$ là một tổ hợp của nhiều nhất $n + 1$ điểm của $K$. Ta thêm các điểm có hệ số $0$ cho đến khi có đủ $n + 1$ điểm, nên điểm đó là một giá trị của $F$. Miền xác định của $F$ đóng và bị chặn, nên nó là tập compact theo @thm:heine-borel. Cho $y_k = F(z_k)$ là một dãy trong $\operatorname{conv} K$. Theo @def:compact-rn, có một dãy con $z_{k_j}$ dần tới một điểm $z$ của miền xác định. Vì $F$ liên tục, $y_{k_j}$ dần tới $F(z) \in \operatorname{conv} K$. Vậy $\operatorname{conv} K$ là tập compact.
:::

Bao lồi của một tập đóng không nhất thiết là tập đóng. Gọi $A$ là hợp của gốc tọa độ và đường thẳng $y = 1$ trong $\mathbb{R}^2$. Một tổ hợp lồi của các điểm của $A$ có dạng $\lambda (0, 0) + (1 - \lambda)(s, 1)$, vì các điểm trên đường thẳng gộp lại thành một điểm $(s, 1)$. Ngược lại, $(s, y) = (1 - y)(0, 0) + y (s/y, 1)$ với $0 < y \le 1$. Vậy
$$\operatorname{conv} A = \{(0, 0)\} \cup \{(s, y) : 0 < y \le 1\}.$$
Các điểm $(1, 1/k)$ nằm trong tập này, nhưng giới hạn $(1, 0)$ của chúng thì không. Vậy $\operatorname{conv} A$ không phải là tập đóng.

## Bước này trong một chương trình

Chứng minh cho ta một thuật toán: tìm một hệ thức afin, trừ đi một bội thích hợp của nó, và lặp lại. Hàm `Caratheodory` trong `examples/G26/helly/helly.go` làm việc này với các số hữu tỉ chính xác. Nó tìm một hệ thức afin dưới dạng một vectơ trong hạt nhân của một ma trận có một hàng cho mỗi tọa độ và một hàng cuối gồm toàn số một. Mỗi bước bỏ đi ít nhất một điểm, nên vòng lặp dừng.

Với lục giác có mọi trọng số bằng $\frac16$, chương trình in ra `[0 3] [1/2 1/2]`. Hệ thức đầu tiên của nó không phải là hệ thức ở trên, và nó kết thúc với $0 = \frac12 x_1 + \frac12 x_4$. Vậy kết quả của định lý không duy nhất, và đôi khi ít hơn $\dim A + 1$ điểm là đủ.

::: check chk:cvxh-caratheodory

1. Hình vuông có các đỉnh $(0, 0)$, $(2, 0)$, $(0, 2)$ và $(2, 2)$, và tâm $(1, 1)$ của nó là trung bình cộng của các đỉnh. Dùng hệ thức afin có các hệ số $1, -1, -1, 1$ để viết $(1, 1)$ bằng hai đỉnh.
2. Chứng minh rằng điểm $(\frac13, \frac13)$ của tam giác có các đỉnh $(0, 0)$, $(1, 0)$ và $(0, 1)$ không nằm trên đoạn thẳng nào nối hai đỉnh.
3. Tìm bao lồi của hai đường thẳng $y = 0$ và $y = 1$ trong $\mathbb{R}^2$. Nó có phải là tập đóng không?
:::
