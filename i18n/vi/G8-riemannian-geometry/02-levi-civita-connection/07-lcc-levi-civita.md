---
title: "Định lý Levi-Civita"
source: content/G8-riemannian-geometry/02-levi-civita-connection/07-lcc-levi-civita.md
source_hash: "57eda2b6"
translator: agent
reviewed_by: ""
---

Trên phân thớ tiếp xúc có thêm một điều kiện nữa, vì các trường vectơ có móc Lie.

## Độ xoắn

::: definition def:lcc-torsion (Độ xoắn)
**Độ xoắn của một liên thông** $\nabla$ trên $TM$ là
$$ T(X, Y) = \nabla_X Y - \nabla_Y X - [X, Y] . $$ {#eq:lcc-torsion}
Liên thông này không có độ xoắn nếu $T = 0$.
:::

Trong $T(fX, Y)$, hai số hạng chứa $Yf$ triệt tiêu nhau, và $T$ phản đối xứng. Vậy $T$ là một tensor. Trong một bản đồ, $T(\partial_i, \partial_j) = (\Gamma^k_{ij} - \Gamma^k_{ji}) \partial_k$. Vậy một liên thông không có độ xoắn khi và chỉ khi $\Gamma^k_{ij} = \Gamma^k_{ji}$ trong mỗi bản đồ. Với một ánh xạ $f(s, t)$ vào $M$, tính đối xứng này cho
$$ D_s \, \partial_t f = D_t \, \partial_s f , $$ {#eq:lcc-symmetry}
vì trong @eq:lcc-along-chart cả hai vế đều là $(\partial_s \partial_t f^k + \Gamma^k_{ij} \, \partial_s f^i \, \partial_t f^j) \partial_k$.

## Mỗi mêtric có một liên thông

::: theorem thm:lcc-levi-civita (Levi-Civita)
Cho $M$ là một đa tạp Riemann. Có đúng một liên thông trên $TM$ vừa là liên thông mêtric vừa không có độ xoắn.
:::

Đó là **liên thông Levi-Civita** của $M$. Chứng minh tìm ra một công thức cho $\langle \nabla_X Y, Z \rangle$, rồi dùng công thức ấy làm định nghĩa.

::: proof
Tính duy nhất. Cho $\nabla$ thỏa mãn cả hai điều kiện. Viết điều kiện mêtric @eq:lcc-metric cho $X \langle Y, Z \rangle$, cho $Y \langle Z, X \rangle$ và cho $Z \langle X, Y \rangle$. Cộng hai phương trình đầu và trừ đi phương trình thứ ba. Thay $\nabla_Y X$ bằng $\nabla_X Y - [X, Y]$, và dùng $\nabla_Y Z - \nabla_Z Y = [Y, Z]$ và $\nabla_X Z - \nabla_Z X = -[Z, X]$. Kết quả là
$$ \begin{aligned} 2 \langle \nabla_X Y, Z \rangle = {} & X \langle Y, Z \rangle + Y \langle Z, X \rangle - Z \langle X, Y \rangle \\ & + \langle [X, Y], Z \rangle - \langle [Y, Z], X \rangle + \langle [Z, X], Y \rangle . \end{aligned} $$ {#eq:lcc-koszul}
Vế phải không chứa $\nabla$, và $\langle \cdot, \cdot \rangle$ không suy biến. Vậy $\nabla_X Y$ được xác định.

Sự tồn tại. Gọi $C(X, Y, Z)$ là vế phải của @eq:lcc-koszul. Nó cộng tính theo mỗi đối số. Khi thay $Z$ bằng $fZ$, các số hạng thêm vào $(Xf) \langle Y, Z \rangle + (Yf) \langle Z, X \rangle - (Yf) \langle Z, X \rangle - (Xf) \langle Z, Y \rangle$ triệt tiêu nhau. Vậy $C(X, Y, \cdot)$ tuyến tính trên các hàm. Nó là một $1$-dạng, và có đúng một trường vectơ $\nabla_X Y$ với $2 \langle \nabla_X Y, Z \rangle = C(X, Y, Z)$ với mọi $Z$. Ta kiểm tra các quy tắc.

- *Tuyến tính theo $X$.* Với $fX$, các số hạng thêm vào là $(Yf) \langle Z, X \rangle - (Zf) \langle X, Y \rangle - (Yf) \langle X, Z \rangle + (Zf) \langle X, Y \rangle = 0$.
- *Quy tắc tích.* Với $fY$, chúng là $(Xf) \langle Y, Z \rangle - (Zf) \langle X, Y \rangle + (Xf) \langle Y, Z \rangle + (Zf) \langle Y, X \rangle = 2 (Xf) \langle Y, Z \rangle$.
- *Không có độ xoắn.* Khi đổi chỗ $X$ và $Y$, chỉ số hạng $\langle [X, Y], Z \rangle$ làm tổng thay đổi. Vậy $C(X, Y, Z) - C(Y, X, Z) = 2 \langle [X, Y], Z \rangle$.
- *Tính mêtric.* Trong $C(X, Y, Z) + C(X, Z, Y)$, mọi số hạng triệt tiêu nhau trừ $2 X \langle Y, Z \rangle$.
:::

Phương trình @eq:lcc-koszul là **công thức Koszul**.

::: remark rem:lcc-nondegenerate (Chứng minh đã dùng những gì)
Chứng minh đã dùng các tính chất đối xứng, trơn và không suy biến của $\langle \cdot, \cdot \rangle$. Nó không dùng việc $\langle v, v \rangle$ dương. Vậy định lý đúng cho một mêtric với ký số $(n - 1, 1)$, như trong thuyết tương đối mà C15 trình bày.
:::

## Các ký hiệu Christoffel

Thay $X = \partial_i$, $Y = \partial_j$ và $Z = \partial_l$ vào @eq:lcc-koszul. Các móc Lie triệt tiêu, và với ma trận nghịch đảo $(g^{kl})$ của $(g_{kl})$,
$$ \Gamma^k_{ij} = \tfrac{1}{2} \, g^{kl} \big( \partial_i g_{jl} + \partial_j g_{il} - \partial_l g_{ij} \big) . $$ {#eq:lcc-christoffel}

::: example ex:lcc-warped (Các mêtric tròn xoay)
Cho $g = dr^2 + f(r)^2 d\theta^2$. Đạo hàm khác $0$ duy nhất của một hệ số là $\partial_r g_{\theta\theta} = 2ff'$. Vậy
$$ \Gamma^r_{\theta\theta} = -f f' , \qquad \Gamma^\theta_{r\theta} = \Gamma^\theta_{\theta r} = \frac{f'}{f} , $$ {#eq:lcc-warped-gamma}
và các ký hiệu khác bằng $0$. Với $f = \sin r$, đây là mặt cầu, và $\nabla_{\partial_\theta} \partial_\theta = -\sin r \cos r \, \partial_r$ khớp với @eq:lcc-opening.
:::

::: example ex:lcc-half-plane (Nửa mặt phẳng)
Cho $g = (dx^2 + dy^2)/y^2$ trên $y > 0$. Khi đó $\partial_y g_{xx} = \partial_y g_{yy} = -2/y^3$, và @eq:lcc-christoffel cho
$$ \Gamma^x_{xy} = \Gamma^x_{yx} = -\frac{1}{y} , \qquad \Gamma^y_{xx} = \frac{1}{y} , \qquad \Gamma^y_{yy} = -\frac{1}{y} . $$ {#eq:lcc-half-plane-gamma}
Mang vectơ $V = \partial_y$ từ $(0, b)$ dọc theo đường thẳng nằm ngang $c(t) = (t, b)$. Các phương trình là $\dot{V}^x = V^y/b$ và $\dot{V}^y = -V^x/b$. Vậy $V(t) = \sin(t/b) \, \partial_x + \cos(t/b) \, \partial_y$. Vectơ quay theo chiều kim đồng hồ, và góc quay là độ dài hyperbolic $t/b$ của đường đi.
:::

## Phép đẳng cự và đa tạp con

Cách dựng chỉ dùng mêtric. Vậy một phép đẳng cự $\varphi \colon M \to N$ biến liên thông của $M$ thành liên thông của $N$. Điều tương tự đúng với các phép đẳng cự địa phương, vì các liên thông có tính địa phương. Vậy các phép đẳng cự địa phương giao hoán với phép vận chuyển song song.

::: proposition prop:lcc-submanifold (Đa tạp con)
Cho $N$ là một đa tạp Riemann với liên thông $\bar{\nabla}$, và cho $M \subseteq N$ là một đa tạp con với mêtric cảm sinh. Khi đó liên thông Levi-Civita của $M$ là phần tiếp xúc $\nabla_X Y = (\bar{\nabla}_X Y)^\top$.
:::

::: proof
Trường $Y$ là một lát cắt của $TN|_M$, tức là kéo lùi của $TN$ bởi phép bao hàm. Theo @prop:lcc-induced, phân thớ này có một liên thông $\bar{\nabla}$. Vậy vế phải có nghĩa. Nó là một liên thông trên $TM$ như trong @ex:lcc-projection, và nó là liên thông mêtric như trong @ex:lcc-subbundle. Với độ xoắn, mở rộng $X$ và $Y$ thành các trường $\bar{X}$ và $\bar{Y}$ trên một tập mở của $N$. Khi đó $\bar{\nabla}_{\bar{X}} \bar{Y} - \bar{\nabla}_{\bar{Y}} \bar{X} = [\bar{X}, \bar{Y}]$. Tại các điểm của $M$, móc Lie này là $[X, Y]$, và nó tiếp xúc với $M$. Vậy các phần tiếp xúc cho $T = 0$. Theo @thm:lcc-levi-civita, đây là liên thông Levi-Civita.
:::

Với $N = \mathbb{R}^m$, liên thông $\bar{\nabla}$ là đạo hàm thông thường. Vậy liên thông cho bởi phép chiếu là liên thông Levi-Civita. Với một mặt trong $\mathbb{R}^3$, các ký hiệu @eq:lcc-christoffel chính là các ký hiệu của @def:egr-christoffel.

## Một phép đổi mêtric bảo giác

Cho $g' = e^{2u} g$. Trong @eq:lcc-koszul, các đạo hàm của thừa số $e^{2u}$ cho ba số hạng thêm vào, và
$$ \nabla'_X Y = \nabla_X Y + (Xu) Y + (Yu) X - \langle X, Y \rangle \operatorname{grad} u . $$ {#eq:lcc-conformal}
Ở đây tích trong và gradient là của $g$. @exr:lcc-conformal yêu cầu viết ra các chi tiết.

::: example ex:lcc-conformal-half-plane (Nửa mặt phẳng từ mêtric phẳng)
Cho $g = dx^2 + dy^2$ trên $y > 0$ và $u = -\log y$, nên $g' = (dx^2 + dy^2)/y^2$. Khi đó $\nabla_{\partial_i} \partial_j = 0$, $\partial_x u = 0$, $\partial_y u = -1/y$ và $\operatorname{grad} u = -\frac{1}{y} \partial_y$. Vậy @eq:lcc-conformal cho
$$ \nabla'_{\partial_x} \partial_x = \frac{1}{y} \partial_y , \qquad \nabla'_{\partial_x} \partial_y = -\frac{1}{y} \partial_x , \qquad \nabla'_{\partial_y} \partial_y = -\frac{2}{y} \partial_y + \frac{1}{y} \partial_y = -\frac{1}{y} \partial_y . $$
Đó chính là các ký hiệu @eq:lcc-half-plane-gamma.
:::

::: pitfall pit:lcc-torsion-frame
Trong một khung không đến từ một bản đồ, từ việc liên thông không có độ xoắn ta không suy ra được rằng các ký hiệu đối xứng. Với một khung trực chuẩn, $\nabla_{e_i} e_j - \nabla_{e_j} e_i = [e_i, e_j]$, và móc Lie này không nhất thiết triệt tiêu. Chỉ dùng @eq:lcc-christoffel cho các trường tọa độ.
:::

::: check chk:lcc-levi-civita
1. Trên $\mathbb{R}^3$ với liên thông tầm thường $\nabla$, đặt $\nabla'_X Y = \nabla_X Y + X \times Y$ với tích có hướng. Nó có phải là liên thông mêtric không? Độ xoắn của nó là gì?
2. Liên thông nào ứng với mêtric $c^2 g$, với một hằng số $c > 0$?
3. Tính các ký hiệu Christoffel của $dr^2 + r^2 d\theta^2$ từ @eq:lcc-warped-gamma, và so sánh với câu hỏi thứ ba của Mục 2.2.
:::
