---
title: Điểm và vectơ
source: content/N2-multivariable-calculus/01-rn/01-rn-points.md
source_hash: "cd45f9e0"
translator: agent
reviewed_by: ""
---

Như trong A1, $\mathbb{R}^n$ là tập các bộ $\mathbf{x} = (x_1, x_2, \dots, x_n)$ gồm $n$ số thực, và $x_i$ là tọa độ thứ $i$ của $\mathbf{x}$. Với $n = 1$ đây là đường thẳng của N1, với $n = 2$ là mặt phẳng và với $n = 3$ là không gian. Ta viết các phần tử của $\mathbb{R}^n$ bằng chữ đậm, và một số đơn lẻ bằng chữ thường, như A1.

Một phần tử của $\mathbb{R}^n$ có hai cách hiểu. Là một điểm, nó là một vị trí: vị trí của chiếc máy bay không người lái, hoặc một trạng thái của một cỗ máy cho bởi $n$ phép đo. Là một vectơ, nó là một độ dời: mũi tên từ gốc tọa độ tới vị trí đó, hoặc từ vị trí này tới vị trí khác. Phép toán đại số là như nhau cho cả hai. Ta cộng hai bộ theo từng thành phần và nhân một bộ với một số theo từng thành phần (@def:sum-and-multiple):
$$ \mathbf{x} + \mathbf{y} = (x_1 + y_1, \dots, x_n + y_n) , \qquad c\mathbf{x} = (c x_1, \dots, c x_n) . $$
Hiệu $\mathbf{y} - \mathbf{x}$ là vectơ dẫn từ điểm $\mathbf{x}$ tới điểm $\mathbf{y}$, vì $\mathbf{x} + (\mathbf{y} - \mathbf{x}) = \mathbf{y}$. Trung điểm của $\mathbf{x}$ và $\mathbf{y}$ là $\tfrac12(\mathbf{x} + \mathbf{y})$, và các điểm $\mathbf{x} + t(\mathbf{y} - \mathbf{x})$ với $0 \le t \le 1$ tạo thành đoạn thẳng từ $\mathbf{x}$ tới $\mathbf{y}$.

Các vectơ $\mathbf{e}_1 = (1, 0, \dots, 0)$, $\mathbf{e}_2 = (0, 1, 0, \dots, 0)$, cho tới $\mathbf{e}_n = (0, \dots, 0, 1)$ tạo thành cơ sở chính tắc của $\mathbb{R}^n$. Mỗi $\mathbf{x}$ là tổ hợp
$$ \mathbf{x} = x_1\mathbf{e}_1 + x_2\mathbf{e}_2 + \dots + x_n\mathbf{e}_n , $$ {#eq:rn-standard-basis}
với các tọa độ làm trọng số. @fig:rn-vectors-r3 minh họa điều này cho một điểm của $\mathbb{R}^3$: ba bước dọc theo các trục dẫn tới điểm đó. Trong $\mathbb{R}^2$ và $\mathbb{R}^3$ ta thường viết $(x, y)$ và $(x, y, z)$ thay cho $(x_1, x_2)$ và $(x_1, x_2, x_3)$.

::: figure fig:rn-vectors-r3 {fig=n2-vectors-r3 width=0.75}
Điểm $\mathbf{p} = (2, 3, 2)$ của $\mathbb{R}^3$, đạt được từ gốc tọa độ bằng các bước $2\mathbf{e}_1$, $3\mathbf{e}_2$ và $2\mathbf{e}_3$ dọc theo các cạnh của một hình hộp. Mũi tên từ $\mathbf{p}$ tới điểm $\mathbf{q} = (1, 1, 3)$ là vectơ $\mathbf{q} - \mathbf{p} = (-1, -2, 1)$.
:::

## Hàm nhiều biến

Các đối tượng của tập này là những hàm có đầu vào là một điểm của một tập con $D$ của $\mathbb{R}^n$. Nếu đầu ra là một số, ta viết $f \colon D \to \mathbb{R}$ và gọi $f$ là một [hàm vô hướng]{.idx}. Nếu đầu ra là một điểm của $\mathbb{R}^m$, ta viết $\mathbf{f} \colon D \to \mathbb{R}^m$, và các tọa độ của $\mathbf{f}(\mathbf{x})$ cho $m$ hàm vô hướng, gọi là các [thành phần]{.idx} của $\mathbf{f}$:
$$ \mathbf{f}(\mathbf{x}) = \big(f_1(\mathbf{x}), \dots, f_m(\mathbf{x})\big) . $$

::: example ex:rn-functions (Hàm nhiều biến)
1. $f(x, y) = x^2 + y^2$ là một hàm vô hướng trên $\mathbb{R}^2$. Nó cho bình phương khoảng cách từ $(x, y)$ tới gốc tọa độ.
2. $f(x, y, z) = xyz$ là thể tích của một hình hộp có các cạnh $x$, $y$ và $z$, với $x$, $y$ và $z$ dương.
3. $\mathbf{f}(x, y) = (x + y, x - y, xy)$ ánh xạ $\mathbb{R}^2$ vào $\mathbb{R}^3$, với các thành phần $x + y$, $x - y$ và $xy$.
4. Các hàm tọa độ $\pi_i(\mathbf{x}) = x_i$ ánh xạ $\mathbb{R}^n$ vào $\mathbb{R}$. Mỗi hàm là tuyến tính, và $\pi_i(\mathbf{x}) = \mathbf{e}_i \cdot \mathbf{x}$.
5. Một ánh xạ $\mathbf{x} \mapsto A\mathbf{x}$ với một ma trận $A$ cỡ $m \times n$ ánh xạ $\mathbb{R}^n$ vào $\mathbb{R}^m$. Các thành phần của nó là tích vô hướng của các hàng của $A$ với $\mathbf{x}$.
:::

Một hàm vô hướng hai biến có đồ thị $\{(x, y, f(x, y))\}$ trong $\mathbb{R}^3$, là một mặt nằm trên miền xác định. Với ba biến trở lên, đồ thị nằm trong $\mathbb{R}^4$ hoặc cao hơn, và ta không còn vẽ được nó. Khi đó ta vẽ các [tập mức]{.idx} $\{\mathbf{x} : f(\mathbf{x}) = c\}$ thay cho đồ thị, giống như một bản đồ vẽ các đường đồng mức thay cho núi non. Chương 2 vẽ cả hai.

Một hàm của một điểm không giống như một bộ các hàm, mỗi hàm một biến. Hàm $f(x, y) = xy$ không phải là một tổng $g(x) + h(y)$, và giá trị của nó tại $(x, y)$ phụ thuộc đồng thời vào cả hai tọa độ. Phần lớn tập này nói về những gì thay đổi khi các biến cùng chuyển động: trong Chương 2, giới hạn dọc theo mỗi đường thẳng qua một điểm có thể tồn tại trong khi giới hạn tại điểm đó không tồn tại.

::: check chk:rn-points
1. Tìm vectơ từ $(1, 0, 2, -1)$ tới $(3, 1, 0, 1)$ trong $\mathbb{R}^4$, và trung điểm của hai điểm đó.
2. Viết $(4, -1, 2)$ dưới dạng tổ hợp của $\mathbf{e}_1$, $\mathbf{e}_2$ và $\mathbf{e}_3$.
3. Cho các thành phần của $\mathbf{f}(x, y) = (x^2 - y^2, 2xy)$, và tính $\mathbf{f}(1, 2)$.
:::
