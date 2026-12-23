---
title: Gradient và mặt phẳng tiếp xúc
source: content/N2-multivariable-calculus/04-total-derivative/06-tot-gradient.md
source_hash: "6b09fb89"
translator: agent
reviewed_by: ""
---

Với một hàm $f \colon U \to \mathbb{R}$ có giá trị trong $\mathbb{R}$, ma trận Jacobi là một hàng gồm $n$ số. Thường thì tốt hơn nếu ta đọc hàng này như một vectơ của $\mathbb{R}^n$, vì khi đó đạo hàm trở thành một tích vô hướng, và hình học của tích vô hướng trong A1 áp dụng được.

## Gradient

::: definition def:gradient (Gradient)
Cho $f \colon U \to \mathbb{R}$ có mọi đạo hàm riêng tại $\mathbf{a} \in U$. **Gradient** của $f$ tại $\mathbf{a}$ là vectơ
$$ \nabla f(\mathbf{a}) = \big( \partial_1 f(\mathbf{a}), \dots, \partial_n f(\mathbf{a}) \big) \in \mathbb{R}^n . $$ {#eq:tot-gradient}
:::

::: lean def:gradient
:::

Ký hiệu $\nabla$ được đọc là "nabla" hoặc "del". Khi $f$ khả vi tại $\mathbf{a}$, @thm:jacobian-represents-derivative cho $Df(\mathbf{a})\mathbf{h} = \nabla f(\mathbf{a}) \cdot \mathbf{h}$, và @eq:tot-remainder trở thành
$$ f(\mathbf{a} + \mathbf{h}) = f(\mathbf{a}) + \nabla f(\mathbf{a}) \cdot \mathbf{h} + \lVert \mathbf{h} \rVert \, \varepsilon(\mathbf{h}) , \qquad \varepsilon(\mathbf{h}) \to 0 . $$

::: proposition prop:directional-from-gradient (Đạo hàm theo hướng từ gradient)
Cho $f \colon U \to \mathbb{R}$ khả vi tại $\mathbf{a}$. Khi đó với mọi $\mathbf{u} \in \mathbb{R}^n$
$$ D_{\mathbf{u}} f(\mathbf{a}) = \nabla f(\mathbf{a}) \cdot \mathbf{u} = \sum_{i=1}^n \partial_i f(\mathbf{a}) \, u_i . $$ {#eq:tot-directional-gradient}
:::

::: proof
Theo @prop:tot-directional-linear và @thm:jacobian-represents-derivative, $D_{\mathbf{u}} f(\mathbf{a}) = Df(\mathbf{a})\mathbf{u} = J_f(\mathbf{a})\mathbf{u}$. Tích của hàng $J_f(\mathbf{a})$ với cột $\mathbf{u}$ là tổng ở vế phải.
:::

::: lean prop:directional-from-gradient
:::

Với $f(x, y) = xy^2$ của @ex:tot-directional-example, gradient là $(y^2, 2xy)$, bằng $(4, 4)$ tại $(1, 2)$. Hàm này là một đa thức, nên nó khả vi theo @thm:c1-implies-differentiable. Khi đó @eq:tot-directional-gradient cho $D_{\mathbf{u}} f(1, 2) = 4 \cdot \tfrac{3}{5} + 4 \cdot \tfrac{4}{5} = \tfrac{28}{5}$, chính là con số ta đã tìm từ định nghĩa. Mệnh đề cần tính khả vi của $f$. Với hàm $g$ của @ex:tot-all-directions gradient tại gốc tọa độ là $(0, 0)$, trong khi $D_{(1, 1)} g(0, 0) = 1$.

## Hướng tăng nhanh nhất

::: theorem thm:gradient-steepest (Gradient chỉ lên dốc)
Cho $f \colon U \to \mathbb{R}$ khả vi tại $\mathbf{a}$ với $\nabla f(\mathbf{a}) \ne \mathbf{0}$, và đặt $\mathbf{w} = \nabla f(\mathbf{a}) / \lVert \nabla f(\mathbf{a}) \rVert$. Với mọi vectơ đơn vị $\mathbf{u}$,
$$ -\lVert \nabla f(\mathbf{a}) \rVert \le D_{\mathbf{u}} f(\mathbf{a}) \le \lVert \nabla f(\mathbf{a}) \rVert . $$
Cận trên đạt dấu bằng chỉ với $\mathbf{u} = \mathbf{w}$, và cận dưới chỉ với $\mathbf{u} = -\mathbf{w}$. Ngoài ra $D_{\mathbf{u}} f(\mathbf{a}) = 0$ khi và chỉ khi $\mathbf{u}$ trực giao với $\nabla f(\mathbf{a})$.
:::

::: proof
Theo @prop:directional-from-gradient, $D_{\mathbf{u}} f(\mathbf{a}) = \nabla f(\mathbf{a}) \cdot \mathbf{u} = \lVert \nabla f(\mathbf{a}) \rVert \, (\mathbf{w} \cdot \mathbf{u})$. Với các vectơ đơn vị $\mathbf{u}$ và $\mathbf{w}$,
$$ \lVert \mathbf{u} - \mathbf{w} \rVert^2 = 2 - 2\,\mathbf{u} \cdot \mathbf{w} , \qquad \lVert \mathbf{u} + \mathbf{w} \rVert^2 = 2 + 2\,\mathbf{u} \cdot \mathbf{w} . $$
Cả hai vế trái đều không âm, nên $-1 \le \mathbf{u} \cdot \mathbf{w} \le 1$. Dấu bằng ở bên phải chỉ xảy ra khi $\mathbf{u} - \mathbf{w} = \mathbf{0}$, và ở bên trái chỉ khi $\mathbf{u} + \mathbf{w} = \mathbf{0}$. Khẳng định cuối cùng đúng vì $\lVert \nabla f(\mathbf{a}) \rVert \ne 0$.
:::

::: lean thm:gradient-steepest
:::

Vậy gradient chỉ theo hướng mà $f$ tăng nhanh nhất, và độ dài của nó là tốc độ nhanh nhất này. Hàm giảm nhanh nhất theo hướng ngược lại, và nó không thay đổi ở bậc nhất theo hướng vuông góc với gradient. Một người đi bộ trên đồi muốn leo nhanh thì đi theo gradient. Một người muốn giữ nguyên độ cao thì đi vuông góc với nó. @fig:tot-steepest-ascent cho thấy các tốc độ $D_{\mathbf{u}} f(\mathbf{a})$ theo nhiều hướng.

::: figure fig:tot-steepest-ascent {fig=n2-steepest-ascent width=0.6}
Hàm $f(x, y) = x^2 + 2y^2$ tại $\mathbf{a} = (1, 0.5)$, với $\nabla f(\mathbf{a}) = (2, 2)$, và đường mức của nó qua $\mathbf{a}$. Từ $\mathbf{a}$ một mũi tên có độ dài $D_{\mathbf{u}} f(\mathbf{a})$ đi theo hướng $\mathbf{u}$, với 15 vectơ đơn vị $\mathbf{u}$ có $D_{\mathbf{u}} f(\mathbf{a}) > 0$. Mũi tên dài nhất là gradient. Các đầu mũi tên nằm trên đường tròn nét đứt có đường kính từ $\mathbf{a}$ tới $\mathbf{a} + \nabla f(\mathbf{a})$, vì $\nabla f(\mathbf{a}) \cdot \mathbf{u}$ là độ dài hình chiếu của gradient lên $\mathbf{u}$.
:::

## Gradient và tập mức

Một tập mức $\{f = c\}$ của một hàm hai biến là một đường cong, như trên một bản đồ độ cao. Cho $\boldsymbol{\gamma}$ là một đường cong trong tập mức với $\boldsymbol{\gamma}(0) = \mathbf{a}$. Khi đó $f(\boldsymbol{\gamma}(t)) = c$ với mọi $t$, nên tốc độ thay đổi của $f$ dọc theo $\boldsymbol{\gamma}$ bằng 0. Quy tắc dây chuyền của Chương 5 biến điều này thành
$$ \nabla f(\mathbf{a}) \cdot \boldsymbol{\gamma}'(0) = 0 , $$
và @exr:tot-gradient-level chứng minh nó ngay bây giờ. Vậy gradient trực giao với tập mức: nó trực giao với vectơ tiếp tuyến của mọi đường cong trong tập mức. @fig:tot-gradient-field cho thấy điều này với cả một họ đường mức.

::: figure fig:tot-gradient-field {fig=n2-gradient-field width=0.75}
Các đường mức $x^2 + 2y^2 = c$ với $c = 0.25, 0.5, 1, 1.5, 2$, và gradient $\nabla f = (2x, 4y)$ được vẽ tại các điểm của một lưới, thu nhỏ theo hệ số 0.12. Mỗi mũi tên cắt các đường mức theo một góc vuông và chỉ về phía các giá trị lớn hơn. Các mũi tên dài ở những nơi các đường mức nằm gần nhau.
:::

## Mặt phẳng tiếp xúc

Trong N1 tiếp tuyến của đồ thị của $f$ tại $a$ là đồ thị của xấp xỉ tuyến tính $x \mapsto f(a) + f'(a)(x - a)$. Với một hàm hai biến đồ thị là một mặt trong $\mathbb{R}^3$, và xấp xỉ tuyến tính của nó có đồ thị là một mặt phẳng.

::: definition def:tangent-plane (Mặt phẳng tiếp xúc)
Cho $f \colon U \to \mathbb{R}$, với $U \subseteq \mathbb{R}^2$, khả vi tại $(a, b)$. **Mặt phẳng tiếp xúc** của đồ thị $z = f(x, y)$ tại điểm $(a, b, f(a, b))$ là mặt phẳng
$$ z = f(a, b) + f_x(a, b)(x - a) + f_y(a, b)(y - b) . $$ {#eq:tot-tangent-plane}
:::

::: lean def:tangent-plane
:::

Mặt phẳng chứa điểm $(a, b, f(a, b))$ của đồ thị và có vectơ pháp tuyến $(f_x(a, b), \, f_y(a, b), \, -1)$. Nó chứa các tiếp tuyến của hai đường cong giao tuyến trong @fig:tot-partial-slices, vì hệ số góc của nó theo các hướng $x$ và $y$ là $f_x$ và $f_y$. Tổng quát hơn, hệ số góc của nó theo mỗi hướng $\mathbf{u}$ là $D_{\mathbf{u}} f(a, b)$, theo @prop:directional-from-gradient. Theo @def:total-derivative, khoảng cách theo phương thẳng đứng từ đồ thị tới mặt phẳng nhỏ so với khoảng cách $\lVert (x - a, y - b) \rVert$. Theo @thm:total-derivative-unique, không mặt phẳng nào khác qua điểm đó có tính chất này. @fig:tot-tangent-plane cho thấy một mặt phẳng tiếp xúc.

Với $f \colon U \to \mathbb{R}$ với $U \subseteq \mathbb{R}^n$, đồ thị của $\mathbf{x} \mapsto f(\mathbf{a}) + \nabla f(\mathbf{a}) \cdot (\mathbf{x} - \mathbf{a})$ là một siêu phẳng trong $\mathbb{R}^{n+1}$ theo nghĩa của @def:hyperplane. Nó là siêu phẳng tiếp xúc của đồ thị của $f$.

::: example ex:tot-tangent-plane-sphere (Mặt phẳng tiếp xúc của một mặt cầu)
Cho $f(x, y) = \sqrt{9 - x^2 - y^2}$ trên hình tròn mở $x^2 + y^2 < 9$. Đồ thị của nó là nửa trên của mặt cầu bán kính 3 tâm tại gốc tọa độ. Tại $(1, 2)$ ta được $f = 2$, $f_x = -x/f = -1/2$ và $f_y = -y/f = -1$. Mặt phẳng tiếp xúc là
$$ z = 2 - \tfrac{1}{2}(x - 1) - (y - 2) , \qquad \text{hay} \qquad x + 2y + 2z = 9 . $$
Vectơ pháp tuyến $(1, 2, 2)$ của nó chỉ dọc theo bán kính tới điểm $(1, 2, 2)$. Vậy mặt phẳng tiếp xúc của mặt cầu trực giao với bán kính, như trong hình học sơ cấp.
:::

::: check chk:tot-gradient
Cho $f(x, y) = x^2 + 2y^2$. Tại điểm $(1, 0.5)$, hãy tìm hướng tăng nhanh nhất và tốc độ thay đổi lớn nhất. Sau đó tìm mặt phẳng tiếp xúc của đồ thị của $f$ tại điểm nằm trên $(1, 0.5)$.
:::
