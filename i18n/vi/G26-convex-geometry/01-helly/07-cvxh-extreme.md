---
title: "Điểm cực biên"
source: content/G26-convex-geometry/01-helly/07-cvxh-extreme.md
source_hash: "ebc28997"
translator: agent
reviewed_by: ""
---

Một điểm cực biên của một tập lồi $C$ là một điểm $x \in C$ không nằm bên trong đoạn thẳng nào của $C$: nếu $x = (1 - t)y + tz$ với $y, z \in C$ và $0 < t < 1$, thì $y = z = x$. Ta viết $\operatorname{ext} C$ cho tập các điểm cực biên. Các điểm cực biên của một tam giác là ba đỉnh của nó. Các điểm cực biên của hình tròn đơn vị đóng là các điểm của đường tròn đơn vị, và một nửa mặt phẳng đóng không có điểm cực biên nào. Một điểm cực biên $x$ của $\operatorname{conv} A$ nằm trong $A$. Thật vậy, viết $x$ thành một tổ hợp lồi của các điểm của $A$, và gọi $a_1$ là một điểm có trọng số $\lambda_1 > 0$. Nếu $\lambda_1 = 1$, thì $x = a_1$. Nếu không thì $x = \lambda_1 a_1 + (1 - \lambda_1)y$ với $y \in \operatorname{conv} A$, nên lại có $a_1 = x$.

Cho $K$ là tập lồi, và cho $H = \{\langle u, x \rangle = c\}$ tựa vào $K$ với $\langle u, x \rangle \ge c$ trên $K$. Khi đó $F = K \cap H$ có $\operatorname{ext} F \subseteq \operatorname{ext} K$. Cho $x \in \operatorname{ext} F$ và $x = (1 - t)y + tz$ với $y, z \in K$ và $0 < t < 1$. Khi đó $(1 - t)\langle u, y \rangle + t\langle u, z \rangle = c$, và mỗi số hạng ít nhất bằng phần tương ứng của nó trong $c$. Vậy $y, z \in F$, và $y = z = x$.

::: theorem thm:cvxh-minkowski (Định lý Minkowski về điểm cực biên) {lean="none: Mathlib có dạng Krein-Milman, với một bao đóng, dưới tên closure_convexHull_extremePoints"}
Cho $K \subseteq \mathbb{R}^n$ là tập compact và lồi. Khi đó $K = \operatorname{conv} \operatorname{ext} K$. Mỗi điểm của $K$ là một tổ hợp lồi của nhiều nhất $\dim K + 1$ điểm cực biên của $K$.
:::

Đây là **định lý Minkowski về điểm cực biên**.

::: proof
Vì $K$ là tập lồi và chứa $\operatorname{ext} K$, nó chứa $\operatorname{conv}\operatorname{ext} K$. Ta chứng minh $K \subseteq \operatorname{conv}\operatorname{ext} K$ bằng quy nạp theo $k = \dim K$. Với $k = -1$ tập là rỗng, và với $k = 0$ nó là một điểm cực biên. Cho $k \ge 1$ và $x \in K$.

Nếu $x \notin \operatorname{relint} K$, thì @thm:cvxh-support cho một siêu phẳng tựa $H$ tại $x$ với $K \not\subseteq H$. Tập $F = K \cap H$ là tập compact và lồi. Bao afin của nó nằm trong $\operatorname{aff} K \cap H$, tập này nhỏ hơn $\operatorname{aff} K$. Vậy $\dim F < k$ theo @prop:subspace-dimension. Theo giả thiết quy nạp, $x \in \operatorname{conv}\operatorname{ext} F \subseteq \operatorname{conv}\operatorname{ext} K$.

Nếu $x \in \operatorname{relint} K$, lấy $y \in K$ với $y \ne x$. Các số $t$ với $x + t(y - x) \in K$ lập thành một khoảng đóng và bị chặn $[t_-, t_+]$, vì $K$ là tập compact và lồi. Hai đầu mút của khoảng cho hai điểm $e_\pm \in K$, và $x$ nằm trên đoạn thẳng nối chúng. Không đầu mút nào nằm trong $\operatorname{relint} K$, vì đường thẳng còn đi tiếp trong $\operatorname{aff} K$ quá điểm đó. Theo trường hợp đầu $e_\pm \in \operatorname{conv}\operatorname{ext} K$, và do đó $x \in \operatorname{conv}\operatorname{ext} K$.

Cuối cùng, $\operatorname{ext} K \subseteq \operatorname{aff} K$, nên @thm:cvxh-caratheodory cho nhiều nhất $\dim K + 1$ điểm cực biên.
:::

::: corollary cor:cvxh-linear-max (Hàm tuyến tính đạt giá trị lớn nhất tại điểm cực biên) {lean="none: Mathlib không phát biểu nó ở dạng này"}
Cho $K \subseteq \mathbb{R}^n$ là tập khác rỗng, compact và lồi, và cho $f(x) = \langle u, x \rangle$. Khi đó $f$ đạt giá trị lớn nhất trên $K$ tại một điểm cực biên của $K$.
:::

::: proof
Theo @thm:extreme-value-rn, giá trị lớn nhất $M$ đạt được tại một $x \in K$ nào đó. Theo @thm:cvxh-minkowski, $x = \sum_i \lambda_i e_i$ với các điểm cực biên $e_i$ và $\lambda_i > 0$. Khi đó $M = \sum_i \lambda_i f(e_i)$ và $f(e_i) \le M$, nên $f(e_i) = M$ với mọi $i$.
:::

Chẳng hạn, $2x + y$ trên hình vuông $[0, 1]^2$ nhận các giá trị $0, 2, 1, 3$ tại bốn đỉnh, nên giá trị lớn nhất của nó là $3$, tại $(1, 1)$.

## Một tập có tập điểm cực biên không đóng

Tập $\operatorname{ext} K$ của một tập lồi compact không nhất thiết là tập đóng. Gọi $C$ là đường tròn $(x - 1)^2 + y^2 = 1$ trong mặt phẳng $z = 0$, gọi $S$ là đoạn thẳng từ $(0, 0, -1)$ đến $(0, 0, 1)$, và đặt $K = \operatorname{conv}(C \cup S)$. Tập $K$ là tập compact theo @cor:cvxh-hull-compact. Đường tròn đi qua gốc tọa độ, trung điểm của $S$. Ta khẳng định
$$\operatorname{ext} K = (C \setminus \{0\}) \cup \{(0, 0, 1), (0, 0, -1)\}.$$
Các điểm cực biên nằm trong $C \cup S$. Gốc tọa độ và các điểm bên trong của $S$ là trung điểm của các đoạn thẳng trong $S$. Bây giờ cho $q = (1 + \cos\theta, \sin\theta, 0)$ với $\theta \ne \pi$, và $f = x\cos\theta + y\sin\theta$. Tại điểm của $C$ có góc $\varphi$ ta được $f = \cos\theta + \cos(\theta - \varphi)$, nên giá trị lớn nhất $1 + \cos\theta > 0$ chỉ đạt được tại $q$, và $f = 0$ trên $S$. Một tổ hợp của các điểm của $C \cup S$ có $f = 1 + \cos\theta$ chỉ dùng $q$, nên $q$ là điểm duy nhất của $K$ tại đó $f$ lớn nhất. Nếu $q = (1 - t)a + tb$ với $a, b \in K$ và $0 < t < 1$, thì $f(a) = f(b) = f(q)$, nên $a = b = q$, và $q$ là điểm cực biên. Các hàm $z$ và $-z$ cho cùng kết luận với $(0, 0, 1)$ và $(0, 0, -1)$. Các điểm của $C$ dần tới gốc tọa độ, mà gốc tọa độ không phải là điểm cực biên.

::: check chk:cvxh-extreme

1. Chứng minh rằng một nửa mặt phẳng đóng không có điểm cực biên nào.
2. Tìm giá trị lớn nhất của $x - 3y$ trên tam giác có các đỉnh $(0, 0)$, $(2, 1)$ và $(1, -1)$.
3. Trong ví dụ cuối, viết gốc tọa độ thành trung điểm của hai điểm của $K$.
:::
