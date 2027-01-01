---
title: "Nhóm đại số tuyến tính"
source: content/A11-algebraic-groups/02-linear-algebraic-groups/02-lnag-definition.md
source_hash: "540bfdb9"
translator: agent
reviewed_by: ""
---

Mục 1.7 đã định nghĩa một nhóm đại số afin là một đa tạp afin có luật nhóm cho bởi các ánh xạ đa thức. Ta đặt cho đối tượng này cái tên mà phần còn lại của sách dùng, và ta chỉ ra rằng đối tượng này luôn nằm trong một $\mathrm{GL}_n$ nào đó.

## Định nghĩa

::: definition def:lnag-linear-algebraic-group (Nhóm đại số tuyến tính) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Một **nhóm đại số tuyến tính** trên $k$ là một đa tạp afin $G$ có một luật nhóm sao cho phép nhân $m \colon G \times G \to G$ và phép lấy nghịch đảo $i \colon G \to G$ là các cấu xạ. Ta gọi đối tượng này là một nhóm đại số, hay một nhóm.
:::

Theo @thm:agsc-points, một nhóm đại số tuyến tính là nhóm các điểm của một lược đồ nhóm đại số trơn trên $k$, duy nhất sai khác một đẳng cấu, với $\mathcal{O}(G) = k[G]$. Ta nói điều này một lần. Từ đây trở đi ta dùng đa tạp, và ta chỉ viết "lược đồ nhóm" trong Mục 2.5 và Mục 2.8.

Tích $G \times G$ là đa tạp tích theo G7, với $k[G \times G] = k[G] \otimes k[G]$ (@prop:avar-product-ring). Phép kéo lùi $\Delta = m^*$ là phép đối nhân. Với $f \in k[G]$, viết $\Delta(f) = \sum_l f_l \otimes f'_l$; khi đó $f(xy) = \sum_l f_l(x)f'_l(y)$.

::: definition def:lnag-homomorphism (Đồng cấu nhóm đại số) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Một **đồng cấu nhóm đại số** $\varphi \colon G \to H$ là một đồng cấu nhóm đồng thời là một cấu xạ đa tạp. Đồng cấu này là một đẳng cấu khi đồng cấu này có một nghịch đảo là một đồng cấu nhóm đại số.
:::

::: definition def:lnag-rational-module (Môđun hữu tỉ) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Một **môđun hữu tỉ** của $G$ là một không gian vectơ hữu hạn chiều $V$ cùng với một đồng cấu nhóm đại số $\rho \colon G \to \mathrm{GL}(V)$. Ta cũng gọi $\rho$ là một biểu diễn hữu tỉ.
:::

Chọn một cơ sở $v_1, \dots, v_n$ của $V$ và viết $\rho(g) = (c_{ij}(g))$. Khi đó mỗi $c_{ij}$ nằm trong $k[G]$, và
$$ \rho_V(v_j) = \sum_i v_i \otimes c_{ij} $$ {#eq:lnag-comodule}
xác định một ánh xạ tuyến tính $\rho_V \colon V \to V \otimes k[G]$ với $g \cdot v_j = \sum_i c_{ij}(g)v_i$. Theo @thm:agsc-points, $\rho$ là một đồng cấu lược đồ nhóm, và theo @thm:tnag-comodules ánh xạ $\rho_V$ làm cho $V$ thành một [[comodule|đối môđun]] phải của $k[G]$. Ngược lại, mỗi đối môđun hữu hạn chiều đến từ đúng một môđun hữu tỉ.

Một nhóm con đóng $H$ của một nhóm đại số $G$ lại là một nhóm đại số, vì các thu hẹp của $m$ và $i$ lên $H \times H$ và $H$ là các cấu xạ. Các nhóm $\mathrm{GL}_n$, $\mathrm{SL}_n$, nhóm đường chéo $D_n$, nhóm tam giác trên $B_n$ và nhóm con $U_n$ của nhóm đó gồm các ma trận có đường chéo bằng $1$ là các nhóm đại số. Các nhóm $\mathbb{G}_a = k$ và $\mathbb{G}_m = k^\times$ cũng vậy. Mục 2.3 thêm vào các nhóm trực giao và các nhóm symplectic.

## Nhóm con đóng

Các ánh xạ $x \mapsto gx$, $x \mapsto xg$, $x \mapsto gxg^{-1}$ và $x \mapsto x^{-1}$ là các đẳng cấu từ đa tạp $G$ lên chính đa tạp đó, vì nghịch đảo của chúng là các ánh xạ cùng loại. Vậy các ánh xạ này đưa tập đóng thành tập đóng, và bao đóng của ảnh của một tập là ảnh của bao đóng của tập đó.

::: proposition prop:lnag-subgroup (Bao đóng của nhóm con) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Cho $G$ là một nhóm đại số và $H$ là một nhóm con của $G$.

1. Bao đóng $\overline{H}$ là một nhóm con đóng của $G$.
2. Nếu $H$ giao hoán, thì $\overline{H}$ giao hoán.
3. Nếu $H$ chuẩn tắc trong $G$, thì $\overline{H}$ chuẩn tắc trong $G$.
4. Với mỗi tập con $S \subseteq G$, tâm hóa tử $Z_G(S)$ là đóng. Nếu $H$ đóng, thì chuẩn hóa tử $N_G(H)$ là đóng.
:::

*Kế hoạch chứng minh.* Mỗi ánh xạ trong danh sách trên là một phép đồng phôi, nên ánh xạ đó giao hoán với phép lấy bao đóng. Một khẳng định đúng trên $H$ và là một điều kiện đóng thì đúng trên $\overline{H}$, lần lượt theo từng biến.

::: proof
1. Phép lấy nghịch đảo cho $\overline{H}^{-1} = \overline{H^{-1}} = \overline{H}$. Với $h \in H$ ta có $h\overline{H} = \overline{hH} = \overline{H}$, nên $H\overline{H} \subseteq \overline{H}$. Với $x \in \overline{H}$, điều này cho $Hx \subseteq \overline{H}$, nên $\overline{H}x = \overline{Hx} \subseteq \overline{H}$. Do đó $\overline{H}\,\overline{H} \subseteq \overline{H}$.
2. Với $h \in G$, ánh xạ $x \mapsto hxh^{-1}x^{-1}$ là một cấu xạ, nên tập các điểm mà tại đó ánh xạ này nhận giá trị $e$ là đóng. Với $h \in H$, tập này chứa $H$, nên tập này chứa $\overline{H}$. Vậy mỗi $x \in \overline{H}$ giao hoán với mỗi $h \in H$. Với $x$ như vậy, tập các $y$ giao hoán với $x$ là đóng và chứa $H$, nên tập đó chứa $\overline{H}$.
3. Với $g \in G$ ta có $g\overline{H}g^{-1} = \overline{gHg^{-1}} = \overline{H}$.
4. Với $s \in G$, tập các $x$ với $xsx^{-1}s^{-1} = e$ là đóng, và $Z_G(S)$ là giao của các tập này theo $s \in S$. Với $h \in H$, tập các $x$ với $xhx^{-1} \in H$ là nghịch ảnh của $H$ qua một cấu xạ, nên tập đó đóng. Giao của các tập này theo $h \in H$ là tập đóng $T$ gồm các $x$ với $xHx^{-1} \subseteq H$. Một phần tử nằm trong $N_G(H)$ khi và chỉ khi phần tử đó nằm trong $T$ và nghịch đảo của phần tử đó nằm trong $T$, nên $N_G(H) = T \cap i(T)$ là đóng.
:::

## Nhúng vào nhóm tuyến tính tổng quát

Với $g \in G$, phép tịnh tiến phải $\rho_g$ trên $k[G]$ là $(\rho_gf)(x) = f(xg)$. Ta có $\rho_{gh} = \rho_g\rho_h$, vì $(\rho_g\rho_hf)(x) = (\rho_hf)(xg) = f(xgh)$.

::: proposition prop:lnag-embedding (Mỗi nhóm đều tuyến tính) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Cho $G$ là một nhóm đại số. Tồn tại một môđun hữu tỉ $V$ và một đồng cấu $r \colon G \to \mathrm{GL}(V)$ sao cho $r(G)$ là một nhóm con đóng của $\mathrm{GL}(V)$ và $r$ là một đẳng cấu nhóm đại số từ $G$ lên $r(G)$.
:::

*Kế hoạch chứng minh.* Lấy một không gian hữu hạn chiều $V$ gồm các hàm, ổn định dưới các phép tịnh tiến phải và chứa các phần tử sinh của $k[G]$. Các hệ số ma trận của $G$ trên $V$ sinh ra $k[G]$. Vậy phép kéo lùi của $r$ là toàn ánh, và hạt nhân của phép kéo lùi đó cắt ra ảnh.

::: proof
*Không gian $V$.* Cho $f_1, \dots, f_s$ sinh ra đại số $k[G]$. Đại số $k[G]$ là một đối môđun phải của chính nó nhờ $\Delta$. Theo @thm:rphf-finiteness, mỗi $f_j$ nằm trong một không gian con hữu hạn chiều $W_j$ với $\Delta(W_j) \subseteq W_j \otimes k[G]$. Cho $V = W_1 + \dots + W_s$, với một cơ sở $v_1, \dots, v_n$. Mỗi phần tử của $V \otimes k[G]$ có dạng $\sum_i v_i \otimes a_i$ với các $a_i \in k[G]$ duy nhất, nên tồn tại các $c_{ij} \in k[G]$ duy nhất với
$$ \Delta(v_j) = \sum_i v_i \otimes c_{ij} , \qquad v_j(xg) = \sum_i v_i(x)c_{ij}(g) . $$ {#eq:lnag-coefficients}

*Đồng cấu.* Theo @eq:lnag-coefficients, $\rho_gv_j = \sum_i c_{ij}(g)v_i$, nên $\rho_g$ đưa $V$ vào $V$. Vì $\rho_g\rho_{g^{-1}} = \rho_e = \mathrm{id}$, thu hẹp $r(g)$ của $\rho_g$ lên $V$ nằm trong $\mathrm{GL}(V)$, và $r$ là một đồng cấu nhóm. Trong cơ sở $(v_i)$ ta có $r(g) = (c_{ij}(g))$ và $\det r(g)^{-1} = \det(c_{ij}(g^{-1}))$. Vậy phép kéo lùi $r^*$ đưa $x_{ij}$ đến $c_{ij}$ và đưa $1/\det$ đến $\det(c_{ij}) \circ i$, và $r$ là một đồng cấu nhóm đại số.

*Phép kéo lùi là toàn ánh.* Đặt $x = e$ trong @eq:lnag-coefficients. Khi đó $v_j = \sum_i v_i(e)c_{ij}$, nên $V$ nằm trong ảnh của $r^*$. Vì $V$ chứa các phần tử sinh $f_j$, đồng cấu $r^* \colon k[\mathrm{GL}(V)] \to k[G]$ là toàn ánh.

*Ảnh.* Cho $J = \ker r^*$, và cho $Z \subseteq \mathrm{GL}(V)$ là tập đóng gồm các không điểm chung của $J$. Khi đó $r^*$ cảm sinh một đẳng cấu $k[\mathrm{GL}(V)]/J \cong k[G]$. Vì $k[G]$ không có phần tử lũy linh khác không, $J$ là một iđêan căn, nên $J$ là iđêan của $Z$ theo định lý không điểm Hilbert, và $k[Z] = k[\mathrm{GL}(V)]/J$. Cho $\bar r^* \colon k[Z] \to k[G]$ là đẳng cấu cảm sinh. Các điểm của $Z$ là các đồng cấu $k[Z] \to k$, và các điểm của $G$ là các đồng cấu $k[G] \to k$ (Mục 1.7). Ánh xạ $\bar r^*$ cho một tương ứng giữa hai tập điểm này, và tương ứng đó gửi điểm $g$ của $G$ đến $g \circ r^* = r(g)$. Vậy $r$ là một song ánh từ $G$ lên $Z$. Phép kéo lùi $\bar r^*$ của song ánh này là một đẳng cấu, nên $r \colon G \to Z$ là một đẳng cấu đa tạp theo @thm:avar-pullback. Do đó $r(G) = Z$ là đóng, và ảnh đó là một nhóm con vì $r$ là một đồng cấu.
:::

::: example ex:lnag-embedding-ga (Nhóm cộng tính và nhóm nhân tính)
Với $\mathbb{G}_a$ ta có $k[\mathbb{G}_a] = k[x]$ và $\Delta(x) = x \otimes 1 + 1 \otimes x$. Lấy $V = k1 + kx$ với $v_1 = 1$ và $v_2 = x$. Khi đó $\Delta(v_1) = v_1 \otimes 1$ và $\Delta(v_2) = v_1 \otimes x + v_2 \otimes 1$. Vậy $c_{11} = c_{22} = 1$, $c_{21} = 0$ và $c_{12} = x$, và $r(g)$ có các hàng $(1, g)$ và $(0, 1)$. Ảnh là $U_2$.

Với $\mathbb{G}_m$ ta có $k[\mathbb{G}_m] = k[x, x^{-1}]$ và $\Delta(x^{\pm 1}) = x^{\pm 1} \otimes x^{\pm 1}$. Với $V = kx + kx^{-1}$ ta được $r(g) = \operatorname{diag}(g, g^{-1})$, và ảnh là nhóm con đường chéo của $\mathrm{SL}_2$.
:::

::: check chk:lnag-definition
1. Chứng minh rằng ánh xạ $\mathbb{G}_a \to U_2$ của @ex:lnag-embedding-ga là một đẳng cấu nhóm đại số. Tìm ánh xạ ngược của ánh xạ đó.
2. Cho $\operatorname{char} k = p > 1$. Chứng minh rằng $F(x) = x^p$ là một đồng cấu nhóm đại số $\mathbb{G}_a \to \mathbb{G}_a$, và đồng cấu này là song ánh.
3. Cho $\operatorname{char} k = 0$. Tìm bao đóng của nhóm con $\mathbb{Z} \cdot 1$ của $\mathbb{G}_a$.
:::
