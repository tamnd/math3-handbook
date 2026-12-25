---
title: Grad, rot và div
source: content/N2-multivariable-calculus/15-stokes-gauss/07-sg-identities.md
source_hash: "0593d86d"
translator: agent
reviewed_by: ""
---

Ba toán tử của giải tích vectơ tạo thành một dãy. Gradient biến một hàm thành một trường vectơ, rot biến một trường vectơ thành một trường vectơ, và độ phân kỳ biến một trường vectơ thành một hàm:
$$ \text{hàm} \xrightarrow{\ \nabla \ } \text{trường vectơ} \xrightarrow{\ \operatorname{curl} \ } \text{trường vectơ} \xrightarrow{\ \operatorname{div} \ } \text{hàm} . $$
Hai bước liên tiếp luôn cho 0, như @fig:sg-vector-identities cho thấy.

::: figure fig:sg-vector-identities {fig=n2-vector-identities width=0.95}
Dãy grad, rot và div trong $\mathbb{R}^3$. Mỗi mũi tên là một toán tử. Hai mũi tên cong bên dưới dãy cho thấy các hợp thành $\operatorname{curl} \nabla$ và $\operatorname{div} \operatorname{curl}$, đều bằng 0. Bên trên dãy là các định lý thuộc về mỗi bước: định lý gradient cho đường cong, định lý Stokes cho mặt, và định lý Gauss cho khối.
:::

::: proposition prop:curl-grad-zero (Rot của một gradient bằng không)
Cho $f$ thuộc lớp $C^2$ trên một tập mở $U \subseteq \mathbb{R}^3$. Khi đó $\operatorname{curl} \nabla f = \mathbf{0}$ trên $U$.
:::

::: proof
Với $\nabla f = (f_x, f_y, f_z)$, tọa độ thứ nhất của rot là $\partial_y f_z - \partial_z f_y = f_{zy} - f_{yz}$. Nó bằng 0 theo định lý Schwarz (@thm:schwarz). Hai tọa độ còn lại tương tự, với các chữ cái được hoán vị vòng quanh.
:::

::: lean prop:curl-grad-zero
:::

::: proposition prop:div-curl-zero (Độ phân kỳ của một rot bằng không)
Cho $\mathbf{F} = (P, Q, R)$ thuộc lớp $C^2$ trên một tập mở $U \subseteq \mathbb{R}^3$. Khi đó $\operatorname{div} \operatorname{curl} \mathbf{F} = 0$ trên $U$.
:::

::: proof
Theo @eq:sg-curl,
$$ \operatorname{div} \operatorname{curl} \mathbf{F} = (R_{yx} - Q_{zx}) + (P_{zy} - R_{xy}) + (Q_{xz} - P_{yz}) . $$
Theo định lý Schwarz, sáu số hạng triệt tiêu nhau theo từng cặp.
:::

::: lean prop:div-curl-zero
:::

Hai đồng nhất thức này khớp với các định lý tích phân. Nếu $\mathbf{F} = \nabla f$, thì lưu số của $\mathbf{F}$ quanh mỗi đường cong đóng bằng 0 theo định lý gradient (@thm:gradient-theorem). Khi đó định lý Stokes nói rằng thông lượng của $\operatorname{curl} \mathbf{F}$ qua mỗi hình tròn nhỏ bằng 0, và vì vậy $\operatorname{curl} \mathbf{F} = \mathbf{0}$ theo @prop:sg-curl-circulation. Tương tự, @eq:sg-closed-curl nói rằng thông lượng của một rot ra khỏi mỗi mặt kín bằng 0, và khi đó @eq:sg-div-limit cho $\operatorname{div} \operatorname{curl} \mathbf{F} = 0$.

## Các câu hỏi ngược

Có phải mỗi trường có rot bằng không là một gradient? Có phải mỗi trường có độ phân kỳ bằng không là một rot? Trên một tập lồi, cả hai câu trả lời đều là có. Với rot, đó là @thm:poincare-lemma của Chương 12: một trường thuộc lớp $C^1$ với $\operatorname{curl} \mathbf{F} = \mathbf{0}$ trên một tập mở hình sao, chẳng hạn một tập lồi, là một gradient. Với độ phân kỳ, ta chứng minh điều đó trên một hình hộp. Một trường $\mathbf{A}$ với $\operatorname{curl} \mathbf{A} = \mathbf{G}$ là một **thế vectơ** của $\mathbf{G}$.

::: proposition prop:sg-vector-potential (Một thế vectơ trên một hình hộp) {lean="none: chứng minh cần lấy đạo hàm dưới dấu tích phân theo từng tọa độ, và chứng minh này dài"}
Cho $U$ là một hình hộp mở, cho $\mathbf{G} = (G_1, G_2, G_3)$ thuộc lớp $C^2$ trên $U$ với $\operatorname{div} \mathbf{G} = 0$, và cho $(x_0, y_0, z_0)$ là một điểm của $U$. Định nghĩa $\mathbf{A} = (A_1, A_2, 0)$ bởi
$$ A_1 = \int_{z_0}^{z} G_2(x, y, t) \, dt - \int_{y_0}^{y} G_3(x, s, z_0) \, ds , \qquad A_2 = -\int_{z_0}^{z} G_1(x, y, t) \, dt . $$
Khi đó $\operatorname{curl} \mathbf{A} = \mathbf{G}$ trên $U$.
:::

::: proof
Rot của $(A_1, A_2, 0)$ là $(-\partial_z A_2, \ \partial_z A_1, \ \partial_x A_2 - \partial_y A_1)$. Theo định lý cơ bản của giải tích, $-\partial_z A_2 = G_1$ và $\partial_z A_1 = G_2$, vì số hạng thứ hai của $A_1$ không phụ thuộc vào $z$. Với tọa độ thứ ba, ta lấy đạo hàm dưới dấu tích phân, theo @lem:tech-differentiate-under, áp dụng được vì $\mathbf{G}$ thuộc lớp $C^2$:
$$ \partial_x A_2 - \partial_y A_1 = -\int_{z_0}^{z} \big( \partial_x G_1 + \partial_y G_2 \big)(x, y, t) \, dt + G_3(x, y, z_0) . $$
Vì $\operatorname{div} \mathbf{G} = 0$, hàm dưới dấu tích phân bằng $-\partial_t G_3(x, y, t)$, nên tích phân bằng $G_3(x, y, z) - G_3(x, y, z_0)$, và tọa độ thứ ba bằng $G_3(x, y, z)$.
:::

Một thế vectơ không duy nhất. Nếu $\operatorname{curl} \mathbf{A} = \mathbf{G}$, thì cũng có $\operatorname{curl}(\mathbf{A} + \nabla f) = \mathbf{G}$ với mỗi $f$ thuộc lớp $C^2$, theo @prop:curl-grad-zero.

::: example ex:sg-potential-rotation (Một thế cho một trường hằng)
Cho $\mathbf{G} = (0, 0, 1)$ và $(x_0, y_0, z_0) = \mathbf{0}$. Công thức cho $A_1 = -y$ và $A_2 = 0$, nên $\mathbf{A} = (-y, 0, 0)$, và thật vậy $\operatorname{curl} \mathbf{A} = (0, 0, 0 - (-1)) = (0, 0, 1)$. Phép quay $\frac{1}{2}(-y, x, 0)$ của @ex:sg-rotation là một thế khác. Hai thế này khác nhau một lượng $\frac{1}{2}(y, x, 0) = \nabla(\frac{1}{2} x y)$.
:::

Trên các tập có lỗ, câu trả lời có thể là không. Trường góc quanh trục $z$ có rot $\mathbf{0}$ trên không gian bỏ đi trục, nhưng lưu số của nó quanh đường tròn đơn vị bằng $2\pi$, nên nó không phải là một gradient ở đó. Trường nghịch đảo bình phương $\mathbf{E}$ có độ phân kỳ 0 trên $\mathbb{R}^3 \setminus \{\mathbf{0}\}$. Nếu nó là một rot ở đó, thông lượng của nó ra khỏi mặt cầu đơn vị sẽ bằng 0 theo @eq:sg-closed-curl. Thông lượng đó bằng $4\pi$, nên $\mathbf{E}$ không phải là một rot trên $\mathbb{R}^3 \setminus \{\mathbf{0}\}$. Các lỗ của một tập quyết định câu hỏi nào trong số này có câu trả lời là có. Ý tưởng này dẫn đến đối đồng điều de Rham của tập G4.

## Toán tử Laplace và các quy tắc khác

Hợp thành $\operatorname{div} \nabla$ không bằng 0: nó là toán tử Laplace $\Delta f = f_{xx} + f_{yy} + f_{zz}$. Cùng với định lý Gauss, nó cho thông lượng của một gradient,
$$ \iint_{\partial E} \nabla f \cdot \mathbf{n} \, dS = \iiint_E \Delta f \, dV . $$ {#eq:sg-laplacian-flux}
Hàm dưới dấu tích phân $\nabla f \cdot \mathbf{n}$ ở vế trái là đạo hàm của $f$ theo hướng của pháp tuyến hướng ra ngoài. Vậy nếu $f$ điều hòa, độ dốc trung bình của $f$ ra khỏi mỗi mặt cầu bằng 0. Trong @exr:sg-green-identities, bạn suy ra các công thức Green từ công thức này.

Các toán tử cũng tuân theo các quy tắc tích, suy ra từ quy tắc tích cho đạo hàm riêng (@exr:sg-product-rules):
$$ \operatorname{div}(f \mathbf{F}) = \nabla f \cdot \mathbf{F} + f \operatorname{div} \mathbf{F} , \qquad \operatorname{curl}(f \mathbf{F}) = \nabla f \times \mathbf{F} + f \operatorname{curl} \mathbf{F} . $$ {#eq:sg-product-rules}

::: check chk:sg-identities
1. Kiểm chứng @prop:div-curl-zero với $\mathbf{F} = (x^2 y, \ y z^2, \ x z)$ bằng cách tính cả hai toán tử.
2. Dùng công thức của @prop:sg-vector-potential để tìm một thế vectơ của $\mathbf{G} = (y, z, x)$, với $(x_0, y_0, z_0) = \mathbf{0}$. Trước hết hãy kiểm tra rằng $\operatorname{div} \mathbf{G} = 0$.
:::
