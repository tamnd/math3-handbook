---
title: "Một định lý về cấp"
source: content/A8-representations-of-finite-groups/07-burnside-paqb/01-bpq-opening.md
source_hash: "eb4b8ede"
translator: agent
reviewed_by: ""
---

Một nhóm hữu hạn là giải được khi nó có một dãy các nhóm con, mỗi nhóm con chuẩn tắc trong nhóm con kế tiếp, với các thương abel (A3, @def:solv-solvable). Một nhóm đơn giải được là nhóm cyclic cấp nguyên tố (A3, @lem:solv-simple). Vậy nhóm đơn $A_5$ không giải được. Một nhóm đơn không abel có thể có những cấp nào? Mục này phát biểu câu trả lời của Burnside và kế hoạch chứng minh nó.

Trong suốt chương này, $G$ là một nhóm hữu hạn, và các đặc trưng là đặc trưng của các biểu diễn trên $\mathbb{C}$ có số chiều hữu hạn.

## Hai số nguyên tố là không đủ

Với các số nguyên tố $p$ và $q$, một nhóm cấp $p^a$ là lũy linh, nên nó giải được (A3, @prop:solv-p-group-nilpotent và @prop:solv-nilpotent-solvable). A3 cũng đã chứng minh bằng cách đếm rằng các nhóm cấp $pq$ và $p^2q$ là giải được (A3, @cor:solv-pq). Trường hợp tổng quát với hai số nguyên tố không thể giải quyết bằng các phép đếm Sylow. Định lý Burnside giải quyết nó: với các số nguyên tố $p$ và $q$, mọi nhóm cấp $p^aq^b$ đều giải được. A3 đã phát biểu nó là @thm:solv-burnside, và Mục 7.5 chứng minh nó là @thm:bpq-burnside.

Cùng với @lem:solv-simple, định lý nói rằng cấp của một nhóm đơn không abel có ít nhất ba ước nguyên tố phân biệt. Cận này là chặt, vì $A_5$ có cấp $2^2 \cdot 3 \cdot 5$. @fig:bpq-orders cho thấy định lý bao quát bao nhiêu cấp.

::: figure fig:bpq-orders {fig=a8-bpq-orders width=0.95}
Các số từ $1$ đến $1000$ xếp thành $25$ hàng, mỗi hàng $40$ số. Một ô tô màu là một số $p^aq^b$ có nhiều nhất hai ước nguyên tố phân biệt, và có $702$ số như vậy. Mọi nhóm có cấp như thế đều giải được. $298$ ô trắng có từ ba ước nguyên tố trở lên. Năm cấp $60$, $168$, $360$, $504$ và $660$ của các nhóm đơn không abel được đánh dấu.
:::

## Kế hoạch chứng minh

Cho $|G| = p^aq^b$ với $a, b \ge 1$. Chứng minh có một bước từ lý thuyết nhóm và một bước từ các đặc trưng.

1. Cho $Q$ là một $q$-nhóm con Sylow và cho $g \ne 1$ nằm trong tâm của $Q$. Tâm hóa tử $C_G(g)$ chứa $Q$, nên lớp của $g$ có cỡ chia hết $p^a$.
2. Một nhóm có một lớp cỡ $p^k > 1$ thì không đơn (@thm:bpq-prime-power-class).

Bước 2 bắt đầu từ trực giao theo cột của @thm:ctab-column-orthogonality. Với $g \ne 1$, nó cho
$$ \sum_{\chi \in \operatorname{Irr}(G)} \chi(1)\chi(g) = 0 . $$
Đặc trưng tầm thường đóng góp $1$. Nếu các số hạng khác với $p \nmid \chi(1)$ triệt tiêu, thì $-1/p$ là một tổng của các số $\frac{\chi(1)}{p}\chi(g)$. Vế trái là một phân số. Vế phải là một số nguyên theo nghĩa rộng hơn, và đó là mâu thuẫn. Hai công cụ làm cho lập luận này chặt chẽ.

1. Một vành các số chứa mọi giá trị của đặc trưng, và có giao với $\mathbb{Q}$ chỉ là $\mathbb{Z}$. Đó là các số nguyên đại số của Mục 7.2.
2. Một lý do để $\chi(g)$ triệt tiêu. Nếu $|C|$ và $\chi(1)$ nguyên tố cùng nhau, thì $\chi(g) = 0$ hoặc $|\chi(g)| = \chi(1)$. Đây là bổ đề lớp của Burnside ở Mục 7.4.

Bảng của $S_4$ cho thấy tổng này hoạt động. Lớp của $(1\ 2\ 3)$ có $8 = 2^3$ phần tử, và các bậc là $1, 1, 2, 3, 3$. Các đặc trưng bậc $3$ triệt tiêu tại $(1\ 2\ 3)$, và tổng là $1 + 1 + 2 \cdot (-1) + 0 + 0 = 0$. Ở đây đặc trưng dấu có $|\operatorname{sgn}(g)| = 1 = \operatorname{sgn}(1)$, và điều này xảy ra vì $S_4$ có nhóm con chuẩn tắc $A_4$.

::: check chk:bpq-opening
1. Những cấp nào dưới $60$ có ba ước nguyên tố phân biệt?
2. Lớp của $(1\ 2)(3\ 4)$ trong $S_4$ có $3$ phần tử. Kiểm tra tổng theo cột $\sum_\chi \chi(1)\chi(g) = 0$ tại đó. Những đặc trưng $\chi$ nào với $3 \nmid \chi(1)$ có $|\chi(g)| = \chi(1)$?
3. Dùng tâm để chứng minh rằng một nhóm cấp $p^a$ với $a \ge 2$ thì không đơn.
:::
