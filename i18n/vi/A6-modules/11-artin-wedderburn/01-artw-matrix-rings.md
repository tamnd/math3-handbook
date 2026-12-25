---
title: Vành ma trận trên vành chia
source: content/A6-modules/11-artin-wedderburn/01-artw-matrix-rings.md
source_hash: "47334876"
translator: agent
reviewed_by: ""
---

## Các iđêan trái của một vành ma trận

Vành $M_2(\mathbb{F}_2)$ có $16$ phần tử, và một phép tìm kiếm qua các tập con của nó tìm được đúng năm iđêan trái. Đó là $0$, toàn bộ vành, và ba iđêan trái, mỗi iđêan có $4$ phần tử. Mỗi iđêan trong ba iđêan này là tập các ma trận có các hàng nằm trong một đường thẳng $W$ của không gian hàng $\mathbb{F}_2^2$ (@fig:artw-left-ideals). Chẳng hạn, các ma trận có cả hai hàng nằm trong $W = \langle (1, 0) \rangle$ là các ma trận có cột thứ hai bằng $0$.

::: figure fig:artw-left-ideals {fig=a6-artw-left-ideals width=0.95}
Ba đường thẳng qua $0$ trong $\mathbb{F}_2^2$, và ba iđêan trái của $M_2(\mathbb{F}_2)$ có $4$ phần tử. Một ma trận nằm trong iđêan trái cùng màu khi cả hai hàng của nó nằm trong đường thẳng $W$. Ở đây $a, b \in \mathbb{F}_2$.
:::

Lý do là phép nhân trái tác động lên các hàng. Hàng $i$ của $BA$ là $\sum_k b_{ik} \cdot (\text{hàng } k \text{ của } A)$, một tổ hợp của các hàng của $A$ với các hệ số ở bên trái. Điều tương tự đúng trên mỗi vành chia $D$. Viết $D^{1 \times n}$ cho không gian hàng, một không gian vectơ trái trên $D$, và cho $E_{ij}$ là các ma trận đơn vị cơ sở.

::: proposition prop:artw-left-ideals (Iđêan trái và không gian con) {lean="none: song ánh với các không gian con cần một lập luận theo từng hàng với các ma trận đơn vị cơ sở, một lập luận dài mà Lean chưa có"}
Cho $D$ là một vành chia và $n \geq 1$. Với một không gian con trái $W$ của $D^{1 \times n}$, cho $L_W$ là tập các ma trận trong $M_n(D)$ có mọi hàng nằm trong $W$. Khi đó $W \mapsto L_W$ là một song ánh từ các không gian con trái của $D^{1 \times n}$ lên các iđêan trái của $M_n(D)$, và nó bảo toàn quan hệ bao hàm.
:::

::: proof
Các hàng của $BA$ là tổ hợp của các hàng của $A$, nên $L_W$ là một iđêan trái. Cho $L$ là một iđêan trái, và cho $W$ là tập mọi hàng của mọi phần tử của $L$. Nếu $r$ là hàng $i$ của $A \in L$, thì $E_{1i} A \in L$ có hàng đầu tiên là $r$ và các hàng khác bằng $0$. Vậy $E_{1i}A + E_{1j}A'$ có hàng đầu tiên là $r + r'$, và $(d E_{11})E_{1i}A$ có hàng đầu tiên là $dr$. Do đó $W$ là một không gian con trái, và $L \subseteq L_W$ theo cách chọn $W$. Ngược lại, cho $A \in L_W$ với các hàng $a_1, \dots, a_n$. Mỗi $a_i$ là hàng $j_i$ của một $A_i \in L$ nào đó, nên $E_{i j_i} A_i \in L$ có hàng $i$ bằng $a_i$ và các hàng khác bằng $0$. Tổng của chúng là $A$, nên $A \in L$. Do đó $L = L_W$. Không gian con $W$ là tập các hàng của $L_W$, nên $W \mapsto L_W$ là đơn ánh.
:::

Vậy các iđêan trái của $M_n(D)$ tạo thành cùng một dàn như các không gian con trái của $D^{1 \times n}$, tức các vectơ hàng. Với $D = \mathbb{F}_2$ và $n = 2$, có năm không gian con, và chúng cho năm iđêan trái ở trên.

::: definition def:artw-minimal-left-ideal (Iđêan trái tối tiểu)
Một **iđêan trái tối tiểu** của một vành $R$ là một iđêan trái $L \neq 0$ không chứa iđêan trái nào ngoài $0$ và $L$.
:::

::: lean def:artw-minimal-left-ideal
:::

Một iđêan trái tối tiểu cũng chính là một môđun con đơn của ${}_R R$. Trong $M_n(D)$, các iđêan trái tối tiểu là các $L_W$ với $\dim W = 1$. Với $W = D e_1$, đây là tập $C_1$ các ma trận bằng $0$ ngoài cột đầu tiên, như trong @prop:ssm-matrix-simple. Vành $\mathbb{Z}$ không có iđêan tối tiểu, vì $n\mathbb{Z} \supsetneq 2n\mathbb{Z} \neq 0$ với mọi $n \geq 1$.

## Vành đơn

Các iđêan hai phía của $M_n(D)$ ít hơn nhiều so với các iđêan trái. A4 đã chứng minh rằng $M_n(F)$ không có iđêan hai phía nào ngoài $0$ và chính nó, với một trường $F$ (@prop:rng-matrix-ideals). Chứng minh đó cũng đúng trên một vành chia.

::: definition def:artw-simple-ring (Vành đơn)
Một vành $R$ là một **vành đơn** khi $R \neq 0$ và các iđêan hai phía duy nhất của nó là $0$ và $R$.
:::

::: lean def:artw-simple-ring
:::

Một vành chia là vành đơn, vì mỗi phần tử khác không là một phần tử khả nghịch. Một vành giao hoán là vành đơn khi và chỉ khi nó là một trường (@thm:rng-field-ideals). Một vành đơn không nhất thiết là một môđun đơn trên chính nó: $M_2(\mathbb{F}_2)$ là một vành đơn có ba iđêan trái khác $0$ và $M_2(\mathbb{F}_2)$.

::: theorem thm:artw-matrix-simple (Vành ma trận trên một vành chia)
Cho $D$ là một vành chia và $n \geq 1$. Khi đó $M_n(D)$ là một vành đơn, nó là vành Artin trái và Artin phải, và nó nửa đơn. Sai khác đẳng cấu, môđun trái đơn duy nhất của nó là môđun cột $D^n$, và $\operatorname{End}_{M_n(D)}(D^n) \cong D^{\mathrm{op}}$.
:::

::: proof
Cho $J \neq 0$ là một iđêan hai phía, và cho $A \in J$ với $a_{kl} \neq 0$. Với mọi $i, j$,
$$ (a_{kl}^{-1} I) \, E_{ik} \, A \, E_{lj} = a_{kl}^{-1} a_{kl} E_{ij} = E_{ij} , $$
và phần tử này nằm trong $J$. Vậy $I = E_{11} + \dots + E_{nn} \in J$ và $J = M_n(D)$.

Mỗi iđêan trái là một không gian con trái của $M_n(D) \cong D^{n^2}$ đối với các ma trận vô hướng $dI$, nên một dây chuyền giảm ngặt các iđêan trái có độ dài nhiều nhất là $n^2$. Điều tương tự đúng cho các iđêan phải. Vậy $M_n(D)$ là vành Artin trái và Artin phải (xem thêm @def:flen-left-artinian). Các khẳng định cuối là @prop:ssm-matrix-ring, @prop:ssm-matrix-simple và @ex:ssm-end-column.
:::

::: lean thm:artw-matrix-simple
:::

Phần còn lại của chương này chứng minh điều ngược lại. Một vành đơn Artin trái là một $M_n(D)$ nào đó (@thm:artw-wedderburn), và một vành nửa đơn là một tích của các vành như vậy (@thm:artw-artin-wedderburn).

::: pitfall pit:artw-end-op
Vành $\operatorname{End}_{M_n(D)}(D^n)$ là $D^{\mathrm{op}}$, không phải $D$. Ánh xạ $\rho_d(v) = vd$ là tuyến tính, và $\rho_d \rho_{d'}(v) = v d' d$, nên $\rho_d \rho_{d'} = \rho_{d'd}$. Với một trường, hoặc với các quaternion $\mathbb{H}$, đẳng cấu với vành đối của nó qua $q \mapsto \bar q$, sự khác biệt không lộ ra. Trong trường hợp tổng quát thì có, nên hãy chú ý đến phía.
:::

::: check chk:artw-matrix-rings
1. $M_2(\mathbb{F}_3)$ có bao nhiêu iđêan trái?
2. Iđêan trái nào của $M_3(\mathbb{Q})$ tương ứng với mặt phẳng $x_3 = 0$ của các vectơ hàng?
3. $\mathbb{Z}/6$ có là một vành đơn không? Còn $\mathbb{Z}/7$ thì sao?
:::
