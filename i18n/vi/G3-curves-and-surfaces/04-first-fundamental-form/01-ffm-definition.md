---
title: "Dạng cơ bản thứ nhất"
source: content/G3-curves-and-surfaces/04-first-fundamental-form/01-ffm-definition.md
source_hash: "a560ecbc"
translator: agent
reviewed_by: ""
---

Một mặt thừa hưởng tích trong của $\mathbb{R}^3$ trên mỗi mặt phẳng tiếp xúc. Trong một bản đồ, tích trong này trở thành một ma trận $2 \times 2$ gồm các hàm, và mọi phép đo của chương này đều đến từ nó.

## Dạng và các hệ số của nó

Mặt phẳng tiếp xúc $T_{\mathbf{p}}S$ của @def:rsf-tangent-plane là một mặt phẳng đi qua $\mathbf{0}$ trong $\mathbb{R}^3$, nên [[inner-product|tích trong]] $\langle \mathbf{w}_1, \mathbf{w}_2 \rangle = \mathbf{w}_1 \cdot \mathbf{w}_2$ của $\mathbb{R}^3$ thu hẹp được lên nó.

::: definition def:ffm-first-fundamental-form (Dạng cơ bản thứ nhất)
Cho $S$ là một mặt chính quy và $\mathbf{p} \in S$. **Dạng cơ bản thứ nhất** của $S$ tại $\mathbf{p}$ là [[quadratic-form|dạng toàn phương]] $I_{\mathbf{p}}(\mathbf{w}) = \langle \mathbf{w}, \mathbf{w} \rangle = \lVert \mathbf{w} \rVert^2$ trên $T_{\mathbf{p}}S$.
:::

::: lean def:ffm-first-fundamental-form
:::

Dạng $I_{\mathbf{p}}$ xác định tích trong trên $T_{\mathbf{p}}S$ bởi $2\langle \mathbf{w}_1, \mathbf{w}_2 \rangle = I_{\mathbf{p}}(\mathbf{w}_1 + \mathbf{w}_2) - I_{\mathbf{p}}(\mathbf{w}_1) - I_{\mathbf{p}}(\mathbf{w}_2)$. Ta gọi cả hai là dạng cơ bản thứ nhất.

Cho $\mathbf{x} \colon U \to S$ là một tham số hóa với $\mathbf{x}(u, v) = \mathbf{p}$. Theo @thm:rsf-tangent-plane, mỗi $\mathbf{w} \in T_{\mathbf{p}}S$ bằng $a\,\mathbf{x}_u + b\,\mathbf{x}_v$ với đúng một cặp $(a, b)$, và
$$ I_{\mathbf{p}}(a\,\mathbf{x}_u + b\,\mathbf{x}_v) = E a^2 + 2F ab + G b^2 , \qquad E = \langle \mathbf{x}_u, \mathbf{x}_u \rangle , \quad F = \langle \mathbf{x}_u, \mathbf{x}_v \rangle , \quad G = \langle \mathbf{x}_v, \mathbf{x}_v \rangle . $$ {#eq:ffm-efg}
Ba hàm trơn $E$, $F$, $G$ trên $U$ là **các hệ số của dạng cơ bản thứ nhất** trong bản đồ $\mathbf{x}$. Dưới dạng ma trận,
$$ I_{\mathbf{p}}(\mathbf{w}) = \begin{pmatrix} a & b \end{pmatrix} M \begin{pmatrix} a \\ b \end{pmatrix} , \qquad M = \begin{pmatrix} E & F \\ F & G \end{pmatrix} = J^{\mathsf{T}} J , $$ {#eq:ffm-matrix}
trong đó $J$ là ma trận $3 \times 2$ với các cột $\mathbf{x}_u$ và $\mathbf{x}_v$. Các cột này độc lập, nên $M$ [[positive-definite|xác định dương]]. Định thức của nó là
$$ EG - F^2 = \lVert \mathbf{x}_u \rVert^2 \lVert \mathbf{x}_v \rVert^2 - \langle \mathbf{x}_u, \mathbf{x}_v \rangle^2 = \lVert \mathbf{x}_u \times \mathbf{x}_v \rVert^2 > 0 . $$ {#eq:ffm-gram}
Đẳng thức ở giữa là đồng nhất thức Lagrange cho [[cross-product|tích có hướng]]. @exr:ffm-lean kiểm tra nó trong Lean. Các sách cổ điển viết dạng này là $ds^2 = E\,du^2 + 2F\,du\,dv + G\,dv^2$, bình phương độ dài của một bước nhỏ $(du, dv)$ trong các tham số.

## Các ví dụ đầu tiên

::: example ex:ffm-plane (Mặt phẳng và mặt trụ)
1. Bản đồ $\mathbf{x}(u, v) = \mathbf{p}_0 + u\,\mathbf{e}_1 + v\,\mathbf{e}_2$ của một mặt phẳng, với $\mathbf{e}_1$, $\mathbf{e}_2$ trực chuẩn, có $E = 1$, $F = 0$, $G = 1$.
2. Mặt phẳng trong [[polar-coordinates|tọa độ cực]], $\mathbf{x}(r, \theta) = (r\cos\theta, r\sin\theta, 0)$ với $r > 0$, có $\mathbf{x}_r = (\cos\theta, \sin\theta, 0)$ và $\mathbf{x}_\theta = (-r\sin\theta, r\cos\theta, 0)$. Vậy $E = 1$, $F = 0$ và $G = r^2$.
3. Mặt trụ $\mathbf{x}(u, v) = (\cos u, \sin u, v)$ có $\mathbf{x}_u = (-\sin u, \cos u, 0)$ và $\mathbf{x}_v = (0, 0, 1)$. Vậy $E = 1$, $F = 0$, $G = 1$, giống như với mặt phẳng.
:::

Cùng một mặt có các hệ số khác nhau trong các bản đồ khác nhau, như mặt phẳng cho thấy. Hai mặt khác nhau có thể có cùng các hệ số, như mặt phẳng và mặt trụ cho thấy. @sec:ffm-isometries giải thích sự kiện thứ hai.

::: example ex:ffm-sphere (Mặt cầu)
Bản đồ @eq:rsf-spherical theo kinh độ $\theta$ và vĩ độ $\varphi$ có $\mathbf{x}_\theta = (-\cos\varphi\sin\theta, \cos\varphi\cos\theta, 0)$ và $\mathbf{x}_\varphi = (-\sin\varphi\cos\theta, -\sin\varphi\sin\theta, \cos\varphi)$. Vậy
$$ E = \cos^2\varphi , \qquad F = 0 , \qquad G = 1 . $$ {#eq:ffm-sphere}
Một bước $d\varphi$ dọc theo một kinh tuyến có độ dài $d\varphi$, và một bước $d\theta$ dọc theo một vĩ tuyến có độ dài $\cos\varphi\,d\theta$, vì vĩ tuyến là một đường tròn bán kính $\cos\varphi$. Bản đồ chiếu nổi @eq:rsf-stereo-inverse có $E = G = 4/(1 + u^2 + v^2)^2$ và $F = 0$ theo @eq:rsf-stereo-metric.
:::

## Mặt tròn xoay, mặt đinh ốc và mặt dây xích

::: proposition prop:ffm-revolution (Mặt tròn xoay)
Bản đồ @eq:rsf-revolution của một mặt tròn xoay với đường cong sinh $(f(v), g(v))$ có
$$ E = f^2 , \qquad F = 0 , \qquad G = f'^2 + g'^2 . $$
Nếu đường cong sinh có tốc độ đơn vị thì $G = 1$.
:::

::: proof
Ta có $\mathbf{x}_u = (-f\sin u, f\cos u, 0)$ và $\mathbf{x}_v = (f'\cos u, f'\sin u, g')$. Vậy $E = f^2$, $F = -ff'\sin u\cos u + ff'\sin u\cos u = 0$ và $G = f'^2 + g'^2$.
:::

::: lean prop:ffm-revolution
:::

Mặt cầu là trường hợp $f = \cos v$, $g = \sin v$, và [[torus|mặt xuyến]] với $f = A + R\cos v$ và $g = R\sin v$ có $E = (A + R\cos v)^2$, $F = 0$ và $G = R^2$.

::: example ex:ffm-catenoid (Mặt dây xích và mặt đinh ốc)
Mặt dây xích $\mathbf{x}(u, v) = (\cosh v\cos u, \cosh v\sin u, v)$ là mặt tròn xoay với $f = \cosh v$ và $g = v$. Theo @prop:ffm-revolution, nó có $E = \cosh^2 v$, $F = 0$ và $G = \sinh^2 v + 1 = \cosh^2 v$.

Mặt đinh ốc của @ex:rsf-ruled với $c = 1$ và tham số $\sinh v$ thay cho $v$ là $\mathbf{y}(u, v) = (\sinh v\cos u, \sinh v\sin u, u)$. Nó có
$$ \mathbf{y}_u = (-\sinh v\sin u, \ \sinh v\cos u, \ 1) , \qquad \mathbf{y}_v = (\cosh v\cos u, \ \cosh v\sin u, \ 0) . $$
Vậy $E = \sinh^2 v + 1 = \cosh^2 v$, $F = 0$ và $G = \cosh^2 v$. Hai bản đồ có cùng các hệ số.
:::

## Đổi bản đồ

Cho $\bar{\mathbf{x}} = \mathbf{x} \circ \boldsymbol{\phi}$ là một bản đồ thứ hai, trong đó $\boldsymbol{\phi}(\bar u, \bar v) = (u, v)$ là phép đổi tham số của @thm:rsf-change-of-parameters với [[jacobian-matrix|ma trận Jacobi]] $D\boldsymbol{\phi}$. Quy tắc dây chuyền cho $\bar J = J\,D\boldsymbol{\phi}$ với các ma trận đạo hàm riêng, nên theo @eq:ffm-matrix
$$ \bar M = (D\boldsymbol{\phi})^{\mathsf{T}} M \, D\boldsymbol{\phi} , \qquad \bar E \bar G - \bar F^2 = (EG - F^2) \, (\det D\boldsymbol{\phi})^2 . $$ {#eq:ffm-change}
Với mặt phẳng, $\boldsymbol{\phi}(r, \theta) = (r\cos\theta, r\sin\theta)$ đưa ma trận đơn vị $M$ thành ma trận với đường chéo $1, r^2$ của @ex:ffm-plane. Công thức thứ hai của @eq:ffm-change là lý do vì sao diện tích không phụ thuộc vào bản đồ (@sec:ffm-area).

::: check chk:ffm-definition
1. Tìm $E$, $F$, $G$ cho bản đồ đồ thị $\mathbf{x}(u, v) = (u, v, h(u, v))$.
2. Mặt nón $\mathbf{x}(r, \theta) = (r\cos\theta, r\sin\theta, r)$, $r > 0$, là một mặt tròn xoay. Tìm các hệ số của nó.
:::
