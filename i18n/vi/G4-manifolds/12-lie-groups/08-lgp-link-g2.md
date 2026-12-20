---
title: O(3) và nhóm Lorentz
source: content/G4-manifolds/12-lie-groups/08-lgp-link-g2.md
source_hash: "cfd5d129"
translator: agent
reviewed_by: ""
---

G2 đã nghiên cứu ba mặt phẳng thông qua các nhóm đẳng cự của chúng, theo chương trình của một hình học Klein (@def:erl-klein-geometry). Hai trong số các nhóm đó là nhóm ma trận của chương này. Mục này đọc chúng như các nhóm Lie và so sánh các đại số Lie của chúng.

## Mặt cầu và mặt phẳng hyperbolic {#sec:lgp-link-g2-groups link=G2}

Theo @thm:sph-isometries, các đẳng cự của mặt cầu $S^2$ là các ánh xạ $x \mapsto Ax$ với $A \in O(3)$. Theo @thm:hyb-isometries, các đẳng cự của mặt phẳng hyperbolic $\mathbf{H}^2$ là các ánh xạ $x \mapsto Ax$ với $A \in O^+(2, 1)$, tức là các ma trận Lorentz giữ tầng trên. Cả hai nhóm đều là nhóm con đóng của $\mathrm{GL}_3(\mathbb{R})$, và theo @prop:lgp-dimensions cả hai đều có số chiều $3$. Mỗi nhóm tác động bắc cầu, và theo @thm:lgp-homogeneous cùng @sec:lgp-actions,
$$ S^2 = O(3)/O(2) , \qquad \mathbf{H}^2 = O^+(2, 1)/O(2) , $$
với cùng một nhóm con ổn định $O(2)$ của điểm $e_3$ trong cả hai trường hợp. Hai mặt phẳng khác nhau ở các nhóm chứ không ở các nhóm con ổn định.

Hình học Euclid cũng theo cùng khuôn mẫu này. Các đẳng cự của $\mathbb{R}^2$ lập thành nhóm $\mathrm{E}(2)$ gồm các ánh xạ $x \mapsto Qx + b$, một nhóm Lie có số chiều $3$, và $\mathbb{R}^2 = \mathrm{E}(2)/O(2)$. G2 gọi chúng là ba mặt phẳng có độ cong không đổi, và mỗi mặt phẳng là một không gian thuần nhất của một nhóm Lie $3$ chiều với nhóm con ổn định $O(2)$.

## Hai đại số Lie {#sec:lgp-link-g2-algebras link=G2}

Đại số Lie của $O(3)$ là $\mathfrak{so}(3)$, với cơ sở $A_1, A_2, A_3$ và các móc @eq:lgp-so3-brackets. Nhóm $O^+(2, 1)$ được xác định bởi $A^{\mathsf{T}} J A = J$ với $J = \operatorname{diag}(1, 1, -1)$. Lấy đạo hàm dọc theo một đường cong $A(t)$ với $A(0) = I$ cho đại số Lie của nó
$$ \mathfrak{so}(2, 1) = \{ X : X^{\mathsf{T}} J + J X = 0 \} . $$
Một cơ sở gồm phép quay $R$ trong mặt phẳng $xy$ và hai phép tăng tốc $K_1$ và $K_2$, là đạo hàm tại $0$ của các phép tăng tốc trong mặt phẳng $xz$ và mặt phẳng $yz$:
$$ R = \begin{pmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix} , \quad K_1 = \begin{pmatrix} 0 & 0 & 1 \\ 0 & 0 & 0 \\ 1 & 0 & 0 \end{pmatrix} , \quad K_2 = \begin{pmatrix} 0 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix} . $$
Các hoán tử là
$$ [R, K_1] = K_2 , \qquad [R, K_2] = -K_1 , \qquad [K_1, K_2] = -R . $$ {#eq:lgp-so21-brackets}
Hãy so sánh với $\mathfrak{so}(3)$: với $A_3$ đóng vai trò của $R$, $[A_3, A_1] = A_2$ và $[A_3, A_2] = -A_1$ khớp với hai móc đầu, còn $[A_1, A_2] = +A_3$ có dấu ngược với móc thứ ba. Dấu này là dấu của độ cong. Hai chuyển động dời $e_3$ theo hai hướng vuông góc có móc là một phép quay quanh $e_3$, quay theo một chiều trên mặt cầu và theo chiều kia trên $\mathbf{H}^2$.

Hai đại số này không đẳng cấu. Trong $\mathfrak{so}(3)$, mỗi $\operatorname{ad} X = [X, \cdot]$ với $X \ne 0$ có các trị riêng $0$ và $\pm i\lVert \mathbf{x} \rVert$, theo tích có hướng. Trong $\mathfrak{so}(2, 1)$, $\operatorname{ad} K_1$ biến $R \mapsto -K_2$, $K_2 \mapsto -R$ và $K_1 \mapsto 0$, nên nó có trị riêng $1$ trên $R - K_2$ và trị riêng $-1$ trên $R + K_2$. Một đẳng cấu sẽ mang $K_1$ tới một phần tử có trị riêng thực khác không. Vậy riêng đại số Lie đã đủ để phân biệt mặt cầu với mặt phẳng hyperbolic. Đại số $\mathfrak{so}(2, 1)$ đẳng cấu với $\mathfrak{sl}(2, \mathbb{R})$ của @eq:lgp-sl2-brackets: ánh xạ $H \mapsto 2K_1$, $E \mapsto K_2 - R$, $F \mapsto K_2 + R$ bảo toàn các móc (@chk:lgp-link-g2).

## Nhóm Möbius {#sec:lgp-link-g2-mobius link=G2}

Theo @thm:pdh-half-plane-isometries, các đẳng cự bảo toàn định hướng của nửa mặt phẳng trên là các ánh xạ Möbius $z \mapsto \frac{az + b}{cz + d}$ với hệ số thực và $ad - bc = 1$. Các ma trận $g$ và $-g$ cho cùng một ánh xạ, nên nhóm này là $PSL(2, \mathbb{R}) = SL(2, \mathbb{R})/\{\pm I\}$, một nhóm Lie có số chiều $3$ với đại số Lie $\mathfrak{sl}(2, \mathbb{R})$. Nó đẳng cấu với thành phần đơn vị của $O^+(2, 1)$, một phiên bản hyperbolic của @thm:lgp-su2-so3 với hạt nhân lại là $\{\pm I\}$. Nhóm afin của @sec:lgp-lie-groups là nhóm con gồm các ma trận có $c = 0$ và $a > 0$, tác động bởi $z \mapsto a^2 z + ab$, và theo @sec:lgp-actions nó tác động bắc cầu trên $\mathbf{H}^2$ với các nhóm con ổn định tầm thường.

G12 tiếp tục với cấu trúc của các nhóm Lie: phân loại các nhóm compact theo đại số Lie của chúng, các biểu diễn của chúng, và các mêtric bất biến biến chúng thành đa tạp Riemann. Ba mặt phẳng mô hình của G2 trở lại ở đó như những không gian đối xứng đơn giản nhất.

::: check chk:lgp-link-g2
1. Kiểm chứng $[R, K_1] = K_2$ và $[K_1, K_2] = -R$ trong @eq:lgp-so21-brackets.
2. Kiểm tra rằng $H \mapsto 2K_1$, $E \mapsto K_2 - R$, $F \mapsto K_2 + R$ mang $[E, F] = H$ thành một móc đúng trong $\mathfrak{so}(2, 1)$.
3. Những ma trận nào của $O(3)$ cho các đẳng cự của $S^2$ giữ cố định $e_3$? Những ma trận nào trong số đó đảo ngược định hướng của $S^2$?
:::
