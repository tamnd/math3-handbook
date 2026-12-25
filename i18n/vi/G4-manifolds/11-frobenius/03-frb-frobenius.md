---
title: Định lý Frobenius
source: content/G4-manifolds/11-frobenius/03-frb-frobenius.md
source_hash: "2fde2346"
translator: agent
reviewed_by: ""
---

Trường mặt phẳng $du = yu \, dx + xu \, dy$ trên $\mathbb{R}^3$ trông có vẻ cong, nhưng thực chất nó phẳng. Đặt $w = u e^{-xy}$. Khi đó
$$ dw = e^{-xy} \big( du - yu \, dx - xu \, dy \big) , $$
nên các mặt phẳng là $\ker dw$, và trong bản đồ $(x, y, w)$ chúng là các mặt phẳng nằm ngang. Các mặt tích phân của chúng là $u = c \, e^{xy}$. @fig:frb-flat-chart cho thấy các mặt này trước và sau khi đổi bản đồ. Mục này chứng minh rằng mỗi phân bố đối hợp đều có những bản đồ như vậy.

::: figure fig:frb-flat-chart {fig=g4-frb-flat-chart width=1.0}
Một bản đồ phẳng. (a) Các mặt tích phân $u = c \, e^{xy}$ của các mặt phẳng $du = yu \, dx + xu \, dy$ trên hình vuông $\lvert x \rvert, \lvert y \rvert \le 1$, với năm giá trị của $c$. (b) Cũng các mặt đó trong bản đồ $(x, y, w)$ với $w = u e^{-xy}$, nơi chúng trở thành các mặt phẳng song song $w = c$.
:::

::: definition def:frb-flat-chart (Bản đồ phẳng)
Cho $\mathcal{D}$ là một phân bố hạng $k$ trên $M$. Một bản đồ $(U, (x^i))$ là phẳng đối với $\mathcal{D}$ khi $\mathcal{D}_q$ được sinh bởi $\partial/\partial x^1, \dots, \partial/\partial x^k$ tại $q$, với mỗi $q \in U$.
:::

::: lean def:frb-flat-chart
:::

Trong một bản đồ phẳng, các lát $x^{k+1} = c^{k+1}, \dots, x^n = c^n$ là các đa tạp tích phân. Vậy một phân bố có một bản đồ phẳng tại mỗi điểm là khả tích. Trên $\mathbb{R}^3 \setminus \{0\}$, các góc cầu và bán kính, theo thứ tự này, cho các bản đồ phẳng đối với các mặt phẳng $p^\perp$ ở xa trục $z$, và sau một phép quay thì cả ở gần trục đó.

::: theorem thm:frb-frobenius (Định lý Frobenius) {lean="none: Mathlib không có định lý Frobenius"}
Với một phân bố $\mathcal{D}$ hạng $k$ trên $M$, các điều sau là tương đương.

1. $\mathcal{D}$ là đối hợp.
2. $\mathcal{D}$ là khả tích.
3. Mỗi điểm của $M$ có một bản đồ phẳng đối với $\mathcal{D}$.
:::

Khẳng định này là **định lý Frobenius**. Một bản đồ phẳng cho các đa tạp tích phân, nên 3 suy ra 2, và 2 suy ra 1 theo @thm:frb-integrable-involutive. Phần việc chính là đi từ các móc đến các bản đồ. Chứng minh đi bằng quy nạp theo $k$, và trường hợp $k = 1$ là định lý hộp dòng. Trong bước quy nạp, ta nắn thẳng một trường của $\mathcal{D}$, chỉ ra rằng $\mathcal{D}$ không đổi dọc theo dòng của nó, và chuyển sang một phân bố hạng $k - 1$ trên một lát.

::: proof
Ta chứng minh 1 suy ra 3 bằng quy nạp theo $k$. Câu hỏi mang tính địa phương, nên cho $M$ là một tập mở của $\mathbb{R}^n$ và $p = 0$. Với $k = 1$, một khung địa phương $X$ của $\mathcal{D}$ có $X_0 \ne 0$, và @thm:vff-flow-box cho một bản đồ trong đó $X = \partial/\partial x^1$. Bản đồ đó là phẳng.

Cho $k \ge 2$, và giả sử kết quả đúng với hạng $k - 1$. Lấy một khung địa phương $X_1, \dots, X_k$ của $\mathcal{D}$ gần $0$. Theo @thm:vff-flow-box, có một bản đồ $(y^i)$ tại $0$, với $y(0) = 0$, trong đó $X_1 = \partial/\partial y^1$. Thay $X_j$ bởi $X_j - (X_j y^1) X_1$ với $j \ge 2$. Các trường mới vẫn lập thành một khung địa phương, và giờ $X_j y^1 = 0$: thành phần của $X_j$ theo $\partial/\partial y^1$ bằng $0$ với $j \ge 2$. Thu nhỏ bản đồ thành một hình lập phương $U = (-\varepsilon, \varepsilon)^n$ trong tọa độ $y$.

Bước 1: $\mathcal{D}$ không đổi dọc theo $y^1$. Trong bản đồ, $X_1$ là hằng, nên $[X_1, X_j] = \partial X_j / \partial y^1$, đạo hàm của từng thành phần. Thành phần của nó theo $\partial/\partial y^1$ là $\partial(X_j y^1)/\partial y^1 = 0$. Theo tính đối hợp, $[X_1, X_j] = \sum_l c_j^l X_l$ với các $c_j^l$ trơn, và áp dụng hai vế vào $y^1$ ta được $c_j^1 = 0$. Vậy với $j \ge 2$
$$ \frac{\partial X_j}{\partial y^1} = \sum_{l \ge 2} c_j^l X_l . $$ {#eq:frb-frame-ode}
Cố định $u = (y^2, \dots, y^n)$, và cho $W(t)$ là ma trận $n \times (k-1)$ với các cột $X_2, \dots, X_k$ tại $(t, u)$. Khi đó @eq:frb-frame-ode nói rằng $W' = W C$, với $C(t)$ là ma trận $(c_j^l)$. Cho $\Phi$ là nghiệm của $\Phi' = \Phi C$ với $\Phi(0) = I$. Khi đó $\Phi(t)$ khả nghịch: $(\det\Phi)' = \operatorname{tr} C \det\Phi$ và $\det\Phi(0) = 1$, nên $\det\Phi(t)$ là hàm mũ của tích phân của $\operatorname{tr} C$, và nó khác $0$. Hơn nữa $W(0)\Phi(t)$ là nghiệm của cùng phương trình tuyến tính như $W$, với cùng giá trị tại $t = 0$. Vậy $W(t) = W(0)\Phi(t)$, và các cột của $W(t)$ sinh ra cùng không gian như các cột của $W(0)$.

Bước 2: một phân bố trên một lát. Đặt $V = (-\varepsilon, \varepsilon)^{n-1}$, với các tọa độ $u$. Theo Bước 1, không gian $\mathcal{E}_u$ sinh bởi $X_2, \dots, X_k$ tại $(t, u)$ không phụ thuộc vào $t$. Nó nằm trong không gian sinh bởi $\partial/\partial y^2, \dots, \partial/\partial y^n$, nên nó là một phân bố hạng $k - 1$ trên $V$, với khung địa phương $X_2(0, u), \dots, X_k(0, u)$. Nó đối hợp. Các trường $Y$, $Z$ nằm trong $\mathcal{E}$ trên $V$ mở rộng lên $U$ mà không phụ thuộc vào $y^1$, và khi đó chúng nằm trong $\mathcal{D}$. Móc của chúng trong $U$ là mở rộng của móc của chúng trong $V$. Móc này nằm trong $\mathcal{D}$ và không có thành phần theo $\partial/\partial y^1$, nên nó nằm trong không gian sinh bởi $X_2, \dots, X_k$, tức là $\mathcal{E}$.

Bước 3: bản đồ. Theo giả thiết quy nạp với hạng $k - 1$, có một bản đồ $(z^2, \dots, z^n)$ của $V$ tại $0$ phẳng đối với $\mathcal{E}$. Đặt $x = (y^1, z^2(u), \dots, z^n(u))$. Ma trận Jacobi của nó theo $y$ là chéo khối với các khối $1$ và $\partial z / \partial u$, nên $x$ là một bản đồ tại $0$. Nghịch đảo của nó là $(x^1, x') \mapsto (x^1, z^{-1}(x'))$. Vậy $\partial/\partial x^1 = \partial/\partial y^1 = X_1$, và với $j \ge 2$, trường $\partial/\partial x^j$ là mở rộng của $\partial/\partial z^j$ không phụ thuộc vào $y^1$. Do đó $\partial/\partial x^1, \dots, \partial/\partial x^k$ sinh ra cùng không gian với $X_1$ và $\mathcal{E}$, tức là $\mathcal{D}$. Bản đồ $x$ là phẳng.
:::

## Các trường giao hoán là các trường tọa độ

Các trường tọa độ giao hoán và độc lập. Mục 5.7 đã hứa điều ngược lại.

::: theorem thm:frb-commuting-frame (Các khung giao hoán) {lean="none: chứng minh cần định lý về các dòng giao hoán, mà thư viện này chưa phát biểu"}
Cho $X_1, \dots, X_k$ là các trường trơn gần $p \in M$ với $[X_i, X_j] = 0$ với mọi $i, j$, độc lập tại $p$. Khi đó có một bản đồ $(x^i)$ tại $p$ với $X_i = \partial/\partial x^i$ với $i \le k$.
:::

::: proof
Gần $p$ các trường vẫn độc lập, nên chúng sinh ra một phân bố $\mathcal{D}$ hạng $k$. Nó đối hợp, vì mọi móc đều bằng $0$. Theo @thm:frb-frobenius, có một bản đồ phẳng $(y^i)$ tại $p$ với $y(p) = 0$. Trong bản đồ đó, mỗi $X_i$ không có thành phần theo $\partial/\partial y^a$ với $a > k$, nên dòng của nó giữ $y^{k+1}, \dots, y^n$ không đổi.

Cho $\theta^i$ là dòng của $X_i$. Với $t \in \mathbb{R}^k$ và $u \in \mathbb{R}^{n-k}$ nhỏ, đặt
$$ \psi(t, u) = \theta^1_{t_1} \circ \theta^2_{t_2} \circ \dots \circ \theta^k_{t_k} \big( y^{-1}(0, u) \big) . $$
Theo @thm:vff-commuting-flows, ở dạng địa phương của @exr:vff-commuting-local, các dòng giao hoán gần $p$. Vậy ta có thể đưa $\theta^i_{t_i}$ lên đầu, và khi đó $\partial\psi/\partial t_i = X_i \circ \psi$. Tại gốc, $\partial\psi/\partial t_i = (X_i)_p$, và $\partial\psi/\partial u^a = \partial/\partial y^{k+a}|_p$. $k$ vectơ đầu tiên sinh ra $\mathcal{D}_p$, không gian sinh bởi $\partial/\partial y^1, \dots, \partial/\partial y^k$ tại $p$. Vậy cả $n$ vectơ lập thành một cơ sở, và $\psi$ là một vi phôi gần $0$ theo định lý hàm ngược. Nghịch đảo $x = \psi^{-1}$ của nó là một bản đồ với $x^i = t_i$ với $i \le k$, và $\partial/\partial x^i = d\psi(\partial/\partial t_i) = X_i$.
:::

Ánh xạ $\psi$ không cần đến bản đồ phẳng: bất kỳ lát nào đi qua $p$ cắt hoành $\mathcal{D}_p$ cũng được. Tuy vậy, bản đồ phẳng cho thấy nhiều hơn: $\psi$ mang mỗi mặt phẳng $u = \text{const}$ vào một lát của bản đồ phẳng. Với $k = 1$, chứng minh này chính là chứng minh của định lý hộp dòng.

Định lý cũng có một phiên bản bằng các dạng. Gần một điểm, viết một phân bố hạng $k$ dưới dạng hạt nhân chung của các $1$-dạng độc lập $\theta^{k+1}, \dots, \theta^n$. Khi đó $\mathcal{D}$ là đối hợp khi và chỉ khi
$$ d\theta^a = \sum_{b > k} \beta^a_b \wedge \theta^b \qquad \text{với } a > k , $$ {#eq:frb-differential-ideal}
với các $1$-dạng $\beta^a_b$ nào đó. Nói cách khác, iđêan các dạng sinh bởi các $\theta^a$ đóng đối với $d$. Ta phát biểu điều này mà không chứng minh. Với một dạng, đây là @prop:frb-form-criterion, và @exr:frb-two-forms xét trường hợp hai dạng. Cartan đã xây dựng lý thuyết hệ vi phân ngoài của ông trên phiên bản này [@cartan1945].

::: check chk:frb-frobenius
1. Tìm một bản đồ phẳng cho $\ker(dz - 2x \, dx)$ trên $\mathbb{R}^3$.
2. Trên $\{x > 0\} \subseteq \mathbb{R}^3$, cho $X = \partial/\partial x$ và $Y = x \, \partial/\partial y$. Chứng minh rằng chúng sinh ra một phân bố đối hợp, nhưng chúng không phải là hai trường tọa độ đầu tiên của bất kỳ bản đồ nào. Tìm một khung giao hoán của cùng phân bố đó.
3. Trên $\mathbb{R}^2 \setminus \{0\}$, chứng minh rằng $X_1 = x \, \partial/\partial x + y \, \partial/\partial y$ và $X_2 = -y \, \partial/\partial x + x \, \partial/\partial y$ giao hoán, và tìm một bản đồ gần $(1, 0)$ với $X_i = \partial/\partial x^i$.
:::
