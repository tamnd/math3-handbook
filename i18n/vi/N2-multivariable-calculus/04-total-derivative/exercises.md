---
title: Bài tập
source: content/N2-multivariable-calculus/04-total-derivative/exercises.md
source_hash: "0f5d9241"
translator: agent
reviewed_by: ""
---

::: exercise exr:tot-partial-practice {level=1}
Tìm mọi đạo hàm riêng của mỗi hàm.

1. $f(x, y) = x^3 y^2 - 4xy + y^5$.
2. $f(x, y) = \arctan(y/x)$ với $x > 0$.
3. $f(x, y, z) = z \, e^{x^2 + y^2}$.
4. $f(\mathbf{x}) = \mathbf{c} \cdot \mathbf{x}$ trên $\mathbb{R}^n$, với một vectơ cố định $\mathbf{c}$.
:::

::: exercise exr:tot-gradient-practice {level=1}
1. Tìm $\nabla f(1, 1)$ với $f(x, y) = x^2 y + \ln(x + y)$.
2. Tìm đạo hàm theo hướng của $f(x, y, z) = xy + yz + zx$ tại $(1, 2, 3)$ theo hướng của vectơ $(1, 1, 1)$, dưới dạng tốc độ trên một đơn vị khoảng cách.
3. Tại những điểm nào của mặt phẳng gradient của $f(x, y) = x^3 - 3x + y^2$ bằng $\mathbf{0}$?
:::

::: exercise exr:tot-tangent-plane-practice {level=1}
Tìm mặt phẳng tiếp xúc của đồ thị của $f$ tại điểm nằm trên $(a, b)$.

1. $f(x, y) = x^2 - y^2$ tại $(a, b) = (2, 1)$.
2. $f(x, y) = e^{x} \sin y$ tại $(a, b) = (0, \pi/2)$.
3. $f(x, y) = xy$ tại một điểm tổng quát $(a, b)$. Chứng minh rằng mặt phẳng tiếp xúc tại $(0, 0)$ là mặt phẳng $z = 0$, và nó cắt đồ thị theo hai đường thẳng.
:::

::: exercise exr:tot-jacobian-practice {level=1}
Tìm ma trận Jacobi của mỗi ánh xạ, và định thức của nó khi nó là ma trận vuông.

1. $\mathbf{f}(x, y) = (x^2 - y^2, \; 2xy)$.
2. $\mathbf{f}(x, y, z) = (x + 2y + 3z, \; xyz)$.
3. $\mathbf{f}(t) = (\cos t, \; \sin t, \; t)$.
:::

::: exercise exr:tot-polar-spherical {level=2}
1. Tìm ma trận Jacobi của ánh xạ tọa độ cực $\mathbf{P}(r, \theta) = (r\cos\theta, r\sin\theta)$ tại $(2, \pi/3)$, và dùng nó để ước lượng $\mathbf{P}(2.01, \pi/3 + 0.02)$.
2. Ánh xạ tọa độ cầu là $\mathbf{S}(\rho, \varphi, \theta) = (\rho\sin\varphi\cos\theta, \; \rho\sin\varphi\sin\theta, \; \rho\cos\varphi)$. Tìm ma trận Jacobi của nó, và chứng minh rằng định thức của nó là $\rho^2 \sin\varphi$.
3. Chứng minh rằng ba cột của $J_{\mathbf{S}}$ trực giao với nhau từng đôi một, và tìm độ dài của chúng.
:::

::: exercise exr:tot-differentiable-not-c1 {level=2}
Cho $f(\mathbf{x}) = \lVert \mathbf{x} \rVert^2 \sin(1/\lVert \mathbf{x} \rVert)$ với $\mathbf{x} \ne \mathbf{0}$ trong $\mathbb{R}^2$, và $f(\mathbf{0}) = 0$, như trong @pit:tot-c1-not-necessary.

1. Chứng minh rằng $f$ khả vi tại $\mathbf{0}$ với $Df(\mathbf{0}) = 0$.
2. Tính $f_x(x, y)$ với $(x, y) \ne (0, 0)$, và chứng minh rằng $f_x(x, 0)$ không có giới hạn khi $x \to 0$.
3. Chứng minh rằng $f$ khả vi tại mọi điểm của $\mathbb{R}^2$ nhưng không thuộc lớp $C^1$ trên $\mathbb{R}^2$.
:::

::: exercise exr:tot-square-root {level=2}
Cho $f(x, y) = \sqrt{|xy|}$.

1. Chứng minh rằng $f_x(0, 0) = f_y(0, 0) = 0$ và $f$ liên tục tại gốc tọa độ.
2. Chứng minh rằng $f$ không khả vi tại gốc tọa độ. Hãy xét các điểm $(t, t)$.
:::

::: exercise exr:tot-norm-derivative {level=2}
Cho $f(\mathbf{x}) = \lVert \mathbf{x} \rVert$ trên $\mathbb{R}^n$.

1. Chứng minh rằng $f$ khả vi tại mọi $\mathbf{a} \ne \mathbf{0}$ với $\nabla f(\mathbf{a}) = \mathbf{a} / \lVert \mathbf{a} \rVert$. Hãy dùng @thm:c1-implies-differentiable.
2. Chứng minh rằng $f$ không có đạo hàm riêng tại $\mathbf{0}$, nên nó không khả vi tại đó.
3. Mô tả bằng lời hướng tăng nhanh nhất của $f$ tại $\mathbf{a} \ne \mathbf{0}$, và các tập mức của $f$.
:::

::: exercise exr:tot-product-rule {level=2}
Cho $f, g \colon U \to \mathbb{R}$ khả vi tại $\mathbf{a}$. Chứng minh từ @def:total-derivative rằng $fg$ khả vi tại $\mathbf{a}$ với
$$ D(fg)(\mathbf{a})\mathbf{h} = f(\mathbf{a}) \, Dg(\mathbf{a})\mathbf{h} + g(\mathbf{a}) \, Df(\mathbf{a})\mathbf{h} , \qquad \nabla(fg)(\mathbf{a}) = f(\mathbf{a}) \nabla g(\mathbf{a}) + g(\mathbf{a}) \nabla f(\mathbf{a}) . $$
:::

::: exercise exr:tot-product-lean {level=2 lean=true}
Trong Mathlib, `HasFDerivAt f f' p` nói rằng `f` có đạo hàm toàn phần `f'` tại `p`, trong đó `f'` là một ánh xạ tuyến tính liên tục. Lấy mặt phẳng là kiểu tích `ℝ × ℝ`, với các phép chiếu `ContinuousLinearMap.fst ℝ ℝ ℝ` và `ContinuousLinearMap.snd ℝ ℝ ℝ`. Hãy chứng minh trong Lean rằng $f(x, y) = xy$ có đạo hàm $p_1 \, \mathrm{snd} + p_2 \, \mathrm{fst}$ tại $\mathbf{p} = (p_1, p_2)$. Sau đó chứng minh rằng ánh xạ này đưa $(h, k)$ tới $p_1 k + p_2 h$, như trong @ex:tot-derivative-examples.
:::

::: lean exr:tot-product-lean
:::

::: exercise exr:tot-weaker-c1 {level=3}
Cho $f \colon U \to \mathbb{R}$ với $U \subseteq \mathbb{R}^2$ mở, và cho $\mathbf{a} \in U$. Giả sử $f_x$ tồn tại tại $\mathbf{a}$, và $f_y$ tồn tại trong một hình cầu quanh $\mathbf{a}$ và liên tục tại $\mathbf{a}$. Chứng minh rằng $f$ khả vi tại $\mathbf{a}$. Vậy một đạo hàm riêng không cần liên tục chút nào.
:::

::: exercise exr:tot-gradient-level {level=3}
Cho $f \colon U \to \mathbb{R}$ khả vi tại $\mathbf{a}$, và cho $\boldsymbol{\gamma} \colon (-\delta, \delta) \to U$ là một đường cong với $\boldsymbol{\gamma}(0) = \mathbf{a}$ khả vi tại 0.

1. Chứng minh từ @eq:tot-remainder rằng $t \mapsto f(\boldsymbol{\gamma}(t))$ có đạo hàm $\nabla f(\mathbf{a}) \cdot \boldsymbol{\gamma}'(0)$ tại $t = 0$. Hãy xử lý cẩn thận trường hợp $\boldsymbol{\gamma}(t) = \mathbf{a}$.
2. Suy ra rằng nếu $\boldsymbol{\gamma}$ chạy trong tập mức $\{f = c\}$, thì $\nabla f(\mathbf{a})$ trực giao với $\boldsymbol{\gamma}'(0)$.
3. Kiểm tra điều này với $f(x, y) = x^2 + 2y^2$ và đường cong $(\cos t, \sin(t)/\sqrt{2})$.
:::

::: exercise exr:tot-mean-value {level=3}
Cho $U$ mở và lồi, và cho $f \colon U \to \mathbb{R}$ khả vi trên $U$ với $\lVert \nabla f(\mathbf{x}) \rVert \le M$ với mọi $\mathbf{x} \in U$.

1. Với $\mathbf{x}, \mathbf{y} \in U$ đặt $\varphi(t) = f(\mathbf{x} + t(\mathbf{y} - \mathbf{x}))$ với $t \in [0, 1]$. Chứng minh rằng $\varphi'(t) = \nabla f(\mathbf{x} + t(\mathbf{y} - \mathbf{x})) \cdot (\mathbf{y} - \mathbf{x})$.
2. Chứng minh rằng $|f(\mathbf{y}) - f(\mathbf{x})| \le M \lVert \mathbf{y} - \mathbf{x} \rVert$.
3. Chỉ ra bằng một ví dụ rằng kết luận có thể sai khi $U$ không lồi. Hãy thử góc $\theta$ của tọa độ cực trên hình vành khăn $1 < \lVert \mathbf{x} \rVert < 2$ đã bỏ đi các điểm của nửa âm trục $x$.
:::

::: exercise exr:tot-zero-gradient {level=3}
Cho $U$ mở và liên thông đường, và cho $f \colon U \to \mathbb{R}$ khả vi với $\nabla f = \mathbf{0}$ trên $U$. Chứng minh rằng $f$ không đổi trên $U$. Hãy dùng @exr:tot-mean-value trên các hình cầu nhỏ, và dùng đường đi giữa hai điểm cùng với tính compact của $[0, 1]$.
:::

::: exercise exr:tot-frechet-example {level=4 source=frechet1912}
Cho $f(x, y) = x^3 y / (x^4 + y^2)$ với $(x, y) \ne (0, 0)$ và $f(0, 0) = 0$.

1. Chứng minh rằng $f$ liên tục tại gốc tọa độ.
2. Chứng minh rằng $D_{\mathbf{u}} f(0, 0) = 0$ với mọi $\mathbf{u}$. Vậy $\mathbf{u} \mapsto D_{\mathbf{u}} f(0, 0)$ tồn tại và tuyến tính.
3. Chứng minh rằng $f$ không khả vi tại gốc tọa độ.

Một ánh xạ có các đạo hàm theo hướng tồn tại và phụ thuộc tuyến tính vào hướng là khả vi Gateaux. Ví dụ này cho thấy điều đó yếu hơn đạo hàm toàn phần, ngay cả với một hàm liên tục. Bài báo năm 1912 của Fréchet so sánh vi phân xây dựng từ các đạo hàm riêng với định nghĩa của @sec:tot-derivative [@frechet1912].
:::
