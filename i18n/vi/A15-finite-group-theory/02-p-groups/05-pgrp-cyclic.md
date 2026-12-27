---
title: "Các nhóm có một nhóm con cyclic lớn"
source: content/A15-finite-group-theory/02-p-groups/05-pgrp-cyclic.md
source_hash: "9a1f6799"
translator: agent
reviewed_by: ""
---

Một $p$-nhóm cấp $p^n$ có một phần tử cấp $p^n$ thì là cyclic. Nếu có một phần tử cấp $p^{n-1}$ thì sao? Khi đó nhóm được mô tả bởi một vài con số, và ta liệt kê được mọi khả năng. Danh sách có bốn họ không abel, và ba họ trong số đó chỉ tồn tại với $p = 2$.

## Ba họ 2-nhóm

Cho $n \ge 3$ và cho $\langle r \rangle$ là cyclic cấp $2^{n-1}$. Ta tìm các nhóm cấp $2^n$ gồm các phần tử $r^i$ và $r^is$, trong đó $s$ tác động lên $\langle r \rangle$ theo $srs^{-1} = r^u$ và $s^2$ là một lũy thừa của $r$. Phần tử $z = r^{2^{n-2}}$ là phần tử cấp 2 duy nhất trong $\langle r \rangle$.

::: definition def:pgrp-two-groups (Nhị diện, nửa nhị diện, quaternion suy rộng) {lean="none: Mathlib có họ thứ nhất và họ cuối cùng dưới tên khác, và không có họ thứ hai"}
Cho $r$ có cấp $2^{n-1}$, và cho một nhóm cấp $2^n$ được sinh bởi $r$ và $s$.

- Nó là nhóm nhị diện $D_{2^{n-1}}$ nếu $n \ge 3$, $srs^{-1} = r^{-1}$ và $s^2 = 1$.
- Nó là **nhóm nửa nhị diện** $SD_{2^n}$ nếu $n \ge 4$, $srs^{-1} = r^{-1 + 2^{n-2}}$ và $s^2 = 1$.
- Nó là **nhóm quaternion suy rộng** $Q_{2^n}$ nếu $n \ge 3$, $srs^{-1} = r^{-1}$ và $s^2 = z$.
:::

Trong mỗi trường hợp, các quy tắc quyết định mọi tích, vì $r^is \cdot r^js = r^{i + uj}s^2$. Vậy sai khác một phép đẳng cấu, có nhiều nhất một nhóm như thế. Các nhóm này tồn tại. Với $u = -1$ và $u = -1 + 2^{n-2}$, ta có $u^2 \equiv 1 \pmod{2^{n-1}}$, vì $n \ge 4$ trong trường hợp thứ hai. Vậy một nhóm cấp 2 tác động lên $\langle r \rangle$ theo $r \mapsto r^u$, và các tích nửa trực tiếp là $D_{2^{n-1}}$ và $SD_{2^n}$. Với $Q_{2^n}$, cho một nhóm cyclic $\langle t \rangle$ cấp 4 tác động theo $trt^{-1} = r^{-1}$. Trong tích nửa trực tiếp cấp $2^{n+1}$, phần tử $zt^2$ nằm trong tâm và có cấp 2. Trong thương theo phần tử này, ảnh của $t$ có bình phương là $z$. Với $n = 3$, nhóm quaternion suy rộng là $Q_8$, với $r = i$ và $s = j$.

::: proposition prop:pgrp-two-groups (Các bình phương và các dãy tâm) {lean="none: được kiểm tra bằng các phép kiểm thử Go"}
Cho $P$ là một trong ba nhóm trên, có cấp $2^n$, và gọi $u$ là số mũ với $srs^{-1} = r^u$.

1. Số phần tử cấp 2 là $2^{n-1} + 1$ với $D_{2^{n-1}}$, là $2^{n-2} + 1$ với $SD_{2^n}$, và là 1 với $Q_{2^n}$.
2. $Z(P) = \{1, z\}$, và $\gamma_i(P) = \langle r^{2^{i-1}} \rangle$ với $i \ge 2$. Vậy $|P : P'| = 4$, và lớp của $P$ là $n - 1$.
:::

::: proof
1. Ta tính $(r^is)^2 = r^i\,(sr^is^{-1})\,s^2 = r^{i(1+u)}s^2$. Với $D_{2^{n-1}}$, tích này luôn là 1, nên cả $2^{n-1}$ phần tử nằm ngoài $\langle r \rangle$ đều có cấp 2. Với $Q_{2^n}$, nó luôn là $z$, nên các phần tử này có cấp 4. Với $SD_{2^n}$, nó là $r^{i2^{n-2}} = z^i$. Vậy các phần tử có $i$ chẵn có cấp 2, và các phần tử có $i$ lẻ có cấp 4. Trong mỗi trường hợp, hãy cộng thêm phần tử $z$ của $\langle r \rangle$.

2. Với cả ba nhóm, số $u - 1$ bằng $2$ nhân với một số lẻ. Một phần tử $r^i$ giao hoán với $s$ khi và chỉ khi $i(u-1)$ là một bội của $2^{n-1}$, tức là khi và chỉ khi $r^i \in \{1, z\}$. Phần tử $r^is$ không giao hoán với $r$. Vậy $Z(P) = \{1, z\}$. Tiếp theo, $[s, r^k] = r^{(u-1)k}$. Với nhóm con $A_k = \langle r^{2^k} \rangle$, điều này cho $[P, A_k] = A_{k+1}$. Thương $P/A_1$ được sinh bởi $r$ và $s$, và chúng giao hoán với nhau trong đó. Vậy $\gamma_2 = P' \le A_1$, và $[s, r]$ sinh ra $A_1$. Từ đó $\gamma_i = A_{i-1}$ theo quy nạp. Số hạng tầm thường đầu tiên là $A_{n-1} = \gamma_n$.
:::

@fig:pgrp-involutions vẽ các bình phương với cấp 16. Đó là cách nhanh nhất để phân biệt ba nhóm. @fig:pgrp-cyclic cho thấy hai phần tử sinh tác động thế nào.

::: figure fig:pgrp-involutions {fig=a15-pgrp-involutions width=0.95}
Các bình phương trong ba nhóm cấp 16. Mỗi điểm là một phần tử. Hàng trên chứa các phần tử $r^is$ với $i = 0, \dots, 7$, và mỗi mũi tên đi từ một phần tử đến bình phương của nó. Bình phương là 1 hoặc $z = r^4$. Trong $D_8$, cả tám mũi tên kết thúc tại 1, trong $SD_{16}$ là bốn mũi tên, và trong $Q_{16}$ không có mũi tên nào.
:::

::: figure fig:pgrp-cyclic {fig=a15-pgrp-cyclic width=1}
Các đồ thị Cayley của ba nhóm với các phần tử sinh $r$ và $s$. Vòng ngoài chứa các lũy thừa của $r$, và vòng trong chứa các phần tử $r^is$, mỗi phần tử nằm cạnh $r^i$. Mũi tên nét liền là phép nhân bên phải với $r$, còn đường hoặc mũi tên nét đứt là phép nhân bên phải với $s$. Khi đi quanh vòng trong, $r$ lùi một bước trong $D_8$ và $Q_{16}$, và tiến ba bước trong $SD_{16}$. Trong $D_8$ và $SD_{16}$, hai bước với $s$ đưa ta về chỗ cũ. Trong $Q_{16}$, chúng đưa ta sang phía đối diện, theo các mũi tên xám, và bốn bước đưa ta về chỗ cũ.
:::

## Sự phân loại

Với mỗi số nguyên tố, còn có thêm một họ nữa. Cho $n \ge 3$ với $p$ lẻ và $n \ge 4$ với $p = 2$. Số $1 + p^{n-2}$ có cấp $p$ modulo $p^{n-1}$. Vậy có một tích nửa trực tiếp
$$
M_{p^n} = \langle r \rangle \rtimes \langle s \rangle, \qquad r^{p^{n-1}} = s^p = 1, \qquad srs^{-1} = r^{1 + p^{n-2}} .
$$ {#eq:pgrp-modular}
Nhóm $M$ cấp 16 trong @ex:pgrp-look-alike là $M_{16}$. Với $n = 3$ và $p$ lẻ, ta được nhóm không abel thứ hai cấp $p^3$ trong @prop:cls-p-cubed.

::: theorem thm:pgrp-cyclic-maximal (Nhóm con cyclic chỉ số p) {lean="none: không có trong Mathlib"}
Cho $P$ là một nhóm cấp $p^n$ có một nhóm con cyclic chỉ số $p$. Khi đó $P$ đẳng cấu với đúng một trong các nhóm sau.

1. $\mathbb{Z}/p^n$, hoặc $\mathbb{Z}/p^{n-1} \times \mathbb{Z}/p$ với $n \ge 2$.
2. $M_{p^n}$, với $n \ge 3$ khi $p$ lẻ và $n \ge 4$ khi $p = 2$.
3. Với $p = 2$: $D_{2^{n-1}}$ với $n \ge 3$, $SD_{2^n}$ với $n \ge 4$, hoặc $Q_{2^n}$ với $n \ge 3$.
:::

::: proof
Kế hoạch có ba bước. Trước hết, ta tìm mọi tác động có thể có lên nhóm con cyclic. Sau đó, ta chọn phần tử nằm ngoài nhóm con này sao cho tốt nhất có thể. Cuối cùng, ta kiểm tra rằng các nhóm khác nhau.

Nếu $P$ abel, thì @thm:fab-structure cho hai nhóm của phần 1, vì số mũ của $P$ ít nhất là $p^{n-1}$. Bây giờ giả sử $P$ không abel, nên $n \ge 3$. Cho $A = \langle r \rangle$ là cyclic cấp $p^{n-1}$. Nó chuẩn tắc theo @lem:pgrp-basic. Lấy $t \in P$ nằm ngoài $A$, và đặt $trt^{-1} = r^u$. Nếu $t$ giao hoán với $r$, thì $P = A\langle t \rangle$ là abel. Vậy $u \not\equiv 1$, nhưng $u^p \equiv 1 \pmod{p^{n-1}}$, vì $t^p \in A$.

*Bước 1, $p$ lẻ.* Vì $u \equiv u^p \equiv 1 \pmod p$, ta viết được $u = 1 + p^jv$ với $j \ge 1$ và $v$ nguyên tố cùng nhau với $p$. Khi đó
$$
u^p = 1 + p \cdot p^jv + \binom p2 p^{2j}v^2 + \dots + p^{pj}v^p .
$$
Mọi hạng tử sau hạng tử thứ hai là bội của $p^{j+2}$, vì $p$ lẻ. Vậy $p^{j+1}$ là lũy thừa chính xác của $p$ trong $u^p - 1$, và $j + 1 \ge n - 1$. Vì $u \not\equiv 1$, ta được $j = n - 2$. Vậy $u \equiv 1 + vp^{n-2}$. Một lũy thừa $t^k$ tác động bởi $u^k \equiv 1 + kvp^{n-2}$. Chọn $k$ với $kv \equiv 1 \pmod p$ và thay $t$ bằng $t^k$. Khi đó $u = 1 + p^{n-2}$.

*Bước 1, $p = 2$.* Lúc này $(u - 1)(u + 1)$ là một bội của $2^{n-1}$, và một trong hai nhân tử chẵn này không chia hết cho 4. Vậy nhân tử kia là một bội của $2^{n-2}$, và $u \equiv \pm 1 \pmod{2^{n-2}}$. Modulo $2^{n-1}$, các giá trị có thể là $-1$, $1 + 2^{n-2}$ và $-1 + 2^{n-2}$. Với $n = 3$, hai giá trị cuối là $-1$ và $1$, nên chỉ còn lại $u = -1$.

*Bước 2.* Phần tử $t^p$ nằm trong $A$ và giao hoán với $t$. Một lũy thừa $r^i$ giao hoán với $t$ khi và chỉ khi $i(u - 1) \equiv 0 \pmod{p^{n-1}}$.

Cho $u = 1 + p^{n-2}$, với $n \ge 4$ nếu $p = 2$. Khi đó $i$ là một bội của $p$, nên $t^p = r^{pb}$ với một $b$ nào đó. Ta tìm $j$ sao cho $s = r^jt$ có cấp $p$. Mọi hoán tử là lũy thừa của $r^{p^{n-2}}$, và phần tử này nằm trong tâm, nên $P$ có lớp 2, và @prop:pgrp-class-two cho
$$
(r^jt)^p = r^{jp}\,t^p\,[t, r^j]^{p(p-1)/2} = r^{p(j + b)}\,r^{jp^{n-2}p(p-1)/2} .
$$
Với $p$ lẻ, nhân tử cuối là 1, và $j = -b$ là một nghiệm. Với $p = 2$, số mũ là $2\bigl(j(1 + 2^{n-3}) + b\bigr)$. Vì $1 + 2^{n-3}$ là số lẻ, có một $j$ làm cho biểu thức trong ngoặc chia hết cho $2^{n-2}$. Vậy $s$ tồn tại. Nó tác động lên $A$ như $t$, và $P \cong M_{p^n}$.

Cho $p = 2$ và $u = -1$. Khi đó $r^i$ chỉ giao hoán với $t$ khi $r^i \in \{1, z\}$. Vậy $t^2 = 1$ và $P$ là nhị diện, hoặc $t^2 = z$ và $P$ là quaternion suy rộng.

Cho $p = 2$, $n \ge 4$ và $u = -1 + 2^{n-2}$. Khi đó $u - 1$ bằng $2$ nhân với một số lẻ, nên ta lại có $t^2 \in \{1, z\}$. Nếu $t^2 = z$, thì $(rt)^2 = r^{1 + u}t^2 = r^{2^{n-2}}z = 1$, và ta thay $t$ bằng $rt$. Vậy $P \cong SD_{2^n}$.

*Bước 3.* Nhóm con hoán tử của $M_{p^n}$ có cấp $p$, nên thương theo nó có cấp $p^{n-1}$. Với $p = 2$ và $n \ge 4$, số này ít nhất là 8, còn với các nhóm ở phần 3 thì thương có cấp 4. Các nhóm ở phần 3 có cùng cấp thì có số phần tử cấp 2 khác nhau, theo @prop:pgrp-two-groups.
:::

::: example ex:pgrp-four-groups (Bốn nhóm cấp 16)
Với cấp 16, định lý cho bốn nhóm không abel. Bảng sau đếm số phần tử có mỗi cấp.

| nhóm | cấp 2 | cấp 4 | cấp 8 | tâm | nhóm con hoán tử |
| --- | --- | --- | --- | --- | --- |
| $M_{16}$ | 3 | 4 | 8 | $\langle r^2 \rangle$ | $\langle r^4 \rangle$ |
| $D_8$ | 9 | 2 | 4 | $\langle r^4 \rangle$ | $\langle r^2 \rangle$ |
| $SD_{16}$ | 5 | 6 | 4 | $\langle r^4 \rangle$ | $\langle r^2 \rangle$ |
| $Q_{16}$ | 1 | 10 | 4 | $\langle r^4 \rangle$ | $\langle r^2 \rangle$ |

Các nhóm con tối đại cho thấy $SD_{16}$ nằm giữa hai nhóm $D_8$ và $Q_{16}$. Ngoài $\langle r \rangle$, còn có hai nhóm con tối đại khác, $\langle r^2, s \rangle$ và $\langle r^2, rs \rangle$. Trong $D_8$, cả hai đẳng cấu với $D_4$, và trong $Q_{16}$, cả hai đẳng cấu với $Q_8$. Trong $SD_{16}$, nhóm con thứ nhất là $D_4$ và nhóm con thứ hai là $Q_8$.
:::

## Ít nhóm con nhỏ

Nếu $P$ có một nhóm con chuẩn tắc $E \cong \mathbb{Z}/p \times \mathbb{Z}/p$, thì ta có thể nghiên cứu tác động của $P$ lên nó. Nhiều chứng minh bắt đầu theo cách này. Bổ đề tiếp theo cho biết cách này bỏ sót những nhóm nào.

::: lemma lem:pgrp-no-rank-two (Không có nhóm con chuẩn tắc hạng hai) {lean="none: không có trong Mathlib"}
Với một $p$-nhóm $P$, các điều sau tương đương.

1. Mọi nhóm con chuẩn tắc abel của $P$ đều cyclic.
2. $P$ không có nhóm con chuẩn tắc nào đẳng cấu với $\mathbb{Z}/p \times \mathbb{Z}/p$.
3. $P$ là cyclic, hoặc $p = 2$ và $P$ là $D_{2^{n-1}}$ hoặc $SD_{2^n}$ với $n \ge 4$, hoặc $Q_{2^n}$ với $n \ge 3$.
:::

::: proof
*Từ 2 suy ra 1.* Cho $A$ là một nhóm con chuẩn tắc abel không cyclic. Các phần tử $a \in A$ với $a^p = 1$ tạo thành một nhóm con đặc trưng của $A$. Nó là abel sơ cấp, chuẩn tắc trong $P$, và có cấp ít nhất là $p^2$ theo @thm:fab-structure. Theo @lem:pgrp-basic, nó chứa một nhóm con chuẩn tắc của $P$ có cấp $p^2$, và nhóm con này đẳng cấu với $\mathbb{Z}/p \times \mathbb{Z}/p$.

*Từ 3 suy ra 2.* Một nhóm cyclic và $Q_{2^n}$ chỉ có một nhóm con cấp $p$. Cho $P$ là $D_{2^{n-1}}$ hoặc $SD_{2^n}$ với $n \ge 4$, và cho $V$ là một nhóm con chuẩn tắc với $V \cong \mathbb{Z}/2 \times \mathbb{Z}/2$. Khi đó $V$ chứa một phần tử $t = r^is$. Nó cũng chứa $(rtr^{-1})t^{-1} = [r, t] = r^{1-u}$. Nhưng $1 - u$ bằng 2 nhân với một số lẻ, nên phần tử này có cấp $2^{n-2} \ge 4$. Đây là một mâu thuẫn.

*Từ 1 suy ra 3.* Cho $A = \langle r \rangle$ là tối đại trong số các nhóm con chuẩn tắc abel, với $|A| = p^a$. Theo @thm:pgrp-self-centralizing, $C_P(A) = A$. Vậy $P/A$ đẳng cấu với một nhóm $U$ gồm các phần tử khả nghịch modulo $p^a$, trong đó $u \in U$ ứng với ánh xạ $r \mapsto r^u$. Nếu $P = A$, thì $P$ là cyclic. Giả sử $P \ne A$. Nhóm $U$ là abel, nên mọi nhóm con nằm giữa $A$ và $P$ đều chuẩn tắc trong $P$.

Cho $u \in U$ có cấp $p$, và cho $B$ là nhóm con nằm giữa $A$ và $P$ với $B/A$ được sinh bởi $u$. Nhóm $B$ không abel và có một nhóm con cyclic chỉ số $p$, nên @thm:pgrp-cyclic-maximal áp dụng được cho nó. Ta chứng minh rằng $B$ không phải là $M_{p^{a+1}}$. Trong nhóm đó với các phần tử sinh $r$ và $s$, theo công thức trong chứng minh trước, các phần tử có $x^p = 1$ là các $r^is^j$ với $i$ là một bội của $p^{a-1}$. Có $p^2$ phần tử như thế, và chúng tạo thành một nhóm con đẳng cấu với $\mathbb{Z}/p \times \mathbb{Z}/p$. Nhóm con này đặc trưng trong $B$, nên nó chuẩn tắc trong $P$, trái với giả thiết.

Vậy $p = 2$. Theo bước thứ nhất của chứng minh trước, phần tử $u$ là $-1$ hoặc $-1 + 2^{a-1}$ modulo $2^a$, và nó không bao giờ là $1 + 2^{a-1}$ khi $a \ge 3$. Nếu $U$ có cấp 2, thì $P = B$ là một trong các nhóm $D_{2^{n-1}}$, $SD_{2^n}$ và $Q_{2^n}$. Nhóm $D_4$ có một nhóm con chuẩn tắc đẳng cấu với $\mathbb{Z}/2 \times \mathbb{Z}/2$, nên $n \ge 4$ trong trường hợp nhị diện.

Còn phải loại trừ $|U| \ge 4$. Khi đó $a \ge 3$. Nếu $U$ có hai phần tử cấp 2, thì chúng là $-1$ và $-1 + 2^{a-1}$, và tích của chúng là $1 - 2^{a-1} \equiv 1 + 2^{a-1}$, và giá trị này không được phép. Nếu $U$ chỉ có một phần tử cấp 2, thì nó có một phần tử $v$ cấp 4, và $v^2$ là $-1$ hoặc $-1 + 2^{a-1}$. Nhưng bình phương của một số lẻ đồng dư với 1 modulo 4, còn các số này thì không.
:::

::: theorem thm:pgrp-unique-subgroup (Chỉ một nhóm con cấp p) {lean="none: không có trong Mathlib"}
Một $p$-nhóm $P \ne 1$ có đúng một nhóm con cấp $p$ khi và chỉ khi nó là cyclic, hoặc $p = 2$ và $P$ là một nhóm quaternion suy rộng.
:::

::: proof
Các nhóm cyclic và các nhóm $Q_{2^n}$ chỉ có một nhóm con cấp $p$, theo @prop:pgrp-two-groups. Ngược lại, giả sử $P$ chỉ có một nhóm con như thế. Nhóm $\mathbb{Z}/p \times \mathbb{Z}/p$ có $p + 1$ nhóm con cấp $p$, nên $P$ không chứa nó. Theo @lem:pgrp-no-rank-two, $P$ là cyclic hoặc là một trong các 2-nhóm của danh sách. Các nhóm $D_{2^{n-1}}$ và $SD_{2^n}$ có nhiều hơn một phần tử cấp 2, nên chỉ còn lại $Q_{2^n}$.
:::

Định lý này trở lại trong Chương 6. Ở đó, một nhóm tác động lên một nhóm khác sao cho không phần tử nào khác 1 giữ cố định một phần tử khác 1. Một nhóm như thế không thể chứa $\mathbb{Z}/p \times \mathbb{Z}/p$. Vậy các nhóm con Sylow của nó là cyclic hoặc quaternion suy rộng.

::: check chk:pgrp-cyclic
1. $\langle r, t \mid r^8 = 1, \ t^2 = r^2, \ trt^{-1} = r^5 \rangle$ là nhóm nào trong @thm:pgrp-cyclic-maximal?
2. Chứng minh rằng $D_{2^{n-1}}/Z$, $SD_{2^n}/Z$ và $Q_{2^n}/Z$ đẳng cấu với nhau khi $n \ge 4$, trong đó $Z$ là tâm. Đó là nhóm nào?
3. Với những $n$ nào thì $SD_{2^n}$ chứa một nhóm con abel cấp $2^{n-1}$ không cyclic?
:::
