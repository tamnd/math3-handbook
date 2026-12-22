---
title: "Các phép đối xứng của hình lục giác"
source: content/A9-lie-algebras/08-weyl-group/01-wgrp-opening.md
source_hash: "3c66f209"
translator: agent
reviewed_by: ""
---

Ta bắt đầu với ba hệ nghiệm của mặt phẳng mà các nghiệm đơn không trực giao, và nhân các phép phản xạ của chúng.

## Ba gương

Cho $A_2$ gồm các vectơ $\varepsilon_i - \varepsilon_j$ trong mặt phẳng $v_1 + v_2 + v_3 = 0$. Cơ sở nghiệm là $\alpha_1 = \varepsilon_1 - \varepsilon_2$ và $\alpha_2 = \varepsilon_2 - \varepsilon_3$. Với $\alpha = \varepsilon_i - \varepsilon_j$ ta có $(\alpha, \alpha) = 2$, nên
$$ s_\alpha(v) = v - (v_i - v_j)(\varepsilon_i - \varepsilon_j) . $$ {#eq:wgrp-swap}
Ánh xạ này đổi chỗ các tọa độ $v_i$ và $v_j$. Vậy ba phép phản xạ là ba phép chuyển vị của các tọa độ, và các tích của chúng là các hoán vị của các tọa độ. Mỗi hoán vị trong $3! = 6$ hoán vị là một tích của các phép chuyển vị. Vậy các phép phản xạ của $A_2$ sinh ra một nhóm cấp $6$, và đó là nhóm đối xứng $S_3$.

Ta cho một hoán vị $w$ tác động bởi $w\varepsilon_i = \varepsilon_{w(i)}$. Bảng dưới đây liệt kê sáu ánh xạ với $s_1 = s_{\alpha_1}$ và $s_2 = s_{\alpha_2}$.

| Tích | Hoán vị | Ánh xạ của mặt phẳng |
| --- | --- | --- |
| $e$ | $e$ | ánh xạ đồng nhất |
| $s_1$ | $(1\ 2)$ | phép phản xạ |
| $s_2$ | $(2\ 3)$ | phép phản xạ |
| $s_1s_2$ | $(1\ 2\ 3)$ | phép quay góc $120^\circ$ |
| $s_2s_1$ | $(1\ 3\ 2)$ | phép quay góc $240^\circ$ |
| $s_1s_2s_1 = s_2s_1s_2$ | $(1\ 3)$ | phép phản xạ |

Hai phép phản xạ là đủ: phép thứ ba là $s_1s_2s_1$. Sáu ánh xạ hoán vị các đỉnh của hình lục giác trong @fig:wgrp-opening. Nhưng chúng không phải là mọi phép đối xứng của hình lục giác, vì hình này có $12$ phép. Phép quay góc $60^\circ$ không thuộc nhóm, và $-1$ cũng không.

## Hình vuông và $G_2$

Các phép phản xạ của $B_2$ đưa hình vuông có các đỉnh $\pm\varepsilon_1 \pm \varepsilon_2$ đến chính nó. Nhóm đối xứng của một hình vuông là nhóm nhị diện của @def:grp-dihedral với $8$ phần tử, bốn phép quay và bốn phép phản xạ (@thm:grp-dihedral-elements). Các gương của $B_2$ là bốn đường thẳng qua $0$ có các hướng $0^\circ$, $45^\circ$, $90^\circ$ và $135^\circ$, nên cả bốn phép phản xạ của hình vuông đều thuộc về các nghiệm. Tích của hai phép phản xạ qua hai đường thẳng tạo góc $45^\circ$ là một phép quay góc $90^\circ$. Vậy các phép phản xạ của $B_2$ sinh ra cả nhóm cấp $8$.

Trong $G_2$ các gương là sáu đường thẳng ở các bội của $30^\circ$. Sáu nghiệm ngắn là các đỉnh của một lục giác đều, và cả sáu phép phản xạ của lục giác này đều thuộc về các nghiệm. Tích của hai phép phản xạ kề nhau là một phép quay góc $60^\circ$. Vậy ta được nhóm nhị diện cấp $12$, toàn bộ nhóm đối xứng của hình lục giác.

Với $A_2$ nhóm này là nhóm đối xứng của một tam giác đều có các đỉnh nằm trên các gương. Bảng tiếp theo so sánh ba trường hợp.

| Hệ nghiệm | Số gương | Góc giữa hai gương kề nhau | Cấp của nhóm | Số buồng |
| --- | --- | --- | --- | --- |
| $A_2$ | $3$ | $60^\circ$ | $6$ | $6$ |
| $B_2$ | $4$ | $45^\circ$ | $8$ | $8$ |
| $G_2$ | $6$ | $30^\circ$ | $12$ | $12$ |

Hai cột cuối trùng nhau. Từ đó có ba câu hỏi.

- Nhóm của các phép phản xạ trong một hệ nghiệm hạng bất kỳ là gì, và nó lớn bao nhiêu?
- Vì sao nó có đúng bằng số buồng phần tử?
- Trong mỗi hình hai phép phản xạ sinh ra nhóm. Trong trường hợp tổng quát ta cần bao nhiêu, và giữa chúng có những hệ thức nào?

::: check chk:wgrp-opening
1. Tính $s_1s_2$ và $s_2s_1$ như các hoán vị theo quy tắc thừa số bên phải tác động trước. So sánh với bảng.
2. Nhóm nào trong ba nhóm chứa $-1$?
3. Kể tên sáu phép đối xứng của hình lục giác không thuộc nhóm của $A_2$.
:::
