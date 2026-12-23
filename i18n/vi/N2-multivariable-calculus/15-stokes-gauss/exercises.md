---
title: Bài tập
source: content/N2-multivariable-calculus/15-stokes-gauss/exercises.md
source_hash: "1ceeffa1"
translator: agent
reviewed_by: ""
---

::: exercise exr:sg-compute {level=1}
Tính rot và độ phân kỳ của mỗi trường.

1. $\mathbf{F} = (xy, \ yz, \ zx)$.
2. $\mathbf{F} = (e^x \sin y, \ e^x \cos y, \ z)$.
3. $\mathbf{F} = \boldsymbol{\omega} \times \mathbf{x}$, trong đó $\boldsymbol{\omega} = (\omega_1, \omega_2, \omega_3)$ là một vectơ hằng.
4. $\mathbf{F} = f(\rho) \, \mathbf{x}$, trong đó $\rho = \lVert \mathbf{x} \rVert$ và $f$ thuộc lớp $C^1$ trên $(0, \infty)$. Với những $f$ nào thì độ phân kỳ bằng 0?
:::

::: exercise exr:sg-gauss-flux {level=1}
Dùng định lý Gauss để tính thông lượng ra khỏi khối, với pháp tuyến hướng ra ngoài.

1. $\mathbf{F} = (x^3, \ y^3, \ z^3)$ ra khỏi hình cầu đơn vị.
2. $\mathbf{F} = (x + y, \ y + z, \ z + x)$ ra khỏi hộp $[0, 1] \times [0, 2] \times [0, 3]$.
3. $\mathbf{F} = (e^y, \ z \sin x, \ x^2)$ ra khỏi một khối sơ cấp bất kỳ.
4. $\mathbf{F} = (x, y, z)$ ra khỏi khối trụ $x^2 + y^2 \le 1$, $0 \le z \le 2$.
:::

::: exercise exr:sg-stokes-plane {level=1}
Cho $T$ là tam giác có các đỉnh $\mathbf{e}_1$, $\mathbf{e}_2$ và $\mathbf{e}_3$, và cho biên của nó chạy từ $\mathbf{e}_1$ đến $\mathbf{e}_2$ đến $\mathbf{e}_3$ rồi quay về $\mathbf{e}_1$. Cho $\mathbf{F} = (z, x, y)$.

1. Tìm vectơ pháp tuyến đơn vị của $T$ sao cho chiều này là định hướng cảm sinh.
2. Dùng định lý Stokes để tính lưu số của $\mathbf{F}$ quanh biên.
3. Tính trực tiếp tích phân đường dọc theo cạnh từ $\mathbf{e}_1$ đến $\mathbf{e}_2$, và dùng tính đối xứng của $\mathbf{F}$ để kiểm tra đáp số của bạn ở phần 2.
:::

::: exercise exr:sg-orientation {level=1}
Tìm định hướng cảm sinh trên biên của mỗi mặt định hướng. Mô tả nó là theo chiều kim đồng hồ hay ngược chiều kim đồng hồ, khi nhìn từ trên xuống.

1. Nửa dưới của mặt cầu đơn vị, với pháp tuyến hướng ra ngoài.
2. Hình tròn đơn vị trong mặt phẳng $xy$, với pháp tuyến $-\mathbf{e}_3$.
3. Hình vành khăn $1 \le x^2 + y^2 \le 4$ trong mặt phẳng $xy$, với pháp tuyến $\mathbf{e}_3$.
4. Phần của paraboloid $z = x^2 + y^2$ với $z \le 1$, với pháp tuyến $(-2x, -2y, 1)$ của đồ thị.
:::

::: exercise exr:sg-inverse-square {level=2}
Cho $\mathbf{E} = \mathbf{x}/\lVert \mathbf{x} \rVert^3$ là trường nghịch đảo bình phương.

1. Tính thông lượng của $\mathbf{E}$ ra khỏi mặt cầu bán kính 1 tâm tại điểm $(3, 0, 0)$.
2. Tính thông lượng của $\mathbf{E}$ ra khỏi hình lập phương $[-1, 1]^3$, và qua một mặt của hình lập phương.
3. Viết thông lượng qua mặt $z = 1$ dưới dạng một tích phân kép trên $[-1, 1]^2$. Giá trị của tích phân này là bao nhiêu?
4. Tính thông lượng của $\mathbf{E}$ ra khỏi ellipsoid $x^2/4 + y^2 + z^2 = 1$.
:::

::: exercise exr:sg-hemisphere {level=2}
Cho $\mathbf{F} = (yz, \ xz + x, \ xy)$, như trong @ex:sg-hemisphere-disc.

1. Tính thông lượng của $\operatorname{curl} \mathbf{F} = (0, 0, 1)$ qua nửa trên của mặt cầu đơn vị, với pháp tuyến hướng ra ngoài, bằng mảnh của tọa độ cầu và @eq:surf-sphere-normal.
2. Tính lưu số của $\mathbf{F}$ quanh đường tròn đơn vị trong mặt phẳng $xy$, ngược chiều kim đồng hồ, từ định nghĩa của tích phân đường.
3. Làm tương tự với nửa dưới của mặt cầu với pháp tuyến hướng ra ngoài, và giải thích vì sao tổng hai thông lượng bằng 0.
:::

::: exercise exr:sg-product-rules {level=2}
Cho $f$ và $g$ là các hàm và $\mathbf{F}$ là một trường vectơ, tất cả đều thuộc lớp $C^2$ trên một tập mở của $\mathbb{R}^3$.

1. Chứng minh hai quy tắc tích của @eq:sg-product-rules.
2. Dùng quy tắc thứ nhất để tính lại $\operatorname{div}(\mathbf{x}/\rho^3)$, với $\rho = \lVert \mathbf{x} \rVert$.
3. Chứng minh rằng $\operatorname{div}(f \nabla g) = \nabla f \cdot \nabla g + f \Delta g$.
:::

::: exercise exr:sg-volume-flux {level=2}
Dùng công thức @eq:sg-volume-flux.

1. Cho $E$ là khối ellipsoid $x^2/a^2 + y^2/b^2 + z^2/c^2 \le 1$, với mảnh $\mathbf{r}(\varphi, \theta) = (a \sin\varphi \cos\theta, \ b \sin\varphi \sin\theta, \ c \cos\varphi)$ trên $[0, \pi] \times [0, 2\pi]$. Chứng minh rằng $\mathbf{r} \cdot (\mathbf{r}_\varphi \times \mathbf{r}_\theta) = abc \sin\varphi$, và suy ra rằng $\operatorname{vol}(E) = \frac{4}{3} \pi abc$.
2. Tính thể tích của khối nón $\sqrt{x^2 + y^2} \le z \le h$ theo cùng cách, với @thm:gauss-general. Vì sao $\mathbf{x} \cdot \mathbf{n} = 0$ trên mặt bên cong?
:::

::: exercise exr:sg-box-compute {level=2 compute=true}
Dùng các hàm `FluxOut` và `DivIntegral` của các ví dụ, hoặc tự viết hàm của bạn.

1. Với $\mathbf{F} = (x^3, \ y^3, \ z^2)$ trên hộp $[0, 1] \times [0, 2] \times [0, 3]$, tính cả hai vế của @thm:gauss-box với $m = 5, 10, 20, 40$. Một vế là chính xác với mọi $m$. Vế nào, và vì sao? Sai số của vế kia phụ thuộc vào $m$ như thế nào?
2. Làm lại với $\mathbf{F} = (\sin(xy) + z, \ e^x \cos(y + z), \ x y z^2)$ trên $[-1, 1] \times [0, 1.5] \times [0.5, 2]$.
3. Tính cả hai vế cho trường nghịch đảo bình phương trên $[-1, 1]^3$, với một $m$ chẵn. Giải thích vì sao chúng không bằng nhau.
:::

::: exercise exr:sg-stokes-graph {level=3}
Bài tập này chứng minh @thm:stokes-patch cho một đồ thị theo con đường của Hankel. Cho $f$ thuộc lớp $C^2$ gần hình chữ nhật $R$, cho $S$ là đồ thị của $f$ trên $R$ với pháp tuyến hướng lên, và cho $\mathbf{F} = (P, Q, R_3)$ thuộc lớp $C^1$ gần $S$.

1. Dọc theo biên của $S$ ta có $dz = f_x \, dx + f_y \, dy$. Chứng minh rằng
$$ \oint_{\partial S} P \, dx + Q \, dy + R_3 \, dz = \int_{\partial R} (P + R_3 f_x) \, dx + (Q + R_3 f_y) \, dy , $$
trong đó $P$, $Q$ và $R_3$ được tính tại $(x, y, f(x, y))$.
2. Áp dụng định lý Green, và khai triển rot vô hướng bằng quy tắc dây chuyền. Chứng minh rằng các số hạng chứa $f_{xy}$ triệt tiêu nhau.
3. So sánh kết quả với thông lượng của $\operatorname{curl} \mathbf{F}$ cho bởi @eq:surf-graph-flux.
:::

::: exercise exr:sg-gauss-graphs {level=3}
Cho $D$ là một miền sơ cấp, cho $\varphi \le \psi$ thuộc lớp $C^1$ gần $D$, và cho $E$ là khối nằm giữa các đồ thị của chúng trên $D$. Đừng giả thiết rằng $E$ có các mô tả theo các hướng $x$ và $y$.

1. Cho $\boldsymbol{\gamma}(s) = (\gamma_1(s), \gamma_2(s))$ với $\alpha \le s \le \beta$ chạy dọc theo $\partial D$. Tham số hóa thành bên bởi $(s, z) \mapsto (\gamma_1(s), \gamma_2(s), z)$, và chứng minh rằng pháp tuyến của nó nằm ngang.
2. Chứng minh đầy đủ @eq:sg-gauss-third cho $E$.
3. Cho $E$ là khối nằm giữa $z = x^2 + y^2$ và $z = 2 - x^2 - y^2$. Tính cả hai vế của @eq:sg-gauss-third với $R = z$.
:::

::: exercise exr:sg-green-identities {level=3}
Cho $E$ là một khối như trong @thm:gauss-general, và cho $f$ và $g$ thuộc lớp $C^2$ trên một tập mở chứa $E$. Viết $\partial g / \partial n = \nabla g \cdot \mathbf{n}$ cho đạo hàm theo pháp tuyến hướng ra ngoài.

1. Chứng minh đẳng thức Green thứ nhất, $\iint_{\partial E} f \, \partial g / \partial n \, dS = \iiint_E (\nabla f \cdot \nabla g + f \Delta g) \, dV$.
2. Chứng minh đẳng thức Green thứ hai, $\iint_{\partial E} (f \, \partial g / \partial n - g \, \partial f / \partial n) \, dS = \iiint_E (f \Delta g - g \Delta f) \, dV$.
3. Cho $E$ liên thông, và cho $f$ điều hòa với $f = 0$ trên $\partial E$. Chứng minh rằng $f = 0$ trên $E$. Suy ra rằng hai hàm điều hòa có cùng giá trị trên $\partial E$ thì bằng nhau.
:::

::: exercise exr:sg-wire {level=3}
Một dây dẫn thẳng dài dọc theo trục $z$ mang một dòng điện. Sai khác một hằng số nhân, từ trường của nó là $\mathbf{B} = (-y, \ x, \ 0)/(x^2 + y^2)$ trên không gian bỏ đi trục $z$.

1. Chứng minh rằng $\operatorname{curl} \mathbf{B} = \mathbf{0}$, và lưu số của $\mathbf{B}$ quanh đường tròn đơn vị trong mặt phẳng $xy$, ngược chiều kim đồng hồ, bằng $2\pi$.
2. Cho $C$ là đường cong đóng $t \mapsto \big( (2 + \cos 3t) \cos t, \ (2 + \cos 3t) \sin t, \ \sin 3t \big)$, $0 \le t \le 2\pi$. Tìm một ánh xạ $\mathbf{r}(s, t)$ trên $[0, 1] \times [0, 2\pi]$ có ảnh tránh trục $z$, với $\mathbf{r}(0, t)$ nằm trên đường tròn đơn vị và $\mathbf{r}(1, t) = C(t)$.
3. Dùng @thm:stokes-patch để chứng minh rằng lưu số của $\mathbf{B}$ quanh $C$ bằng $2\pi$. Đây là định luật Ampère cho một dây dẫn thẳng.
:::

::: exercise exr:sg-gauss-lean {level=3 lean=true}
Mathlib chứng minh định lý divergence trên một hộp trong $\mathbb{R}^{n+1}$ dưới tên `MeasureTheory.integral_divergence_of_hasFDerivAt_off_countable` [@mathlib2026]. Trong phát biểu này, không gian là `Fin (n + 1) → ℝ`, hộp là `Set.Icc a b`, và trường là một hàm `f` duy nhất nhận giá trị trong `Fin (n + 1) → E`, cùng với đạo hàm `f'` của nó. Số hạng biên là một tổng theo các tọa độ `i` của hiệu các tích phân trên hai mặt vuông góc với `i`, được viết bằng `Fin.insertNth` và `Fin.succAbove`. Biến thể có dấu phẩy trên nhận một họ hàm, mỗi hàm cho một tọa độ. Các giả thiết cho phép một tập đếm được các điểm mà tại đó trường không có đạo hàm. Dùng định lý với $n = 2$ và tập rỗng các điểm xấu để phát biểu và chứng minh @thm:gauss-box trong Lean, cho một trường thuộc lớp $C^1$ trên toàn bộ $\mathbb{R}^3$.
:::

::: lean exr:sg-gauss-lean
:::

::: exercise exr:sg-gauss-charge {level=4 source=gauss1813}
Năm 1813, Gauss tính lực hút của một ellipsoid đặc bằng các tích phân trên mặt biên của nó, và ông đã chứng minh các trường hợp riêng của định lý divergence cho mục đích này [@gauss1813]. Bài tập này chứng minh định luật Gauss cho một điện tích phân bố liên tục, và cùng với nó là định lý của Newton rằng một hình cầu hút các điểm bên ngoài như thể khối lượng của nó tập trung tại tâm.

Cho $\rho$ liên tục trên $\mathbb{R}^3$ và bằng 0 bên ngoài một hình cầu $B$, và cho
$$ \mathbf{E}(\mathbf{x}) = \iiint_B \rho(\mathbf{y}) \, \frac{\mathbf{x} - \mathbf{y}}{\lVert \mathbf{x} - \mathbf{y} \rVert^3} \, dV(\mathbf{y}) \quad \text{với } \mathbf{x} \notin B . $$

1. Cho $W$ là một khối như trong @thm:gauss-general chứa $B$ ở bên trong, với $\partial W$ nằm ngoài $B$. Đổi thứ tự các tích phân, và dùng @prop:sg-gauss-law để chứng minh rằng $\iint_{\partial W} \mathbf{E} \cdot \mathbf{n} \, dS = 4\pi \iiint_B \rho \, dV$.
2. Cho $B$ là hình cầu bán kính $a$ tâm tại gốc tọa độ, và cho $\rho$ chỉ phụ thuộc vào $\lVert \mathbf{y} \rVert$. Chứng minh rằng một phép quay $T$ quanh gốc tọa độ biến $\mathbf{E}(\mathbf{x})$ thành $\mathbf{E}(T\mathbf{x})$. Suy ra rằng $\mathbf{E}(\mathbf{x}) = g(\lVert \mathbf{x} \rVert) \, \mathbf{x} / \lVert \mathbf{x} \rVert$ với một hàm $g$ nào đó.
3. Dùng các phần 1 và 2 với $W$ là một hình cầu bán kính $r > a$ để chứng minh rằng $\mathbf{E}(\mathbf{x}) = q \, \mathbf{x}/\lVert \mathbf{x} \rVert^3$ với $\lVert \mathbf{x} \rVert > a$, trong đó $q = \iiint_B \rho \, dV$ là tổng điện tích.
:::
