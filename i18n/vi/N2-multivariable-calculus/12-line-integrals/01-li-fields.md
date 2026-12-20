---
title: Trường vectơ và đường dòng
source: content/N2-multivariable-calculus/12-line-integrals/01-li-fields.md
source_hash: "73ba0ab1"
translator: agent
reviewed_by: ""
---

Một bản đồ thời tiết biểu diễn gió bằng những mũi tên nhỏ. Tại mỗi nơi, mũi tên chỉ hướng gió thổi, và độ dài của nó cho biết tốc độ. Bản đồ là một hàm gán một vectơ cho mỗi điểm của một miền. Lực hấp dẫn, dòng nước chảy trong một ống và gradient của nhiệt độ đều là những hàm cùng loại.

## Trường vectơ

::: definition def:vector-field (Trường vectơ)
Cho $U$ là một tập mở của $\mathbb{R}^n$. Một **trường vectơ** trên $U$ là một ánh xạ $\mathbf{F} \colon U \to \mathbb{R}^n$. Nó liên tục, hoặc thuộc lớp $C^1$, nếu ánh xạ $\mathbf{F}$ liên tục, hoặc thuộc lớp $C^1$.
:::

::: lean def:vector-field
:::

Ta vẽ một trường vectơ bằng các mũi tên của nó: tại một điểm $\mathbf{p}$ ta vẽ vectơ $\mathbf{F}(\mathbf{p})$ với gốc tại $\mathbf{p}$. Các mũi tên của một trường thực tế thường quá dài so với hình vẽ, nên ta vẽ $c \, \mathbf{F}(\mathbf{p})$ với một hệ số cố định $c > 0$ cho cả hình. Trong mặt phẳng ta viết $\mathbf{F} = (P, Q)$, với hai hàm $P, Q \colon U \to \mathbb{R}$, và trong không gian $\mathbf{F} = (P, Q, R)$.

Một trường vectơ và một ánh xạ $U \to \mathbb{R}^n$ là cùng một thứ. Cách gọi cho thấy ta nghĩ về ánh xạ như thế nào: một ánh xạ biến một điểm thành một điểm, còn một trường vectơ gắn một mũi tên vào mỗi điểm.

::: example ex:li-gallery (Bốn trường của mặt phẳng)
@fig:li-gallery cho thấy bốn trường trên $\mathbb{R}^2$.

1. Trường hằng $\mathbf{F} = (1, \frac12)$ có cùng một mũi tên tại mọi điểm, như một luồng gió đều.
2. Trường bán kính $\mathbf{F}(x, y) = (x, y)$ chỉ ra xa gốc tọa độ, và độ dài của nó là khoảng cách tới gốc tọa độ.
3. Trường quay $\mathbf{F}(x, y) = (-y, x)$ trực giao với trường bán kính, vì $(-y, x) \cdot (x, y) = 0$, và có cùng độ dài. Các mũi tên của nó quay ngược chiều kim đồng hồ quanh gốc tọa độ, như vận tốc của các điểm trên một bánh xe đang quay.
4. Trường $\mathbf{F}(x, y) = (x, -y)$ đẩy ra dọc theo trục $x$ và đẩy vào dọc theo trục $y$. Nó là gradient của $f(x, y) = \frac12 (x^2 - y^2)$.
:::

::: figure fig:li-gallery {fig=n2-vector-field-gallery width=1}
Bốn trường vectơ của mặt phẳng, mỗi trường được vẽ bằng các mũi tên $0.18 \, \mathbf{F}(\mathbf{p})$ trên một lưới các điểm $\mathbf{p}$. (a) Một trường hằng. (b) Trường bán kính $(x, y)$. (c) Trường quay $(-y, x)$. (d) Trường $(x, -y)$. Tại gốc tọa độ, các trường (b), (c) và (d) bằng 0, được biểu diễn bằng một chấm.
:::

Gradient của một hàm khả vi $f \colon U \to \mathbb{R}$ là một trường vectơ $\nabla f$ trên $U$. Theo @thm:gradient-steepest, các mũi tên của nó chỉ theo hướng mà $f$ tăng nhanh nhất, và theo @prop:chain-gradient-level-set chúng trực giao với các tập mức của $f$. Các trường gradient là chủ đề chính của @sec:li-gradient và @sec:li-conservative.

::: example ex:li-gravity (Trường hấp dẫn)
Một khối lượng $M$ tại gốc tọa độ của không gian hút một khối lượng $m$ tại điểm $\mathbf{x} \ne \mathbf{0}$ với lực
$$ \mathbf{F}(\mathbf{x}) = -\frac{G M m}{\lVert \mathbf{x} \rVert^3} \, \mathbf{x} , $$ {#eq:li-gravity}
trong đó $G$ là hằng số hấp dẫn. Đây là một trường vectơ thuộc lớp $C^1$ trên tập mở $\mathbb{R}^3 \setminus \{ \mathbf{0} \}$. Các mũi tên của nó chỉ về gốc tọa độ, và độ dài $GMm / \lVert \mathbf{x} \rVert^2$ của chúng giảm theo bình phương khoảng cách. Một trường có dạng $\mathbf{F}(\mathbf{x}) = g(\lVert \mathbf{x} \rVert) \, \mathbf{x} / \lVert \mathbf{x} \rVert$ là một trường xuyên tâm. Ở đây $g(r) = -GMm/r^2$.
:::

Không phải mọi quy tắc cho ra các vectơ đều là một trường vectơ theo nghĩa của @def:vector-field. Tiếp tuyến đơn vị của đường tròn đơn vị cho một vectơ tại mỗi điểm của đường tròn, nhưng đường tròn không phải là một tập mở, và quy tắc này không nói gì về các điểm khác của mặt phẳng. Trường quay mở rộng nó: trên đường tròn, $(-y, x)$ là tiếp tuyến đơn vị.

## Đường dòng

Thả một nút bần nhỏ xuống sông. Nó trôi theo dòng nước, nên tại mỗi thời điểm vận tốc của nó là vectơ của trường tại vị trí của nó.

::: definition def:flow-line (Đường dòng)
Cho $\mathbf{F}$ là một trường vectơ trên $U$. Một **đường dòng** của $\mathbf{F}$ là một đường cong $\boldsymbol{\gamma} \colon I \to U$ thuộc lớp $C^1$ trên một khoảng mở $I$ sao cho
$$ \boldsymbol{\gamma}'(t) = \mathbf{F}(\boldsymbol{\gamma}(t)) \quad \text{với mọi } t \in I . $$ {#eq:li-flow-line}
Các đường dòng cũng được gọi là các đường cong tích phân.
:::

Vậy một đường dòng là một nghiệm của một hệ phương trình vi phân. Trong mặt phẳng, với $\boldsymbol{\gamma} = (x, y)$, hệ là $x' = P(x, y)$, $y' = Q(x, y)$.

::: example ex:li-flow-rotation (Các đường dòng của trường quay)
Với $\mathbf{F} = (-y, x)$, hệ là $x' = -y$, $y' = x$. Đường cong $\boldsymbol{\gamma}(t) = (r\cos(t + t_0), \, r\sin(t + t_0))$ là một nghiệm, vì $x' = -r\sin(t + t_0) = -y$ và $y' = r\cos(t + t_0) = x$. Vậy các đường dòng là các đường tròn tâm tại gốc tọa độ, được đi ngược chiều kim đồng hồ với tốc độ góc 1, như trong @fig:li-flow-lines (a). Với $r = 0$, đường dòng đứng yên tại gốc tọa độ, nơi trường bằng 0.
:::

::: example ex:li-flow-saddle (Các đường dòng của một trường yên ngựa)
Với $\mathbf{F} = (x, -y)$, hệ là $x' = x$, $y' = -y$, với các nghiệm $x(t) = x_0 e^t$ và $y(t) = y_0 e^{-t}$. Tích $x(t) \, y(t) = x_0 y_0$ không đổi, nên mỗi đường dòng chạy dọc theo một nhánh của một hypebol $xy = c$, hoặc dọc theo một nửa trục khi $c = 0$. Các điểm đi vào dọc theo trục $y$ và đi ra dọc theo trục $x$ (@fig:li-flow-lines (b)).
:::

::: figure fig:li-flow-lines {fig=n2-flow-lines width=1}
Các đường dòng của hai trường, với các mũi tên của trường màu xám. (a) Với trường quay, các đường dòng là các đường tròn, được đi ngược chiều kim đồng hồ. (b) Với trường $(x, -y)$, chúng là các phần của các hypebol $xy = c$ và bốn nửa trục. Các đầu mũi tên chỉ hướng chuyển động. Tại gốc tọa độ cả hai trường bằng 0, và đường dòng đi qua đó đứng yên tại đó.
:::

Các đường dòng của một trường gradient $\nabla f$ là các đường dốc lên nhất của $f$. Dọc theo một đường như vậy, $(f \circ \boldsymbol{\gamma})'(t) = \nabla f(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t) = \lVert \nabla f(\boldsymbol{\gamma}(t)) \rVert^2 \ge 0$ theo quy tắc dây chuyền, nên $f$ tăng dọc theo đường dòng. Nước mưa chảy xuống một ngọn đồi dọc theo các đường dòng của $-\nabla h$, trong đó $h$ là độ cao.

::: remark rem:li-flow-existence (Các đường dòng có tồn tại không?)
Với một trường thuộc lớp $C^1$, có một đường dòng đi qua mỗi điểm, và hai đường dòng đi qua cùng một điểm tại cùng một thời điểm thì trùng nhau. Đây là định lý Picard và Lindelöf về phương trình vi phân, nằm ngoài phạm vi chương này. Ta không dùng nó: trong chương này các đường dòng giúp ta hình dung một trường, và trong mỗi ví dụ ta tìm chúng bằng một công thức.
:::

::: pitfall pit:li-flow-speed
Một đường dòng có vết và tốc độ của trường. Trường $2\mathbf{F}$ có cùng các đường dòng với $\mathbf{F}$ khi xem như các tập, nhưng chúng được đi nhanh gấp đôi. Vậy một hình vẽ các vết cho thấy hướng của trường, nhưng không cho thấy độ dài của nó. Trong @fig:li-flow-lines, các mũi tên của trường cho thấy độ dài.
:::

::: check chk:li-fields
1. Phác họa trường $\mathbf{F}(x, y) = (y, 0)$ và tìm các đường dòng của nó.
2. Chứng tỏ rằng $\boldsymbol{\gamma}(t) = (e^t, e^{2t})$ là một đường dòng của $\mathbf{F}(x, y) = (x, 2y)$. Vết của nó nằm trên đường cong nào?
3. Ba trong bốn trường của @ex:li-gallery là gradient. Tìm một hàm cho mỗi trường đó.
:::
