---
title: "Lớp cực đại"
source: content/A15-finite-group-theory/02-p-groups/08-pgrp-maximal-class.md
source_hash: "dc86f963"
translator: agent
reviewed_by: ""
---

Hầu hết các nhóm trong mục trước có lớp 2. Bây giờ ta nhìn sang đầu đối diện: các nhóm có dãy tâm dưới dài nhất có thể. Có ít nhóm như thế, và với $p = 2$ ta đã biết tất cả chúng.

## Dãy có thể dài đến đâu?

Cho $P$ có cấp $p^n$ với $n \ge 2$ và lớp $c$. Thương $P/P'$ không cyclic, trừ khi $P$ là cyclic, vì $P' \le \Phi(P)$. Vậy $|P : P'| \ge p^2$. Mỗi bước còn lại trong $\gamma_2 > \gamma_3 > \dots > \gamma_{c+1} = 1$ có chỉ số ít nhất là $p$. Do đó $n \ge 2 + (c - 1)$, và $c \le n - 1$.

::: definition def:pgrp-maximal-class (Lớp cực đại, đối lớp) {lean="none: không có trong Mathlib"}
Cho $P$ là một nhóm cấp $p^n$ với $n \ge 2$ và lớp $c$. Số $n - c$ là **đối lớp** (coclass) của $P$. Nếu $n \ge 3$ và $c = n - 1$, thì $P$ là một **$p$-nhóm có lớp cực đại**.
:::

Vậy một nhóm có lớp cực đại có đối lớp 1, $|P : P'| = p^2$, và mọi bước còn lại của dãy tâm dưới của nó có chỉ số $p$. Điều này để lại ít tự do. Nếu $N$ là một nhóm con chuẩn tắc chỉ số $p^i$ với $i \ge 2$, thì $P/N$ có lớp nhiều nhất là $i - 1$, nên $\gamma_i(P) \le N$. Cả hai có chỉ số $p^i$, nên $N = \gamma_i(P)$. Trong một nhóm có lớp cực đại, chỉ có một nhóm con chuẩn tắc với mỗi cấp cho đến $p^{n-2}$. @fig:pgrp-class so sánh ba lớp với cấp 32.

::: figure fig:pgrp-class {fig=a15-pgrp-class width=0.95}
Dãy tâm dưới của ba nhóm cấp 32. Mỗi mức là một nhân tử 2 trong cấp. Trong $D_{16}$, một nhóm có lớp cực đại, bước thứ nhất có hai mức và mỗi bước còn lại có một mức, nên lớp là 4. Nhóm $D_8 \times \mathbb{Z}/2$ có lớp 3. Nhóm $M_{32}$ có lớp 2, và bước thứ nhất của nó có bốn mức.
:::

Theo @prop:pgrp-two-groups, các nhóm $D_{2^{n-1}}$, $SD_{2^n}$ và $Q_{2^n}$ có lớp cực đại. Định lý tiếp theo nói nhiều hơn mệnh đề đảo. Bước thứ nhất của dãy quyết định mọi thứ.

::: theorem thm:pgrp-maximal-class (2-nhóm có một thương abel nhỏ) {lean="none: không có trong Mathlib"}
Cho $P$ là một 2-nhóm không abel với $|P : P'| = 4$. Khi đó $P$ là nhị diện, nửa nhị diện hoặc quaternion suy rộng. Nói riêng, đó là tất cả các 2-nhóm có lớp cực đại.
:::

::: proof
Kế hoạch là quy nạp theo $|P|$. Thương theo một nhóm con cấp 2 nằm trong tâm thuộc danh sách, nên nó có một nhóm con cyclic lớn. Ta nâng nhóm con này lên $P$. Nếu $|P| = 8$, thì $P$ là $D_4$ hoặc $Q_8$ theo @thm:pgrp-cyclic-maximal, vì một nhóm không abel cấp 8 có một phần tử cấp 4.

Cho $|P| = 2^n$ với $n \ge 4$. Số hạng không tầm thường cuối cùng của dãy tâm dưới nằm trong tâm. Cho $Z_0$ là một nhóm con cấp 2 trong đó. Khi đó $Z_0 \le P'$, nên nhóm con hoán tử của $P/Z_0$ là $P'/Z_0$, và nó có chỉ số 4. Vì $|P/Z_0| \ge 8$, nhóm $P/Z_0$ không abel. Theo giả thiết quy nạp, nó là nhị diện, nửa nhị diện hoặc quaternion suy rộng. Vậy nó có một nhóm con cyclic chỉ số 2, và ta gọi $A$ là nghịch ảnh của nhóm con ấy trong $P$. Vậy $|P : A| = 2$. Vì $A/Z_0$ là cyclic và $Z_0$ nằm trong tâm, $A$ là abel.

*Nhóm $A$ là cyclic.* Giả sử nó không cyclic, và cho $rZ_0$ sinh ra $A/Z_0$. Khi đó $A = Z_0 \times \langle r \rangle$, và $r$ có cấp $2^{n-2} \ge 4$. Cho $t \in P$ là một phần tử nằm ngoài $A$. Ánh xạ $f : A \to A$, $a \mapsto [t, a] = (tat^{-1})a^{-1}$ là một đồng cấu, vì $A$ là abel và chuẩn tắc. Hạt nhân của nó là $C_A(t)$. Ảnh $B$ của nó nằm trong $P'$. Ta có $tf(a)t^{-1} = f(tat^{-1})$, nên $B$ chuẩn tắc trong $P = A\langle t \rangle$. Trong $P/B$, phần tử $t$ giao hoán với $A$, nên $P/B$ là abel. Do đó $B = P'$, và
$$
|C_A(t)| = |A|/|P'| = 2^{n-1}/2^{n-2} = 2 .
$$
Vậy $C_A(t) = Z_0$. Các bình phương của các phần tử của $A$ tạo thành nhóm $\langle r^2 \rangle \ne 1$, và nhóm này đặc trưng trong $A$. Vậy nó chuẩn tắc trong $P$, và phần tử cấp 2 duy nhất $y$ của nó nằm trong tâm của $P$. Điều này cho $y \in C_A(t) = Z_0$. Nhưng $y \in \langle r \rangle$ và $\langle r \rangle \cap Z_0 = 1$, một mâu thuẫn.

Vậy $P$ là một nhóm không abel có một nhóm con cyclic chỉ số 2. Theo @thm:pgrp-cyclic-maximal, nó là một trong ba nhóm trên hoặc là $M_{2^n}$. Trường hợp cuối bị loại trừ, vì $|M_{2^n} : M_{2^n}'| = 2^{n-1} \ge 8$.
:::

Chứng minh này dùng chính phép tính cho ta công thức $|P| = p|P'||Z(P)|$ với các nhóm có một nhóm con abel chỉ số $p$, xem @exr:pgrp-abelian-index-p. Với $p$ lẻ, có nhiều nhóm có lớp cực đại hơn hẳn. $p$-nhóm con Sylow của $S_{p^2}$ là một trong số đó, theo @exr:pgrp-sylow-p-squared. Blackburn nghiên cứu chúng vào năm 1958 [@blackburn1958].

## Mười bốn nhóm cấp 16

Bây giờ ta có đủ các bất biến để phân biệt mọi nhóm cấp 16. Bảng sau xếp chúng theo lớp và theo $d(P)$. Các cột cuối cho số phần tử cấp 2, 4, 8 và 16.

| Nhóm | Lớp | $d(P)$ | 2 | 4 | 8 | 16 |
| --- | --- | --- | --- | --- | --- | --- |
| $\mathbb{Z}/16$ | 1 | 1 | 1 | 2 | 4 | 8 |
| $\mathbb{Z}/8 \times \mathbb{Z}/2$ | 1 | 2 | 3 | 4 | 8 | 0 |
| $\mathbb{Z}/4 \times \mathbb{Z}/4$ | 1 | 2 | 3 | 12 | 0 | 0 |
| $\mathbb{Z}/4 \times (\mathbb{Z}/2)^2$ | 1 | 3 | 7 | 8 | 0 | 0 |
| $(\mathbb{Z}/2)^4$ | 1 | 4 | 15 | 0 | 0 | 0 |
| $D_4 \times \mathbb{Z}/2$ | 2 | 3 | 11 | 4 | 0 | 0 |
| $Q_8 \times \mathbb{Z}/2$ | 2 | 3 | 3 | 12 | 0 | 0 |
| $D_4 \circ \mathbb{Z}/4$ | 2 | 3 | 7 | 8 | 0 | 0 |
| $\mathbb{Z}/4 \rtimes \mathbb{Z}/4$ | 2 | 2 | 3 | 12 | 0 | 0 |
| $M_{16}$ | 2 | 2 | 3 | 4 | 8 | 0 |
| $(\mathbb{Z}/2)^2 \rtimes \mathbb{Z}/4$ | 2 | 2 | 7 | 8 | 0 | 0 |
| $D_8$ | 3 | 2 | 9 | 2 | 4 | 0 |
| $SD_{16}$ | 3 | 2 | 5 | 6 | 4 | 0 |
| $Q_{16}$ | 3 | 2 | 1 | 10 | 4 | 0 |

Trong $D_4 \circ \mathbb{Z}/4$, nhóm con cấp 2 của $\mathbb{Z}/4$ được dán với $Z(D_4)$. Trong $\mathbb{Z}/4 \rtimes \mathbb{Z}/4$, một phần tử sinh tác động theo $r \mapsto r^{-1}$. Trong $(\mathbb{Z}/2)^2 \rtimes \mathbb{Z}/4$, một phần tử sinh đổi chỗ hai vectơ cơ sở. Không có hai hàng nào giống nhau, nên 14 nhóm này đôi một khác nhau. Gói Go của chương này dựng tất cả các nhóm ấy và kiểm tra bảng. Việc không còn nhóm nào khác là một phép tính hữu hạn, và ta không làm phép tính ấy ở đây [@besche2002].

## Đối lớp

Các nhóm có lớp cực đại có đối lớp 1. Với một đối lớp cố định $r$ thì sao? Với $p = 2$ và $r = 1$, mỗi nhóm có một nhóm con cyclic chỉ số 2, dù cấp của nó là bao nhiêu. Leedham-Green và Newman nêu giả thuyết vào năm 1980 rằng với mỗi đối lớp cố định, các nhóm là abel nếu bỏ qua một phần bị chặn, theo một nghĩa mà bây giờ ta làm cho chính xác [@leedhamgreennewman1980]. Giả thuyết này nay là một định lý: Leedham-Green và Shalev, mỗi người đưa ra một chứng minh vào năm 1994 [@leedhamgreen1994; @shalev1994].

Có một hàm $f(p, r)$ sao cho mỗi $p$-nhóm $P$ có đối lớp $r$ có một nhóm con chuẩn tắc $N$ có lớp nhiều nhất là 2 với $|P : N| \le f(p, r)$. Với $p = 2$, có thể chọn $N$ là abel.

Ta không chứng minh điều này ở đây. Nó nói rằng một $p$-nhóm có cấp lớn và đối lớp nhỏ thì gần với một nhóm abel, với một phần bị chặn ở phía trên. Vậy hai số $n$ và $c$ phân chia thế giới các $p$-nhóm. Nơi $n - c$ nhỏ, có một lý thuyết cấu trúc. Nơi $c$ nhỏ và $n$ lớn, có nhiều nhóm đến mức ta chỉ có thể đếm chúng.

::: check chk:pgrp-maximal-class
1. Đối lớp của $\mathbb{Z}/p^n$ là bao nhiêu, và của một nhóm siêu đặc biệt cấp $p^{1+2n}$ là bao nhiêu?
2. Một 2-nhóm $P$ có $P/P' \cong \mathbb{Z}/2 \times \mathbb{Z}/2$ và đúng năm phần tử cấp 2. Những nhóm nào là có thể?
3. Một 2-nhóm có lớp cực đại cấp $2^n$ có bao nhiêu nhóm con chuẩn tắc?
:::
