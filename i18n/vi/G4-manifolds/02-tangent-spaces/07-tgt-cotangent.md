---
title: Đối vectơ
source: content/G4-manifolds/02-tangent-spaces/07-tgt-cotangent.md
source_hash: "44919388"
translator: agent
reviewed_by: ""
---

Một hàm trơn $f$ trên $M$ có vi phân $df_p \colon T_pM \to T_{f(p)}\mathbb{R}$ tại mỗi điểm. Không gian đích là một bản sao của $\mathbb{R}$, nên $df_p$ là một phiếm hàm tuyến tính trên $T_pM$. Các phiếm hàm tuyến tính trên các không gian tiếp xúc tạo thành một họ không gian thứ hai, quan trọng không kém họ thứ nhất. Chương 8 dựng các dạng vi phân từ chúng.

## Không gian đối tiếp xúc

::: definition def:tgt-cotangent-space (Không gian đối tiếp xúc)
**Không gian đối tiếp xúc** của $M$ tại $p$ là [[dual-space|không gian đối ngẫu]] $T_p^*M$ của $T_pM$, tức là không gian các ánh xạ tuyến tính $T_pM \to \mathbb{R}$ (@def:dual-space). Các phần tử của nó là **các đối vectơ** tại $p$.
:::

::: lean def:tgt-cotangent-space
:::

Với một hàm trơn $f$, đồng nhất $T_{f(p)}\mathbb{R}$ với $\mathbb{R}$ qua $c \, d/dt \mapsto c$. Khi đó $df_p$ trở thành đối vectơ
$$ df_p(v) = v(f) , \qquad v \in T_pM . $$ {#eq:tgt-df}
Thật vậy, $df_p(v)$ là đạo hàm tại một điểm $g \mapsto v(g \circ f)$, và hệ số của $d/dt$ trong nó là giá trị $v(f)$ của nó trên hàm tọa độ $t$ của $\mathbb{R}$. Vậy $df_p$ ghi lại các đạo hàm của $f$ theo mọi vectơ tiếp xúc tại $p$. Trong $\mathbb{R}^n$, $df_{\mathbf{a}}(\mathbf{v}) = \nabla f(\mathbf{a}) \cdot \mathbf{v}$: đối vectơ là hàng các đạo hàm riêng, tác động lên các vectơ cột.

::: proposition prop:tgt-dual-basis (Cơ sở đối ngẫu của một bản đồ) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $(x^i)$ là tọa độ của một bản đồ trơn tại $p$. Các đối vectơ $dx^1|_p, \dots, dx^n|_p$ tạo thành [[dual-basis|cơ sở đối ngẫu]] của cơ sở $\partial/\partial x^1|_p, \dots, \partial/\partial x^n|_p$ (@def:dual-basis). Với một hàm $f$ trơn gần $p$, và với mỗi đối vectơ $\omega \in T_p^*M$,
$$ df_p = \sum_{i=1}^n \frac{\partial f}{\partial x^i}(p) \, dx^i|_p , \qquad \omega = \sum_{i=1}^n \omega\Big( \frac{\partial}{\partial x^i}\Big|_p \Big) \, dx^i|_p . $$ {#eq:tgt-df-coordinates}
Nếu $(\tilde{x}^j)$ là tọa độ của một bản đồ thứ hai thì
$$ d\tilde{x}^j|_p = \sum_{i=1}^n \frac{\partial \tilde{x}^j}{\partial x^i}(p) \, dx^i|_p , \qquad \omega_i = \sum_{j=1}^n \frac{\partial \tilde{x}^j}{\partial x^i}(p) \, \tilde{\omega}_j , $$ {#eq:tgt-covector-change}
trong đó $\omega_i$ và $\tilde{\omega}_j$ là các thành phần của $\omega$ trong hai cơ sở đối ngẫu.
:::

::: proof
Theo @eq:tgt-df, $dx^i|_p(\partial/\partial x^j|_p) = \partial x^i/\partial x^j = \delta^i_j$. Vậy các $dx^i|_p$ tạo thành cơ sở đối ngẫu. Một phiếm hàm tuyến tính được xác định bởi các giá trị của nó trên một cơ sở, và điều này cho công thức thứ hai của @eq:tgt-df-coordinates. Công thức thứ nhất là trường hợp $\omega = df_p$, vì $df_p(\partial/\partial x^i|_p) = \partial f/\partial x^i(p)$ theo @eq:tgt-coordinate-vector. Công thức thứ nhất của @eq:tgt-covector-change là @eq:tgt-df-coordinates với $f = \tilde{x}^j$. Với công thức thứ hai, $\omega_i = \omega(\partial/\partial x^i|_p)$, và ta khai triển $\partial/\partial x^i|_p$ theo @eq:tgt-change-basis.
:::

Hãy so sánh hai quy tắc. Các thành phần của một vectơ tiếp xúc thay đổi theo @eq:tgt-change-components: các thành phần mới bằng ma trận Jacobi nhân với các thành phần cũ. Các thành phần của một đối vectơ thay đổi theo chiều ngược lại: các thành phần cũ bằng ma trận Jacobi chuyển vị nhân với các thành phần mới. Vì lý do này, vật lý gọi vectơ tiếp xúc là phản biến và đối vectơ là hiệp biến.

::: example ex:tgt-polar-covectors (Lại tọa độ cực)
Trên $\mathbb{R}^2$ bỏ đi một tia, với $r = \sqrt{x^2 + y^2}$ và $\theta$ là góc, @eq:tgt-df-coordinates cho
$$ dr = \frac{x \, dx + y \, dy}{r} , \qquad d\theta = \frac{-y \, dx + x \, dy}{r^2} . $$
Ta kiểm tra các hệ thức của cơ sở đối ngẫu với @ex:tgt-polar: $dr(\partial/\partial r) = (x\cos\theta + y\sin\theta)/r = 1$ và $d\theta(\partial/\partial r) = (-y\cos\theta + x\sin\theta)/r^2 = 0$. Đối vectơ $d\theta$ được xác định trên toàn mặt phẳng thủng bởi công thức này, dù bản thân $\theta$ thì không. Chương 10 chứng minh rằng không có hàm trơn $f$ nào trên mặt phẳng thủng có $df = d\theta$, và đây là ví dụ đầu tiên về đối đồng điều de Rham.
:::

::: example ex:tgt-height-covector (Vi phân của hàm độ cao)
Theo @ex:tgt-height-differential, trong bản đồ $\varphi_N$,
$$ dh = \frac{4u^1}{(s + 1)^2} \, du^1 + \frac{4u^2}{(s + 1)^2} \, du^2 , $$
chỉ bằng không tại $\mathbf{u} = \mathbf{0}$, tức là cực nam. Trong $\varphi_S$ nó chỉ bằng không tại cực bắc. Vậy $dh_p = 0$ đúng tại hai cực, nơi $h$ đạt giá trị nhỏ nhất và lớn nhất. Tại mọi điểm khác, $dh_p$ là một đối vectơ khác không có hạt nhân là tiếp tuyến của vĩ tuyến qua $p$.
:::

## Đối vectơ như một chồng đường thẳng

Một vectơ tiếp xúc là một mũi tên. Một đối vectơ được vẽ tốt nhất như một họ các đường thẳng song song. Trong $\mathbb{R}^2$, đối vectơ $\omega = a \, dx + b \, dy \ne 0$ có các đường mức $ax + by = k$ với $k \in \mathbb{Z}$. Số $\omega(\mathbf{v})$ đếm xem mũi tên $\mathbf{v}$ cắt qua bao nhiêu đường trong số này, có tính dấu. Một đối vectơ lớn hơn có các đường dày hơn. Với $df_p$, các đường là các đường mức của phần tuyến tính của $f$ tại $p$. Chúng là tiếp tuyến của các đường mức của $f$, với khoảng cách cho bởi tốc độ biến thiên của $f$. @fig:tgt-covector cho thấy một chồng như vậy với $f(x, y) = x^2 + 2y^2$.

::: figure fig:tgt-covector {fig=g4-tgt-covector width=1.0}
Đối vectơ như một chồng đường thẳng. (a) Các đường mức $f = 0.25k$ của $f(x, y) = x^2 + 2y^2$ gần điểm $p = (1, 0.5)$. (b) Đối vectơ $df_p = 2 \, dx + 2 \, dy$ được vẽ bằng các đường mức $2x + 2y = 0.25k$ của nó trong vùng gần $p$, cùng một vectơ tiếp xúc $\mathbf{v} = (0.25, 0.125)$ tại $p$ có điểm cuối nằm trên đường thứ ba kể từ đường qua $p$, vì $df_p(\mathbf{v}) = 0.75$.
:::

Hình ảnh này khớp với phép đổi tọa độ. Kéo giãn mặt phẳng $2$ lần theo phương $x$. Một mũi tên dài ra, và các thành phần của nó tăng $2$ lần. Một chồng đường thẳng thưa ra, và các thành phần của nó giảm $2$ lần. Số đường thẳng mà mũi tên cắt qua không đổi.

## Phân thớ đối tiếp xúc

::: definition def:tgt-cotangent-bundle (Phân thớ đối tiếp xúc)
**Phân thớ đối tiếp xúc** của $M$ là hợp rời $T^*M = \bigsqcup_{p \in M} T_p^*M$ của các không gian đối tiếp xúc, với phép chiếu $\pi(p, \omega) = p$. Với một bản đồ trơn $(U, (x^i))$, bản đồ tự nhiên của nó biến $\big( p, \sum_i \xi_i \, dx^i|_p \big)$ thành $(x^1(p), \dots, x^n(p), \xi_1, \dots, \xi_n)$.
:::

::: lean def:tgt-cotangent-bundle
:::

Chứng minh của @thm:tgt-tangent-bundle lại dùng được, từng chữ một. Thay đổi duy nhất là ánh xạ chuyển, bây giờ là
$$ (\mathbf{x}, \boldsymbol{\xi}) \mapsto \Big( \tau(\mathbf{x}), \, \big( D\tau(\mathbf{x})^{\mathsf T} \big)^{-1} \boldsymbol{\xi} \Big) , $$
theo @eq:tgt-covector-change. Nghịch đảo của một ma trận khả nghịch có các phần tử trơn cũng có các phần tử trơn, nên ánh xạ này trơn. Do đó $T^*M$ là một đa tạp trơn có số chiều $2n$, và $\pi$ trơn.

Không gian tiếp xúc $T_pM$ và không gian đối tiếp xúc $T_p^*M$ đều có số chiều $n$, nên chúng đẳng cấu. Nhưng không có đẳng cấu nào đến từ chính đa tạp, vì các quy tắc đổi tọa độ khác nhau. Một tích vô hướng trên mỗi không gian tiếp xúc cho một đẳng cấu như vậy, và Chương 7 gọi một cách chọn như thế là một mêtric Riemann.

Phân thớ đối tiếp xúc là không gian pha của cơ học cổ điển. Với một hệ có các vị trí tạo thành một đa tạp $M$, với tọa độ $q^i$, trạng thái là một vị trí cùng với một động lượng, và động lượng là một đối vectơ $\sum_i p_i \, dq^i$. Các phương trình Hamilton là một trường vectơ trên $T^*M$. Cuốn sách về cơ học cổ điển, C8, bắt đầu từ hình ảnh này.

::: check chk:tgt-cotangent
1. Tính $df_{(1, 2)}$ với $f(x, y) = x^2 y$, và tính giá trị của nó tại $\mathbf{v} = (1, -1)$.
2. Viết $dx$ theo $dr$ và $d\theta$.
3. Số chiều của $T^*_pM$ là bao nhiêu khi $M = SO(3)$? Khi $M = T^*S^2$?
:::
