---
title: "Tách một chỗ giao nhau"
source: content/G7-algebraic-varieties/09-blowing-up/01-blw-opening.md
source_hash: "de6206e3"
translator: agent
reviewed_by: ""
---

## Hệ số góc làm tọa độ mới

Cho $\operatorname{char} k \ne 2$, và gọi $C$ là đường cong có điểm nút $y^2 = x^3 + x^2$. Gần gốc tọa độ, phương trình của nó gần như là $y^2 = x^2$. Vì vậy $C$ có hai nhánh ở đó, một nhánh có hệ số góc $1$ và một nhánh có hệ số góc $-1$. Đường thẳng nối gốc tọa độ với một điểm $(x, y)$ có $x \ne 0$ thì có hệ số góc $y/x$. Ta lấy số này làm tọa độ mới $y_1$, vậy $y = xy_1$. Phương trình của $C$ trở thành
$$ x^2y_1^2 = x^3 + x^2 , \qquad \text{tức là} \qquad x^2(y_1^2 - x - 1) = 0 . $$ {#eq:blw-node}
Nhân tử $x^2$ nói rằng $x = 0$ là một nghiệm với mọi $y_1$. Nhân tử kia là parabol trơn $x = y_1^2 - 1$. Nó cắt đường thẳng $x = 0$ tại hai điểm $y_1 = 1$ và $y_1 = -1$, như trong @fig:blw-opening.

Ánh xạ $(x, y_1) \mapsto (x, xy_1)$ từ mặt phẳng mới đến mặt phẳng cũ là ánh xạ của @ex:vdim-crush. Nó là song ánh bên ngoài các đường thẳng $x = 0$, và nó chuyển đường thẳng $x = 0$ của mặt phẳng mới thành gốc tọa độ. Nhưng đường thẳng đứng $x = 0$ của mặt phẳng cũ có hệ số góc $\infty$, và các điểm của nó ngoài gốc tọa độ không có nghịch ảnh. Đường cong $xy = x^3 + y^3$ có một nhánh tại gốc tọa độ với tiếp tuyến này, và mặt phẳng mới chỉ cho thấy nhánh kia của nó. Tọa độ $x_1 = x/y$ thì cho thấy nhánh ấy. Để xử lý mọi hướng như nhau, ta lấy cả hai bản đồ cùng lúc. Khi đó tập mọi hệ số góc là $k$ cùng với thêm một điểm, tức là một đường thẳng xạ ảnh $\mathbb{P}^1$.

## Ba câu hỏi

*Có phải lúc nào cũng có bước cuối cùng?* Với điểm tự tiếp xúc $y^2 = x^4$ ta được $x^2(y_1^2 - x^2) = 0$. Đây vẫn là một chỗ giao nhau, và ta cần bước thứ hai.

*Ta mất gì khi bỏ nhân tử $x^2$?* Số mũ của nó là bội của gốc tọa độ trên $C$. Các số mũ này xác định số các điểm chung và giống.

*Các mặt mới là gì?* Hai bản đồ hợp lại thành một mặt không afin (@exr:blw-not-affine). Nếu bắt đầu với $\mathbb{P}^2$, ta được các mặt xạ ảnh, và ta đếm điểm chung của các đường cong trên đó.

::: check chk:blw-opening
1. Đặt $y = xy_1$ trong phương trình của đường cong có điểm lùi $y^2 = x^3$. Đường cong mới là gì, và nó cắt đường thẳng $x = 0$ tại những điểm nào?
2. Những điểm $(x, y)$ nào không nằm trong ảnh của ánh xạ $(x, y_1) \mapsto (x, xy_1)$?
3. Các đường thẳng $y = cx$ với $c \in k$ trông như thế nào trong các tọa độ $(x, y_1)$?
:::
