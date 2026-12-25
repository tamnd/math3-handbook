---
title: Nhóm Lie
source: content/G4-manifolds/12-lie-groups/01-lgp-lie-groups.md
source_hash: "e7e46638"
translator: agent
reviewed_by: ""
---

Đường tròn đơn vị $S^1 = \{ z \in \mathbb{C} : |z| = 1 \}$ vừa là một đa tạp vừa là một nhóm. Hai điểm nhân với nhau như các số phức, $(e^{is}, e^{it}) \mapsto e^{i(s + t)}$, và nghịch đảo của $z$ là $\bar{z}$. Trong tọa độ thực $z = x + iy$, $w = u + iv$, tích là $(xu - yv, xv + yu)$, một ánh xạ đa thức, còn phép lấy nghịch đảo là $(x, y) \mapsto (x, -y)$. Cả hai đều trơn. Cấu trúc nhóm và cấu trúc trơn khớp với nhau, và mục này biến ý tưởng đó thành một định nghĩa.

::: definition def:lgp-lie-group (Nhóm Lie)
Một **nhóm Lie** là một nhóm $G$ có cấu trúc của một đa tạp trơn sao cho phép nhân $m \colon G \times G \to G$, $m(g, h) = gh$, và phép lấy nghịch đảo $i \colon G \to G$, $i(g) = g^{-1}$, là các ánh xạ trơn.
:::

::: lean def:lgp-lie-group
:::

Một nhóm Lie là một nhóm tôpô theo nghĩa của @def:spq-topological-group, vì các ánh xạ trơn thì liên tục. Ta viết $e$ cho phần tử đơn vị. Hai điều kiện có thể được kiểm tra cùng một lúc. Nếu $(g, h) \mapsto gh^{-1}$ trơn thì $g \mapsto g^{-1}$ trơn, vì đó là thu hẹp của ánh xạ kia lên $\{ e \} \times G$, và $gh = g (h^{-1})^{-1}$ là hợp của các ánh xạ trơn.

## Ví dụ

Các ví dụ dưới đây sẽ trở lại trong mọi mục của chương.

1. Không gian $\mathbb{R}^n$ với phép cộng là một nhóm Lie, vì $(x, y) \mapsto x - y$ tuyến tính.
2. Đường tròn $S^1$, theo phép tính ở trên. Tích của $S^1 \subset \mathbb{R}^2$ là thu hẹp của một ánh xạ đa thức $\mathbb{R}^2 \times \mathbb{R}^2 \to \mathbb{R}^2$, và một ánh xạ trơn vào $\mathbb{R}^2$ có giá trị nằm trong đa tạp con nhúng $S^1$ thì trơn khi xem là ánh xạ vào $S^1$ (@thm:sie-immersed-smooth).
3. Tích của hai nhóm Lie là một nhóm Lie, với cấu trúc tích của @prop:smf-product và phép nhân trong từng thừa số. Vậy xuyến $T^n = S^1 \times \dots \times S^1$ của @ex:smf-torus là một nhóm Lie, giao hoán như $S^1$.
4. Các ma trận khả nghịch $\mathrm{GL}_n(\mathbb{R})$ lập thành một tập con mở của $M(n, \mathbb{R}) = \mathbb{R}^{n^2}$ (@ex:smf-gl). Các phần tử của $AB$ là các đa thức theo các phần tử của $A$ và $B$. Theo quy tắc Cramer, các phần tử của $A^{-1}$ là các đa thức chia cho $\det A$, một hàm không có không điểm trên $\mathrm{GL}_n(\mathbb{R})$. Vậy $\mathrm{GL}_n(\mathbb{R})$ là một nhóm Lie có số chiều $n^2$, và theo cách tương tự $\mathrm{GL}_n(\mathbb{C})$ là một nhóm Lie có số chiều $2n^2$.
5. Nhóm afin $\mathrm{Aff}^+(\mathbb{R})$ của đường thẳng gồm các ánh xạ $x \mapsto ax + b$ của đường thẳng với $a > 0$. Ta viết ánh xạ này thành cặp $(a, b)$ trong nửa mặt phẳng mở $a > 0$. Phép hợp cho
$$ (a, b)(c, d) = (ac, ad + b) , \qquad (a, b)^{-1} = (1/a, -b/a) , $$ {#eq:lgp-affine}
cả hai đều trơn. Phần tử đơn vị là $(1, 0)$. Nhóm này không giao hoán: $(2, 0)(1, 1) = (2, 2)$, trong khi $(1, 1)(2, 0) = (2, 1)$. Dưới dạng một nhóm ma trận, nó là tập các ma trận $\begin{pmatrix} a & b \\ 0 & 1 \end{pmatrix}$ với $a > 0$, vì ma trận này biến $(x, 1)$ thành $(ax + b, 1)$.

Ví dụ cuối cùng của danh sách này cần đến các quaternion của Hamilton [@hamilton1844]. Một quaternion là một vectơ $q = a + bi + cj + dk$ của $\mathbb{R}^4$, được nhân theo các quy tắc
$$ i^2 = j^2 = k^2 = ijk = -1 , $$ {#eq:lgp-hamilton}
từ đó suy ra $ij = k = -ji$, $jk = i = -kj$ và $ki = j = -ik$. Phép nhân này song tuyến tính và kết hợp nhưng không giao hoán, và ta viết $\mathbb{H}$ cho $\mathbb{R}^4$ cùng với phép nhân đó. Liên hợp của $q$ là $\bar{q} = a - bi - cj - dk$, và $q \bar{q} = \bar{q} q = a^2 + b^2 + c^2 + d^2 = |q|^2$. Kiểm tra trực tiếp trên các đơn vị cho $\overline{pq} = \bar{q} \bar{p}$. Khi đó
$$ |pq|^2 = pq \, \overline{pq} = p q \bar{q} \bar{p} = |q|^2 p \bar{p} = |p|^2 |q|^2 , $$
nên độ dài của một tích bằng tích các độ dài.

6. Các quaternion đơn vị lập thành mặt cầu $S^3 \subset \mathbb{R}^4$. Theo $|pq| = |p||q|$, tích của hai quaternion đơn vị lại là một quaternion đơn vị, và nghịch đảo của $q \in S^3$ là $\bar{q}$. Phép nhân là thu hẹp của một ánh xạ song tuyến tính của $\mathbb{R}^4$, nên $S^3$ là một nhóm Lie có số chiều $3$, gọi là **nhóm các quaternion đơn vị**. Nhóm này không giao hoán, vì $ij = -ji$.

Không phải đa tạp nào cũng là một nhóm Lie. @prop:lgp-orientable dưới đây chỉ ra rằng phân thớ tiếp xúc của một nhóm Lie là tầm thường. Vậy $S^2$, vốn không có trường vectơ nào không có không điểm (@prop:drc-hairy-ball), không mang cấu trúc nhóm Lie nào. Không gian $\mathbb{R}P^2$ cũng vậy, vì nó không định hướng được. Trong các mặt cầu, chỉ có $S^0$, $S^1$ và $S^3$ là nhóm Lie, một định lý mà G12 sẽ giải thích.

@fig:lgp-opening cho thấy ba nhóm Lie của chương: đường tròn, mặt cầu $S^3$ gồm các quaternion đơn vị, và nhóm quay $SO(3)$ dưới dạng quả cầu của @prop:smf-so3-ball.

## Phép tịnh tiến

Trong một nhóm Lie, mỗi phần tử dịch chuyển toàn bộ nhóm bằng phép nhân.

::: definition def:lgp-left-translation (Phép tịnh tiến trái)
Với $g \in G$, phép tịnh tiến trái bởi $g$ là ánh xạ $L_g \colon G \to G$, $L_g(h) = gh$, còn phép tịnh tiến phải là $R_g(h) = hg$.
:::

::: lean def:lgp-left-translation
:::

Ánh xạ $L_g$ trơn, vì nó là hợp của $h \mapsto (g, h)$ và $m$. Nó có nghịch đảo trơn $L_{g^{-1}}$, nên nó là một vi phôi, và $L_g \circ L_h = L_{gh}$. Nó biến $e$ thành $g$, nên vi phân $d(L_g)_e \colon T_eG \to T_gG$ của nó là một đẳng cấu tuyến tính. Các phép tịnh tiến làm cho một nhóm Lie trông như nhau gần mọi điểm của nó.

Trên $S^1$, ánh xạ $L_{e^{is}}$ là phép quay một góc $s$. Trên $\mathrm{GL}_n(\mathbb{R})$, ánh xạ $L_A(B) = AB$ là thu hẹp của một ánh xạ tuyến tính của $M(n, \mathbb{R})$, nên vi phân của nó chính là ánh xạ tuyến tính đó: $d(L_A)_B(X) = AX$. Trên nhóm afin, @eq:lgp-affine cho $L_{(c, d)}(a, b) = (ca, cb + d)$, với ma trận Jacobi $c I$.

Các phép tịnh tiến cho một khung của phân thớ tiếp xúc. Chọn một cơ sở $v_1, \dots, v_n$ của $T_eG$ và đặt $E_k(g) = d(L_g)_e v_k$. Trên nhóm afin, với $v_1 = \partial/\partial a$ và $v_2 = \partial/\partial b$ tại $(1, 0)$, cách này cho $E_1 = a \, \partial/\partial a$ và $E_2 = a \, \partial/\partial b$.

::: proposition prop:lgp-orientable (Nhóm Lie là khả song) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $G$ là một nhóm Lie với một cơ sở $v_1, \dots, v_n$ của $T_eG$. Các trường $E_k(g) = d(L_g)_e v_k$ trơn, và chúng là một cơ sở của $T_gG$ tại mỗi điểm $g$. Vậy $G$ khả song, và nói riêng là định hướng được.
:::

::: proof
Với một $v \in T_eG$ cố định, vi phân của $m$ tại $(g, e)$ theo hướng $(0, v)$ là $d(L_g)_e v$, vì $m(g, \cdot) = L_g$. Vậy $E_k(g) = dm\big( (g, 0), (e, v_k) \big)$, trong đó $dm \colon TG \times TG \to TG$ là vi phân toàn cục của $m$ (@prop:tgt-global-differential). Ánh xạ $g \mapsto \big( (g, 0), (e, v_k) \big)$ trơn, nên $E_k$ trơn. Tại mỗi $g$, các vectơ $E_k(g)$ là ảnh của một cơ sở qua đẳng cấu $d(L_g)_e$. Vậy $E_1, \dots, E_n$ là một khung toàn cục, $TG$ tầm thường theo @thm:vbd-frame-trivial, và khung đối ngẫu $\theta^1, \dots, \theta^n$ của $E_1, \dots, E_n$ cho dạng thể tích $\theta^1 \wedge \dots \wedge \theta^n$, nên $G$ định hướng được theo @thm:stk-volume-form-orientable.
:::

Trên $S^3$ với $v_1 = i$, $v_2 = j$, $v_3 = k$, khung là $qi$, $qj$, $qk$. Khung $iq$, $jq$, $kq$ của @prop:vbd-ts3-trivial đến từ các phép tịnh tiến phải theo cách tương tự. Trên một nhóm giao hoán như $T^n$, hai khung trùng nhau.

::: check chk:lgp-lie-groups
1. Chứng minh rằng nhóm các ma trận $\begin{pmatrix} 1 & x & z \\ 0 & 1 & y \\ 0 & 0 & 1 \end{pmatrix}$, với $(x, y, z) \in \mathbb{R}^3$, là một nhóm Lie, và tìm tích và nghịch đảo trong tọa độ $(x, y, z)$.
2. Tính $(1 + i)(1 + j)$ và $(1 + j)(1 + i)$ trong $\mathbb{H}$, và kiểm tra $|pq| = |p||q|$ cho chúng.
3. Tìm khung $E_1$, $E_2$ của @prop:lgp-orientable trên nhóm nhân $\mathbb{R}_{>0} \times \mathbb{R}_{>0}$, với cơ sở $\partial/\partial x$, $\partial/\partial y$ tại $(1, 1)$.
:::
