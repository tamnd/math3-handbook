---
title: Góc dọc theo một đường cong
source: content/G3-curves-and-surfaces/09-local-gauss-bonnet/01-lgb-angles.md
source_hash: "f8a527a7"
translator: agent
reviewed_by: ""
---

Định lý quay tiếp tuyến (@thm:gpc-hopf) đo góc của tiếp tuyến của một đường cong phẳng so với một hướng cố định. Trên một mặt không có hướng cố định nào. Trong mục này ta chọn một hướng như vậy trong một bản đồ: một trường vectơ tiếp xúc đơn vị $\mathbf{e}_1$, cùng một trường thứ hai $\mathbf{e}_2$ vuông góc với nó. Khi đó góc của một trường vectơ dọc theo một đường cong so với $\mathbf{e}_1$ có đạo hàm, và đạo hàm này tách thành hai phần. Một phần là đạo hàm hiệp biến của trường. Phần kia chỉ phụ thuộc vào hệ khung và vận tốc của đường cong, và trong @sec:lgb-theorem định lý Green biến nó thành tích phân của độ cong Gauss.

## Hệ khung của một bản đồ

Cho $S$ là một mặt định hướng với ánh xạ Gauss $\mathbf{N}$ (@def:gmap-gauss-map). Một bản đồ $\mathbf{x} \colon U \to S$ là một [bản đồ dương]{.idx} khi pháp tuyến bản đồ @eq:rsf-chart-normal của nó là $\mathbf{N}$. Nếu $U$ liên thông, một bản đồ là dương hoặc trở thành dương khi ta đổi chỗ $u$ và $v$. Trên một bản đồ dương đặt
$$ \mathbf{e}_1 = \frac{\mathbf{x}_u}{\sqrt{E}} , \qquad \mathbf{e}_2 = \mathbf{N} \times \mathbf{e}_1 , $$ {#eq:lgb-frame}
xem như các hàm của $(u, v)$. Chúng là các vectơ tiếp xúc đơn vị trơn với $\mathbf{e}_1 \cdot \mathbf{e}_2 = 0$ và $\mathbf{e}_1 \times \mathbf{e}_2 = \mathbf{N}$. Vectơ $\mathbf{e}_2$ là vectơ mà quá trình Gram-Schmidt tạo ra từ $\mathbf{x}_v$, vì
$$ \mathbf{x}_v \cdot \mathbf{e}_2 = \mathbf{x}_v \cdot (\mathbf{N} \times \mathbf{e}_1) = \mathbf{N} \cdot (\mathbf{e}_1 \times \mathbf{x}_v) = \frac{\lVert \mathbf{x}_u \times \mathbf{x}_v \rVert}{\sqrt{E}} = \frac{\sqrt{EG - F^2}}{\sqrt{E}} > 0 . $$
Các đạo hàm của $\mathbf{e}_1$ không có phần nào dọc theo $\mathbf{e}_1$, vì $\mathbf{e}_1$ là một vectơ đơn vị. Các phần dọc theo $\mathbf{e}_2$ của chúng là hai hàm
$$ a = (\mathbf{e}_1)_u \cdot \mathbf{e}_2 , \qquad b = (\mathbf{e}_1)_v \cdot \mathbf{e}_2 , $$ {#eq:lgb-connection}
cho biết $\mathbf{e}_1$ quay về phía $\mathbf{e}_2$ nhanh đến đâu dọc theo hai họ đường tọa độ. Chúng chỉ phụ thuộc vào dạng cơ bản thứ nhất. Thật vậy, $(\mathbf{e}_1)_u$ là $\mathbf{x}_{uu}/\sqrt{E}$ cộng một bội của $\mathbf{x}_u$, và $\mathbf{x}_u \cdot \mathbf{e}_2 = 0$. Với $\mathbf{e}_2 = (E\mathbf{x}_v - F\mathbf{x}_u)/\sqrt{E(EG - F^2)}$ và các công thức $\mathbf{x}_{uu} \cdot \mathbf{x}_u = \frac12 E_u$, $\mathbf{x}_{uu} \cdot \mathbf{x}_v = F_u - \frac12 E_v$ và $\mathbf{x}_{uv} \cdot \mathbf{x}_u = \frac12 E_v$, $\mathbf{x}_{uv} \cdot \mathbf{x}_v = \frac12 G_u$, ta được
$$ a = \frac{2EF_u - EE_v - FE_u}{2E\sqrt{EG - F^2}} , \qquad b = \frac{EG_u - FE_v}{2E\sqrt{EG - F^2}} . $$ {#eq:lgb-ab}
Với tọa độ trực giao, khi $F = 0$, điều này là $a = -E_v/(2\sqrt{EG})$ và $b = G_u/(2\sqrt{EG})$.

## Góc của một trường

Chương 8 định nghĩa đạo hàm hiệp biến $D\mathbf{w}/dt$ của một trường vectơ tiếp xúc $\mathbf{w}$ dọc theo một đường cong trên $S$ là phần tiếp xúc của $\mathbf{w}'$. Ta cần một sự kiện về nó. Nếu $\mathbf{w}$ là một trường đơn vị thì $\mathbf{w}' \cdot \mathbf{w} = 0$, nên $D\mathbf{w}/dt$ là một bội của $\mathbf{N} \times \mathbf{w}$, vectơ tiếp xúc đơn vị vuông góc với $\mathbf{w}$ về phía bên trái của nó. Hệ số là giá trị đại số
$$ \Big[ \frac{D\mathbf{w}}{dt} \Big] = \mathbf{w}' \cdot (\mathbf{N} \times \mathbf{w}) . $$ {#eq:lgb-algebraic}
Nó cho biết $\mathbf{w}$ quay sang trái trong mặt nhanh đến đâu, và nó bằng $0$ với một trường song song. Với tiếp tuyến đơn vị $\boldsymbol{\alpha}'$ của một đường cong có độ dài cung $s$, nó là độ cong trắc địa $\kappa_g$ của đường cong.

Cho $\boldsymbol{\alpha}(t) = \mathbf{x}(u(t), v(t))$ là một đường cong khả vi trong $\mathbf{x}(U)$, và cho $\mathbf{w}$ là một trường tiếp xúc đơn vị khả vi dọc theo nó. Ánh xạ $t \mapsto (\mathbf{w} \cdot \mathbf{e}_1, \ \mathbf{w} \cdot \mathbf{e}_2)$ đi vào đường tròn đơn vị, nên theo @thm:gpc-lifting nó có một hàm góc $\psi$ (@def:gpc-angle-function), và
$$ \mathbf{w} = \cos\psi \, \mathbf{e}_1 + \sin\psi \, \mathbf{e}_2 . $$ {#eq:lgb-angle}
Hàm $\psi$ khả vi, vì nó là tích phân của $w_1 w_2' - w_2 w_1'$ với hai tọa độ $w_1$ và $w_2$, như trong chứng minh của @prop:gpc-angle-derivative. Ta gọi $\psi$ là một góc của $\mathbf{w}$ so với $\mathbf{e}_1$. Hai góc như vậy sai khác nhau một bội hằng của $2\pi$. @fig:lgb-frame cho thấy hệ khung và một trường dọc theo một đường cong.

::: figure fig:lgb-frame {fig=g3-lgb-frame width=0.8}
Hệ khung $\mathbf{e}_1$, $\mathbf{e}_2$ (các mũi tên đậm) của bản đồ $\mathbf{x}(u, v) = (u, v, \frac14(u^2 - v^2))$ tại bốn điểm của một đường cong, và một trường đơn vị $\mathbf{w}$ dọc theo đường cong (các mũi tên màu). Tại mỗi điểm, $\psi$ là góc từ $\mathbf{e}_1$ đến $\mathbf{w}$ trong mặt phẳng tiếp xúc.
:::

::: lemma lem:lgb-frame (Bổ đề hệ khung) {lean="none: thư viện này chỉ có phần 1 tại một điểm, chưa có phần 2 với độ cong"}
Cho $\mathbf{x} \colon U \to S$ là một bản đồ dương với hệ khung @eq:lgb-frame và các hàm $a$ và $b$ của @eq:lgb-connection.

1. Cho $\boldsymbol{\alpha}(t) = \mathbf{x}(u(t), v(t))$ là một đường cong khả vi, $\mathbf{w}$ là một trường tiếp xúc đơn vị khả vi dọc theo nó và $\psi$ là một góc của $\mathbf{w}$ so với $\mathbf{e}_1$. Khi đó
$$ \Big[ \frac{D\mathbf{w}}{dt} \Big] = \psi' + a\,u' + b\,v' . $$ {#eq:lgb-frame-derivative}
2. Các hàm $a$ và $b$ thỏa mãn
$$ b_u - a_v = -K\sqrt{EG - F^2} . $$ {#eq:lgb-frame-curvature}
:::

::: proof
1. Dọc theo $\boldsymbol{\alpha}$ các vectơ của hệ khung là các hàm của $t$, với $\mathbf{e}_1' = (\mathbf{e}_1)_u u' + (\mathbf{e}_1)_v v'$. Vậy $\mathbf{e}_1' \cdot \mathbf{e}_2 = a u' + b v'$. Từ $\mathbf{e}_1 \cdot \mathbf{e}_2 = 0$ ta được $\mathbf{e}_2' \cdot \mathbf{e}_1 = -(a u' + b v')$, và $\mathbf{e}_1' \cdot \mathbf{e}_1 = \mathbf{e}_2' \cdot \mathbf{e}_2 = 0$. Đạo hàm của @eq:lgb-angle là
$$ \mathbf{w}' = \psi' \big( -\sin\psi \, \mathbf{e}_1 + \cos\psi \, \mathbf{e}_2 \big) + \cos\psi \, \mathbf{e}_1' + \sin\psi \, \mathbf{e}_2' , $$
và $\mathbf{N} \times \mathbf{w} = -\sin\psi \, \mathbf{e}_1 + \cos\psi \, \mathbf{e}_2$. Tích vô hướng của hai vectơ này là
$$ \psi' + \cos^2\psi \, (\mathbf{e}_1' \cdot \mathbf{e}_2) - \sin^2\psi \, (\mathbf{e}_2' \cdot \mathbf{e}_1) = \psi' + a u' + b v' . $$
2. Bản đồ trơn, nên $(\mathbf{e}_1)_{uv} = (\mathbf{e}_1)_{vu}$, và các đạo hàm của @eq:lgb-connection cho
$$ b_u - a_v = (\mathbf{e}_1)_v \cdot (\mathbf{e}_2)_u - (\mathbf{e}_1)_u \cdot (\mathbf{e}_2)_v . $$
Viết mỗi đạo hàm trong hệ khung $\mathbf{e}_1$, $\mathbf{e}_2$, $\mathbf{N}$. Vectơ $(\mathbf{e}_1)_v$ không có phần dọc theo $\mathbf{e}_1$, và $(\mathbf{e}_2)_u$ không có phần dọc theo $\mathbf{e}_2$. Vậy tích vô hướng của chúng là tích các phần dọc theo $\mathbf{N}$ của chúng, và điều tương tự đúng cho tích thứ hai. Vì $\mathbf{e}_i \cdot \mathbf{N} = 0$, phần dọc theo $\mathbf{N}$ của $(\mathbf{e}_i)_u$ là $-\mathbf{e}_i \cdot \mathbf{N}_u$, và tương tự với $v$. Vậy
$$ b_u - a_v = (\mathbf{e}_1 \cdot \mathbf{N}_v)(\mathbf{e}_2 \cdot \mathbf{N}_u) - (\mathbf{e}_1 \cdot \mathbf{N}_u)(\mathbf{e}_2 \cdot \mathbf{N}_v) = -\det \begin{pmatrix} \mathbf{e}_1 \cdot \mathbf{N}_u & \mathbf{e}_1 \cdot \mathbf{N}_v \\ \mathbf{e}_2 \cdot \mathbf{N}_u & \mathbf{e}_2 \cdot \mathbf{N}_v \end{pmatrix} . $$
Ma trận này là ma trận của ánh xạ tuyến tính $(\xi, \eta) \mapsto d\mathbf{N}(\xi\mathbf{x}_u + \eta\mathbf{x}_v)$ trong cơ sở $\mathbf{e}_1$, $\mathbf{e}_2$. Nó là tích $AB$ của ma trận $A$ của $d\mathbf{N}_{\mathbf{p}}$ trong cơ sở này và ma trận $B$ có các cột là $\mathbf{x}_u$ và $\mathbf{x}_v$ trong cơ sở này. Bây giờ $\det A = \det(-W_{\mathbf{p}}) = K$ theo @def:gcv-gauss-curvature, và
$$ \det B = (\mathbf{x}_u \cdot \mathbf{e}_1)(\mathbf{x}_v \cdot \mathbf{e}_2) - (\mathbf{x}_v \cdot \mathbf{e}_1)(\mathbf{x}_u \cdot \mathbf{e}_2) = (\mathbf{x}_u \times \mathbf{x}_v) \cdot (\mathbf{e}_1 \times \mathbf{e}_2) = \sqrt{EG - F^2} , $$
vì $\mathbf{e}_1 \times \mathbf{e}_2 = \mathbf{N}$ và bản đồ là dương.
:::

Theo @eq:lgb-ab vế trái của @eq:lgb-frame-curvature chỉ phụ thuộc vào $E$, $F$ và $G$. Vậy bổ đề cho một chứng minh thứ hai rằng $K$ chỉ phụ thuộc vào dạng cơ bản thứ nhất, tức Theorema Egregium của Chương 7. Với tọa độ đẳng nhiệt, khi $E = G = \lambda^2$ và $F = 0$, @eq:lgb-ab cho $a = -\lambda_v/\lambda$ và $b = \lambda_u/\lambda$, và @eq:lgb-frame-curvature trở thành
$$ K = -\frac{\Delta \log\lambda}{\lambda^2} , \qquad \Delta = \frac{\partial^2}{\partial u^2} + \frac{\partial^2}{\partial v^2} , $$ {#eq:lgb-isothermal}
công thức của $K$ trong tọa độ đẳng nhiệt ở Chương 7.

## Hai trường, và độ cong trắc địa

Phần 1 của bổ đề so sánh một trường với hệ khung. Hai trường dọc theo cùng một đường cong có thể được so sánh mà không cần hệ khung. Cho $\mathbf{v}$ và $\mathbf{w}$ là các trường tiếp xúc đơn vị dọc theo một đường cong. Một hàm khả vi $\varphi$ với
$$ \mathbf{w} = \cos\varphi \, \mathbf{v} + \sin\varphi \, (\mathbf{N} \times \mathbf{v}) $$
là một góc từ $\mathbf{v}$ đến $\mathbf{w}$.

::: theorem thm:lgb-angle-derivative (Đạo hàm của góc giữa hai trường)
Cho $\mathbf{v}$ và $\mathbf{w}$ là các trường tiếp xúc đơn vị khả vi dọc theo một đường cong trên một mặt định hướng, và cho $\varphi$ là một góc khả vi từ $\mathbf{v}$ đến $\mathbf{w}$. Khi đó
$$ \Big[ \frac{D\mathbf{w}}{dt} \Big] - \Big[ \frac{D\mathbf{v}}{dt} \Big] = \frac{d\varphi}{dt} . $$ {#eq:lgb-angle-derivative}
:::

::: proof
Ta chứng minh định lý cho một đường cong nằm trong ảnh của một bản đồ dương, và @exr:lgb-angle-derivative cho một chứng minh không dùng bản đồ. Cho $\psi$ là một góc của $\mathbf{v}$ so với $\mathbf{e}_1$. Khi đó $\mathbf{N} \times \mathbf{v} = -\sin\psi \, \mathbf{e}_1 + \cos\psi \, \mathbf{e}_2$, và các công thức cộng cho $\mathbf{w} = \cos(\psi + \varphi)\,\mathbf{e}_1 + \sin(\psi + \varphi)\,\mathbf{e}_2$. Vậy $\psi + \varphi$ là một góc của $\mathbf{w}$ so với $\mathbf{e}_1$. Theo @eq:lgb-frame-derivative hai giá trị đại số là $(\psi + \varphi)' + au' + bv'$ và $\psi' + au' + bv'$, và hiệu của chúng là $\varphi'$.
:::

::: lean thm:lgb-angle-derivative
:::

Nếu $\mathbf{v}$ song song, định lý nói rằng $[D\mathbf{w}/dt]$ là tốc độ quay của $\mathbf{w}$ so với một trường song song. Lấy $\mathbf{w}$ là tiếp tuyến đơn vị $\boldsymbol{\alpha}'$ của một đường cong có độ dài cung $s$, và cho $\varphi$ là một góc của $\boldsymbol{\alpha}'$ so với $\mathbf{e}_1$. Khi đó @eq:lgb-frame-derivative cho
$$ \kappa_g = \frac{d\varphi}{ds} + a\frac{du}{ds} + b\frac{dv}{ds} . $$ {#eq:lgb-kappa-g}
Trong bản đồ mặt phẳng $\mathbf{x}(u, v) = (u, v, 0)$ hệ khung là hằng, $a = b = 0$, và @eq:lgb-kappa-g chính là @prop:gpc-angle-derivative: độ cong trắc địa của một đường cong phẳng là độ cong có dấu của nó. Với một trường song song $\mathbf{w}$, cùng bổ đề đó cho
$$ \psi' = -(a u' + b v') . $$ {#eq:lgb-parallel}

::: example ex:lgb-latitude (Các vĩ tuyến của mặt cầu)
Cho $\mathbf{x}(u, v) = (\cos v\cos u, \ \cos v\sin u, \ \sin v)$ là mặt cầu đơn vị theo kinh độ $u$ và vĩ độ $v$, với $-\pi/2 < v < \pi/2$. Pháp tuyến bản đồ của nó là $\mathbf{x}$, pháp tuyến hướng ra ngoài, và $E = \cos^2 v$, $F = 0$, $G = 1$. Theo @eq:lgb-ab, $a = \sin v$ và $b = 0$. Vectơ $\mathbf{e}_1$ của hệ khung chỉ về hướng đông và $\mathbf{e}_2$ chỉ về hướng bắc.

Chạy vĩ tuyến $v = v_0$ về hướng đông với tốc độ đơn vị, nên $u = s/\cos v_0$. Tiếp tuyến của nó là $\mathbf{e}_1$, nên $\varphi = 0$, và @eq:lgb-kappa-g cho $\kappa_g = \sin v_0/\cos v_0 = \tan v_0$. Xích đạo là một đường trắc địa, còn các vĩ tuyến khác quay về phía cực gần hơn. Một trường song song dọc theo vĩ tuyến có $\psi' = -\sin v_0 \, u'$ theo @eq:lgb-parallel. Sau một vòng quanh vĩ tuyến, khi $u$ chạy từ $0$ đến $2\pi$, góc của nó so với hướng đông đã thay đổi một lượng $-2\pi\sin v_0$. Ở bán cầu bắc một trường song song quay sang phải so với hướng đông, và trên xích đạo nó không quay.
:::

Chương 8 tìm ra cùng góc quay của một trường song song quanh một vĩ tuyến từ mặt nón tiếp xúc với mặt cầu dọc theo vĩ tuyến đó. Trong @sec:lgb-holonomy ta sẽ thấy $2\pi\sin v_0$ bằng $2\pi$ trừ diện tích của chỏm cầu ở phía bắc vĩ tuyến.

::: check chk:lgb-angles
1. Cho $\mathbf{x}(r, \theta) = (r\cos\theta, \ r\sin\theta, \ 0)$ là mặt phẳng trong tọa độ cực, với $r > 0$. Tìm $\mathbf{e}_1$, $\mathbf{e}_2$, $a$ và $b$.
2. Dùng @eq:lgb-kappa-g với bản đồ của phần 1 để tìm $\kappa_g$ của đường tròn $r = r_0$ chạy ngược chiều kim đồng hồ.
3. Chứng minh từ @eq:lgb-algebraic rằng $[D(-\mathbf{w})/dt] = [D\mathbf{w}/dt]$.
:::
