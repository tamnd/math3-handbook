---
title: "Liên thông mới từ liên thông cũ"
source: content/G8-riemannian-geometry/02-levi-civita-connection/04-lcc-induced.md
source_hash: "ef00eb6e"
translator: agent
reviewed_by: ""
---

Một liên thông trên $E$ và một liên thông trên $F$ cho các liên thông trên mọi phân thớ mà đại số tuyến tính dựng được từ $E$ và $F$. Quy tắc tích tìm ra tất cả các liên thông đó.

::: proposition prop:lcc-induced (Các liên thông cảm sinh)
Cho $E$ và $F$ là các phân thớ trên $M$ có liên thông, đều viết là $\nabla$. Trên mỗi phân thớ sau đây có duy nhất một liên thông theo quy tắc đã ghi, với các lát cắt $s$ của $E$ và $u$ của $F$.

1. Trên $E \oplus F$: $\nabla_X(s, u) = (\nabla_X s, \nabla_X u)$.
2. Trên phân thớ đối ngẫu $E^*$: $(\nabla_X \lambda)(s) = X(\lambda(s)) - \lambda(\nabla_X s)$.
3. Trên $E \otimes F$: $\nabla_X(s \otimes u) = \nabla_X s \otimes u + s \otimes \nabla_X u$.
4. Trên $\operatorname{Hom}(E, F)$: $(\nabla_X B)(s) = \nabla_X(Bs) - B(\nabla_X s)$.
5. Trên phân thớ kéo lùi $f^*E \to N$ bởi một ánh xạ trơn $f \colon N \to M$: $\nabla_v(s \circ f) = \nabla_{df(v)} s$ với $v \in TN$.
:::

::: proof
Quy tắc 1 không cần chứng minh. Trong quy tắc 4, thay $s$ bằng $hs$ với một hàm $h$. Các số hạng $(Xh) Bs$ triệt tiêu nhau, nên vế phải tuyến tính trên các hàm theo $s$. Vậy nó xác định một lát cắt $\nabla_X B$ của $\operatorname{Hom}(E, F)$. Quy tắc tích cho $B$ suy ra từ quy tắc tích trên $F$. Quy tắc 2 là trường hợp $F = M \times \mathbb{R}$, hoặc $M \times \mathbb{C}$ với một phân thớ phức, cùng với liên thông tầm thường.

Với quy tắc 3, lấy các khung $(s_j)$ và $(u_b)$. Định nghĩa $\nabla_X$ trên $s_j \otimes u_b$ bằng quy tắc đó, và trên các tổ hợp bằng quy tắc tích. Khi đó quy tắc đúng với mọi tích $s \otimes u$, vì hai vế thay đổi như nhau khi nhân $s$ hay $u$ với một hàm. Vậy định nghĩa không phụ thuộc vào các khung.

Với quy tắc 5, một khung $(s_j)$ của $E$ trên $U$ cho khung $(s_j \circ f)$ của $f^*E$ trên $f^{-1}(U)$. Quy tắc buộc ma trận của liên thông phải là $f^*\omega$. Theo @eq:lcc-change-of-frame, các kéo lùi của các ma trận trong hai khung thuộc về cùng một liên thông, vì phép kéo lùi giao hoán với $d$ và với phép nhân.
:::

Trong các khung với các ma trận $\omega_E$ và $\omega_F$, một lát cắt của $\operatorname{Hom}(E, F)$ là một ma trận $B$ gồm các hàm, và quy tắc 4 trở thành
$$ \nabla B = dB + \omega_F B - B \, \omega_E . $$ {#eq:lcc-hom-matrix}
Ma trận trên $E^*$ là $-\omega_E^{\mathsf{T}}$. Với một đường cong $c \colon I \to M$ và trường $d/dt$ trên $I$, quy tắc 5 cho một liên thông trên $c^*E$, và đó chính là ánh xạ $D_t$ của @thm:lcc-along-curve.

Với một dạng song tuyến tính $h$ trên $E$, tức là một lát cắt của $E^* \otimes E^*$, các quy tắc 2 và 3 cho
$$ (\nabla_X h)(s, u) = X\big( h(s, u) \big) - h(\nabla_X s, u) - h(s, \nabla_X u) . $$ {#eq:lcc-bilinear}

## Các liên thông bảo toàn một mêtric

Giả sử $E$ mang một mêtric, tức là một họ trơn các tích trong $\langle \cdot, \cdot \rangle$ trên các thớ. Trên một phân thớ phức ta lấy các tích trong Hermite, tuyến tính theo vị trí thứ nhất.

::: definition def:lcc-metric (Liên thông mêtric)
Một **liên thông mêtric** là một liên thông trên $E$ với
$$ X \langle s, u \rangle = \langle \nabla_X s, u \rangle + \langle s, \nabla_X u \rangle $$ {#eq:lcc-metric}
với mọi trường vectơ $X$ và mọi lát cắt $s$ và $u$.
:::

Theo @eq:lcc-bilinear, điều này nói rằng $\nabla \langle \cdot, \cdot \rangle = 0$: bản thân mêtric là song song.

::: proposition prop:lcc-metric (Ba cách nói về tính mêtric)
Với một liên thông $\nabla$ trên một phân thớ $E$ có mêtric, các điều sau tương đương.

1. Liên thông $\nabla$ là một liên thông mêtric.
2. Với mỗi đường cong $c$ từ $p$ đến $q$, phép vận chuyển $P_c \colon E_p \to E_q$ bảo toàn tích trong.
3. Trong mỗi khung trực chuẩn, $\omega^i_j = -\overline{\omega^j_i}$. Với một phân thớ thực, điều này nói rằng $\omega$ phản đối xứng.
:::

Để thấy 1 kéo theo 2, lấy đạo hàm của $\langle s, u \rangle$ với hai lát cắt song song dọc theo $c$. Với 3, thay các lát cắt của một khung trực chuẩn vào @eq:lcc-metric. @exr:lcc-prove-metric yêu cầu viết ra các chi tiết.

Mỗi phân thớ có mêtric đều có một liên thông mêtric. Trên miền xác định của một khung trực chuẩn, liên thông tầm thường là một liên thông như vậy. Một tổng $\sum_\alpha \chi_\alpha \nabla^\alpha$ như trong chứng minh của @prop:lcc-affine vẫn thỏa mãn @eq:lcc-metric, vì phương trình này tuyến tính theo $\nabla$ và $\sum_\alpha \chi_\alpha = 1$.

::: example ex:lcc-subbundle (Phân thớ con)
Cho $E \subseteq M \times \mathbb{R}^N$ là một phân thớ con, với tích trong của $\mathbb{R}^N$ trên các thớ. Liên thông cho bởi phép chiếu là liên thông mêtric: $X \langle s, u \rangle = \langle Xs, u \rangle + \langle s, Xu \rangle$, và $u$ nằm trong thớ, nên chỉ hình chiếu của $Xs$ có đóng góp. Điều tương tự đúng trong $M \times \mathbb{C}^N$.
:::

::: example ex:lcc-tautological (Phân thớ đường tự nhiên)
Một điểm của $\mathbb{C}P^1$ là một đường thẳng trong $\mathbb{C}^2$ đi qua $0$. Phân thớ tự nhiên $L \subseteq \mathbb{C}P^1 \times \mathbb{C}^2$ có thớ là chính đường thẳng này, như trong trường hợp thực (@def:vbd-tautological). Lấy liên thông cho bởi phép chiếu. Trên tập các đường thẳng $[1 : z]$ với $z \in \mathbb{C}$, lát cắt $s = (1, z)$ là một khung. Đạo hàm của nó là $ds = (0, dz)$. Hình chiếu của $(0, dz)$ lên đường thẳng chứa $s$ là $\frac{\langle (0, dz), s \rangle}{\langle s, s \rangle} s$, nên
$$ \omega = \frac{\bar{z} \, dz}{1 + |z|^2} . $$ {#eq:lcc-tautological-form}
:::

::: check chk:lcc-induced
1. Cho $\nabla$ là một liên thông trên $E$. Lát cắt nào của $\operatorname{End} E$ luôn song song?
2. Tính $\nabla(dx^k)$ trên $T^*M$ từ các ký hiệu Christoffel của một liên thông trên $TM$.
3. Cho $c$ là một đường cong đóng trong một mặt có định hướng với một mêtric Riemann, và cho $\nabla$ là một liên thông mêtric trên phân thớ tiếp xúc. Vì sao $P_c$ là một phép quay?
:::
