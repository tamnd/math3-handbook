---
title: "Hệ thức đèn lồng"
source: content/G17-geometric-group-theory/10-mapping-class-groups/06-mcgs-lantern.md
source_hash: "de417ba8"
translator: agent
reviewed_by: ""
---

Cho $L$ là một đĩa có ba lỗ. Biên của nó gồm đường tròn ngoài $d_0$ và các đường tròn $d_1, d_2, d_3$ của các lỗ. Ta viết $T_{d_j}$ cho phép xoắn dọc theo một đường cong song song với $d_j$. Các lỗ nằm ở các đỉnh của một tam giác, cùng chiều kim đồng hồ theo thứ tự $1, 2, 3$. Cho $x$ là một đường cong tròn quanh các lỗ $1$ và $2$, cho $y$ đi quanh $2$ và $3$, và $z$ đi quanh $3$ và $1$ (@fig:mcgs-lantern).

::: figure fig:mcgs-lantern {fig=g17-mcgs-lantern width=1.0}
(a) Đĩa có ba lỗ và các đường cong $x, y, z$, mỗi đường cong đi quanh hai lỗ. (b) Các cung $e_1, e_2, e_3$ từ điểm $*$ đến các lỗ. (c) Ảnh của $e_1$ dưới $T_xT_yT_z$. Nó đi một vòng quanh mọi lỗ và một vòng quanh lỗ $1$.
:::

::: proposition prop:mcgs-lantern (Hệ thức đèn lồng) {lean="none: not in Mathlib"}
Trong $\operatorname{Mod}(L)$, và trong $\operatorname{Mod}(S)$ với mỗi mặt $S$ chứa $L$,
$$ T_xT_yT_z = T_{d_0}T_{d_1}T_{d_2}T_{d_3} . $$ {#eq:mcgs-lantern}
:::

Đây là **hệ thức đèn lồng**. Thứ tự là quan trọng: $x, y, z$ nối tiếp nhau cùng chiều kim đồng hồ, và $T_z$ được áp dụng trước tiên.

::: proof
Chọn các cung $e_j$ từ một điểm $*$ trên $d_0$ đến $d_j$ như trong hình. Chúng cắt $L$ thành một đĩa. Theo @lem:mcgs-arcs, chỉ cần so sánh các ảnh của $e_j$, sai khác đồng luân với các đầu mút cố định.

Cho $u_j$ là vòng từ $*$ dọc theo $e_j$, đi một vòng quanh $d_j$ ngược chiều kim đồng hồ, rồi quay về. Đặt $X = u_1u_2$, $Y = u_2u_3$ và $U = u_1u_2u_3$; vòng $U$ đi một vòng quanh mọi lỗ. Đường cong $x$ là vòng $X$ không có điểm gốc, và $y$ là $Y$. Đường cong $z$ đi qua bên dưới lỗ $2$. Nếu bạn đi đến $z$ dọc theo $e_1$ rồi đi một vòng, bạn được $Z_1 = Uu_2^{-1}$, và dọc theo $e_3$ bạn được $Z_3 = u_2^{-1}U$. Một cung đi vào một trong các đường cong thì rẽ trái, nên trước hết nó đi vòng cùng chiều kim đồng hồ. Điều này cho bảng dưới đây. Các cung không được nêu tên thì cố định.

| Ánh xạ | Ảnh của các cung | Ảnh của các vòng |
| --- | --- | --- |
| $T_x$ | $e_j \mapsto X^{-1}e_j$ với $j = 1, 2$ | $u_j \mapsto X^{-1}u_jX$ |
| $T_y$ | $e_j \mapsto Y^{-1}e_j$ với $j = 2, 3$ | $u_j \mapsto Y^{-1}u_jY$ |
| $T_z$ | $e_j \mapsto Z_j^{-1}e_j$ với $j = 1, 3$ | $u_j \mapsto Z_j^{-1}u_jZ_j$ |

Bây giờ ta tính. Ánh xạ $T_y$ cố định $Y$ và $u_1$, nên nó biến $Z_1 = u_1Yu_2^{-1}$ thành $u_1u_2^{-1}Y = u_1u_3$. Do đó
$$ T_xT_yT_z(e_1) = T_x(u_3^{-1}u_1^{-1}e_1) = u_3^{-1} \cdot X^{-1}u_1^{-1}X \cdot X^{-1}e_1 = U^{-1}u_1^{-1}e_1 . $$
Tương tự, $T_xT_yT_z(e_2) = T_x(u_3^{-1}u_2^{-1}e_2) = U^{-1}u_2^{-1}e_2$. Với cung thứ ba, $T_y$ biến $Z_3 = u_2^{-1}u_1Y$ thành $Y^{-1}u_2^{-1}Yu_1Y$, nên $T_yT_z(e_3) = Y^{-1}u_1^{-1}Y^{-1}u_2 \cdot e_3 = Y^{-1}u_1^{-1}u_3^{-1}e_3$, và $T_x$ biến phần tử này thành $u_3^{-1}X^{-1}u_2^{-1}X \cdot X^{-1}u_1^{-1}X \cdot u_3^{-1}e_3 = U^{-1}u_3^{-1}e_3$. Ở vế kia của hệ thức, $T_{d_j}(e_j) = u_j^{-1}e_j$ và $T_{d_0}(e_j) = U^{-1}e_j$, vì mỗi cung rẽ trái tại $d_0$ và tại $d_j$. Vậy vế phải cũng biến $e_j$ thành $U^{-1}u_j^{-1}e_j$.

Các ánh xạ của $L$ mở rộng lên $S$ bằng ánh xạ đồng nhất, nên hệ thức đúng trong $\operatorname{Mod}(S)$.
:::

Dehn đã biết hệ thức này, và Johnson đã tìm lại nó và đặt tên cho nó [@johnson1979]. Nó có ba phép xoắn ở một vế và bốn phép xoắn ở vế kia, với một hệ quả mạnh.

::: theorem thm:mcgs-perfect (Abel hóa) {lean="none: not in Mathlib"}
1. Với $g \geq 3$, mỗi đồng cấu từ $\operatorname{Mod}(S_g)$ đến một nhóm abel là tầm thường.
2. Abel hóa của $\operatorname{Mod}(S_1) = \mathrm{SL}(2, \mathbb{Z})$ là $\mathbb{Z}/12$.
:::

::: proof
1. Cho $C$ là một mặt liên thông có giống $g - 3$ và bốn đường tròn biên. Dán $L$ và $C$ dọc theo các đường tròn của chúng. Kết quả là một mặt đóng có giống $(g - 3) + 3 = g$, nên nó là $S_g$. Không đường cong nào trong bảy đường cong của @eq:mcgs-lantern tách mặt này. Với $d_j$, điều này đúng vì ba đường tròn còn lại vẫn nối $C$ với $L$. Các đường cong $x$, $y$ và $z$ cắt $L$ thành hai mảnh, và cả hai mảnh đều chạm $C$. Theo @prop:mcgs-change và @eq:mcgs-conjugation, mọi phép xoắn dọc theo các đường cong không tách đều liên hợp với nhau. Vậy chúng có cùng ảnh $t$ trong một nhóm abel, viết theo phép cộng. Hệ thức đèn lồng cho $3t = 4t$, nên $t = 0$. Theo @thm:mcgs-dehn-lickorish, các phép xoắn này sinh ra $\operatorname{Mod}(S_g)$.
2. Cho $h$ là một đồng cấu đến một nhóm abel. Theo hệ thức bện, $h(T_a) = h(T_b) = t$, và $t$ sinh ra ảnh. Từ $(T_aT_b)^6 = 1$ ta được $12t = 0$. Vậy abel hóa là cyclic, và cấp của nó là một ước của $12$. Theo @thm:bsth-sl2, có một đồng cấu đến $\mathbb{Z}/12$ với $S \mapsto 3$ và $U \mapsto 2$, vì $4 \cdot 3 = 6 \cdot 2 = 0$ và $2 \cdot 3 = 3 \cdot 2$. Nó là toàn ánh, vì $3 - 2 = 1$.
:::

Với $g = 2$, abel hóa là $\mathbb{Z}/10$. Điều này suy ra từ một trình bày của nhóm mà ở đây ta không có [@korkmaz2002]. Powell là người đầu tiên chứng minh phần 1 [@powell1978], và chứng minh ngắn dùng hệ thức đèn lồng là của Harer [@farbmargalit2012].

::: check chk:mcgs-lantern
1. Vì sao chứng minh của phần 1 không dùng được với $g = 2$?
2. Cho $g \geq 3$. Chứng tỏ rằng $\operatorname{Mod}(S_g)$ không có nhóm con nào có chỉ số $2$.
:::
