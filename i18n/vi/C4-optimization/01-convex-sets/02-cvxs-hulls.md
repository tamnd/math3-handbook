---
title: Bao lồi và định lý Carathéodory
source: content/C4-optimization/01-convex-sets/02-cvxs-hulls.md
source_hash: "7850620c"
translator: agent
reviewed_by: ""
---

Mọi tập $S \subseteq \mathbb{R}^n$ đều nằm trong một tập lồi, chẳng hạn trong chính $\mathbb{R}^n$. Theo @prop:cvxs-operations giao của mọi tập lồi chứa $S$ lại là lồi, và nó là tập nhỏ nhất trong số đó.

::: definition def:cvxs-convex-hull (Bao lồi)
**Bao lồi** $\operatorname{conv} S$ của một tập $S \subseteq \mathbb{R}^n$ là giao của mọi tập lồi chứa $S$.
:::

::: lean def:cvxs-convex-hull
:::

::: proposition prop:cvxs-hull-combinations (Bao lồi là tập các tổ hợp lồi)
Với mọi $S \subseteq \mathbb{R}^n$, $\operatorname{conv} S$ là tập mọi tổ hợp lồi của hữu hạn điểm của $S$.
:::

::: proof
Cho $T$ là tập các tổ hợp lồi của hữu hạn điểm của $S$. Mỗi tập lồi chứa $S$ đều chứa $T$ theo @lem:cvxs-combinations, nên $T \subseteq \operatorname{conv} S$. Ngược lại, $T$ chứa $S$, và $T$ lồi: cho $x = \sum_i \lambda_i x_i$ và $y = \sum_j \mu_j y_j$ thuộc $T$ và $0 \le t \le 1$. Khi đó
$$ (1 - t) x + t y = \sum_i (1 - t) \lambda_i x_i + \sum_j t \mu_j y_j , $$
và các trọng số $(1 - t) \lambda_i$ và $t \mu_j$ không âm với tổng $(1 - t) + t = 1$. Vậy $T$ là một trong các tập của giao, và $\operatorname{conv} S \subseteq T$.
:::

::: lean prop:cvxs-hull-combinations
:::

Bao của hữu hạn điểm trong mặt phẳng, không cùng nằm trên một đường thẳng, là một đa giác lồi, và mỗi góc của nó là một trong các điểm đó. @fig:cvxs-hull-caratheodory vẽ mười hai điểm và bao của chúng.

::: figure fig:cvxs-hull-caratheodory {fig=c4-cvxs-hull-caratheodory width=0.8}
Mười hai điểm trong mặt phẳng và bao lồi của chúng, một lục giác với các góc $(-1, 2)$, $(0, 0)$, $(3, \frac12)$, $(4, 2)$, $(3, 4)$ và $(1, \frac72)$. Điểm $p = (2, 2)$ của bao là tổ hợp lồi $\frac14 (0, 0) + \frac{5}{12} (4, 2) + \frac13 (1, \frac72)$ của ba trong các điểm, như @thm:cvxs-caratheodory hứa hẹn trong mặt phẳng.
:::

Phương pháp của A. Andrew tìm bao của $m$ điểm trong mặt phẳng với $O(m \log m)$ phép toán [@andrew1979]. Nó sắp xếp các điểm theo tọa độ rồi đi qua chúng hai lần, từ trái sang phải cho phần dưới của biên và quay lại cho phần trên. Trong mỗi lượt đi, nó giữ một chuỗi điểm rẽ trái ở mỗi bước. Hàm `Hull2D` của gói `convex` chạy phương pháp này, và phép kiểm thử `TestHull2D` kiểm tra nó trên bảy điểm, một điểm bên trong bao và một điểm trên một cạnh.

## Định lý Carathéodory

Một điểm của bao của mười hai điểm là một tổ hợp lồi của mười hai điểm đó, và @fig:cvxs-hull-caratheodory gợi ý rằng ba điểm là đủ. Trong $\mathbb{R}^n$ con số đó là $n + 1$.

::: theorem thm:cvxs-caratheodory (Định lý Carathéodory)
Cho $S \subseteq \mathbb{R}^n$. Mọi điểm của $\operatorname{conv} S$ là một tổ hợp lồi của không quá $n + 1$ điểm của $S$.
:::

::: proof
Cho $x \in \operatorname{conv} S$. Theo @prop:cvxs-hull-combinations, $x = \sum_{i=1}^k \lambda_i x_i$ với $x_i \in S$, $\lambda_i \ge 0$ và $\sum_i \lambda_i = 1$. Chọn một tổ hợp như vậy với $k$ nhỏ nhất. Khi đó mọi $\lambda_i > 0$, vì một điểm có trọng số 0 có thể bỏ đi. Giả sử $k \ge n + 2$. $k - 1 \ge n + 1$ vectơ $x_2 - x_1, \dots, x_k - x_1$ của $\mathbb{R}^n$ phụ thuộc tuyến tính, nên có $\mu_2, \dots, \mu_k$, không đồng thời bằng 0, với $\sum_{i \ge 2} \mu_i (x_i - x_1) = 0$. Đặt $\mu_1 = -\sum_{i \ge 2} \mu_i$. Khi đó
$$ \sum_{i=1}^k \mu_i x_i = 0 \qquad \text{và} \qquad \sum_{i=1}^k \mu_i = 0 , $$
và các $\mu_i$ không đồng thời bằng 0. Vì các $\mu_i$ có tổng bằng 0, ít nhất một trong chúng dương. Đặt
$$ t = \min \Big\{ \frac{\lambda_i}{\mu_i} : \mu_i > 0 \Big\} > 0 , $$
đạt tại $i = j$. Khi đó $\lambda_i - t \mu_i \ge 0$ với mọi $i$: với $\mu_i \le 0$ vì $t > 0$, và với $\mu_i > 0$ theo cách chọn $t$. Ngoài ra $\lambda_j - t \mu_j = 0$, $\sum_i (\lambda_i - t \mu_i) = 1$ và $\sum_i (\lambda_i - t \mu_i) x_i = x - t \cdot 0 = x$. Vậy $x$ là một tổ hợp lồi của $k - 1$ điểm $x_i$ với $i \ne j$, trái với cách chọn $k$. Do đó $k \le n + 1$.
:::

::: lean thm:cvxs-caratheodory
:::

Đây là **định lý Carathéodory** [@caratheodory1907]. Cận $n + 1$ là chặt: trọng tâm của $n + 1$ điểm $0, e_1, \dots, e_n$ cần đến tất cả chúng, vì bao của $n$ điểm bất kỳ trong số đó nằm trong một siêu phẳng không chứa trọng tâm. Chứng minh cũng là một thuật toán. Mỗi bước giải một hệ tuyến tính để tìm $\mu$ và bỏ đi một điểm.

Định lý có ngay một ứng dụng đầu tiên. Bao của một tập đóng không nhất thiết đóng. Cho $S$ là hợp của điểm $(0, 0)$ và đường thẳng $y = 1$ trong $\mathbb{R}^2$. Khi đó $\operatorname{conv} S$ là dải $0 < y \le 1$ thêm điểm $(0, 0)$, tập này không đóng: các điểm $(1, \frac1k)$ thuộc nó, còn giới hạn $(1, 0)$ của chúng thì không. Với một tập compact điều này không thể xảy ra.

::: proposition prop:cvxs-hull-compact (Bao của một tập compact là compact)
Nếu $K \subseteq \mathbb{R}^n$ compact, thì $\operatorname{conv} K$ compact.
:::

::: proof
Theo @thm:heine-borel chỉ cần chứng minh $\operatorname{conv} K$ bị chặn và đóng. Nếu $\lVert x \rVert \le R$ với mọi $x \in K$, thì $\lVert \sum_i \lambda_i x_i \rVert \le \sum_i \lambda_i R = R$, nên bao bị chặn. Cho $z_k \in \operatorname{conv} K$ hội tụ đến $z$. Theo @thm:cvxs-caratheodory, $z_k = \sum_{i=1}^{n+1} \lambda_{k,i} x_{k,i}$ với $(\lambda_{k,1}, \dots, \lambda_{k,n+1}) \in \Delta_{n+1}$ và $x_{k,i} \in K$, trong đó ta thêm các điểm có trọng số 0 khi cần ít hơn $n + 1$ điểm. Dãy các điểm $(\lambda_{k,1}, \dots, \lambda_{k,n+1}, x_{k,1}, \dots, x_{k,n+1})$ bị chặn, nên theo @thm:bolzano-weierstrass-rn có một dãy con hội tụ. Giới hạn có các trọng số trong tập đóng $\Delta_{n+1}$ và các điểm trong tập đóng $K$. Dọc theo dãy con, $z_k$ dần đến tổ hợp lồi của các điểm giới hạn với các trọng số giới hạn, nên $z$ là tổ hợp đó và thuộc $\operatorname{conv} K$.
:::

::: lean prop:cvxs-hull-compact
:::

Nói riêng, bao của hữu hạn điểm là compact, nên nó đóng và bị chặn.

## Bao afin và phần trong tương đối

Một đoạn thẳng trong $\mathbb{R}^2$ không có điểm trong: mỗi hình tròn quanh một điểm của đoạn đều đi ra ngoài đoạn. Tuy vậy đoạn thẳng có các điểm ở giữa và các đầu mút, và điều tương tự đúng với một tam giác trong $\mathbb{R}^3$. Để nói về chúng, ta đo phần trong bên trong mặt phẳng nhỏ nhất chứa tập. Một tổng $\sum_i \lambda_i x_i$ với $\sum_i \lambda_i = 1$, không có điều kiện về dấu của các $\lambda_i$, là một tổ hợp afin.

::: definition def:cvxs-affine-hull (Bao afin)
**Bao afin** $\operatorname{aff} S$ của một tập $S \subseteq \mathbb{R}^n$ là tập mọi tổ hợp afin của hữu hạn điểm của $S$.
:::

::: lean def:cvxs-affine-hull
:::

Bao afin của hai điểm khác nhau là đường thẳng qua chúng, và bao afin của ba điểm không thẳng hàng là mặt phẳng qua chúng. Nếu $x_0 \in S$, thì $\operatorname{aff} S = x_0 + V$, trong đó $V$ là không gian con sinh bởi các vectơ $x - x_0$ với $x \in S$: thật vậy $\sum_i \lambda_i x_i = x_0 + \sum_i \lambda_i (x_i - x_0)$ khi $\sum_i \lambda_i = 1$. Vậy bao afin là một tịnh tiến của một không gian con, và nó đóng. Số chiều của một tập lồi $C$ là số chiều của không gian con $V$ này.

::: definition def:cvxs-relative-interior (Phần trong tương đối)
**Phần trong tương đối** của một tập lồi $C \subseteq \mathbb{R}^n$ là
$$ \operatorname{ri} C = \{ x \in C : B(x, r) \cap \operatorname{aff} C \subseteq C \text{ với một số } r > 0 \} . $$
:::

::: lean def:cvxs-relative-interior
:::

Với đoạn thẳng từ $(0, 0)$ đến $(1, 0)$ trong $\mathbb{R}^2$, phần trong là rỗng, bao afin là trục $x$, và phần trong tương đối là đoạn thẳng bỏ đi hai đầu mút. Khi $\operatorname{aff} C = \mathbb{R}^n$, phần trong tương đối là phần trong.

Mọi tập lồi khác rỗng $C$ đều có một điểm trong phần trong tương đối của nó. Cho $d$ là số chiều của nó, và chọn $d + 1$ điểm $x_0, \dots, x_d$ của $C$ sao cho các vectơ $x_i - x_0$ sinh ra $V$. Các điểm $x_0 + \sum_{i \ge 1} \lambda_i (x_i - x_0)$ với $\lambda_i > 0$ và $\sum_{i \ge 1} \lambda_i < 1$ tạo thành một tập con mở của $\operatorname{aff} C$ nằm trong $C$. Trọng tâm $(x_0 + \dots + x_d)/(d + 1)$, với mọi $\lambda_i = 1/(d + 1)$, nằm trong tập con này, nên nó là một điểm của $\operatorname{ri} C$. Nguyên lý đoạn thẳng @lem:cvxs-segment vẫn đúng khi thay phần trong bằng phần trong tương đối, với cùng chứng minh bên trong $\operatorname{aff} C$.

::: check chk:cvxs-hulls
1. Tìm bao lồi của bốn điểm $(0, 0)$, $(2, 0)$, $(0, 2)$ và $(1, 1)$, và viết $(\frac12, \frac12)$ thành một tổ hợp lồi của ba trong số chúng.
2. Bao afin và phần trong tương đối của tam giác có các đỉnh $e_1$, $e_2$ và $e_3$ trong $\mathbb{R}^3$ là gì?
:::
