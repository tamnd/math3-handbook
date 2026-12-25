---
title: "Các đường thẳng đi qua một điểm"
source: content/G7-algebraic-varieties/11-cubic-surfaces/02-cubs-points.md
source_hash: "8a0c3d2d"
translator: agent
reviewed_by: ""
---

## Thiết diện phẳng

::: definition def:cubs-surface (Mặt bậc ba)
Một **mặt bậc ba** là một đa tạp $S = V(F) \subset \mathbb{P}^3$ với một dạng $F \ne 0$ bậc $3$ theo bốn biến. Nó là một *mặt bậc ba trơn* nếu $F$ là một dạng trơn, tức là nếu $F$ và bốn đạo hàm riêng của nó không có không điểm chung nào trong $\mathbb{P}^3$.
:::

::: lean def:cubs-surface
:::

Theo @prop:tspc-smooth-form, khi đó đa tạp $S$ trơn, có số chiều $2$, và $I(S) = (F)$. Vậy mặt phẳng tiếp xúc $\mathbb{T}_pS$ tại một điểm $p = [a]$ của $S$ có phương trình $\sum_j \frac{\partial F}{\partial x_j}(a) \, x_j = 0$. Mặt phẳng $x^3 = 0$ cho thấy nên đòi hỏi một dạng trơn, chứ không chỉ một đa tạp trơn.

Để tìm các đường thẳng trên $S$ ta cắt $S$ bằng các mặt phẳng. Cho $H$ là một mặt phẳng. Ta chọn các tọa độ $x, y, z, w$ sao cho $H$ là $w = 0$. Khi đó $F_H(x, y, z) = F(x, y, z, 0)$ bằng $0$ hoặc là một dạng bậc $3$ trên $H = \mathbb{P}^2$, và $S \cap H$ là tập không điểm của nó. Ta gọi $F_H$ là *thiết diện* của $S$ cắt bởi $H$.

::: proposition prop:cubs-plane-sections (Thiết diện phẳng) {lean="none: Mathlib has no smooth cubic surfaces with their tangent planes and no factorization of plane cubics, so the plane sections have no statement there"}
Cho $S = V(F)$ là một mặt bậc ba trơn và $H$ là một mặt phẳng.

1. Ta có $F_H \ne 0$, và $F_H$ không có nhân tử bội.
2. Tập $S \cap H$ là một đường bậc ba bất khả quy, hoặc một đường conic bất khả quy và một đường thẳng, hoặc hợp của ba đường thẳng khác nhau.
3. Một điểm $p \in S \cap H$ là một điểm kỳ dị của $F_H$ khi và chỉ khi $H = \mathbb{T}_pS$.
4. Mặt $S$ bất khả quy.
:::

::: proof
*Phần 1.* Ta có $F = wQ + F_H(x, y, z)$ với một dạng $Q$ bậc $2$ theo $x, y, z, w$. Giả sử $F_H = g^2h$ với các dạng tuyến tính $g \ne 0$ và $h$ theo $x, y, z$. Điều này bao gồm mọi trường hợp trái với khẳng định, kể cả $F_H = 0$ với $h = 0$. Tập $w = g = 0$ là một đường thẳng. Vậy nó có một điểm $p$ với $Q(p) = 0$ (@prop:pvar-line-hypersurface). Mọi đạo hàm của các tích $wQ$ và $g^2h$ là tổng của các hạng tử có nhân tử $w$, $g$ hoặc $Q$. Vậy $F$ và các đạo hàm của nó bằng $0$ tại $p$. Điều này mâu thuẫn.

*Phần 2* suy ra từ đó. Các nhân tử của $F_H$ có bậc $3$, hoặc $2$ và $1$, hoặc $1$, $1$ và $1$, và chúng không tỉ lệ với nhau.

*Phần 3.* Điểm $p$ là điểm kỳ dị của $F_H$ khi và chỉ khi các đạo hàm của $F$ theo $x$, $y$, $z$ bằng $0$ tại $p$. Điều này có nghĩa là phương trình của $\mathbb{T}_pS$ là một bội của $w$.

*Phần 4.* Nếu $S$ khả quy thì $F$ có một nhân tử thực sự, và một nhân tử là tuyến tính. Thiết diện cắt bởi mặt phẳng của nhân tử này bằng $0$, trái với phần 1.
:::

## Nhiều nhất là ba đường thẳng

::: proposition prop:cubs-three-lines (Các đường thẳng đi qua một điểm) {lean="none: Mathlib has no tangent planes of a cubic surface with the lines through a point, so this statement is not there"}
Cho $p$ là một điểm của một mặt bậc ba trơn $S = V(F)$.

1. Mọi đường thẳng đi qua $p$ và nằm trong $S$ đều nằm trong mặt phẳng tiếp xúc $H = \mathbb{T}_pS$.
2. Có nhiều nhất là ba đường thẳng như vậy.
3. Có đúng ba đường khi và chỉ khi $p$ là một điểm có bội $3$ trên $F_H$. Khi đó $S \cap H$ là hợp của ba đường thẳng này.
:::

::: proof
Đặt $p = [a]$. Nếu đường thẳng đi qua $p$ và $[v]$ nằm trong $S$, thì $F(a + tv) = 0$ với mọi $t$. Hệ số của $t$ trong đa thức này là $\sum_j \frac{\partial F}{\partial x_j}(a) \, v_j$. Vậy $[v] \in \mathbb{T}_pS$, và đây là phần 1. Khi đó các đường thẳng ấy chứa trong $S \cap H$, và mỗi đường cho một nhân tử tuyến tính của $F_H \ne 0$. Vậy có nhiều nhất là ba đường. Trong @exr:cubs-three-lines bạn chứng minh phần 3.
:::

Mọi trường hợp đều xảy ra (@fig:cubs-point). Phần lớn các điểm của $S$ không nằm trên đường thẳng nào của $S$, vì ta sẽ thấy rằng $S$ chỉ có hữu hạn đường thẳng.

::: figure fig:cubs-point {fig=g7-cubs-point width=0.95}
Thiết diện của một mặt bậc ba trơn cắt bởi mặt phẳng tiếp xúc tại một điểm $p$ nằm trên một, hai hoặc ba đường thẳng của mặt. Với một đường thẳng, còn có một đường conic đi qua $p$. Với hai đường thẳng, đường thẳng thứ ba của mặt phẳng không chứa $p$.
:::

Ba đường thẳng đi qua cùng một điểm là một ngoại lệ, và những điểm có điều đó mang một tên riêng.

::: definition def:cubs-eckardt (Điểm Eckardt)
Một điểm $p$ của một mặt bậc ba trơn $S$ là một **điểm Eckardt** của $S$ nếu có ba đường thẳng của $S$ đi qua $p$.
:::

::: lean def:cubs-eckardt
:::

::: example ex:cubs-eckardt-fermat (Các điểm Eckardt của mặt Fermat)
Cho $\operatorname{char} k \ne 3$ và cho $S$ là mặt Fermat @eq:cubs-fermat. Tại $p = [1 : -\omega : 0 : 0]$ với $\omega^3 = 1$, các đạo hàm là $3$, $3\omega^2$, $0$, $0$. Vậy mặt phẳng tiếp xúc là $x + \omega^2y = 0$. Trong mặt phẳng này $x^3 = -y^3$, và thiết diện là $z^3 + w^3$. Nó là tích của ba dạng tuyến tính bằng $0$ tại $p$. Vậy $p$ là một điểm Eckardt, và các đường thẳng là $x + \omega^2y = z + \omega'w = 0$. Có $6$ cặp biến và $3$ căn bậc ba. Vậy mặt này có ít nhất $18$ điểm Eckardt. Trong @sec:cubs-real ta thấy rằng không có điểm nào khác nếu đặc số khác $2$, và rằng đặc số $2$ thì khác.
:::

::: check chk:cubs-points
1. Mặt $xyz = w^3$ chứa điểm $p = [0 : 0 : 1 : 0]$. Điểm $p$ có phải là một điểm trơn không? Những đường thẳng nào của mặt đi qua $p$?
2. Thiết diện của một mặt bậc ba trơn cắt bởi một mặt phẳng $H$ gồm ba đường thẳng không cùng đi qua một điểm. Tại những điểm nào của $S$ thì $H$ là mặt phẳng tiếp xúc?
3. Vì sao không thể có vô hạn điểm của một mặt bậc ba trơn có cùng một mặt phẳng tiếp xúc?
:::
