---
title: Bài tập
source: content/N2-multivariable-calculus/06-higher-derivatives/exercises.md
source_hash: "4b35163c"
translator: agent
reviewed_by: ""
---

::: exercise exr:hder-hessian-practice {level=1}
Tìm ma trận Hesse của mỗi hàm tại điểm đã cho.

1. $f(x, y) = x^2 y + y^3$ tại $(1, 1)$.
2. $f(x, y) = \sin(xy)$ tại $(0, 0)$.
3. $f(x, y, z) = xy + yz + zx$ tại một điểm bất kỳ.
:::

::: exercise exr:hder-mixed-practice {level=1}
1. Cho $f(x, y) = x e^{xy}$. Tính $f_{xy}$ và $f_{yx}$ và kiểm tra rằng chúng bằng nhau.
2. Cho $f(x, y) = x^3 y^4$. Tính $f_{xxy}$, $f_{xyx}$ và $f_{yxx}$. Kết quả nào của chương cho biết chúng bằng nhau?
:::

::: exercise exr:hder-taylor-practice {level=1}
Tìm đa thức Taylor cấp hai của mỗi hàm tại điểm đã cho.

1. $f(x, y) = \cos x \cos y$ tại $(0, 0)$.
2. $f(x, y) = \ln(1 + x + 2y)$ tại $(0, 0)$.
3. $f(x, y) = x / y$ tại $(1, 1)$. Viết kết quả theo $h = x - 1$ và $k = y - 1$, và kiểm tra nó bằng tích $(1 + h)(1 - k + k^2)$.
:::

::: exercise exr:hder-multi-index-practice {level=1}
1. Cho $\alpha = (2, 0, 1)$ và $\mathbf{h} = (1, 2, 3)$. Tìm $|\alpha|$, $\alpha!$ và $\mathbf{h}^\alpha$, và tính $\partial^\alpha f$ với $f(x, y, z) = x^3 y z^2$.
2. Có bao nhiêu đa chỉ số cấp 3 với ba biến? Liệt kê chúng.
3. Khai triển $(h_1 + h_2 + h_3)^2$ bằng @eq:hder-multinomial.
:::

::: exercise exr:hder-laplacian-practice {level=1}
Tính toán tử Laplace của mỗi hàm, và cho biết hàm nào là điều hòa.

1. $x^2 + y^2 + z^2$ trên $\mathbb{R}^3$.
2. $x^4 - 6x^2 y^2 + y^4$ trên $\mathbb{R}^2$.
3. $e^{ax} \sin(by)$ trên $\mathbb{R}^2$, với các số thực $a$ và $b$.
:::

::: exercise exr:hder-second-counterexample {level=2}
Cho $f(x, y) = \dfrac{x^3 y}{x^2 + y^2}$ với $(x, y) \ne (0, 0)$ và $f(0, 0) = 0$.

1. Tính $f_x$ và $f_y$ ngoài gốc tọa độ và tại gốc tọa độ.
2. Chứng minh rằng $|f_x(x, y)| \le 3|y|$ và $|f_y(x, y)| \le |x|$, và suy ra $f$ thuộc lớp $C^1$ trên $\mathbb{R}^2$.
3. Chứng minh rằng $f_{xy}(0, 0) = 0$ và $f_{yx}(0, 0) = 1$.
:::

::: exercise exr:hder-harmonic-examples {level=2}
1. Cho $g$ khả vi hai lần trên $(0, \infty)$ và $u(\mathbf{x}) = g(\lVert \mathbf{x} \rVert)$ trên $\mathbb{R}^n \setminus \{\mathbf{0}\}$. Chứng minh rằng $\Delta u = g''(r) + \dfrac{n - 1}{r} \, g'(r)$ với $r = \lVert \mathbf{x} \rVert$.
2. Suy ra $\ln(x^2 + y^2)$ là điều hòa trên $\mathbb{R}^2 \setminus \{\mathbf{0}\}$ và $\lVert \mathbf{x} \rVert^{2 - n}$ là điều hòa trên $\mathbb{R}^n \setminus \{\mathbf{0}\}$ với $n \ge 3$.
3. Chứng minh rằng $\Delta(uv) = u \, \Delta v + 2 \nabla u \cdot \nabla v + v \, \Delta u$ với các hàm thuộc lớp $C^2$. Khi nào tích của hai hàm điều hòa là điều hòa? Thử câu trả lời của bạn với $xy$ và với $x \cdot x$.
:::

::: exercise exr:hder-hessian-gradient {level=2}
1. Cho $A$ là một ma trận cỡ $n \times n$, không nhất thiết đối xứng, $\mathbf{b} \in \mathbb{R}^n$, và $f(\mathbf{x}) = \tfrac12 \mathbf{x}^{\mathsf T} A \mathbf{x} + \mathbf{b} \cdot \mathbf{x}$. Chứng minh rằng $\nabla f(\mathbf{x}) = \tfrac12 (A + A^{\mathsf T}) \mathbf{x} + \mathbf{b}$ và $H_f = \tfrac12 (A + A^{\mathsf T})$.
2. Cho $f(\mathbf{x}) = \lVert \mathbf{x} \rVert$ trên $\mathbb{R}^n \setminus \{\mathbf{0}\}$, và $\mathbf{u} = \mathbf{x} / \lVert \mathbf{x} \rVert$. Chứng minh rằng $H_f(\mathbf{x}) = \dfrac{1}{\lVert \mathbf{x} \rVert} (I - \mathbf{u} \mathbf{u}^{\mathsf T})$. Tìm $H_f(\mathbf{x}) \mathbf{u}$ và $H_f(\mathbf{x}) \mathbf{v}$ với $\mathbf{v} \perp \mathbf{u}$, và giải thích hai kết quả bằng hình dạng của mặt nón $z = \sqrt{x^2 + y^2}$.
:::

::: exercise exr:hder-taylor-error {level=2}
Cho $f(x, y) = e^x \cos y$ và $T_2(x, y) = 1 + x + \tfrac12 (x^2 - y^2)$, đa thức Taylor của @ex:hder-taylor-exp-cos.

1. Dùng @thm:taylor-higher-order-rn với $k = 2$ để chứng minh rằng $|f(x, y) - T_2(x, y)| \le \dfrac{e^{0.1}}{6} (|x| + |y|)^3$ trên hình vuông $|x|, |y| \le 0.1$.
2. Suy ra cận $0.00148$ trên hình vuông, và so sánh nó với giá trị của $|f - T_2|$ tại đỉnh $(0.1, 0.1)$.
:::

::: exercise exr:hder-stencil-error {level=2}
Cho $u(x, y) = x^4 + y^4$ và $\mathbf{a} = \mathbf{0}$.

1. Tính thương năm điểm của @prop:hder-five-point với mỗi $h > 0$, và sai số của nó.
2. Chứng minh rằng sai số bằng cận $M h^2 / 6$. Vậy không thể làm hằng số $1/6$ của mệnh đề nhỏ hơn.
:::

::: exercise exr:hder-taylor-unique {level=3}
1. Cho $P$ là một đa thức $n$ biến bậc không quá $k$ với $P(\mathbf{h}) = o(\lVert \mathbf{h} \rVert^k)$ khi $\mathbf{h} \to \mathbf{0}$. Chứng minh rằng $P = 0$. (Viết $P(t\mathbf{v})$ thành một đa thức theo $t$ với $\mathbf{v}$ cố định.)
2. Suy ra: nếu $f$ thuộc lớp $C^k$ gần $\mathbf{a}$ và $P$ là một đa thức bậc không quá $k$ với $f(\mathbf{a} + \mathbf{h}) = P(\mathbf{h}) + o(\lVert \mathbf{h} \rVert^k)$, thì $P$ là đa thức Taylor cấp $k$ của $f$ tại $\mathbf{a}$.
3. Tìm đa thức Taylor cấp 3 của $e^x \sin y$ tại gốc tọa độ từ tích của hai chuỗi của N1.
4. Cho $f$ thuộc lớp $C^{k+1}$ trên $\mathbb{R}^n$ với $\partial^\alpha f = 0$ với mọi $|\alpha| = k + 1$. Chứng minh rằng $f$ là một đa thức bậc không quá $k$.
:::

::: exercise exr:hder-mean-value-property {level=3}
Cho $u$ là điều hòa và thuộc lớp $C^3$ trên một tập mở $U \subseteq \mathbb{R}^2$ chứa hình tròn đóng tâm $\mathbf{a}$ bán kính $R$. Với $0 < r \le R$ đặt
$$ m(r) = \frac{1}{2\pi} \int_0^{2\pi} u(\mathbf{a} + r(\cos\theta, \sin\theta)) \, d\theta , $$
là trung bình của $u$ trên đường tròn bán kính $r$.

1. Dùng @lem:tech-differentiate-under để chứng minh rằng $m$ khả vi hai lần, và viết $m'$ và $m''$ dưới dạng tích phân.
2. Dùng @eq:hder-polar-laplacian để chứng minh rằng $m''(r) + m'(r)/r = 0$, nên $r \, m'(r)$ là hằng số.
3. Chứng minh rằng $m'$ bị chặn gần 0, và suy ra $m(r) = u(\mathbf{a})$ với mọi $r$. Một hàm điều hòa bằng trung bình của nó trên mỗi đường tròn.
:::

::: exercise exr:hder-mixed-zero {level=3}
1. Cho $f$ thuộc lớp $C^2$ trên $\mathbb{R}^2$ với $f_{xy} = 0$. Chứng minh rằng $f(x, y) = g(x) + h(y)$ với hai hàm một biến $g$ và $h$ nào đó.
2. Cho $c > 0$ và $u(x, t)$ thuộc lớp $C^2$ trên $\mathbb{R}^2$ với $u_{tt} = c^2 u_{xx}$, phương trình sóng. Đặt $w(\xi, \eta) = u\big(\tfrac12 (\xi + \eta), \tfrac{1}{2c} (\xi - \eta)\big)$. Chứng minh rằng $w_{\xi\eta} = 0$, và suy ra $u(x, t) = F(x + ct) + G(x - ct)$ với hai hàm một biến $F$ và $G$ nào đó.
:::

::: exercise exr:hder-laplacian-rotation {level=3}
Cho $u$ thuộc lớp $C^2$ trên $\mathbb{R}^n$, $Q$ là một ma trận trực giao, $\mathbf{b} \in \mathbb{R}^n$, và $v(\mathbf{x}) = u(Q\mathbf{x} + \mathbf{b})$.

1. Chứng minh rằng $H_v(\mathbf{x}) = Q^{\mathsf T} H_u(Q\mathbf{x} + \mathbf{b}) \, Q$.
2. Suy ra $\Delta v(\mathbf{x}) = \Delta u(Q\mathbf{x} + \mathbf{b})$. Vậy toán tử Laplace không nhận ra các phép quay và phép tịnh tiến, và một hàm điều hòa sau khi quay vẫn là điều hòa.
3. Chứng minh rằng toán tử $u \mapsto u_{xx} + 2u_{yy}$ trên $\mathbb{R}^2$ không có tính chất này.
:::

::: exercise exr:hder-maximum-principle {level=4 source=gauss1840}
Cho $U \subseteq \mathbb{R}^n$ mở và bị chặn, $\overline U$ là bao đóng của nó và $\partial U$ là biên của nó. Cho $u$ liên tục trên $\overline U$, thuộc lớp $C^2$ trên $U$, và điều hòa trên $U$.

1. Với $\varepsilon > 0$ đặt $v = u + \varepsilon \lVert \mathbf{x} \rVert^2$. Chứng minh rằng $v$ đạt giá trị lớn nhất trên $\overline U$ tại một điểm của $\partial U$.
2. Cho $\rho$ là một cận của $\lVert \mathbf{x} \rVert$ trên $\overline U$. Chứng minh rằng $\max_{\overline U} u \le \max_{\partial U} u + \varepsilon \rho^2$ với mỗi $\varepsilon > 0$, và suy ra nguyên lý cực đại $\max_{\overline U} u = \max_{\partial U} u$.
3. Chứng minh rằng $\min_{\overline U} u = \min_{\partial U} u$ cũng đúng.
4. Hai hàm như vậy có cùng giá trị trên $\partial U$. Chứng minh rằng chúng bằng nhau trên $\overline U$. Vậy các giá trị trên biên xác định một hàm điều hòa.
:::

## Cùng trao đổi

- Ma trận Hesse là ma trận Jacobi của gradient. Mỗi hàng của nó cho bạn biết điều gì về trường gradient?
- Định lý Schwarz đòi hỏi tính liên tục của các đạo hàm riêng hỗn hợp. Ví dụ của Peano có các đạo hàm riêng cấp một liên tục. Vì sao điều đó chưa đủ?
- Công thức Taylor trong $\mathbb{R}^n$ đến từ công thức Taylor một biến dọc theo một đoạn thẳng. Những kết quả nào của chương này đến từ N1 theo cùng cách đó, và những kết quả nào cần nhiều hơn một hướng cùng một lúc?
- Công thức năm điểm biến toán tử Laplace thành hiệu giữa một giá trị và trung bình của các điểm lân cận. Hình ảnh này giải thích thế nào việc một hàm điều hòa không có cực đại chặt bên trong miền xác định của nó?
