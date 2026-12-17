---
title: Lời giải
source: content/N2-multivariable-calculus/15-stokes-gauss/solutions.md
source_hash: "dde7a1a7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sg-curl-div
1. $\operatorname{curl} \mathbf{F} = (x - x, \ y - y, \ z - z) = \mathbf{0}$ và $\operatorname{div} \mathbf{F} = 0$. Thực ra $\mathbf{F} = \nabla(xyz)$. Với $\mathbf{G}$ ta được $\operatorname{curl} \mathbf{G} = (0 - 0, \ 0 - 0, \ -2y - 0) = (0, 0, -2y)$ và $\operatorname{div} \mathbf{G} = 2x - 2x + 1 = 1$.
2. Với $F_1 = F_2 = 0$ và $F_3 = f$, @eq:sg-curl cho $(f_y - 0, \ 0 - f_x, \ 0 - 0) = (f_y, -f_x, 0)$. Tích vô hướng của nó với $\nabla f = (f_x, f_y, 0)$ là $f_y f_x - f_x f_y = 0$.
:::

::: answer chk:sg-stokes-patch
1. $\operatorname{curl} \mathbf{F} = (0, 0, 2)$ và $\mathbf{r}_\varphi \times \mathbf{r}_\theta = \sin\varphi \, \mathbf{r}$, nên thông lượng bằng $\int_0^{2\pi} \int_0^{\pi/2} 2 \cos\varphi \sin\varphi \, d\varphi \, d\theta = 2\pi$. Cạnh $\varphi = 0$ được biến thành cực bắc, tại đó $\mathbf{r}_\theta = \mathbf{0}$, nên nó cho 0. Các cạnh $\theta = 0$ và $\theta = 2\pi$ được biến thành cùng một nửa kinh tuyến, chạy theo hai chiều ngược nhau, nên chúng triệt tiêu nhau. Cạnh $\varphi = \pi/2$ là xích đạo, chạy theo chiều $\theta$ tăng, và tại đó $\oint -y \, dx + x \, dy = 2\pi$.
2. $\mathbf{r}_u = (0, 1, 0)$ và $\mathbf{r}_v = (1, 0, 0)$, nên $\mathbf{r}_u \times \mathbf{r}_v = (0, 0, -1)$. Biên của hình vuông lần lượt đi qua $(0, 0, 0)$, $(0, 1, 0)$, $(1, 1, 0)$ và $(1, 0, 0)$ theo thứ tự này, tức là theo chiều kim đồng hồ khi nhìn từ trên xuống. Khi nhìn từ dưới lên, từ đầu mút của pháp tuyến, nó ngược chiều kim đồng hồ, đúng như quy tắc bàn tay phải đòi hỏi.
:::

::: answer chk:sg-stokes-surface
1. Cái hộp là một mặt kín, nên @eq:sg-closed-curl cho 0 với mọi trường thuộc lớp $C^1$. Không cần tính trường.
2. Tại $(1, 0, 0)$ pháp tuyến là $\mathbf{e}_1$. Trên đường tròn đáy mặt nằm ở phía trên, nên $\mathbf{e}_1 \times \mathbf{v}$ phải hướng lên, và $\mathbf{v} = \mathbf{e}_2$: đường tròn đáy chạy ngược chiều kim đồng hồ khi nhìn từ trên xuống. Trên đường tròn nắp $\mathbf{e}_1 \times \mathbf{v}$ phải hướng xuống, nên $\mathbf{v} = -\mathbf{e}_2$ và đường tròn nắp chạy theo chiều kim đồng hồ khi nhìn từ trên xuống.
:::

::: answer chk:sg-gauss
1. $\operatorname{div} \mathbf{F} = y + z + x$, và mỗi số hạng trong ba số hạng có tích phân bằng $1/2$ trên hình lập phương, nên thông lượng bằng $3/2$.
2. Trên mặt nằm trong mặt phẳng $x = 0$ các điểm có $x = 0$ và pháp tuyến là $-\mathbf{e}_1$, nên $\mathbf{x} \cdot \mathbf{n} = -x = 0$. Điều tương tự đúng trên các mặt nằm trong các mặt phẳng $y = 0$ và $z = 0$: vectơ vị trí nằm trong mặt đó. Trên mặt $x + y + z = 1$ ta có $\mathbf{n} = (1, 1, 1)/\sqrt{3}$ và $\mathbf{x} \cdot \mathbf{n} = 1/\sqrt{3}$. Mặt này là một tam giác đều có cạnh $\sqrt{2}$ và diện tích $\sqrt{3}/2$. Vậy thể tích bằng $\frac{1}{3} \cdot \frac{1}{\sqrt{3}} \cdot \frac{\sqrt{3}}{2} = \frac{1}{6}$.
:::

::: answer chk:sg-general
1. Bằng định lý Gauss: $\operatorname{div} \mathbf{F} = 3$, nên thông lượng bằng $3 \cdot \frac{4\pi}{3}(27 - 1) = 104\pi$. Tính trực tiếp: trên mặt cầu ngoài $\mathbf{F} \cdot \mathbf{n} = 3$ và diện tích là $36\pi$, cho $108\pi$. Trên mặt cầu trong, pháp tuyến hướng ra ngoài của $E$ hướng về gốc tọa độ, nên $\mathbf{F} \cdot \mathbf{n} = -1$ và diện tích là $4\pi$, cho $-4\pi$. Tổng bằng $104\pi$.
2. Có. Gốc tọa độ không nằm trong hộp, nên $\mathbf{E}$ thuộc lớp $C^1$ trên một tập mở chứa hộp, và $\operatorname{div} \mathbf{E} = 0$ ở đó. @thm:gauss-box cho thông lượng bằng 0.
:::

::: answer chk:sg-applications
1. Tổng thông lượng ra khỏi hình lập phương bằng $4\pi q$ theo @prop:sg-gauss-law. Sáu mặt bằng nhau và điện tích nằm ở tâm, nên mỗi mặt nhận cùng một thông lượng, $4\pi q/6 = 2\pi q/3$.
2. $\operatorname{div} \mathbf{u} = 1 + 1 - 2 = 0$. Với $\rho$ hằng, phương trình liên tục @eq:sg-continuity trở thành $\rho \operatorname{div} \mathbf{u} = 0$, và điều này đúng. Vậy câu trả lời là có.
:::

::: answer chk:sg-identities
1. $\operatorname{curl} \mathbf{F} = (0 - 2yz, \ 0 - z, \ 0 - x^2) = (-2yz, \ -z, \ -x^2)$. Độ phân kỳ của nó là $0 + 0 + 0 = 0$.
2. $\operatorname{div} \mathbf{G} = 0 + 0 + 0 = 0$. Công thức cho $A_1 = \int_0^z t \, dt - \int_0^y x \, ds = z^2/2 - xy$ và $A_2 = -\int_0^z y \, dt = -yz$. Khi đó $\operatorname{curl}(A_1, A_2, 0) = (0 + y, \ z - 0, \ 0 + x) = (y, z, x)$.
:::

## Bài tập

::: solution exr:sg-compute
1. $\operatorname{curl} \mathbf{F} = (0 - y, \ 0 - z, \ 0 - x) = (-y, -z, -x)$ và $\operatorname{div} \mathbf{F} = y + z + x$.
2. $\operatorname{curl} \mathbf{F} = (0, \ 0, \ e^x \cos y - e^x \cos y) = \mathbf{0}$ và $\operatorname{div} \mathbf{F} = e^x \sin y - e^x \sin y + 1 = 1$.
3. $\boldsymbol{\omega} \times \mathbf{x} = (\omega_2 z - \omega_3 y, \ \omega_3 x - \omega_1 z, \ \omega_1 y - \omega_2 x)$. Thành phần thứ nhất của rot là $\partial_y(\omega_1 y - \omega_2 x) - \partial_z(\omega_3 x - \omega_1 z) = 2\omega_1$, và hai thành phần còn lại suy ra theo cùng cách, nên $\operatorname{curl} \mathbf{F} = 2\boldsymbol{\omega}$. Độ phân kỳ bằng 0, vì thành phần thứ $i$ không chứa $x_i$. Đây là @ex:sg-rotation cho mỗi trục.
4. $\partial \rho / \partial x = x/\rho$, nên $\partial_x (f(\rho) x) = f'(\rho) x^2/\rho + f(\rho)$. Tổng theo ba tọa độ là $\operatorname{div} \mathbf{F} = \rho f'(\rho) + 3 f(\rho)$. Thành phần thứ nhất của rot là $\partial_y(f z) - \partial_z(f y) = f' (yz - zy)/\rho = 0$, và do đó $\operatorname{curl} \mathbf{F} = \mathbf{0}$. Độ phân kỳ bằng 0 khi và chỉ khi $\rho f' + 3f = 0$. Nhân với $\rho^2$: điều này là $(\rho^3 f)' = 0$, nên $f = c/\rho^3$, tức là trường nghịch đảo bình phương và các bội của nó.
:::

::: solution exr:sg-gauss-flux
1. $\operatorname{div} \mathbf{F} = 3(x^2 + y^2 + z^2)$. Trong tọa độ cầu, tích phân trên hình cầu bằng $\int_0^1 3\rho^2 \cdot 4\pi \rho^2 \, d\rho = 12\pi/5$.
2. $\operatorname{div} \mathbf{F} = 3$ và thể tích bằng 6, nên thông lượng bằng 18.
3. $\operatorname{div} \mathbf{F} = 0 + 0 + 0 = 0$, nên thông lượng bằng 0.
4. $\operatorname{div} \mathbf{F} = 3$ và thể tích bằng $2\pi$, nên thông lượng bằng $6\pi$.
:::

::: solution exr:sg-stokes-plane
1. $(\mathbf{e}_2 - \mathbf{e}_1) \times (\mathbf{e}_3 - \mathbf{e}_2) = (-1, 1, 0) \times (0, -1, 1) = (1, 1, 1)$. Biên quay ngược chiều kim đồng hồ quanh vectơ này, nên $\mathbf{n} = (1, 1, 1)/\sqrt{3}$.
2. $\operatorname{curl} \mathbf{F} = (1, 1, 1)$, nên $\operatorname{curl} \mathbf{F} \cdot \mathbf{n} = \sqrt{3}$. Tam giác có diện tích $\sqrt{3}/2$, và lưu số bằng $\sqrt{3} \cdot \sqrt{3}/2 = 3/2$.
3. Với $\mathbf{r}(t) = (1 - t, \ t, \ 0)$ ta được $\mathbf{F} = (0, \ 1 - t, \ t)$ và $\mathbf{r}' = (-1, 1, 0)$, nên tích phân bằng $\int_0^1 (1 - t) \, dt = 1/2$. Ánh xạ $(x, y, z) \mapsto (z, x, y)$ biến $\mathbf{e}_1$ thành $\mathbf{e}_2$, $\mathbf{e}_2$ thành $\mathbf{e}_3$ và $\mathbf{e}_3$ thành $\mathbf{e}_1$, và $\mathbf{F}$ không đổi qua ánh xạ này. Vậy ba cạnh cho cùng một tích phân, và tổng bằng $3/2$.
:::

::: solution exr:sg-orientation
1. Tại $(1, 0, 0)$ pháp tuyến hướng ra ngoài là $\mathbf{e}_1$ và mặt nằm ở phía dưới, nên $\mathbf{e}_1 \times \mathbf{v} = -\mathbf{e}_3$ và $\mathbf{v} = -\mathbf{e}_2$. Đường tròn chạy theo chiều kim đồng hồ.
2. Tại $(1, 0, 0)$ vectơ $-\mathbf{e}_3 \times \mathbf{v}$ phải hướng về tâm, tức là $-\mathbf{e}_1$. Điều này cho $\mathbf{v} = -\mathbf{e}_2$, và đường tròn chạy theo chiều kim đồng hồ.
3. Đường tròn ngoài chạy ngược chiều kim đồng hồ và đường tròn trong chạy theo chiều kim đồng hồ, như với một miền có lỗ trong Chương 13.
4. Pháp tuyến hướng lên, và biên là đường tròn $x^2 + y^2 = 1$ ở độ cao 1. Nó chạy ngược chiều kim đồng hồ.
:::

::: solution exr:sg-inverse-square
1. Gốc tọa độ không nằm trong hình cầu, nên $\mathbf{E}$ thuộc lớp $C^1$ gần hình cầu và có độ phân kỳ bằng 0 ở đó. Thông lượng bằng 0 theo @thm:gauss-general.
2. Hình lập phương chứa gốc tọa độ. Theo @prop:sg-gauss-law với một điện tích $q = 1$, thông lượng bằng $4\pi$. Do tính đối xứng, sáu mặt nhận các phần bằng nhau, nên mỗi mặt nhận $2\pi/3$.
3. Trên mặt $z = 1$ pháp tuyến là $\mathbf{e}_3$ và $\mathbf{E} \cdot \mathbf{n} = (x^2 + y^2 + 1)^{-3/2}$. Vậy $\int_{-1}^{1} \int_{-1}^{1} (x^2 + y^2 + 1)^{-3/2} \, dx \, dy = 2\pi/3$, theo phần 2.
4. Ellipsoid chứa gốc tọa độ, nên thông lượng bằng $4\pi$, như trong phần 2.
:::

::: solution exr:sg-hemisphere
1. $(0, 0, 1) \cdot \sin\varphi \, \mathbf{r} = \sin\varphi \cos\varphi$, và $\int_0^{2\pi} \int_0^{\pi/2} \sin\varphi \cos\varphi \, d\varphi \, d\theta = 2\pi \cdot \frac{1}{2} = \pi$.
2. Trên đường tròn $\mathbf{r}(t) = (\cos t, \sin t, 0)$, nên $\mathbf{F} = (0, \cos t, \cos t \sin t)$ và $\mathbf{r}' = (-\sin t, \cos t, 0)$. Tích phân bằng $\int_0^{2\pi} \cos^2 t \, dt = \pi$.
3. Trên nửa dưới $\varphi$ chạy từ $\pi/2$ đến $\pi$, và $\int_{\pi/2}^{\pi} \sin\varphi \cos\varphi \, d\varphi = -1/2$. Thông lượng bằng $-\pi$. Hai nửa hợp thành mặt cầu đơn vị, một mặt kín, nên tổng bằng 0 theo @eq:sg-closed-curl. Một cách nhìn khác: các định hướng cảm sinh trên xích đạo từ hai nửa ngược chiều nhau, nên hai tích phân đường triệt tiêu nhau.
:::

::: solution exr:sg-product-rules
1. Theo quy tắc tích, $\partial_i(f F_i) = (\partial_i f) F_i + f \partial_i F_i$. Cộng theo $i$ ta được quy tắc thứ nhất. Thành phần thứ nhất của $\operatorname{curl}(f\mathbf{F})$ là
$$ \partial_y(f F_3) - \partial_z(f F_2) = (f_y F_3 - f_z F_2) + f(\partial_y F_3 - \partial_z F_2) , $$
và đó là thành phần thứ nhất của $\nabla f \times \mathbf{F} + f \operatorname{curl} \mathbf{F}$. Các thành phần còn lại suy ra theo cùng cách.
2. Với $f = \rho^{-3}$ ta có $\nabla f = -3\rho^{-4} \, \mathbf{x}/\rho = -3\rho^{-5} \mathbf{x}$, và $\operatorname{div} \mathbf{x} = 3$. Vậy $\operatorname{div}(\rho^{-3} \mathbf{x}) = -3\rho^{-5} \rho^2 + 3\rho^{-3} = 0$.
3. Áp dụng quy tắc thứ nhất cho $\mathbf{F} = \nabla g$, và dùng $\operatorname{div} \nabla g = \Delta g$.
:::

::: solution exr:sg-volume-flux
1. $\mathbf{r}_\varphi = (a \cos\varphi \cos\theta, \ b \cos\varphi \sin\theta, \ -c \sin\varphi)$ và $\mathbf{r}_\theta = (-a \sin\varphi \sin\theta, \ b \sin\varphi \cos\theta, \ 0)$. Tích có hướng của chúng là $(bc \sin^2\varphi \cos\theta, \ ac \sin^2\varphi \sin\theta, \ ab \sin\varphi \cos\varphi)$, vectơ này hướng ra khỏi $E$. Tích vô hướng với $\mathbf{r}$ là $abc \sin^3\varphi + abc \sin\varphi \cos^2\varphi = abc \sin\varphi$. Vậy $\operatorname{vol}(E) = \frac{1}{3} \int_0^{2\pi} \int_0^\pi abc \sin\varphi \, d\varphi \, d\theta = \frac{4}{3} \pi abc$.
2. Mặt bên cong là ảnh của $\mathbf{r}(s, \theta) = (s \cos\theta, \ s \sin\theta, \ s)$, và $\mathbf{x} = s \, \mathbf{r}_s$ tiếp xúc với nó. Vậy $\mathbf{x} \cdot \mathbf{n} = 0$ ở đó. Trên hình tròn ở đỉnh $\mathbf{n} = \mathbf{e}_3$ và $\mathbf{x} \cdot \mathbf{n} = h$, và hình tròn này có diện tích $\pi h^2$. Thể tích bằng $\frac{1}{3} h \cdot \pi h^2 = \pi h^3/3$.
:::

::: solution exr:sg-box-compute
1. Vế thông lượng cho 48 với mọi $m$. Trên các mặt có $x$ không đổi, hàm dưới dấu tích phân là $F_1 = x^3$, một hằng số, và điều tương tự đúng với các mặt còn lại, nên công thức trung điểm trên các mặt không có sai số. Độ phân kỳ $3x^2 + 3y^2 + 2z$ không phải là hằng, và công thức trung điểm lấy tích phân $x^2$ trên một ô có bề rộng $h$ với sai số $h^3/12$. Cộng lại trên toàn hộp, điều này cho giá trị $48 - 7.5/m^2$: 47.7, 47.925, 47.98125 và 47.9953125. Sai số giảm 4 lần khi $m$ tăng gấp đôi.
2. Cả hai vế dần tới $3(1 - \cos 1.5) - (e - e^{-1})(2 \sin 2 - \sin 3.5 - \sin 0.5) \approx -1.18428$. Tích phân của độ phân kỳ cho khoảng $-1.15778$, $-1.17763$, $-1.18262$ và $-1.18386$, và vế thông lượng có các sai số cùng cỡ. Cả hai sai số giảm như $1/m^2$.
3. Vế thông lượng dần tới $4\pi \approx 12.566$, nhưng tích phân của độ phân kỳ gần bằng 0, vì độ phân kỳ bằng 0 tại mỗi trung điểm. Trường không thuộc lớp $C^1$ tại gốc tọa độ, nên @thm:gauss-box không áp dụng được. Toàn bộ thông lượng đến từ điện tích điểm tại gốc tọa độ, mà không trung điểm nào nhìn thấy.
:::

## Gợi ý

::: hint exr:sg-stokes-graph
1. Thay $\mathbf{r}(t) = (x(t), y(t), f(x(t), y(t)))$ vào tích phân đường; khi đó $z' = f_x x' + f_y y'$.
2. Đặt $p(x, y) = P + R_3 f_x$ và $q(x, y) = Q + R_3 f_y$. Khi đó $q_x = Q_x + Q_z f_x + (R_{3,x} + R_{3,z} f_x) f_y + R_3 f_{yx}$, và $p_y$ cũng như vậy với $x$ và $y$ đổi chỗ cho nhau. Định lý Schwarz (@thm:schwarz) loại bỏ $R_3 f_{xy}$.
3. Bạn sẽ được $q_x - p_y = -(R_{3,y} - Q_z) f_x - (P_z - R_{3,x}) f_y + (Q_x - P_y)$, chính là $\operatorname{curl} \mathbf{F} \cdot (-f_x, -f_y, 1)$.
:::

::: hint exr:sg-gauss-graphs
1. Pháp tuyến của thành bên là $(\gamma_2', -\gamma_1', 0)$ hoặc vectơ đối của nó, và do đó thành phần thứ ba của nó bằng 0.
2. Chứng minh của @thm:gauss-elementary cho thành phần thứ ba chỉ dùng mô tả theo hướng $z$. Hãy viết nó ra đầy đủ với thành bên của phần 1.
3. $D$ là hình tròn đơn vị. Cả hai vế đều bằng $\pi$: thể tích là $\iint_D (2 - 2r^2) \, dA = \pi$, mặt trên cho $\iint_D (2 - r^2) \, dA = 3\pi/2$ và mặt dưới cho $-\iint_D r^2 \, dA = -\pi/2$.
:::

::: hint exr:sg-green-identities
1. Áp dụng @thm:gauss-general cho $f \nabla g$, và dùng phần 3 của @exr:sg-product-rules.
2. Đổi chỗ $f$ và $g$ trong phần 1 rồi trừ.
3. Dùng phần 1 với $g = f$. Khi đó $\iiint_E \lVert \nabla f \rVert^2 \, dV = 0$, nên $\nabla f = \mathbf{0}$ trên $E$, và $f$ là hằng trên tập liên thông $E$. Với hai hàm điều hòa, áp dụng điều này cho hiệu của chúng.
:::

::: hint exr:sg-wire
1. Đây là trường góc của Chương 13 (@eq:green-angle-field) với thành phần thứ ba bằng 0.
2. Lấy $\mathbf{r}(s, t) = \big( (1 + s(1 + \cos 3t)) \cos t, \ (1 + s(1 + \cos 3t)) \sin t, \ s \sin 3t \big)$. Khoảng cách từ nó đến trục $z$ ít nhất bằng 1.
3. Rot bằng $\mathbf{0}$ gần ảnh, nên thông lượng bằng 0. Các cạnh $t = 0$ và $t = 2\pi$ của hình chữ nhật được biến thành cùng một đường cong, chạy theo hai chiều ngược nhau. Cạnh $s = 1$ cho lưu số quanh $C$, và cạnh $s = 0$ cho số đối của lưu số quanh đường tròn.
:::

::: hint exr:sg-gauss-lean
Lấy `f x = ![F₁ x, F₂ x, F₃ x]` với `f' x = fderiv ℝ f x` và tập xấu `s = ∅`. Khi đó `∑ i, f' x (e i) i` là độ phân kỳ. Giả thiết liên tục suy ra từ `ContDiff.continuous`, giả thiết đạo hàm suy ra từ `ContDiff.differentiable` và `DifferentiableAt.hasFDerivAt`, và tính khả tích suy ra từ `ContinuousOn.integrableOn_Icc`.
:::

::: hint exr:sg-gauss-charge
1. Với $\mathbf{y} \in B$ cố định, thông lượng trong của $(\mathbf{x} - \mathbf{y})/\lVert \mathbf{x} - \mathbf{y} \rVert^3$ ra khỏi $\partial W$ bằng $4\pi$ theo @prop:sg-gauss-law. Hàm dưới dấu tích phân liên tục trên tập compact $\partial W \times B$, nên có thể đổi thứ tự các tích phân.
2. Thế $\mathbf{y} = T\mathbf{z}$ vào tích phân cho $\mathbf{E}(T\mathbf{x})$, với $\lvert \det T \rvert = 1$ và $\rho(T\mathbf{z}) = \rho(\mathbf{z})$. Sau đó dùng các phép quay giữ cố định $\mathbf{x}$: vectơ $\mathbf{E}(\mathbf{x})$ được giữ cố định bởi tất cả các phép quay đó, nên nó nằm trên đường thẳng đi qua $\mathbf{x}$.
3. Thông lượng ra khỏi mặt cầu bán kính $r$ bằng $4\pi r^2 g(r)$. Phần 1 cho $4\pi q$, nên $g(r) = q/r^2$.
:::
