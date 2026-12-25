---
title: Linh hóa tử
source: content/A2-advanced-linear-algebra/03-duality/04-dual-annihilators.md
source_hash: "98bcce0b"
translator: agent
reviewed_by: ""
---

Một không gian con $W$ của $V$ có thể được mô tả từ bên trong, bằng các vectơ sinh ra nó, hoặc từ bên ngoài, bằng các phiếm hàm triệt tiêu trên nó. Mặt phẳng $x + y + z = 0$ trong $\mathbb{R}^3$ được cho từ bên ngoài: nó là tập mà tại đó một phiếm hàm bằng không. Mục này nghiên cứu cách mô tả từ bên ngoài.

## Linh hóa tử của một không gian con

::: definition def:dual-annihilator (Linh hóa tử)
Cho $W$ là một không gian con của $V$. **Linh hóa tử** của $W$ là tập các phiếm hàm bằng không trên $W$:
$$ W^0 = \{ \varphi \in V^{*} : \varphi(w) = 0 \text{ với mọi } w \in W \} . $$
:::

::: lean def:dual-annihilator
:::

$W^0$ là một không gian con của $V^{*}$: nếu $\varphi$ và $\psi$ bằng không trên $W$ thì $\varphi + \psi$ và $c\varphi$ cũng vậy. Có hai trường hợp hiển nhiên: $\{0\}^0 = V^{*}$, và $V^0 = \{0\}$. Không gian con càng lớn thì một phiếm hàm càng phải thỏa mãn nhiều điều kiện, nên linh hóa tử càng nhỏ: nếu $W_1 \subseteq W_2$ thì $W_2^0 \subseteq W_1^0$.

::: example ex:dual-annihilator-line (Linh hóa tử của một đường thẳng trong R^3)
Cho $L$ là đường thẳng sinh bởi $w = (1, 1, 1)$ trong $\mathbb{R}^3$. Một phiếm hàm $\varphi(x, y, z) = ax + by + cz$ triệt tiêu trên $L$ đúng khi $\varphi(w) = a + b + c = 0$. Vậy $L^0$ là mặt phẳng $a + b + c = 0$ trong không gian các hàng $(a, b, c)$. Nó có số chiều 2, với cơ sở $\varphi_1 = x - y$ và $\varphi_2 = y - z$. Hạt nhân của $\varphi_1$ và $\varphi_2$ là hai mặt phẳng chứa $L$, và $L$ là giao của chúng.
:::

@fig:dual-annihilator vẽ cả hai phía của ví dụ. Bên trái là đường thẳng và hai trong số các mặt phẳng chứa nó. Bên phải là mặt phẳng $L^0$ của các phiếm hàm. Mỗi điểm của $L^0$ là một phiếm hàm có hạt nhân là một mặt phẳng chứa $L$.

::: figure fig:dual-annihilator {fig=a2-dual-annihilator width=1}
Một đường thẳng và linh hóa tử của nó. (a) Đường thẳng $L$ sinh bởi $(1, 1, 1)$ trong $V = \mathbb{R}^3$, và hạt nhân của $\varphi_1 = x - y$ và $\varphi_2 = y - z$, hai mặt phẳng chứa $L$. (b) Mặt phẳng $L^0$ của các phiếm hàm $ax + by + cz$ với $a + b + c = 0$, vẽ trong các tọa độ $(a, b, c)$ của $V^{*}$, với các điểm $\varphi_1$ và $\varphi_2$.
:::

## Số chiều của linh hóa tử

Trong ví dụ, $\dim L + \dim L^0 = 1 + 2 = 3$. Điều này đúng với mọi không gian con của một không gian hữu hạn chiều. Chứng minh gọn nhất đi qua không gian thương $V/W$.

::: theorem thm:dual-annihilator-dimension (Số chiều của một linh hóa tử)
Cho $W$ là một không gian con của $V$, và cho $q \colon V \to V/W$ là ánh xạ thương. Khi đó $\psi \mapsto \psi \circ q$ là một đẳng cấu
$$ (V/W)^{*} \cong W^0 . $$
Nếu $V$ hữu hạn chiều thì
$$ \dim W + \dim W^0 = \dim V . $$ {#eq:dual-annihilator-dimension}
:::

::: proof
Với $\psi$ trong $(V/W)^{*}$, phiếm hàm $\psi \circ q$ bằng không trên $W$, vì $q$ cũng vậy. Vậy ánh xạ $\psi \mapsto \psi \circ q$ đi vào $W^0$, và nó tuyến tính. Nó là đơn ánh: nếu $\psi \circ q = 0$ thì $\psi$ bằng không trên mọi lớp kề $q(v)$, nên $\psi = 0$. Nó là toàn ánh: một phiếm hàm $\varphi$ bằng không trên $W$ phân tích được thành $\varphi = \bar{\varphi} \circ q$ theo @thm:quo-universal. Trong trường hợp hữu hạn chiều, @thm:dual-basis và @thm:quo-dimension cho $\dim W^0 = \dim (V/W)^{*} = \dim V/W = \dim V - \dim W$.
:::

::: lean thm:dual-annihilator-dimension
:::

Một cơ sở của $W^0$ dễ viết ra từ một cơ sở thích hợp của $V$. Mở rộng một cơ sở $b_1, \dots, b_k$ của $W$ thành một cơ sở $b_1, \dots, b_n$ của $V$, và cho $\varphi_1, \dots, \varphi_n$ là cơ sở đối ngẫu. Khi đó $\varphi_{k+1}, \dots, \varphi_n$ là một cơ sở của $W^0$. Một bài tập mức 3 yêu cầu chứng minh điều này. Trong @ex:dual-annihilator-line, cơ sở $(1, 1, 1)$, $(0, 1, 1)$, $(0, 0, 1)$ của $\mathbb{R}^3$ có cơ sở đối ngẫu $x$, $y - x$, $z - y$, và hai phiếm hàm sau sinh ra $L^0$.

## Không gian con của V và của đối ngẫu của nó

Linh hóa tử biến các không gian con của $V$ thành các không gian con của $V^{*}$. Theo chiều ngược lại, một tập $S$ các phiếm hàm có một tập không điểm chung
$$ Z(S) = \{ v \in V : \varphi(v) = 0 \text{ với mọi } \varphi \in S \} , $$
là một không gian con của $V$. Với một tập các hàng, $Z(S)$ là tập nghiệm của hệ thuần nhất có các hàng đó. Trong trường hợp hữu hạn chiều, hai phép toán này đảo ngược nhau.

::: proposition prop:dual-annihilator-match (Không gian con của V và của đối ngẫu của nó tương ứng với nhau)
Cho $V$ có số chiều $n$. Khi đó $W \mapsto W^0$ là một tương ứng một đối một giữa các không gian con của $V$ và các không gian con của $V^{*}$. Nghịch đảo của nó là $U \mapsto Z(U)$. Nó đảo ngược quan hệ bao hàm, nó gửi số chiều $k$ tới số chiều $n - k$, và
$$ (W_1 + W_2)^0 = W_1^0 \cap W_2^0 , \qquad (W_1 \cap W_2)^0 = W_1^0 + W_2^0 . $$
:::

::: proof
Trước hết, $Z(W^0) = W$. Mỗi vectơ của $W$ là một không điểm chung của $W^0$, nên $W \subseteq Z(W^0)$. Nếu $v \notin W$ thì $v + W \neq 0$ trong $V/W$. Theo @prop:dual-evaluation-injective, áp dụng cho $V/W$, có một $\psi$ trong $(V/W)^{*}$ với $\psi(v + W) \neq 0$. Khi đó $\psi \circ q$ nằm trong $W^0$ và khác không tại $v$, nên $v \notin Z(W^0)$.

Tiếp theo, $Z(U)^0 = U$ với mỗi không gian con $U$ của $V^{*}$. Mỗi phiếm hàm của $U$ triệt tiêu trên $Z(U)$, nên $U \subseteq Z(U)^0$. Về số chiều, áp dụng @thm:dual-annihilator-dimension cho $U$ bên trong $V^{*}$: $\dim U^0 = n - \dim U$, trong đó $U^0$ nằm trong $V^{**}$. Ánh xạ lấy giá trị $E$ của @thm:dual-double-dual là một đẳng cấu, và $E(v)$ nằm trong $U^0$ đúng khi $v$ nằm trong $Z(U)$. Vậy $\dim Z(U) = n - \dim U$, và theo @eq:dual-annihilator-dimension, $\dim Z(U)^0 = \dim U$. Một không gian con của $Z(U)^0$ có cùng số chiều thì bằng toàn bộ nó.

Vậy hai ánh xạ là nghịch đảo của nhau. Một phiếm hàm triệt tiêu trên $W_1 + W_2$ đúng khi nó triệt tiêu trên $W_1$ và trên $W_2$, điều này cho công thức thứ nhất. Công thức thứ hai là một bài tập mức 3.
:::

::: lean prop:dual-annihilator-match
:::

Mệnh đề này là một cuốn từ điển. Một không gian con có số chiều $k$ trong $V$ cũng chính là một không gian con có số chiều $n - k$ trong $V^{*}$: không gian các phương trình cắt ra nó. Các đường thẳng trong $\mathbb{R}^3$ ứng với các mặt phẳng phiếm hàm, và các mặt phẳng ứng với các đường thẳng phiếm hàm. Các không gian con lớn của $V$ cần ít phương trình.

::: pitfall pit:dual-annihilator-not-complement (Linh hóa tử không phải là phần bù trực giao)
Trong $\mathbb{R}^n$ với tích vô hướng, các hàng của $W^0$ có cùng các thành phần với các vectơ của phần bù trực giao $W^{\perp}$ trong A1. Dù vậy, $W^0$ sống trong $V^{*}$ còn $W^{\perp}$ sống trong $V$. Trên $\mathbb{F}_2$, đường thẳng $W$ sinh bởi $(1, 1)$ có $W^{\perp} = W$, vì $(1, 1) \cdot (1, 1) = 0$, nên $W \cap W^{\perp} \neq 0$. Linh hóa tử không gặp vấn đề đó. $W^0$ là đường thẳng của phiếm hàm $x + y$ trong $V^{*}$, và công thức số chiều đúng trên mọi trường. Câu hỏi về $W \cap W^0$ không đặt ra, vì hai không gian này sống trong những không gian khác nhau.
:::

::: check chk:dual-annihilators
1. Tìm một cơ sở của linh hóa tử của mặt phẳng $W = \{(x, y, z) : x - 2y + z = 0\}$ trong $\mathbb{R}^3$.
2. Cho $W$ là bao tuyến tính của $(1, 0, 1, 0)$ và $(0, 1, 0, 1)$ trong $\mathbb{R}^4$. $\dim W^0$ bằng bao nhiêu?
3. $\{0\}^0$ và $V^0$ là gì, và công thức số chiều đọc thế nào với chúng?
:::
