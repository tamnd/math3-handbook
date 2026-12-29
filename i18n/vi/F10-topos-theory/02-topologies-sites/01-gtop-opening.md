---
title: "Phủ không cần điểm"
source: content/F10-topos-theory/02-topologies-sites/01-gtop-opening.md
source_hash: "cbb23687"
translator: agent
reviewed_by: ""
---

Mục này xem xét một quy tắc dán trong hai bối cảnh. Bối cảnh thứ nhất là đường thẳng, và ở đó quy tắc này là điều kiện bó của F6. Bối cảnh thứ hai là một vành, và ở đó không có điểm nào để nhìn vào. Cùng ba sự kiện về các phủ xuất hiện trong cả hai bối cảnh.

## Dán trên đường thẳng

Cho $U \subseteq \mathbb{R}$ là một tập mở, và cho $C(U)$ là tập các hàm liên tục $U \to \mathbb{R}$. Các tập mở $U_i \subseteq U$ *phủ* $U$ nếu hợp của chúng là $U$. Theo @def:shv-sheaf, tiền bó $C$ là một bó trên $\mathbb{R}$. Cho $(U_i)_{i \in I}$ phủ $U$, và cho các $s_i \in C(U_i)$ trùng nhau trên mỗi $U_i \cap U_j$. Khi đó có đúng một $s \in C(U)$ mà hạn chế của nó lên mỗi $U_i$ là $s_i$.

Hãy xem phát biểu này dùng những gì. Nó dùng các tập mở, các phép bao hàm giữa chúng, và phép hạn chế một hàm lên một tập mở nhỏ hơn. Đó là tiền bó $C$ trên tập sắp thứ tự bộ phận $\mathsf{Open}(\mathbb{R})$ của @def:shv-open-sets. Ngoài ra, nó dùng thêm một thông tin: họ $(U_i)$ nào phủ tập $U$ nào. Các điểm của $\mathbb{R}$ chỉ đi vào qua thông tin này. Vậy nếu ta biết các phủ, thì ta phát biểu được điều kiện bó và có thể quên các điểm.

Các phủ của tập mở có ba tính chất, và @fig:gtop-opening cho thấy chúng.

1. *Cả tập phủ chính nó.* Họ có một thành viên $U$ phủ $U$.
2. *Một phủ hạn chế được.* Nếu $(U_i)$ phủ $U$ và $V \subseteq U$ là tập mở, thì $(U_i \cap V)$ phủ $V$. Thật vậy, mỗi điểm của $V$ nằm trong một $U_i$ nào đó, nên nằm trong $U_i \cap V$.
3. *Một phủ của các thành viên là một phủ.* Nếu $(U_i)$ phủ $U$ và mỗi $(U_{ij})_j$ phủ $U_i$, thì tất cả các $U_{ij}$ phủ $U$.

Trong hình, khoảng $U = (0, 4)$ có phủ bởi $U_1 = (0, 1.8)$, $U_2 = (1.2, 3)$ và $U_3 = (2.4, 4)$. Khoảng $V = (0.6, 2)$ chỉ gặp $U_1$ và $U_2$. Vết $U_3 \cap V$ là tập rỗng, và tập rỗng có thể ở lại trong họ. Trong phần (c), mỗi $U_i$ được phủ bởi hai khoảng ngắn hơn, và sáu khoảng ấy phủ $U$.

Một bó dán theo các phủ, và ba sự kiện này là điều làm cho phép dán nhất quán. Sự kiện 2 cho phép ta so sánh hai lát cắt trên một tập nhỏ hơn. Sự kiện 3 cho phép ta dán theo hai bước: trước hết trên mỗi $U_i$, rồi trên $U$. Mục 2.6 chỉ ra rằng điều kiện bó trên một site dùng đúng các bước này.

## Dán trong một vành

Bây giờ lấy vành $\mathbb{Z}$, và hai vành
$$ \mathbb{Z}[1/2] = \{ a / 2^k : a \in \mathbb{Z}, k \ge 0 \} , \qquad \mathbb{Z}[1/3] = \{ b / 3^m : b \in \mathbb{Z}, m \ge 0 \} $$
nằm trong $\mathbb{Q}$. Cho $x = a / 2^k$ và $y = b / 3^m$ bằng nhau như hai số hữu tỉ. Khi đó $a \cdot 3^m = b \cdot 2^k$. Lũy thừa $2^k$ chia hết $a \cdot 3^m$ và không có ước chung nào với $3^m$, nên nó chia hết $a$. Do đó $x$ là một số nguyên. Ngược lại, một số nguyên nằm trong cả hai vành. Vậy các số nguyên chính là các cặp $(x, y)$ trùng nhau.

Hãy đọc điều này như một quy tắc dán. Vành $\mathbb{Z}$ đóng vai trò của $U$. Các vành $\mathbb{Z}[1/2]$ và $\mathbb{Z}[1/3]$ đóng vai trò của $U_1$ và $U_2$. Vành $\mathbb{Z}[1/6]$, trong đó cả $2$ và $3$ đều khả nghịch, đóng vai trò của $U_1 \cap U_2$. Các ánh xạ hạn chế là các phép bao hàm $\mathbb{Z} \to \mathbb{Z}[1/2] \to \mathbb{Z}[1/6]$. Chúng đi theo hướng ngược với các phép bao hàm của tập mở, nên site là phạm trù đối của một phạm trù các vành.

Điều gì làm cho hai vành này là một phủ? Lập luận ở trên đã dùng sự kiện $2$ và $3$ không có ước chung nào. Trong ngôn ngữ của iđêan, $3 - 2 = 1$, nên iđêan $(2, 3)$ là cả vành. Tổng quát, với một vành giao hoán $R$ và các phần tử $f_1, \dots, f_n$ với $(f_1, \dots, f_n) = R$, ta sẽ nói rằng các vành $R[1/f_i]$ phủ $R$. Mục 2.8 định nghĩa $R[1/f]$ cho mỗi vành và chứng minh ba sự kiện:

1. $R[1/1] \cong R$, nên $R$ phủ chính nó.
2. Một đồng cấu vành $\varphi \colon R \to S$ đưa một phủ của $R$ tới một phủ của $S$, bởi các phần tử $\varphi(f_i)$. Đây là phép hạn chế của một phủ.
3. Một phủ của mỗi $R[1/f_i]$ cho một phủ của $R$.

Ở đây không có không gian và không có điểm. Các vật là các vành, và các “phủ” là một sự lựa chọn các họ đồng cấu vành. Các mục tiếp theo xây dựng lý thuyết dán trên loại dữ liệu này. Một không gian các điểm cho một vành có tồn tại, và A7 và G13 nghiên cứu nó. Tập sách này không dùng nó.

## Kế hoạch của chương

Các phủ của một không gian là các họ tập mở. Lý thuyết trở nên đơn giản hơn nếu ta thay một họ bằng sàng mà nó sinh ra. Đó là tập các tập mở nằm trong một thành viên nào đó của họ. Mục 2.2 nhắc lại các sàng từ Chương 1 và thêm sàng của một họ. Mục 2.3 phát biểu ba sự kiện cho các sàng. Mục 2.4 quay lại các họ, vì trong thực hành các phủ được cho dưới dạng các họ.

::: check chk:gtop-opening
1. Các khoảng $(0, 2)$ và $(2, 4)$ có phủ $(0, 4)$ không? Hãy tìm các hàm liên tục trên chúng trùng nhau tại nơi hai khoảng gặp nhau, nhưng không phải là các hạn chế của một hàm liên tục trên $(0, 4)$.
2. Họ rỗng phủ tập mở rỗng. Điều kiện bó cho phần tử nào của $C(\varnothing)$ đối với họ này?
3. Hãy tìm các số nguyên $u$ và $v$ với $u \cdot 4 + v \cdot 9 = 1$. Vì sao $\mathbb{Z}[1/4]$ và $\mathbb{Z}[1/9]$ cho cùng một phép dán như $\mathbb{Z}[1/2]$ và $\mathbb{Z}[1/3]$?
4. Các vành $\mathbb{Z}[1/2]$ và $\mathbb{Z}[1/6]$ có phủ $\mathbb{Z}$ không? Hãy cho một số hữu tỉ nằm trong cả hai vành mà không phải là số nguyên.
:::
