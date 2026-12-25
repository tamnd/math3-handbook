---
title: Công thức Taylor cấp hai
source: content/N2-multivariable-calculus/06-higher-derivatives/04-hder-taylor.md
source_hash: "a34fb05b"
translator: agent
reviewed_by: ""
---

Đạo hàm cho xấp xỉ afin tốt nhất $f(\mathbf{a}) + \nabla f(\mathbf{a}) \cdot \mathbf{h}$ của $f(\mathbf{a} + \mathbf{h})$. Bước tiếp theo thêm một số hạng bậc hai. Phương pháp là phương pháp của @sec:chain-mvt: thu hẹp $f$ lên đoạn thẳng từ $\mathbf{a}$ đến $\mathbf{a} + \mathbf{h}$, và dùng định lý Taylor của N1 cho hàm một biến nhận được. @fig:hder-taylor-segment minh họa ý tưởng này cho một hàm.

::: figure fig:hder-taylor-segment {fig=n2-taylor-segment width=0.95}
Công thức Taylor dọc theo một đoạn thẳng, cho $f(x, y) = e^x \cos y$, $\mathbf{a} = (0, 0)$ và $\mathbf{h} = (1, 0.8)$. (a) Các đường mức của $f$ và đoạn thẳng từ $\mathbf{a}$ đến $\mathbf{a} + \mathbf{h}$. (b) Hàm $\varphi(t) = f(\mathbf{a} + t\mathbf{h})$ trên $[0, 1]$ và đa thức Taylor của nó $\varphi(0) + \varphi'(0) t + \tfrac12 \varphi''(0) t^2 = 1 + t + 0.18 \, t^2$.
:::

Cho $f$ thuộc lớp $C^2$ trên một tập mở $U$, và cho đoạn thẳng $[\mathbf{a}, \mathbf{a} + \mathbf{h}]$ nằm trong $U$. Vì $U$ mở, hàm
$$ \varphi(t) = f(\mathbf{a} + t\mathbf{h}) $$
xác định trên một khoảng mở chứa $[0, 1]$. Theo quy tắc dây chuyền dọc theo một đường cong (@eq:chain-along-curve), với vận tốc $\mathbf{h}$,
$$ \varphi'(t) = \nabla f(\mathbf{a} + t\mathbf{h}) \cdot \mathbf{h} = \sum_{i=1}^{n} h_i \, \partial_i f(\mathbf{a} + t\mathbf{h}) . $$
Mỗi số hạng lại là một hàm thuộc lớp $C^1$ dọc theo đoạn thẳng, và cùng quy tắc đó cho
$$ \varphi''(t) = \sum_{i=1}^{n} h_i \sum_{j=1}^{n} h_j \, \partial_j \partial_i f(\mathbf{a} + t\mathbf{h}) = \mathbf{h}^{\mathsf T} H_f(\mathbf{a} + t\mathbf{h}) \, \mathbf{h} . $$ {#eq:hder-second-along-segment}
Vậy đạo hàm cấp hai dọc theo một đường thẳng là dạng toàn phương của ma trận Hesse, tính tại hướng của đường thẳng. @fig:hder-taylor-segment vẽ $\varphi$ cho một hàm và một đoạn thẳng.

::: theorem thm:taylor-second-order-rn (Công thức Taylor cấp hai) {lean="none: Mathlib có công thức Taylor với phần dư dạng tích phân, nhưng không có dạng với một điểm c trên đoạn thẳng cho hàm nhiều biến"}
Cho $U \subseteq \mathbb{R}^n$ mở, $f \colon U \to \mathbb{R}$ thuộc lớp $C^2$, và $\mathbf{a}, \mathbf{a} + \mathbf{h} \in U$ với $[\mathbf{a}, \mathbf{a} + \mathbf{h}] \subseteq U$.

1. Tồn tại một điểm $\mathbf{c}$ trên đoạn thẳng $[\mathbf{a}, \mathbf{a} + \mathbf{h}]$ sao cho
$$ f(\mathbf{a} + \mathbf{h}) = f(\mathbf{a}) + \nabla f(\mathbf{a}) \cdot \mathbf{h} + \tfrac12 \, \mathbf{h}^{\mathsf T} H_f(\mathbf{c}) \, \mathbf{h} . $$ {#eq:hder-taylor-lagrange}
2. Khi $\mathbf{h} \to \mathbf{0}$,
$$ f(\mathbf{a} + \mathbf{h}) = f(\mathbf{a}) + \nabla f(\mathbf{a}) \cdot \mathbf{h} + \tfrac12 \, \mathbf{h}^{\mathsf T} H_f(\mathbf{a}) \, \mathbf{h} + o(\lVert \mathbf{h} \rVert^2) . $$ {#eq:hder-taylor-peano}
:::

::: proof
1. Hàm $\varphi$ khả vi hai lần trên một khoảng mở chứa $[0, 1]$. Theo định lý Taylor với phần dư Lagrange (@thm:taylor-lagrange) với $n = 1$, tồn tại $\tau \in (0, 1)$ sao cho
$$ \varphi(1) = \varphi(0) + \varphi'(0) + \tfrac12 \varphi''(\tau) . $$
Ở đây $\varphi(1) = f(\mathbf{a} + \mathbf{h})$, $\varphi(0) = f(\mathbf{a})$ và $\varphi'(0) = \nabla f(\mathbf{a}) \cdot \mathbf{h}$, và @eq:hder-second-along-segment cho $\varphi''(\tau) = \mathbf{h}^{\mathsf T} H_f(\mathbf{c}) \mathbf{h}$ với $\mathbf{c} = \mathbf{a} + \tau\mathbf{h}$.
2. Chọn $r > 0$ sao cho quả cầu $B(\mathbf{a}, r) \subseteq U$. Với $\lVert \mathbf{h} \rVert < r$ đoạn thẳng nằm trong quả cầu, là một tập lồi, nên phần 1 áp dụng được. Hiệu giữa hai vế của @eq:hder-taylor-peano, không kể số hạng $o(\lVert \mathbf{h} \rVert^2)$, là
$$ R(\mathbf{h}) = \tfrac12 \, \mathbf{h}^{\mathsf T} \big( H_f(\mathbf{c}) - H_f(\mathbf{a}) \big) \mathbf{h} , $$
với $\mathbf{c}$ trên đoạn thẳng. Theo bất đẳng thức Cauchy-Schwarz và chuẩn toán tử (@eq:rn-operator-inequality),
$$ |R(\mathbf{h})| \le \tfrac12 \, \lVert H_f(\mathbf{c}) - H_f(\mathbf{a}) \rVert \, \lVert \mathbf{h} \rVert^2 . $$
Chuẩn toán tử không vượt quá chuẩn Frobenius (@eq:rn-frobenius-bound), là căn bậc hai của tổng bình phương các phần tử. Mỗi phần tử của $H_f$ liên tục tại $\mathbf{a}$, và $\lVert \mathbf{c} - \mathbf{a} \rVert \le \lVert \mathbf{h} \rVert$. Vậy $\lVert H_f(\mathbf{c}) - H_f(\mathbf{a}) \rVert \to 0$ khi $\mathbf{h} \to \mathbf{0}$, và $|R(\mathbf{h})| / \lVert \mathbf{h} \rVert^2 \to 0$.
:::

Đa thức bậc 2 theo $\mathbf{h}$,
$$ T_2(\mathbf{h}) = f(\mathbf{a}) + \nabla f(\mathbf{a}) \cdot \mathbf{h} + \tfrac12 \, \mathbf{h}^{\mathsf T} H_f(\mathbf{a}) \, \mathbf{h} , $$
là đa thức Taylor cấp hai của $f$ tại $\mathbf{a}$. Với hai biến, với $\mathbf{h} = (h, k)$ và tính đối xứng $f_{xy} = f_{yx}$,
$$ T_2(h, k) = f + f_x h + f_y k + \tfrac12 \big( f_{xx} h^2 + 2 f_{xy} hk + f_{yy} k^2 \big) , $$ {#eq:hder-taylor-two-variables}
trong đó mọi đạo hàm đều tính tại $\mathbf{a}$.

::: example ex:hder-taylor-exp-cos (Một xấp xỉ bậc hai)
Cho $f(x, y) = e^x \cos y$ và $\mathbf{a} = (0, 0)$. Khi đó $f = f_x = f_{xx} = 1$, $f_y = f_{xy} = 0$ và $f_{yy} = -1$ tại gốc tọa độ, nên
$$ e^x \cos y \approx T_2(x, y) = 1 + x + \tfrac12 (x^2 - y^2) . $$
Tại $(0.1, 0.2)$ hàm có giá trị $1.083141$ và đa thức cho $1.085$. Sai số $0.0019$ là nhỏ so với $\lVert \mathbf{h} \rVert^2 = 0.05$, đúng như phần 2 của định lý khẳng định. Xấp xỉ afin $1 + x = 1.1$ có sai số $0.017$. @fig:hder-quadratic-approx vẽ đồ thị của $f$ và đồ thị của $T_2$ gần gốc tọa độ.
:::

::: figure fig:hder-quadratic-approx {fig=n2-quadratic-approx width=0.7}
Đồ thị của $f(x, y) = e^x \cos y$ (nét liền) và đồ thị của đa thức Taylor cấp hai của nó tại gốc tọa độ, $1 + x + \tfrac12 (x^2 - y^2)$ (nét đứt), trên hình vuông $|x|, |y| \le 1$. Hai mặt tiếp xúc với nhau đến cấp hai tại gốc tọa độ và tách xa nhau ở các góc.
:::

Số hạng bậc hai quyết định hình dạng của đồ thị gần một điểm tại đó $\nabla f(\mathbf{a}) = \mathbf{0}$. Tại đó $f(\mathbf{a} + \mathbf{h}) - f(\mathbf{a})$ bằng $\tfrac12 \mathbf{h}^{\mathsf T} H_f(\mathbf{a}) \mathbf{h}$ sai khác một lượng có cấp nhỏ hơn. Nếu dạng toàn phương dương với mọi $\mathbf{h} \ne \mathbf{0}$, đồ thị trông giống một cái bát; nếu nó âm, giống một cái chỏm; nếu nó nhận cả hai dấu, giống một yên ngựa. @fig:hder-hessian-shapes vẽ ba hình dạng này. Chương 7 biến hình ảnh này thành tiêu chuẩn đạo hàm cấp hai.

::: check chk:hder-taylor
1. Tìm đa thức Taylor cấp hai của $f(x, y) = \sin(x + 2y)$ tại gốc tọa độ.
2. Với $f(x, y) = x^2 y$, viết $\varphi(t) = f(\mathbf{a} + t\mathbf{h})$ với $\mathbf{a} = (1, 1)$ và $\mathbf{h} = (1, 2)$, và kiểm tra @eq:hder-second-along-segment tại $t = 0$.
:::
