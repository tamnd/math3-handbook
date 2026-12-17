---
title: Miền chính quy và phép tam giác phân
source: content/G3-curves-and-surfaces/10-global-gauss-bonnet/01-ggb-triangulations.md
source_hash: "5887f978"
translator: agent
reviewed_by: ""
---

Định lý Gauss-Bonnet địa phương đúng cho một miền đơn: một miền có một đường cong biên, nằm cùng phần bên trong của nó trong một bản đồ. Một mặt cầu không phải là một miền đơn, một dải quanh một mặt xuyến cũng không. Để xét chúng, ta cắt chúng thành các mảnh, mỗi mảnh là một miền đơn có ba góc. Mục này cho biết ta cắt những miền nào và một phép cắt thành tam giác là gì. Trong suốt chương, $S$ là một mặt đã định hướng, với ánh xạ Gauss $\mathbf{N}$.

## Miền chính quy

::: definition def:ggb-regular-region (Miền chính quy)
Một **miền chính quy** của $S$ là một [[compact-set|tập compact]] $R \subseteq S$ có biên trong $S$ là hợp của hữu hạn đường cong đóng đơn rời nhau, mỗi đường là một đa giác cong (@def:lgb-curvilinear-polygon). Biên có thể rỗng.
:::

Một mặt compact là một miền chính quy có biên rỗng. Một miền đơn là một miền chính quy có một đường cong biên. Một dải đóng giữa hai vĩ tuyến của một mặt cầu là một miền chính quy có hai đường cong biên, và một mặt xuyến bỏ đi hai đĩa nhỏ cũng vậy. Một nửa mặt phẳng đóng không phải là một miền chính quy, vì nó không compact. Nửa mặt cầu trên đóng bỏ đi cực bắc cũng không: nó không compact, và biên của nó có một điểm không nằm trên đường cong nào.

Ta định hướng mỗi đường cong biên sao cho $R$ nằm bên trái nó, như trong @def:lgb-simple-region: tại mỗi điểm của một cạnh, vectơ $\mathbf{N} \times \boldsymbol{\alpha}'$ hướng vào trong $R$. Với định hướng này, các đường cong tạo thành [biên định hướng dương]{.idx} của $R$. Trên dải giữa hai vĩ tuyến của mặt cầu đơn vị, với pháp tuyến hướng ra ngoài, vĩ tuyến dưới chạy về phía đông và vĩ tuyến trên chạy về phía tây.

## Tam giác và phép tam giác phân

Một tam giác của $S$ là một miền đơn có biên với ba đỉnh. Ba cạnh của biên là các cạnh của tam giác. Một đỉnh tại đó biên không đổi hướng, với góc ngoài $0$, vẫn được tính là một đỉnh. Vậy ba cạnh của một tam giác là các đường cong lớp $C^2$ chỉ gặp nhau tại các đầu mút.

::: definition def:ggb-triangulation (Phép tam giác phân)
Một **phép tam giác phân** của một miền chính quy $R$ là một tập hữu hạn $\mathcal{T}$ gồm các tam giác $T_1, \dots, T_F$ của $S$ sao cho:

1. hợp của các tam giác là $R$;
2. hai tam giác khác nhau thì rời nhau, hoặc gặp nhau tại một đỉnh của mỗi tam giác, hoặc gặp nhau theo một cạnh của mỗi tam giác, cùng hai đầu mút của cạnh đó;
3. một cạnh nằm trên biên của $R$ là cạnh của đúng một tam giác, và mỗi cạnh khác là cạnh của đúng hai tam giác.

Các đỉnh và các cạnh của phép tam giác phân là các đỉnh và các cạnh của các tam giác của nó. Ta viết $V$, $E$ và $F$ cho số đỉnh, số cạnh và số tam giác.
:::

Điều kiện 2 cấm một đỉnh của một tam giác nằm ở giữa một cạnh của tam giác khác, và cấm hai tam giác có hai cạnh chung. Điều kiện 3 nói rằng các tam giác khớp với nhau như các mặt của một khối đa diện kín, trừ dọc theo biên của $R$. Vì một tam giác nằm trong ảnh của một bản đồ, một phép tam giác phân của một mặt compact cần nhiều tam giác: một mặt cầu không phải là ảnh của một bản đồ, nên nó không phải là một tam giác.

Hai tam giác có một cạnh chung đi qua cạnh đó theo hai chiều ngược nhau, khi mỗi tam giác mang biên định hướng dương của nó. Mỗi tam giác nằm bên trái biên của nó, và hai tam giác nằm ở hai phía của cạnh, nên nhìn từ phía mà $\mathbf{N}$ hướng tới, một tam giác đi theo cạnh một chiều và tam giác kia đi theo chiều ngược lại. Đây là sự kiện mà toàn bộ chương dựa vào. @fig:ggb-proof trong @sec:ggb-theorem cho thấy điều này.

Câu hỏi đầu tiên là phép tam giác phân có tồn tại không. Chúng tồn tại, và có thể làm mịn tùy ý. Định lý được Radó chứng minh cho các mặt tôpô năm 1925 [@rado1925]. Với một miền chính quy của một mặt trơn, ta còn có thể đòi hỏi các cạnh là các đường cong trơn, như ta làm ở đây. Ta phát biểu định lý và không chứng minh.

::: theorem thm:ggb-triangulations-exist (Sự tồn tại của phép tam giác phân)
Cho $R$ là một miền chính quy của $S$, cho $\{W_j\}$ là một họ các tập mở của $S$ phủ $R$, và cho $P$ là một tập hữu hạn các điểm của $R$ không nằm trên biên của nó. Khi đó $R$ có một phép tam giác phân trong đó mỗi tam giác nằm trong một tập $W_j$ nào đó, mỗi đỉnh của một đường cong biên của $R$ là một đỉnh, và mỗi điểm của $P$ nằm bên trong một tam giác, không nằm trên cạnh nào.
:::

## Hai ví dụ

Mặt cầu. Cho $\Delta$ là một tứ diện đều có tâm tại gốc tọa độ, và chiếu mặt của nó từ gốc tọa độ lên mặt cầu đơn vị $S^2$, bởi $\mathbf{p} \mapsto \mathbf{p}/\lVert \mathbf{p} \rVert$. Một cạnh của $\Delta$ nằm trong một mặt phẳng qua gốc tọa độ, nên nó được chiếu thành một cung của một đường tròn lớn. Bốn mặt được chiếu thành bốn tam giác, mỗi tam giác có diện tích $\pi$, một phần tư mặt cầu. Mỗi tam giác nằm trong một nửa mặt cầu mở, nửa có tâm là ảnh của tâm mặt tương ứng, và phép chiếu từ gốc tọa độ lên mặt phẳng tiếp xúc tại tâm đó là một bản đồ chứa tam giác. Hai tam giác gặp nhau theo một cạnh, nên bốn tam giác tạo thành một phép tam giác phân của $S^2$ với
$$ V = 4 , \qquad E = 6 , \qquad F = 4 . $$
Cùng phép chiếu đó dùng được cho mọi khối đa diện lồi có các mặt tam giác, và cho mọi khối đa diện lồi sau khi cắt các mặt của nó thành tam giác. Khối bát diện cho một phép tam giác phân của $S^2$ với $6$, $12$ và $8$, và khối hai mươi mặt cho một phép với $12$, $30$ và $20$.

Mặt xuyến. Cho $\mathbf{x}(u, v) = \big( (a + r\cos v)\cos u, \ (a + r\cos v)\sin u, \ r\sin v \big)$ là mặt xuyến tròn xoay với $0 < r < a$. Ánh xạ $\mathbf{x}$ tuần hoàn chu kỳ $2\pi$ theo $u$ và theo $v$. Cắt hình vuông $[0, 2\pi]^2$ thành $m \times n$ hình chữ nhật nhỏ, với $m, n \ge 3$, và cắt mỗi hình chữ nhật thành hai tam giác bằng một đường chéo. Các ảnh tạo thành một phép tam giác phân của mặt xuyến, cho thấy trong @fig:ggb-triangulation. Mỗi điểm lưới của hình vuông cho một đỉnh, nhưng các điểm trên cạnh phải chính là các điểm trên cạnh trái, và các điểm trên cạnh trên chính là các điểm trên cạnh dưới. Vậy
$$ V = mn , \qquad E = 3mn , \qquad F = 2mn , $$
vì mỗi hình chữ nhật đóng góp cạnh dưới, cạnh trái và đường chéo của nó, cùng hai tam giác. Điều kiện $m, n \ge 3$ là cần cho điều kiện 2: với $m = 2$, hai cạnh dưới của các hình chữ nhật trong một hàng nối cùng hai đỉnh, và @exr:ggb-torus-grid cho thấy điều kiện 2 không cho phép điều này.

::: figure fig:ggb-triangulation {fig=g3-ggb-triangulation width=0.9}
Bên trái: hình vuông $[0, 2\pi]^2$ được cắt thành $6 \times 4$ hình chữ nhật và $48$ tam giác, với cạnh trái và cạnh phải được đánh dấu là như nhau, cạnh dưới và cạnh trên cũng vậy. Bên phải: ảnh của các tam giác trên mặt xuyến tròn xoay. Tam giác được đánh dấu và ba tam giác kề nó là như nhau trong cả hai hình.
:::

Lưới với $m = n = 3$ có $9$ đỉnh. Một phép tam giác phân khéo hơn của mặt xuyến chỉ có $7$ đỉnh, và mỗi cặp đỉnh của nó được nối bởi một cạnh. Đánh số các đỉnh $0, 1, \dots, 6$ và lấy $14$ tam giác
$$ \{i, \ i + 1, \ i + 3\} \quad\text{và}\quad \{i, \ i + 2, \ i + 3\} , \qquad i = 0, 1, \dots, 6 , $$
với các số lấy theo modulo $7$. Mỗi cặp trong $21$ cặp đỉnh là cạnh của đúng hai tam giác trong số đó. @fig:ggb-seven-vertex vẽ $14$ tam giác trên một dải có hai đầu được dán lại, và hai cạnh dài được dán với độ lệch ba vị trí, tạo thành một mặt xuyến. Phép tam giác phân này có $V = 7$, $E = 21$ và $F = 14$. @exr:ggb-rado1925 cho thấy không có phép tam giác phân nào của mặt xuyến có ít đỉnh hơn.

::: figure fig:ggb-seven-vertex {fig=g3-ggb-seven-vertex width=1.0}
Mặt xuyến bảy đỉnh. $14$ tam giác nằm trên một dải của lưới tam giác đều. Đỉnh $(a, b)$ của lưới mang số $a + 3b$ theo modulo $7$. Hai đầu của dải mang cùng các số và được dán lại, và cạnh trên được dán với cạnh dưới ở nơi các số trùng nhau, lệch ba vị trí sang phải. Các tam giác được đánh dấu là $6$ tam giác quanh đỉnh $0$.
:::

::: check chk:ggb-triangulations
1. Đĩa đóng $x^2 + y^2 \le 1$ trong mặt phẳng $z = 0$ có phải là một miền chính quy không? Hình vuông đóng $[0, 1]^2$ thì sao?
2. Khối bát diện với các đỉnh $\pm\mathbf{e}_1$, $\pm\mathbf{e}_2$, $\pm\mathbf{e}_3$ được chiếu lên $S^2$. Mô tả tám tam giác.
3. Vì sao lưới trên mặt xuyến với $m = n = 2$ không thỏa mãn điều kiện 2?
:::
