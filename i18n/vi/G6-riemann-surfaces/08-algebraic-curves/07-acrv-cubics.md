---
title: "Đường bậc ba trơn"
source: content/G6-riemann-surfaces/08-algebraic-curves/07-acrv-cubics.md
source_hash: "e069a85c"
translator: agent
reviewed_by: ""
---

Ở giống $1$, một mặt compact vừa là một xuyến, vừa là một đường bậc ba phẳng, vừa là một nhóm abel.

::: proposition prop:acrv-cubic (Giống 1 và các đường bậc ba trơn) {lean="none: chứng minh dùng định lý rằng một mặt giống 1 là một xuyến và mô hình bậc ba suy từ định lý Riemann-Roch, mà Mathlib không có"}
Một mặt Riemann compact có giống $1$ khi và chỉ khi nó song chỉnh hình với một đường cong phẳng xạ ảnh trơn bậc $3$. Khi đó nó song chỉnh hình với một xuyến $\mathbb{C}/\Lambda$.
:::

::: proof
Một mặt giống $1$ là một đường bậc ba phẳng trơn theo @prop:rroc-genus-one-cubic, và là một xuyến theo @thm:ajac-genus-one. Một đường bậc ba phẳng trơn có giống $1$ theo @eq:acrv-plane-genus với $d = 3$.
:::

Vậy một đường bậc ba phẳng trơn $C$ không có tham số hóa nào bằng các hàm hữu tỉ. Một ánh xạ chỉnh hình $\mathbb{P}^1 \to C$ bậc $n \geq 1$ sẽ cho $-2 = n \cdot 0 + r$ với $r \geq 0$ trong @eq:brc-riemann-hurwitz. Đường bậc ba có điểm nút trong @fig:acrv-projection có tham số hóa $(s^2 - 1, s^3 - s)$, nhưng giống của nó bằng $0$.

## Luật nhóm

Cho $C$ là một đường bậc ba phẳng trơn. Theo @prop:acrv-plane-genus, ước của một đường thẳng trên $C$ có bậc $3$. Ta nói một đường thẳng cắt $C$ tại $P, Q, R$ nếu ước của nó là $P + Q + R$. Hai trong các điểm đó trùng nhau nếu đường thẳng là một tiếp tuyến. Một *điểm uốn* là một điểm $O$ sao cho $3O$ là ước của một đường thẳng.

::: proposition prop:acrv-group-law (Ba điểm trên một đường thẳng) {lean="none: chứng minh dùng định lý Abel và định lý rằng một mặt giống 1 là một xuyến, mà Mathlib không có"}
Cho $C$ là một đường bậc ba phẳng trơn, cho $O \in C$, và cho $A \colon C \to \mathbb{C}/\Lambda$ là ánh xạ song chỉnh hình của @thm:ajac-genus-one với điểm gốc $O$. Có một $s \in \mathbb{C}/\Lambda$ sao cho với mọi $P, Q, R \in C$
$$ P + Q + R \text{ là ước của một đường thẳng} \iff A(P) + A(Q) + A(R) = s . $$ {#eq:acrv-group-law}
Ta có $s = 0$ khi và chỉ khi $O$ là một điểm uốn. Đường bậc ba $C$ có đúng $9$ điểm uốn.
:::

::: proof
Cho $H = P_0 + Q_0 + R_0$ là ước của đường thẳng $L_0 = 0$, và đặt $s = A(P_0) + A(Q_0) + A(R_0)$. Nếu $D = P + Q + R$ là ước của $L = 0$ thì $D - H = \operatorname{div}(L/L_0)$, và @thm:ajac-abel cho $A(P) + A(Q) + A(R) = s$. Ngược lại, giả sử đẳng thức này đúng. Khi đó $D - H = \operatorname{div} f$ theo cùng định lý đó, và $f \in L(H)$. Theo @prop:rroc-large-degree, $l(H) = 3$. Các hàm $L/L_0$, với $L$ chạy trên các dạng tuyến tính, lập thành một không gian con số chiều $3$ của $L(H)$, vì $C$ không nằm trên đường thẳng nào. Vậy $f = L/L_0$ với một $L$ nào đó, và $D$ là ước của đường thẳng $L = 0$.

Một điểm $P$ là điểm uốn khi và chỉ khi $3 A(P) = s$. Với $P = O$, điều này nói rằng $s = 0$. Phương trình $3a = s$ có $9$ nghiệm $a$ trong $\mathbb{C}/\Lambda$: từ một nghiệm, ta được các nghiệm còn lại bằng cách cộng các lớp của $\frac{1}{3} \Lambda$.
:::

Chọn một điểm uốn $O$, và chuyển phép cộng của $\mathbb{C}/\Lambda$ sang $C$ qua $A$. Khi đó $O$ là phần tử không, và

- ba điểm của $C$ có tổng $O$ khi và chỉ khi chúng là các giao điểm của một đường thẳng với $C$;
- điểm $-P$ là giao điểm thứ ba trên đường thẳng đi qua $O$ và $P$;
- ta có $P + Q = -R$, trong đó $R$ là giao điểm thứ ba trên đường thẳng đi qua $P$ và $Q$.

Với $P = O$ hoặc $P = Q$, đường thẳng là tiếp tuyến. Đây là quy tắc dây cung và tiếp tuyến (@fig:acrv-chord). Quy tắc này có tính kết hợp, vì phép cộng trong $\mathbb{C}/\Lambda$ có tính kết hợp. Cách chọn điểm uốn là quan trọng: với một gốc khác, ba điểm trên một đường thẳng có tổng là hằng số $s$, và quy tắc thay đổi (@exr:acrv-origin). Trên $Y^2 Z = 4 X^3 - g_2 X Z^2 - g_3 Z^3$, điểm $(0 : 1 : 0)$ là một điểm uốn, vì $Z = 0$ cho $X^3 = 0$, và ta được quy tắc của @prop:divl-torus-cubic. Viết theo tọa độ, đó là @thm:ell-addition.

::: figure fig:acrv-chord {fig=g6-acrv-chord width=0.95}
Phép cộng trên một đường bậc ba và trên một xuyến. (a) Các điểm thực của $y^2 = x^3 + 1$ với đường thẳng đi qua $P$, $Q$ và $R$. Đường thẳng đứng nét đứt đi qua $O$ tại vô cùng và đưa $R$ tới $P + Q$. (b) Xuyến như một hình bình hành có các cạnh được dán, với các điểm $0, u, \dots, 5u$ cho một phần tử $u$ cấp $6$. Ba điểm tô đặc ứng với $P$, $Q$ và $R$, và tổng của chúng bằng $0$. Điểm rỗng ứng với $P + Q$.
:::

::: example ex:acrv-chord (Một nhóm con cấp 6)
Trên $y^2 = x^3 + 1$ với $O = (0 : 1 : 0)$, cho $R = (2, 3)$. Đường thẳng $y = x + 1$ cắt đường cong tại những điểm có $x^3 + 1 = (x + 1)^2$, tức là $x (x + 1)(x - 2) = 0$. Vậy $(0, 1) + (-1, 0) + (2, 3) = O$. Tiếp tuyến tại $R$ có hệ số góc $3 \cdot 4/(2 \cdot 3) = 2$. Đường thẳng $y = 2x - 1$ cho $x^3 + 1 = (2x - 1)^2$, tức là $x (x - 2)^2 = 0$. Giao điểm thứ ba là $(0, -1)$, nên $2R = (0, 1)$. Tiếp tuyến tại $(0, 1)$ là $y = 1$, với $x^3 = 0$. Vậy $(0, 1)$ là một điểm uốn, và $3 (0, 1) = O$. Điểm $(-1, 0)$ có cấp $2$. Do đó $R$ có cấp $6$, và các bội của nó là $(2, 3), (0, 1), (-1, 0), (0, -1), (2, -3), O$.
:::

::: check chk:acrv-cubics
1. Trên $y^2 = x^3 + 1$ với $O = (0 : 1 : 0)$, tìm $(0, 1) + (-1, 0)$.
2. Cho $h$ có bậc $3$ và các nghiệm phân biệt. Những điểm $P$ nào của $y^2 = h(x)$ có $2P = O$ với $O = (0 : 1 : 0)$?
3. Chứng minh rằng $O = (1 : -1 : 0)$ là một điểm uốn của $x^3 + y^3 + z^3 = 0$, và tìm $-(x : y : z)$.
:::
