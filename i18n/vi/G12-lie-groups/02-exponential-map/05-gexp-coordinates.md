---
title: "Các tọa độ"
source: content/G12-lie-groups/02-exponential-map/05-gexp-coordinates.md
source_hash: "8b1a1357"
translator: agent
reviewed_by: ""
---

Ánh xạ mũ cho các bản đồ của $G$ hợp với tích. Trong một cơ sở $E_1, \dots, E_n$ của $\mathfrak{g}$, các số $(x_1, \dots, x_n)$ là các **tọa độ loại một** của $\exp(x_1 E_1 + \dots + x_n E_n)$, và là các **tọa độ loại hai** của $\exp(x_1 E_1) \exp(x_2 E_2) \cdots \exp(x_n E_n)$. Nói chung, cả hai chỉ là tọa độ ở gần $e$.

::: proposition prop:gexp-coordinates (Tọa độ loại một và loại hai) {lean="none: Mathlib không có ánh xạ mũ của một nhóm Lie"}
Cho $\mathfrak{g} = V_1 \oplus \dots \oplus V_k$ như một không gian vectơ. Khi đó ánh xạ $\Psi(X_1 + \dots + X_k) = \exp X_1 \exp X_2 \cdots \exp X_k$ với $X_i \in V_i$ là một vi phôi từ một lân cận của $0$ lên một lân cận của $e$. Trường hợp $k = 1$ cho tọa độ loại một, và $k = n$ cho tọa độ loại hai.
:::

::: proof
Ánh xạ $\Psi$ trơn. Vận tốc của $\exp(tX_1) \cdots \exp(tX_k)$ tại $t = 0$ là $X_1 + \dots + X_k$. Vậy $d\Psi_0$ là ánh xạ đồng nhất, và ta áp dụng được định lý hàm ngược (@thm:tgt-inverse-function).
:::

::: example ex:gexp-euler (Các phép xoay quanh ba trục)
Trong $SO(3)$, lấy $\Psi(x, y, z) = \exp(x\hat{\mathbf{e}}_1) \exp(y\hat{\mathbf{e}}_2) \exp(z\hat{\mathbf{e}}_3)$. Theo @lem:gexp-left-velocity, các vận tốc trái của ba đường tọa độ là $R_z^{-1} R_y^{-1} \mathbf{e}_1$, $R_z^{-1} \mathbf{e}_2$ và $\mathbf{e}_3$, ở đó $R_y$ và $R_z$ là phép xoay thứ hai và thứ ba. Định thức của chúng là $\det(R_y^{-1} \mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3) = \cos y$. Vậy tọa độ loại hai hỏng tại $y = \pm 90^\circ$, nơi trục thứ nhất và trục thứ ba trở nên song song.
:::

Trong đại số Heisenberg với $[X, Y] = Z$ và $Z$ nằm trong tâm, công thức $X * Y = X + Y + \frac{1}{2} [X, Y]$ cho phép đổi giữa hai loại:
$$ \exp(xX) \exp(yY) \exp(zZ) = \exp\big( xX + yY + (z + \tfrac{1}{2} xy) Z \big) . $$ {#eq:gexp-heisenberg-kinds}

## Mỗi nhóm Lie là giải tích

Một ánh xạ giữa các tập mở của $\mathbb{R}^m$ và $\mathbb{R}^n$ là [[analytic-function|giải tích]] thực nếu ở gần mỗi điểm, các thành phần của nó là các chuỗi lũy thừa hội tụ theo các tọa độ. Tổng, tích và hợp của các ánh xạ giải tích là giải tích, và nghịch đảo địa phương trong định lý hàm ngược cũng vậy. Ánh xạ $(X, Y) \mapsto X * Y$ là giải tích ở gần $(0, 0)$. Để thấy điều đó, lấy chuẩn $|\sum x_i E_i| = K \sum |x_i|$ với $K$ lớn đến mức $C = 1$ dùng được cho các móc mà mọi hằng số cấu trúc được thay bằng giá trị tuyệt đối của chúng. Khi đó chứng minh của @thm:gexp-dynkin cũng chặn tổng các giá trị tuyệt đối của mọi đơn thức theo các tọa độ của $X$ và $Y$.

::: proposition prop:gexp-analytic (Cấu trúc giải tích) {lean="none: chứng minh cần công thức Baker, Campbell và Hausdorff, mà Mathlib không có"}
Có một quả cầu $B$ quanh $0$ trong $\mathfrak{g}$ sao cho các bản đồ $g \exp X \mapsto X$ trên các tập $g \exp B$, với $g \in G$, có các ánh xạ chuyển giải tích. Trong các bản đồ này, tích và nghịch đảo của $G$ là giải tích, và mỗi đồng cấu giữa các nhóm Lie cũng vậy.
:::

::: proof
Cho $B'$ là một quả cầu mà trên đó $\exp$ là một vi phôi lên một tập mở. Chọn $B$ nhỏ đến mức $(X * Y) * Z$ xác định, giải tích và nằm trong $B'$ với $X, Y, Z \in B$.

*Các ánh xạ chuyển.* Cho $g \exp X = h \exp Y$ với $X, Y \in B$, và cho $g \exp X_0 = h \exp Y_0$ là một điểm cố định cùng loại. Khi đó $h^{-1} g = \exp Y_0 \exp(-X_0)$. Vậy $\exp Y = \exp Y_0 \exp(-X_0) \exp X$. Vì $\exp$ là đơn ánh trên $B'$, $Y = \big( Y_0 * (-X_0) \big) * X$, và nó giải tích theo $X$.

*Các phép toán.* Ở gần một điểm $(g_0, h_0)$ của $G \times G$, ta có
$$ (g_0 \exp X)(h_0 \exp Y) = g_0 h_0 \exp\big( (\operatorname{Ad}(h_0^{-1}) X) * Y \big) , \qquad (g_0 \exp X)^{-1} = g_0^{-1} \exp\big( {-\operatorname{Ad}(g_0) X} \big) . $$
Ánh xạ thứ nhất giải tích theo $(X, Y)$ ở gần $(0, 0)$, và ánh xạ thứ hai tuyến tính. Với một đồng cấu $F$, $F(g_0 \exp X) = F(g_0) \exp(dF_e X)$ là tuyến tính trong các bản đồ.
:::

Vậy mỗi nhóm Lie là một đa tạp giải tích thực với các phép toán giải tích, mặc dù định nghĩa chỉ đòi hỏi các phép toán trơn.

::: check chk:gexp-coordinates
1. Dùng @eq:gexp-heisenberg-kinds để viết $\exp(X + Y)$ trong tọa độ loại hai.
2. Những tọa độ nào của $SO(3)$ trong @ex:gexp-euler ứng với phép xoay góc $90^\circ$ quanh trục $y$? Vì sao chúng không phải là tọa độ ở đó?
:::
