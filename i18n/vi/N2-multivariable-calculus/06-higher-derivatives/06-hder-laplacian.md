---
title: Toán tử Laplace và hàm điều hòa
source: content/N2-multivariable-calculus/06-higher-derivatives/06-hder-laplacian.md
source_hash: "10cad31b"
translator: agent
reviewed_by: ""
---

Một tổ hợp các đạo hàm riêng cấp hai xuất hiện khắp nơi trong vật lý: tổng các đạo hàm cấp hai theo các hướng của các trục.

::: definition def:laplacian (Toán tử Laplace)
Cho $U \subseteq \mathbb{R}^n$ mở và $f \colon U \to \mathbb{R}$ thuộc lớp $C^2$. **Toán tử Laplace** của $f$ là hàm
$$ \Delta f = \frac{\partial^2 f}{\partial x_1^2} + \dots + \frac{\partial^2 f}{\partial x_n^2} = \operatorname{tr} H_f . $$
:::

::: lean def:laplacian
:::

::: definition def:harmonic (Hàm điều hòa)
Một hàm $u$ thuộc lớp $C^2$ trên một tập mở $U \subseteq \mathbb{R}^n$ là **điều hòa** trên $U$ khi $\Delta u = 0$ trên $U$.
:::

::: lean def:harmonic
:::

Phương trình $\Delta u = 0$ là phương trình Laplace. Nó mô tả nhiệt độ trong một vật đã đạt trạng thái cân bằng, thế của điện trường trong một miền không có điện tích, và thế hấp dẫn bên ngoài các khối lượng sinh ra nó.

::: example ex:hder-harmonic-examples (Các hàm điều hòa)
1. Mỗi hàm afin $a + \mathbf{b} \cdot \mathbf{x}$ là điều hòa, vì mọi đạo hàm cấp hai của nó bằng 0.
2. Các hàm $x^2 - y^2$ và $xy$ là điều hòa trên $\mathbb{R}^2$: với hàm thứ nhất, $2 + (-2) = 0$. Hàm $x^2 + y^2$ thì không, vì toán tử Laplace của nó bằng 4.
3. Hàm $e^x \cos y$ là điều hòa trên $\mathbb{R}^2$, vì $u_{xx} = e^x \cos y$ và $u_{yy} = -e^x \cos y$.
4. Trong $\mathbb{R}^3 \setminus \{\mathbf{0}\}$ cho $u = 1/r$ với $r = \lVert \mathbf{x} \rVert$. Từ $\partial_i r = x_i / r$ ta được $\partial_i u = -x_i / r^3$ và $\partial_i \partial_i u = -1/r^3 + 3x_i^2 / r^5$. Tổng theo $i = 1, 2, 3$ là $-3/r^3 + 3r^2/r^5 = 0$. Đây là thế của một điện tích điểm, hoặc của một khối lượng điểm.
:::

Trong mặt phẳng, toán tử Laplace có một dạng trong tọa độ cực. @exr:chain-polar-laplacian suy ra nó bằng quy tắc dây chuyền: nếu $v(r, \theta) = u(r\cos\theta, r\sin\theta)$, thì
$$ \Delta u = v_{rr} + \frac{1}{r} v_r + \frac{1}{r^2} v_{\theta\theta} . $$ {#eq:hder-polar-laplacian}
Với $v = r^m \cos m\theta$ với một số nguyên $m \ge 1$, vế phải bằng $\big( m(m - 1) + m - m^2 \big) r^{m-2} \cos m\theta = 0$. Vậy $r^m \cos m\theta$ và, tương tự, $r^m \sin m\theta$ là điều hòa. Với $m = 2$ chúng là $x^2 - y^2$ và $2xy$.

## Trung bình của các điểm lân cận

Phương trình $\Delta u = 0$ cho biết gì về các giá trị của $u$? Lấy một điểm $\mathbf{a}$ của mặt phẳng và một bước nhỏ $h > 0$, và so sánh $u(\mathbf{a})$ với trung bình của bốn điểm lân cận $\mathbf{a} \pm h\mathbf{e}_1$ và $\mathbf{a} \pm h\mathbf{e}_2$ trên một lưới, như trong @fig:hder-laplacian-stencil.

::: figure fig:hder-laplacian-stencil {fig=n2-laplacian-stencil width=0.5}
Sơ đồ năm điểm trên một lưới bước $h$. Giá trị tại tâm nhận trọng số $-4$ và mỗi điểm trong bốn điểm lân cận nhận trọng số $1$; tổng có trọng số chia cho $h^2$ xấp xỉ toán tử Laplace tại tâm. Với một hàm điều hòa, giá trị tại tâm gần với trung bình của bốn điểm lân cận.
:::

::: proposition prop:hder-five-point (Công thức năm điểm) {lean="none: chứng minh cần công thức Taylor cấp ba dọc theo mỗi trục, và chứng minh này dài"}
Cho $u$ thuộc lớp $C^4$ trên một tập mở $U \subseteq \mathbb{R}^2$ chứa hình vuông tâm $\mathbf{a}$ và nửa cạnh $h$. Cho $M$ là một cận của $|u_{xxxx}|$ và $|u_{yyyy}|$ trên hình vuông này. Khi đó
$$ \Big| \frac{u(\mathbf{a} + h\mathbf{e}_1) + u(\mathbf{a} - h\mathbf{e}_1) + u(\mathbf{a} + h\mathbf{e}_2) + u(\mathbf{a} - h\mathbf{e}_2) - 4u(\mathbf{a})}{h^2} - \Delta u(\mathbf{a}) \Big| \le \frac{M h^2}{6} . $$
:::

::: proof
Đặt $g(t) = u(\mathbf{a} + t\mathbf{e}_1)$. Theo @thm:taylor-lagrange với $n = 3$, tồn tại $\xi_1 \in (0, h)$ và $\xi_2 \in (-h, 0)$ sao cho
$$ g(\pm h) = g(0) \pm g'(0) h + \tfrac12 g''(0) h^2 \pm \tfrac16 g'''(0) h^3 + \tfrac1{24} g''''(\xi_{1,2}) h^4 . $$
Trong tổng $g(h) + g(-h)$ các số hạng bậc lẻ triệt tiêu, nên
$$ g(h) + g(-h) - 2g(0) = h^2 g''(0) + \tfrac{1}{24} \big( g''''(\xi_1) + g''''(\xi_2) \big) h^4 . $$
Ở đây $g''(0) = u_{xx}(\mathbf{a})$ và $|g''''| \le M$, nên sau khi chia cho $h^2$ sai số không vượt quá $M h^2 / 12$. Điều tương tự đúng theo hướng $\mathbf{e}_2$ với $u_{yy}$. Cộng hai ước lượng lại.
:::

Vậy với một hàm điều hòa, giá trị tại tâm khác trung bình của bốn điểm lân cận không quá $M h^4 / 24$. Các hàm điều hòa là những hàm mà tại mỗi điểm và ở mỗi thang đo nhỏ đều gần với trung bình của các điểm lân cận. Đây là lý do chúng được dùng để mô tả các trạng thái cân bằng: một nhiệt độ khác với trung bình xung quanh nó sẽ truyền đi.

::: example ex:hder-stencil-numbers (Công thức bằng các con số)
Cho $u = e^x \cos y$, là hàm điều hòa, và $\mathbf{a} = \mathbf{0}$. Với $h = 0.1$ thương trong @prop:hder-five-point bằng $0.0016667$, và với $h = 0.05$ nó bằng $0.00041667$. Chia đôi $h$ làm sai số giảm 4 lần, như cận $M h^2 / 6$ dự đoán. Thực ra $e^h + e^{-h} - 2 = h^2 + h^4/12 + \dots$ và $2\cos h - 2 = -h^2 + h^4/12 - \dots$, nên thương bằng $h^2/6$ sai khác các số hạng cấp $h^4$.
:::

## Không có cực đại bên trong

Một hàm bằng trung bình của các điểm lân cận thì không thể lớn hơn tất cả chúng. Ở dạng sau đây, lập luận này là chặt chẽ.

::: proposition prop:hder-no-interior-max (Không có cực đại bên trong)
Cho $U \subseteq \mathbb{R}^n$ mở và $u$ thuộc lớp $C^2$ trên $U$ với $\Delta u > 0$ trên $U$. Khi đó $u$ không có cực đại địa phương trong $U$.
:::

::: proof
Giả sử $u$ có một cực đại địa phương tại $\mathbf{a} \in U$. Với mỗi $i$, hàm một biến $g(t) = u(\mathbf{a} + t\mathbf{e}_i)$ có cực đại địa phương tại $t = 0$, nên $g'(0) = 0$ (@thm:fermat-extremum). Nếu $g''(0) > 0$, thì $g$ có cực tiểu địa phương ngặt tại $0$ theo @thm:second-derivative-test, nên $g(t) > g(0)$ với mọi $t \ne 0$ nhỏ, mâu thuẫn với cực đại. Vậy $g''(0) = \partial_i \partial_i u(\mathbf{a}) \le 0$ với mỗi $i$, và lấy tổng ta được $\Delta u(\mathbf{a}) \le 0$, trái với giả thiết.
:::

::: lean prop:hder-no-interior-max
:::

Một hàm điều hòa có $\Delta u = 0$, chứ không phải $\Delta u > 0$, nên mệnh đề không áp dụng trực tiếp cho nó. Nhưng $u + \varepsilon \lVert \mathbf{x} \rVert^2$ có toán tử Laplace bằng $2n\varepsilon > 0$, và với mẹo này @exr:hder-maximum-principle chứng minh rằng một hàm điều hòa trên một tập mở bị chặn đạt giá trị lớn nhất trên biên. @fig:hder-harmonic vẽ một ví dụ.

::: figure fig:hder-harmonic {fig=n2-harmonic width=0.6}
Đồ thị của hàm điều hòa $u = e^x \cos y$ trên hình tròn bán kính $1.5$. Đường cong biên của đồ thị được vẽ bằng màu. Giá trị lớn nhất trên hình tròn đóng là $e^{1.5} \approx 4.48$, tại điểm biên $(1.5, 0)$, và giá trị nhỏ nhất cũng nằm trên biên; không có điểm nào bên trong cao hơn hay thấp hơn tất cả các điểm lân cận của nó.
:::

::: check chk:hder-laplacian
1. Hàm nào trong các hàm $x^3 - 3xy^2$, $x^3 + y^3$ và $e^y \sin x$ là điều hòa trên $\mathbb{R}^2$?
2. Dùng @eq:hder-polar-laplacian để tìm mọi hàm điều hòa trên $\mathbb{R}^2 \setminus \{\mathbf{0}\}$ chỉ phụ thuộc vào $r$.
:::
