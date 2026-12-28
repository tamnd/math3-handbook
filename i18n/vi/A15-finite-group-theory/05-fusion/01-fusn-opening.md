---
title: "Một nhóm con Sylow, ba kiểu"
source: content/A15-finite-group-theory/05-fusion/01-fusn-opening.md
source_hash: "3a5d1467"
translator: agent
reviewed_by: ""
---

Cho $r = (1\ 2\ 3\ 4)$ và $s = (1\ 3)$. Chúng sinh ra một nhóm $P$ cấp 8, một bản sao của $D_4$. Các phần tử cấp 2 của nó là
$$
r^2 = (1\ 3)(2\ 4), \quad s = (1\ 3), \quad r^2s = (2\ 4), \quad rs = (1\ 4)(2\ 3), \quad r^3s = (1\ 2)(3\ 4) .
$$ {#eq:fusn-involutions}
Trong $P$, phần tử $r^2$ nằm trong tâm, $s$ liên hợp với $r^2s$, và $rs$ liên hợp với $r^3s$. Vậy năm phần tử này tạo thành các lớp có cỡ 1, 2 và 2.

## Năm nhóm

Cấp của $S_4$ là $24 = 8 \cdot 3$, nên $P$ là một 2-nhóm con Sylow của $S_4$. Hai hoán vị liên hợp trong $S_4$ nếu chúng có cùng kiểu chu trình. Vậy $s$ và $r^2s$ vẫn ở trong một lớp, còn $r^2$ nhập vào lớp của $rs$ và $r^3s$. Cấp của $S_5$ là $120 = 8 \cdot 15$. Ở đây $P$ lại là một 2-nhóm con Sylow, và các lớp trong $P$ giống như với $S_4$.

Hai nhóm còn lại có các phần tử khác, nhưng bên trong có cùng nhóm $D_4$.

::: example ex:fusn-a6 (Các nhóm $A_6$ và $\mathrm{GL}_3(2)$)
Cấp của $A_6$ là $360 = 8 \cdot 45$. Lấy $r = (1\ 2\ 3\ 4)(5\ 6)$ và $s = (1\ 3)(5\ 6)$. Các hoán vị này là chẵn, và chúng sinh ra một nhóm cấp 8. Các điểm 5 và 6 chỉ dùng để sửa dấu. Bây giờ $s$ và $r^2s = (2\ 4)(5\ 6)$ có kiểu chu trình của $r^2$. Trong $A_6$, cả 45 phần tử thuộc kiểu này đều liên hợp với nhau. Thật vậy, chúng liên hợp trong $S_6$, còn $(1\ 3)$ giao hoán với $r^2$ và là hoán vị lẻ. Vậy năm phần tử cấp 2 tạo thành một lớp.

Cấp của $\mathrm{GL}_3(2)$ là $168 = 8 \cdot 21$. Một 2-nhóm con Sylow gồm các ma trận tam giác trên với các số 1 trên đường chéo. Cho $E_{ij}$ là ma trận chỉ có một số 1, ở hàng $i$ và cột $j$, và đặt
$$
x = I + E_{12}, \qquad y = I + E_{23}, \qquad z = I + E_{13} .
$$ {#eq:fusn-matrices}
Khi đó $xy$ có cấp 4 và $(xy)^2 = z$. Các phần tử cấp 2 là $z$, $x$, $xz$, $y$, $yz$. Cho $g \in \mathrm{GL}_3(2)$ có cấp 2. Khi đó $(g - I)^2 = g^2 - I = 0$ và $g \ne I$, nên $g - I$ có hạng 1. Mọi $g$ như thế có cùng dạng Jordan, nên chúng liên hợp với nhau. Ta lại được một lớp gồm năm phần tử.
:::

Trong cả năm nhóm, các phần tử $r$ và $r^{-1}$ cấp 4 đã liên hợp ngay trong $P$. Vậy chỉ các phần tử cấp 2 phân biệt các nhóm này.

## Những nhóm con nào gây ra điều đó?

Nhóm $P = D_4$ có hai nhóm con đẳng cấu với $V_4$:
$$
V = \{1, r^2, rs, r^3s\}, \qquad U = \{1, r^2, s, r^2s\} .
$$ {#eq:fusn-two-four-groups}
Mỗi phần tử cấp 2 nằm trong một trong hai nhóm này, còn $r^2$ nằm trong cả hai. Trong $P$, mỗi phần tử nằm ngoài $V$ đổi chỗ $rs$ với $r^3s$ và giữ cố định $r^2$. Nếu một nhóm $G$ chứa một phần tử $g$ cấp 3 chuẩn hóa $V$ mà không giao hoán với mọi phần tử của $V$, thì $g$ hoán vị ba phần tử $r^2, rs, r^3s$ theo một chu trình.

Thương $N_G(V)/C_G(V)$ đo điều này. Nó đẳng cấu với một nhóm các hoán vị của ba phần tử cấp 2, nên cấp của nó là ước của 6. Nó chứa phép đổi chỗ đến từ $P$. Do đó nó có cấp 2 hoặc 6, và với $U$ cũng vậy. Bảng sau cho các giá trị.

| Nhóm | Cấp | Các phần của năm phần tử | Cấp của $N_G(V)/C_G(V)$ | Cấp của $N_G(U)/C_G(U)$ |
| --- | --- | --- | --- | --- |
| $D_4$ | 8 | 1, 2, 2 | 2 | 2 |
| $S_4$ | 24 | 3, 2 | 6 | 2 |
| $S_5$ | 120 | 3, 2 | 6 | 2 |
| $\mathrm{GL}_3(2)$ | 168 | 5 | 6 | 6 |
| $A_6$ | 360 | 5 | 6 | 6 |

Trong $S_4$, nhóm $V$ chuẩn tắc, và $S_4$ tác động lên nó bằng cả sáu hoán vị. Nhóm $U$ chứa các chuyển vị $s$ và $r^2s$ cùng phần tử $r^2$ có kiểu chu trình khác. Vậy không phần tử nào của $S_4$ hay $S_5$ di chuyển $r^2$ bên trong $U$. Trong $\mathrm{GL}_3(2)$ và $A_6$, trên cả hai nhóm này đều có một tác động cấp 6. Ta kiểm tra điều đó với $\mathrm{GL}_3(2)$ trong Mục 5.5.

Bảng gợi ý một quy tắc: hai số ứng với $V$ và $U$ xác định các phần. Có thể có bốn cặp số. Các cặp $(6, 2)$ và $(2, 6)$ chỉ khác nhau ở tên của $V$ và $U$, vì $D_4$ có một tự đẳng cấu đổi chỗ hai nhóm con này. Vậy quy tắc ấy sẽ cho ba kiểu fusion, và năm nhóm ở trên cho thấy cả ba.

Nhưng quy tắc này có đúng không? Một phần tử $g$ của một nhóm lớn có thể đưa $s$ đến $rs$ mà không chuẩn hóa $U$ hay $V$. Những phần tử như thế có thể tạo ra fusion mà hai số ấy không nhìn thấy. Định lý Alperin trong Mục 5.4 loại trừ điều này. Sau đó Mục 5.5 chứng minh rằng trong tất cả các nhóm con của $D_4$, chỉ $V$ và $U$ có thể đóng góp nhiều hơn chính $P$.

::: check chk:fusn-opening
1. Nhóm $S_4 \times \mathbb{Z}/3$ cũng có $D_4$ là một 2-nhóm con Sylow. Ba ô cuối trong hàng của nó là gì?
2. Tìm mọi cặp phần tử trong @eq:fusn-involutions liên hợp trong $S_4$ nhưng không liên hợp trong $P$.
3. Cho $g \in S_4$ có cấp 3. Vì sao $g$ không giao hoán với $r^2$?
:::
