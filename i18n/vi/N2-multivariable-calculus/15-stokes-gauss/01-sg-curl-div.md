---
title: Rot và độ phân kỳ
source: content/N2-multivariable-calculus/15-stokes-gauss/01-sg-curl-div.md
source_hash: "73231e98"
translator: agent
reviewed_by: ""
---

Trong chương này, một trường vectơ trong không gian là một ánh xạ $\mathbf{F} = (P, Q, R)$ từ một tập mở $U \subseteq \mathbb{R}^3$ vào $\mathbb{R}^3$. Trong mặt phẳng, Chương 13 cho hai hàm của một trường: rot vô hướng $Q_x - P_y$, đo sự xoay, và độ phân kỳ $P_x + Q_y$, đo sự loang ra. Trong không gian, độ phân kỳ vẫn là một hàm. Rot trở thành một vectơ, vì một chất lưu trong không gian có thể xoay quanh mỗi trục, và lượng xoay phụ thuộc vào trục.

## Hai định nghĩa

::: definition def:curl (Rot)
Cho $\mathbf{F} = (P, Q, R)$ là một trường vectơ thuộc lớp $C^1$ trên một tập mở $U \subseteq \mathbb{R}^3$. **Rot** của $\mathbf{F}$ là trường vectơ
$$ \operatorname{curl} \mathbf{F} = \Big( \frac{\partial R}{\partial y} - \frac{\partial Q}{\partial z}, \ \frac{\partial P}{\partial z} - \frac{\partial R}{\partial x}, \ \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \Big) \quad \text{trên } U . $$ {#eq:sg-curl}
:::

::: lean def:curl
:::

::: definition def:divergence (Độ phân kỳ)
Cho $\mathbf{F} = (F_1, \dots, F_n)$ là một trường vectơ thuộc lớp $C^1$ trên một tập mở $U \subseteq \mathbb{R}^n$. [Độ phân kỳ]{.idx} của $\mathbf{F}$ là hàm
$$ \operatorname{div} \mathbf{F} = \frac{\partial F_1}{\partial x_1} + \dots + \frac{\partial F_n}{\partial x_n} \quad \text{trên } U . $$
Với $\mathbf{F} = (P, Q, R)$ trong không gian, nó bằng $P_x + Q_y + R_z$.
:::

::: lean def:divergence
:::

Với $n = 2$, đây là độ phân kỳ của @def:divergence-plane. Tọa độ thứ ba của rot là rot vô hướng của @def:scalar-curl. Nói riêng, một trường phẳng $(P(x, y), Q(x, y))$, mở rộng thành trường $(P, Q, 0)$ trong không gian, có rot $(0, 0, Q_x - P_y)$: nó chỉ xoay quanh các trục thẳng đứng.

Có một quy tắc để nhớ cả hai công thức. Viết $\nabla = (\partial_x, \partial_y, \partial_z)$ như một vectơ có các tọa độ là các toán tử lấy đạo hàm riêng. Vectơ này là **toán tử nabla**. Khi đó
$$ \operatorname{div} \mathbf{F} = \nabla \cdot \mathbf{F} , \qquad \operatorname{curl} \mathbf{F} = \nabla \times \mathbf{F} = \det \begin{pmatrix} \mathbf{e}_1 & \mathbf{e}_2 & \mathbf{e}_3 \\ \partial_x & \partial_y & \partial_z \\ P & Q & R \end{pmatrix} , $$
trong đó định thức được khai triển theo hàng đầu tiên, như với tích có hướng trong A1, và $\partial_x$ nhân $Q$ nghĩa là $Q_x$. Với một hàm $f$, gradient là $\nabla f$. Nhiều sách viết $\nabla \cdot \mathbf{F}$ và $\nabla \times \mathbf{F}$ thay cho $\operatorname{div} \mathbf{F}$ và $\operatorname{curl} \mathbf{F}$.

::: example ex:sg-rotation (Một phép quay cứng)
Một vật rắn quay quanh trục $z$ với tốc độ góc $\omega$. Vận tốc của điểm $\mathbf{x} = (x, y, z)$ của nó là $\mathbf{F} = (-\omega y, \ \omega x, \ 0)$. Khi đó
$$ \operatorname{curl} \mathbf{F} = \big( 0 - 0, \ 0 - 0, \ \omega - (-\omega) \big) = (0, 0, 2\omega) , \qquad \operatorname{div} \mathbf{F} = 0 . $$
Rot hướng dọc theo trục quay, và độ dài của nó bằng hai lần tốc độ góc. Tổng quát, phép quay với vectơ vận tốc góc $\boldsymbol{\omega}$ có trường vận tốc $\boldsymbol{\omega} \times \mathbf{x}$, và rot của nó là $2\boldsymbol{\omega}$ (@exr:sg-compute).
:::

::: example ex:sg-radial (Các trường xuyên tâm)
Trường $\mathbf{F}(\mathbf{x}) = \mathbf{x}$ có $\operatorname{div} \mathbf{F} = 1 + 1 + 1 = 3$ và $\operatorname{curl} \mathbf{F} = \mathbf{0}$. Trường nghịch đảo bình phương $\mathbf{E}(\mathbf{x}) = \mathbf{x}/\lVert \mathbf{x} \rVert^3$ của @ex:surf-inverse-square xác định với $\mathbf{x} \ne \mathbf{0}$. Viết $\rho = \lVert \mathbf{x} \rVert$, sao cho $\partial \rho / \partial x = x/\rho$. Khi đó
$$ \frac{\partial}{\partial x} \Big( \frac{x}{\rho^3} \Big) = \frac{1}{\rho^3} - \frac{3x^2}{\rho^5} , $$
và điều tương tự đúng với $y$ và $z$. Tổng bằng $3/\rho^3 - 3(x^2 + y^2 + z^2)/\rho^5 = 0$. Vậy $\operatorname{div} \mathbf{E} = 0$ tại mỗi điểm $\mathbf{x} \ne \mathbf{0}$, và cũng có $\operatorname{curl} \mathbf{E} = \mathbf{0}$ tại đó.
:::

## Rot như mật độ lưu số

Đặt một bánh guồng nhỏ vào một chất lưu đang chuyển động tại điểm $\mathbf{p}$, với trục của nó dọc theo một vectơ đơn vị $\mathbf{n}$. Chất lưu đẩy lên các cánh guồng, và bánh xe quay khi lực đẩy ở một bên mạnh hơn ở bên kia. Trong @sec:sg-stokes-patch, ta chứng minh rằng
$$ \mathbf{n} \cdot \operatorname{curl} \mathbf{F}(\mathbf{p}) = \lim_{\rho \to 0} \frac{1}{\pi \rho^2} \oint_{C_\rho} \mathbf{F} \cdot d\mathbf{r} , $$ {#eq:sg-curl-limit}
trong đó $C_\rho$ là đường tròn bán kính $\rho$ quanh $\mathbf{p}$ trong mặt phẳng trực giao với $\mathbf{n}$. Đường tròn chạy ngược chiều kim đồng hồ khi nhìn từ đầu mút của $\mathbf{n}$. Vậy $\mathbf{n} \cdot \operatorname{curl} \mathbf{F}(\mathbf{p})$ là lưu số trên một đơn vị diện tích quanh trục $\mathbf{n}$, và bánh xe quay nhanh nhất khi trục của nó hướng dọc theo $\operatorname{curl} \mathbf{F}(\mathbf{p})$. Một trường có $\operatorname{curl} \mathbf{F} = \mathbf{0}$ trên $U$ là [không xoáy]{.idx}.

@fig:sg-curl-paddle so sánh hai trường cùng chảy quanh trục $z$. Các đường dòng không cho thấy rot. Trường xoáy của hình (b) chảy theo các đường tròn, nhưng nó không làm bánh xe quay.

::: figure fig:sg-curl-paddle {fig=n2-curl-paddle width=0.95}
Hai trường chảy theo các đường tròn quanh trục $z$, nhìn từ trên xuống, với một bánh guồng tại điểm $(1, 0, 0)$. (a) Phép quay cứng $(-y, x, 0)$ có rot $(0, 0, 2)$, và bánh xe quay ngược chiều kim đồng hồ, như mũi tên cong cho thấy. (b) Trường xoáy $(-y, x, 0)/(x^2 + y^2)$ nhanh hơn ở gần trục, và rot của nó bằng $\mathbf{0}$ ở xa trục. Chất lưu chuyển động nhanh hơn ở cánh trong so với cánh ngoài, nhưng các đường dòng cũng uốn cong quanh trục, và hai hiệu ứng triệt tiêu nhau: bánh xe không quay.
:::

## Độ phân kỳ như mật độ nguồn

Độ phân kỳ đo lượng chất lưu rời khỏi một miền nhỏ quanh một điểm. Cho $Q_h$ là hình lập phương cạnh $h$ có tâm $\mathbf{p}$. Trong @sec:sg-gauss-box, ta chứng minh rằng
$$ \operatorname{div} \mathbf{F}(\mathbf{p}) = \lim_{h \to 0} \frac{1}{h^3} \iint_{\partial Q_h} \mathbf{F} \cdot d\mathbf{S} , $$ {#eq:sg-div-limit}
trong đó $\partial Q_h$ có pháp tuyến hướng ra ngoài. Vậy độ phân kỳ là thông lượng ra trên một đơn vị thể tích. Nơi $\operatorname{div} \mathbf{F} > 0$, trường có một nguồn, nơi $\operatorname{div} \mathbf{F} < 0$, nó có một giếng, và một trường có $\operatorname{div} \mathbf{F} = 0$ trên $U$ là [không phân kỳ]{.idx}. @fig:sg-divergence-source cho thấy ba trường hợp.

::: figure fig:sg-divergence-source {fig=n2-divergence-source width=0.95}
Ba trường trong mặt phẳng $xy$ và một hình vuông nhỏ quanh điểm $(0.5, 0.5)$. (a) Trường $(x, y, 0)$ có độ phân kỳ 2: chất lưu rời khỏi hình vuông nhiều hơn đi vào. (b) Trường $(-x, -y, 0)$ có độ phân kỳ $-2$. (c) Phép quay $(-y, x, 0)$ có độ phân kỳ 0: chất lưu đi vào hình vuông qua hai cạnh và rời đi qua hai cạnh kia với cùng tốc độ.
:::

Trường nghịch đảo bình phương của @ex:sg-radial không phân kỳ, nhưng thông lượng của nó ra khỏi mỗi mặt cầu quanh gốc tọa độ bằng $4\pi$ theo @ex:surf-inverse-square. Không có mâu thuẫn nào. Trường không xác định tại gốc tọa độ, và nguồn của toàn bộ thông lượng nằm ở đó. Ta trở lại điều này trong @sec:sg-applications.

::: check chk:sg-curl-div
1. Tính rot và độ phân kỳ của $\mathbf{F} = (yz, \ xz, \ xy)$ và của $\mathbf{G} = (x^2, \ -2xy, \ z)$.
2. Cho $\mathbf{F} = (0, 0, f(x, y))$, với $f$ thuộc lớp $C^1$. Chứng minh rằng $\operatorname{curl} \mathbf{F} = (f_y, -f_x, 0)$, và vectơ này trực giao với $\nabla f$.
:::
