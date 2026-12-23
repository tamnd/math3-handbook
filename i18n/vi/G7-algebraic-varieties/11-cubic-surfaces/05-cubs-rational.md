---
title: "Hai đường thẳng chéo nhau"
source: content/G7-algebraic-varieties/11-cubic-surfaces/05-cubs-rational.md
source_hash: "5346229e"
translator: agent
reviewed_by: ""
---

## Năm đường cắt chung

Cho $l$ và $m$ là hai đường thẳng chéo nhau trên một mặt bậc ba trơn $S$. Chúng tồn tại theo @cor:cubs-skew. Một đường thẳng cắt cả hai được gọi là một *đường cắt chung* của $l$ và $m$.

::: proposition prop:cubs-transversals (Các đường thẳng cắt hai đường thẳng chéo nhau) {lean="none: the Lean files state the configuration of the 27 lines, but the lines of a smooth cubic surface that meet two skew lines need the five planes theorem, which is not there"}
Có đúng năm đường thẳng của $S$ cắt cả $l$ và $m$. Không có hai đường nào trong năm đường này cắt nhau.
:::

::: proof
Gọi $H_1, \dots, H_5$ là các mặt phẳng tiếp xúc tại ba điểm chứa $l$, với các đường thẳng $l_i, l_i'$ của @thm:cubs-five-planes. Đường thẳng $m$ không nằm trong $H_i$, vì nó không cắt $l$. Vậy nó cắt $H_i$ tại một điểm $p$, và $p$ nằm trên $l_i$ hoặc $l_i'$. Nếu $p$ nằm trên cả hai, thì $m$, $l_i$, $l_i'$ là ba đường thẳng của $S$ đi qua $p$. Chúng nằm trong một mặt phẳng theo @prop:cubs-three-lines, và mặt phẳng này là $H_i$. Điều này mâu thuẫn. Vậy $m$ cắt đúng một đường thẳng của mỗi cặp. Mọi đường thẳng của $S$ cắt $l$ đều thuộc các cặp này, nên có năm đường cắt chung. Các đường thẳng thuộc những cặp khác nhau không cắt nhau.
:::

## Một ánh xạ đến một mặt bậc hai

Lấy một điểm $p$ của $S$ không nằm trên $l$ và cũng không nằm trên $m$. Có đúng một đường thẳng đi qua $p$ cắt cả $l$ và $m$. Nếu đường thẳng này không nằm trong $S$, thì nó cắt $S$ tại một điểm của $l$, tại một điểm của $m$ và tại $p$. Vậy một điểm của $S$ cho một điểm của $l$ và một điểm của $m$. Ngược lại, hai điểm, một điểm trên $l$ và một điểm trên $m$, xác định một đường thẳng. Nếu đường thẳng này không nằm trong $S$, thì điểm thứ ba của nó trên $S$ là $p$ (@fig:cubs-skew). Một cặp điểm của hai đường thẳng là một điểm của $\mathbb{P}^1 \times \mathbb{P}^1$. Bây giờ ta viết điều này bằng các phương trình.

::: figure fig:cubs-skew {fig=g7-cubs-skew width=0.78}
Hai đường thẳng chéo nhau $l$ và $m$ của một mặt bậc ba trơn, với năm đường cắt chung $n_1, \dots, n_5$ của chúng trên mặt. Đường nét đứt nối một điểm của $l$ với một điểm của $m$, và $p$ là điểm thứ ba của nó trên mặt.
:::

Ta chọn các tọa độ sao cho $l$ là $z = w = 0$ và $m$ là $x = y = 0$. Vì $F$ bằng $0$ trên cả hai đường thẳng, mỗi hạng tử của $F$ chứa một trong các biến $x, y$ và một trong các biến $z, w$. Vậy
$$ F = P + R , $$ {#eq:cubs-pr}
trong đó $P$ có bậc $2$ theo $x, y$ và bậc $1$ theo $z, w$, còn $R$ có bậc $1$ theo $x, y$ và bậc $2$ theo $z, w$. Ta viết
$$ P = zP_1(x, y) + wP_2(x, y) , \qquad R = xR_1(z, w) + yR_2(z, w) . $$ {#eq:cubs-pr-parts}
Tại một điểm $[x : y : 0 : 0]$ của $l$ các đạo hàm của $F$ là $0, 0, P_1, P_2$. Vì $F$ trơn, $P_1$ và $P_2$ không có không điểm chung nào trong $\mathbb{P}^1$. Tương tự, $R_1$ và $R_2$ không có không điểm chung nào.

Với một điểm $q = ([x : y], [z : w])$ của $\mathbb{P}^1 \times \mathbb{P}^1$, các điểm của đường thẳng ứng với $q$ là $[\sigma x : \sigma y : \tau z : \tau w]$, và
$$ F(\sigma x, \sigma y, \tau z, \tau w) = \sigma\tau \, \big( \sigma P(x, y, z, w) + \tau R(x, y, z, w) \big) . $$ {#eq:cubs-third-point}
Các không điểm $\tau = 0$ và $\sigma = 0$ là các điểm trên $l$ và $m$. Không điểm thứ ba là $[\sigma : \tau] = [R : -P]$.

::: theorem thm:cubs-rational (Các mặt bậc ba trơn là hữu tỉ) {lean="none: Mathlib has no morphisms of a cubic surface to P^1 x P^1 and no birational equivalence of varieties, so this theorem has no statement there"}
Cho $S$ là một mặt bậc ba trơn với hai đường thẳng chéo nhau $l$, $m$ trong các tọa độ ở trên.

1. Có một cấu xạ $\varphi : S \to \mathbb{P}^1 \times \mathbb{P}^1$ với $\varphi([x : y : z : w]) = ([x : y], [z : w])$ ở ngoài $l$ và $m$.
2. Cấu xạ $\varphi$ là một tương đương song hữu tỉ với nghịch đảo
$$ \psi : \mathbb{P}^1 \times \mathbb{P}^1 \dashrightarrow S , \qquad ([x : y], [z : w]) \mapsto [xR : yR : -zP : -wP] . $$ {#eq:cubs-psi}
3. Mặt $S$ là một đa tạp hữu tỉ.
:::

::: proof
*Phần 1.* Ánh xạ $[x : y : z : w] \mapsto [z : w]$ là một cấu xạ trên $S \setminus l$. Ta cần một công thức khác ở gần $l$. Mỗi hạng tử của $R$ có tổng số mũ của $z$ và $w$ bằng hai, nên $R = zU + wV$ với các dạng $U$, $V$ bậc $2$ có các hạng tử đều chứa $z$ hoặc $w$. Trên $S$ ta có
$$ 0 = P + R = z(P_1 + U) + w(P_2 + V) . $$
Vậy $[z : w] = [-(P_2 + V) : P_1 + U]$ tại mọi điểm của $S$ mà tại đó cả hai vế đều xác định. Trên $l$ ta có $U = V = 0$, và $P_1$, $P_2$ không cùng bằng $0$. Vậy vế phải xác định tại mỗi điểm của $l$, và hai công thức cùng nhau xác định một cấu xạ $S \to \mathbb{P}^1$. Do tính đối xứng, $[x : y]$ cũng mở rộng được thành một cấu xạ.

*Phần 2.* Các thành phần của $\psi$ có bậc $2$ theo $x, y$ và bậc $2$ theo $z, w$. Theo @eq:cubs-third-point các giá trị nằm trong $S$. Cả $P$ và $R$ đều khác $0$, vì $P_1, P_2$ không có không điểm chung nào, và điều tương tự đúng với $R_1, R_2$. Vậy $\psi$ là một ánh xạ hữu tỉ, xác định tại những điểm mà $P$ và $R$ không cùng bằng $0$. Tại những điểm mà cả $P$ và $R$ khác $0$, ta có $\varphi(\psi(q)) = q$. Bây giờ cho $p = [x : y : z : w] \in S$ là một điểm ở ngoài $l$ và $m$ với $R(p) \ne 0$. Khi đó $P(p) = -R(p)$, nên
$$ \psi(\varphi(p)) = [xR : yR : -zP : -wP] = [xR : yR : zR : wR] = p . $$
Có những điểm như vậy. Mặt $S$ bất khả quy và không nằm trong mặt phẳng nào, và $R$ không đồng nhất bằng $0$ trên $S$, vì $R$ không phải là bội của $F = P + R$. Vậy các tập mở mà ta dùng là trù mật, và $\varphi$ và $\psi$ là nghịch đảo của nhau với tư cách các ánh xạ hữu tỉ.

*Phần 3.* Tích $\mathbb{P}^1 \times \mathbb{P}^1$ chứa tập mở $\mathbb{A}^1 \times \mathbb{A}^1 = \mathbb{A}^2$ (@prop:mrat-product). Vậy nó song hữu tỉ với $\mathbb{P}^2$, và $S$ cũng vậy.
:::

Tại các điểm của $l$ ánh xạ này cũng có một ý nghĩa hình học. Với $p = [x : y : 0 : 0] \in l$, mặt phẳng tiếp xúc có phương trình $zP_1(x, y) + wP_2(x, y) = 0$. Nó chứa $l$, và nó cắt $m$ tại điểm $[z : w] = [-P_2 : P_1]$. Vậy thành phần thứ hai của $\varphi$ chuyển $p$ thành điểm $\mathbb{T}_pS \cap m$.

::: example ex:cubs-fermat-map (Mặt Fermat)
Cho $\operatorname{char} k \ne 3$, và cho $\zeta \ne 1$ là một căn bậc ba của $1$, nên $1 + \zeta + \zeta^2 = 0$. Với mặt Fermat ta lấy $m$ là $x + y = z + w = 0$ và $l$ là $x + \zeta y = z + \zeta w = 0$. Các dạng $u_1 = x + y$, $u_2 = z + w$, $v_1 = x + \zeta y$, $v_2 = z + \zeta w$ là các tọa độ. Ta có $x + \zeta^2y = -\zeta(u_1 + \zeta v_1)$, và tương tự với $z$ và $w$. Vậy
$$ x^3 + y^3 + z^3 + w^3 = -\zeta u_1v_1(u_1 + \zeta v_1) - \zeta u_2v_2(u_2 + \zeta v_2) = -\zeta(P + R) $$
với $P = u_1^2v_1 + u_2^2v_2$ và $R = \zeta(u_1v_1^2 + u_2v_2^2)$. Theo @eq:cubs-psi điểm của mặt ứng với cặp $([u_1 : u_2], [v_1 : v_2])$ có các tọa độ mới $u_1R$, $u_2R$, $-v_1P$, $-v_2P$. Điều này cho mọi điểm ở ngoài $27$ đường thẳng bằng các đa thức. Các đường cắt chung ứng với năm không điểm chung của $P$ và $R$. Đó là các cặp với $u_1 = v_2 = 0$ và với $u_2 = v_1 = 0$, và ba cặp với $[u_1 : u_2] = [v_1 : v_2]$ và $u_1^3 = -u_2^3$.
:::

::: check chk:cubs-rational
1. Ánh xạ $\varphi$ chuyển những đường cong nào của $S$ thành một điểm?
2. Cho $q \in \mathbb{P}^1 \times \mathbb{P}^1$ với $P(q) = 0$ và $R(q) \ne 0$. Điểm $\psi(q)$ là gì?
3. Có bao nhiêu đường thẳng của $S$ không cắt $l$ và cũng không cắt $m$?
:::
