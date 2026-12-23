---
title: "Đường cong trên mặt phẳng được nổ tại các điểm"
source: content/G7-algebraic-varieties/09-blowing-up/08-blw-classes.md
source_hash: "ac8c9a83"
translator: agent
reviewed_by: ""
---

## Lớp của một đường cong

Cho $p_1, \dots, p_r$ là các điểm khác nhau của $\mathbb{P}^2$, và gọi $\sigma : S \to \mathbb{P}^2$ là phép nổ tại các điểm này, với các đường cong ngoại lệ $E_1, \dots, E_r$. Một đường cong bất khả quy trên $S$ là một trong các $E_i$ hoặc là biến đổi ngặt của một đường cong phẳng bất khả quy. Ta cho phép có bội như với các đường cong phẳng. Vậy một *đường cong trên $S$* là một tổng hữu hạn các đường cong bất khả quy với các hệ số $\ge 0$, không phải tất cả bằng $0$. Biến đổi ngặt của một dạng $F$ là tổng các biến đổi ngặt của các nhân tử bất khả quy của nó, mỗi nhân tử được lấy đúng số lần nó xuất hiện.

::: definition def:blw-class (Lớp của một đường cong) {lean="none: Mathlib has no strict transforms of plane curves on a blown-up plane, so their classes in Z^(r + 1) have no statement there"}
Cho $F$ là một đường cong phẳng bậc $d$ với các bội $m_i = m_{p_i}(F)$. **Lớp trên mặt phẳng được nổ** của biến đổi ngặt của nó là $(d; m_1, \dots, m_r) \in \mathbb{Z}^{r + 1}$. Lớp của $E_i$ là $(0; 0, \dots, -1, \dots, 0)$ với $-1$ ở vị trí $i$. Lớp của một tổng các đường cong là tổng các lớp. Với hai lớp ta đặt
$$ (d; m_1, \dots, m_r) \cdot (d'; m_1', \dots, m_r') = dd' - \sum_{i = 1}^r m_im_i' . $$ {#eq:blw-form}
*Số tự giao* của một đường cong là giá trị của tích này khi nhân lớp của nó với chính lớp đó.
:::

Các quy ước này khớp với nhau, vì bậc và bội cộng lại trong một tích các dạng. Ta chọn lớp của $E_i$ sao cho biến đổi toàn phần có một lớp đơn giản. Biến đổi toàn phần chứa $E_i$ với bội $m_i$ (@exr:blw-total), nên lớp của nó là
$$ (d; m_1, \dots, m_r) + \sum_i m_i(0; 0, \dots, -1, \dots, 0) = (d; 0, \dots, 0) . $$ {#eq:blw-total-class}

Gần mỗi điểm $q$ của $S$ một đường cong $C$ trên $S$ có một phương trình $f$ trong các tọa độ địa phương của một mặt phẳng (@cor:blw-smooth-surface). Với hai đường cong $C$ và $D$ có các phương trình $f$ và $g$ gần $q$, ta đặt $i_q(C, D) = \dim_k \mathcal{O}_{S, q}/(f, g)$, như trong mặt phẳng.

::: theorem thm:blw-classes (Điểm chung và lớp) {lean="none: Mathlib has no curves on a blown-up plane with their intersection numbers, so the formula with the classes has no statement there"}
Cho $C$ và $D$ là các đường cong trên $S$ không có thành phần chung. Khi đó
$$ \sum_{q \in S}i_q(C, D) = [C] \cdot [D] , $$ {#eq:blw-classes}
trong đó $[C]$ và $[D]$ là các lớp. Nói riêng, $[C] \cdot [D] \ge 0$, và tích này bằng $0$ khi và chỉ khi $C$ và $D$ rời nhau.
:::

::: proof
Cả hai vế đều cộng tính theo $C$ và theo $D$ (@thm:bzt-rules). Vậy ta cho $C$ và $D$ bất khả quy.

*Hai biến đổi ngặt.* Cho $C$ và $D$ đến từ các dạng $F$ và $G$ có bậc $d$ và $d'$. Bên ngoài các đường cong $E_i$ ánh xạ $\sigma$ là một đẳng cấu. Theo @eq:blw-noether-step tổng các $i_q(C, D)$ lấy trên $q \in E_i$ là $i_{p_i}(F, G) - m_im_i'$. Điều này cũng đúng nếu $m_i$ hoặc $m_i'$ bằng $0$. Định lý Bézout (@thm:bzt-bezout) cho
$$ \sum_{q \in S}i_q(C, D) = \sum_{p \in \mathbb{P}^2}i_p(F, G) - \sum_i m_im_i' = dd' - \sum_i m_im_i' . $$

*Một biến đổi ngặt và $E_i$.* Tích của các lớp là $m_i$. Nếu $m_i = 0$ thì hai đường cong rời nhau. Nếu không, ta lấy $p_i$ làm gốc của một hệ tọa độ sao cho $x = 0$ không phải là tiếp tuyến của $F$. Trong bản đồ thứ nhất $E_i$ có phương trình $x = 0$. Theo @lem:blw-ring tổng các số $\dim \mathcal{O}_q/x\mathcal{O}_q$ là $\dim \mathcal{O}_1/x\mathcal{O}_1 = m_i$.

*Hai đường cong ngoại lệ.* Hai đường cong $E_i$ và $E_j$ với $i \ne j$ rời nhau, và tích các lớp của chúng là $0$.
:::

## Các đường cong âm

Đường cong $E_i$ có số tự giao $-1$.

::: corollary cor:blw-negative (Các đường cong không thể di chuyển) {lean="none: Mathlib has no curves on a blown-up plane with their classes, so this corollary has no statement there"}
Cho $C$ là một đường cong bất khả quy trên $S$ với $[C] \cdot [C] < 0$. Khi đó $C$ là đường cong duy nhất trên $S$ có lớp $[C]$.
:::

::: proof
Cho $D$ là một đường cong với $[D] = [C]$. Khi đó $[C] \cdot [D] < 0$, nên $C$ và $D$ có một thành phần chung, và thành phần này là $C$. Do đó $D = C + D'$, trong đó $D'$ là $0$ hoặc là một đường cong có lớp $0$. Một đường cong bậc $0$ là một tổng $\sum n_iE_i$ với lớp $(0; -n_1, \dots, -n_r)$. Vậy $D' = 0$.
:::

::: example ex:blw-hexagon (Lục giác)
Ta nổ ba điểm tọa độ như trong @prop:blw-cremona. Đường thẳng $x = 0$ đi qua $p_2$ và $p_3$, nên $L_1$ có lớp $(1; 0, 1, 1)$. Theo cùng một cách, $L_2$ có lớp $(1; 1, 0, 1)$ và $L_3$ có lớp $(1; 1, 1, 0)$. Cả sáu cạnh của lục giác trong @fig:blw-cremona đều có số tự giao $-1$. Tích của hai cạnh khác nhau là $1$ với hai cạnh kề nhau, chẳng hạn $L_1 \cdot E_2 = 1$, và là $0$ trong các trường hợp khác, chẳng hạn $L_1 \cdot L_2 = 1 - 1 = 0$.
:::

Lấy sáu điểm của mặt phẳng, không có ba điểm nào nằm trên một đường thẳng và không phải tất cả nằm trên một đường conic. Chúng cho $27$ đường cong có số tự giao $-1$: $6$ đường cong $E_i$, $15$ đường thẳng đi qua hai trong số các điểm, và $6$ đường conic đi qua năm trong số các điểm. Trong Chương 11 chúng trở thành $27$ đường thẳng trên một mặt bậc ba.

## Không chỉ đường cong

Một mặt có thể kỳ dị dọc theo cả một đường cong, nên các phép nổ tại điểm là không đủ để giải kỳ dị của nó. Ta cũng có thể nổ dọc theo một đa tạp con trơn. Định lý Hironaka [@hironaka1964] đúng trong mọi số chiều. Cho $X$ là một đa tạp xạ ảnh bất khả quy trên một trường có đặc số $0$. Khi đó có một đa tạp xạ ảnh trơn $X'$ và một cấu xạ song hữu tỉ $X' \to X$ là một đẳng cấu trên tập các điểm trơn của $X$. Cấu xạ này là hợp thành của các phép nổ dọc theo các đa tạp con trơn. Ta không chứng minh và cũng không dùng định lý này.

::: check chk:blw-classes
1. Tính số tự giao của biến đổi ngặt của một đường bậc ba có điểm nút, nếu ta nổ điểm nút của nó.
2. Cho $r = 1$. Chứng tỏ rằng các đường thẳng đi qua $p_1$ cho các đường cong rời nhau trên $S$ có số tự giao $0$.
3. Hai đường conic đi qua cùng bốn điểm $p_1, \dots, p_4$, và ta nổ các điểm này. Các biến đổi ngặt có bao nhiêu điểm chung?
:::
