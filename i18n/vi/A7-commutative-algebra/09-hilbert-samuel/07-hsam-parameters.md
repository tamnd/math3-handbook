---
title: "Hệ tham số"
source: content/A7-commutative-algebra/09-hilbert-samuel/07-hsam-parameters.md
source_hash: "0e1743f9"
translator: agent
reviewed_by: ""
---

Theo định lý chiều, một vành địa phương Noether có số chiều $d$ có một iđêan định nghĩa với $d$ phần tử sinh, và không có iđêan định nghĩa nào với ít phần tử sinh hơn. Các phần tử sinh như vậy đóng vai trò các tọa độ.

::: definition def:hsam-parameters (Hệ tham số)
Cho $(A, \mathfrak{m}, k)$ là một vành địa phương Noether có số chiều $d$. Một **hệ tham số** của $A$ là một dãy gồm $d$ phần tử $x_1, \dots, x_d \in \mathfrak{m}$ sinh ra một iđêan định nghĩa của $A$.
:::

::: lean def:hsam-parameters
:::

Các phần tử này không nhất thiết sinh ra $\mathfrak{m}$. Chúng phải cắt ra điểm đóng, nên $A/(x_1, \dots, x_d)$ phải có độ dài hữu hạn. Nếu $d = 0$, dãy rỗng là hệ tham số duy nhất. Trong $k[x_1, \dots, x_r]_{(x_1, \dots, x_r)}$, các biến tạo thành một hệ tham số, và các lũy thừa $x_1^{a_1}, \dots, x_r^{a_r}$ bất kỳ với $a_i \ge 1$ cũng vậy.

::: proposition prop:hsam-parameters-exist (Sự tồn tại và mở rộng của hệ tham số)
Cho $(A, \mathfrak{m}, k)$ là một vành địa phương Noether có số chiều $d$.

1. Vành $A$ có một hệ tham số.
2. Với mọi $x_1, \dots, x_i \in \mathfrak{m}$, ta có $\dim A/(x_1, \dots, x_i) \ge d - i$.
3. Các phần tử $x_1, \dots, x_i \in \mathfrak{m}$ với $i \le d$ là phần đầu của một hệ tham số khi và chỉ khi $\dim A/(x_1, \dots, x_i) = d - i$.
:::

::: proof
1. Đây là đẳng thức $\delta(A) = \dim A$ của @thm:hsam-dimension.
2. Áp dụng phần 1 của @prop:hsam-hypersurface $i$ lần.
3. Đặt $B = A/(x_1, \dots, x_i)$. Cho $x_1, \dots, x_d$ là một hệ tham số. Khi đó chia $B$ cho $d - i$ phần tử cho một vành có số chiều $0$, nên phần 2 cho $B$ kéo theo $0 \ge \dim B - (d - i)$. Cùng với phần 2 cho $A$, ta có $\dim B = d - i$. Ngược lại, cho $\dim B = d - i$. Theo phần 1 cho $B$, có $x_{i + 1}, \dots, x_d \in \mathfrak{m}$ với ảnh tạo thành một hệ tham số của $B$. Khi đó $A/(x_1, \dots, x_d)$ có độ dài hữu hạn, nên $x_1, \dots, x_d$ là một hệ tham số của $A$.
:::

::: lean prop:hsam-parameters-exist
:::

Theo phần 3 và @prop:hsam-hypersurface, một phần tử $f \in \mathfrak{m}$ không là ước của không là phần tử đầu tiên của một hệ tham số.

## Hai cặp trên mặt nón

Cho $A$ là vành địa phương của mặt nón $xz = y^2$ tại gốc tọa độ, nên $\dim A = 2$.

Cặp $(x, z)$ là một hệ tham số. Thương $A/(x, z)$ là $k[y]/(y^2)$, có độ dài $2$. Nói cách khác, $y^2 = xz$ cho $\mathfrak{m}^2 \subseteq (x, z)$.

Cặp $(x, y)$ không phải là một hệ tham số. Thương $A/(x, y)$ là $k[z]_{(z)}$, có số chiều $1$. Về mặt hình học, mặt phẳng $x = 0$ tiếp xúc với mặt nón dọc theo đường thẳng $x = y = 0$. Trên đường thẳng này $y$ đã triệt tiêu, nên phương trình thứ hai không cắt bớt gì. Mặt phẳng $z = 0$ chỉ gặp đường thẳng đó tại đỉnh (@fig:hsam-parameters).

::: figure fig:hsam-parameters {fig=a7-hsam-parameters width=0.55}
Mặt nón $xz = y^2$ với hai đường thẳng mà các mặt phẳng $x = 0$ và $z = 0$ cắt ra trên nó. Hai đường thẳng gặp nhau tại đỉnh. Các phương trình $x = z = 0$ để lại vành $k[y]/(y^2)$ có độ dài $2$, một điểm béo, được đánh dấu bằng vòng tròn quanh đỉnh.
:::

::: check chk:hsam-parameters
1. Với những $a, b \ge 1$ nào thì $(x^a, z^b)$ là một hệ tham số của mặt nón tại gốc tọa độ?
2. Trong $x$, $y$ và $y - x$, những phần tử nào là hệ tham số của đường cong nút tại gốc tọa độ?
3. Tìm một hệ tham số của vành địa phương của $k[x, y, z]/(xy, xz)$ tại gốc tọa độ.
:::
