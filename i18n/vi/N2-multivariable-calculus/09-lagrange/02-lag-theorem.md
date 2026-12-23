---
title: Định lý Lagrange
source: content/N2-multivariable-calculus/09-lagrange/02-lag-theorem.md
source_hash: "8b3482bd"
translator: agent
reviewed_by: ""
---

Bây giờ ta chứng minh quy tắc $\nabla f = \lambda \nabla g$ cho một ràng buộc trong $\mathbb{R}^n$. Khi đó tập ràng buộc $g = c$ là một mặt có số chiều $n - 1$ gần mỗi điểm tại đó $\nabla g \ne \mathbf{0}$, và định lý hàm ẩn viết nó thành một đồ thị.

::: theorem thm:lagrange-one-constraint (Lagrange, một ràng buộc)
Cho $U$ là một tập mở của $\mathbb{R}^n$, $f$ và $g$ là các hàm thuộc lớp $C^1$ trên $U$, $c$ là một số, và $S = \{\mathbf{x} \in U : g(\mathbf{x}) = c\}$. Giả sử $f$ có một cực trị địa phương trên $S$ tại $\mathbf{a}$, và $\nabla g(\mathbf{a}) \ne \mathbf{0}$. Khi đó tồn tại đúng một số $\lambda$ sao cho
$$ \nabla f(\mathbf{a}) = \lambda \, \nabla g(\mathbf{a}) . $$ {#eq:lag-rule}
:::

::: proof
Vì $\nabla g(\mathbf{a}) \ne \mathbf{0}$, có một đạo hàm riêng của $g$ tại $\mathbf{a}$ khác không. Đánh số lại các biến sao cho $\partial_n g(\mathbf{a}) \ne 0$, và viết $\mathbf{x} = (\mathbf{u}, v)$ với $\mathbf{u}$ thuộc $\mathbb{R}^{n-1}$ và $v$ thuộc $\mathbb{R}$, và $\mathbf{a} = (\mathbf{b}, a_n)$.

Ta dùng định lý hàm ẩn (@thm:implicit-function). Định lý cho một tập mở $V$ của $\mathbb{R}^{n-1}$ chứa $\mathbf{b}$, một tập mở $W$ của $\mathbb{R}^n$ chứa $\mathbf{a}$, và một hàm $\varphi \colon V \to \mathbb{R}$ thuộc lớp $C^1$ với $\varphi(\mathbf{b}) = a_n$. Các điểm của $S \cap W$ chính là các điểm $(\mathbf{u}, \varphi(\mathbf{u}))$ với $\mathbf{u}$ thuộc $V$. Lấy đạo hàm $g(\mathbf{u}, \varphi(\mathbf{u})) = c$ theo $u_i$ bằng quy tắc dây chuyền, tại $\mathbf{u} = \mathbf{b}$:
$$ \partial_i g(\mathbf{a}) + \partial_n g(\mathbf{a}) \, \partial_i \varphi(\mathbf{b}) = 0 , \qquad i = 1, \dots, n - 1 . $$ {#eq:lag-implicit-slope}

Đặt $h(\mathbf{u}) = f(\mathbf{u}, \varphi(\mathbf{u}))$ với $\mathbf{u}$ thuộc $V$. Xét một cực đại địa phương của $f$ trên $S$; cực tiểu được xử lý như vậy với $-f$. Với $\mathbf{u}$ gần $\mathbf{b}$, điểm $(\mathbf{u}, \varphi(\mathbf{u}))$ nằm trong $S$ và gần $\mathbf{a}$, vì $\varphi$ liên tục. Vậy $h(\mathbf{u}) \le f(\mathbf{a}) = h(\mathbf{b})$ gần $\mathbf{b}$: hàm $h$ có cực đại địa phương tại điểm $\mathbf{b}$ của tập mở $V$. Theo quy tắc Fermat (@thm:fermat-rn) mọi đạo hàm riêng của nó tại $\mathbf{b}$ bằng không, và theo quy tắc dây chuyền
$$ \partial_i f(\mathbf{a}) + \partial_n f(\mathbf{a}) \, \partial_i \varphi(\mathbf{b}) = 0 , \qquad i = 1, \dots, n - 1 . $$

Đặt $\lambda = \partial_n f(\mathbf{a}) / \partial_n g(\mathbf{a})$. Khi đó $\partial_n f(\mathbf{a}) = \lambda \, \partial_n g(\mathbf{a})$. Với $i < n$, đẳng thức vừa viết và @eq:lag-implicit-slope cho
$$ \partial_i f(\mathbf{a}) = -\partial_n f(\mathbf{a}) \, \partial_i \varphi(\mathbf{b}) = -\lambda \, \partial_n g(\mathbf{a}) \, \partial_i \varphi(\mathbf{b}) = \lambda \, \partial_i g(\mathbf{a}) . $$
Vậy $\nabla f(\mathbf{a}) = \lambda \nabla g(\mathbf{a})$. Số $\lambda$ là duy nhất vì $\nabla g(\mathbf{a}) \ne \mathbf{0}$.
:::

::: lean thm:lagrange-one-constraint
:::

::: definition def:lagrange-multiplier (Nhân tử Lagrange và hàm Lagrange)
Số $\lambda$ trong @eq:lag-rule là **nhân tử Lagrange** của $\mathbf{a}$. **Hàm Lagrange** của $f$ và ràng buộc $g = c$ là
$$ L(\mathbf{x}, \lambda) = f(\mathbf{x}) - \lambda \big( g(\mathbf{x}) - c \big) , $$
một hàm của $n + 1$ biến $(\mathbf{x}, \lambda)$.
:::

::: lean def:lagrange-multiplier
:::

Các đạo hàm riêng của $L$ theo $x_1, \dots, x_n$ là các tọa độ của $\nabla f - \lambda \nabla g$, và đạo hàm riêng theo $\lambda$ là $c - g(\mathbf{x})$. Vậy các điểm tới hạn của $L$ chính là các nghiệm của hệ $n + 1$ phương trình
$$ \nabla f(\mathbf{x}) = \lambda \, \nabla g(\mathbf{x}) , \qquad g(\mathbf{x}) = c . $$ {#eq:lag-system}
Định lý biến một bài toán có ràng buộc thành việc tìm các điểm tới hạn không có ràng buộc, với cái giá là thêm một ẩn.

## Phương pháp

Định lý cho một điều kiện mà mỗi điểm cực trị phải thỏa mãn, chứ không phải một chứng minh rằng một điểm là cực trị. Để tìm giá trị lớn nhất và nhỏ nhất của $f$ trên $S$:

1. Chứng tỏ rằng các giá trị cực trị tồn tại. Nếu $S$ đóng và bị chặn, nó compact, và $f$ có giá trị lớn nhất và giá trị nhỏ nhất trên $S$ theo @thm:extreme-value-rn.
2. Tìm các điểm của $S$ tại đó $\nabla g = \mathbf{0}$. Định lý không nói gì tại các điểm đó, nên chúng vẫn ở lại trong danh sách.
3. Giải hệ @eq:lag-system. Các nghiệm của nó là các ứng viên còn lại.
4. Tính $f$ tại mọi ứng viên. Giá trị lớn nhất là cực đại và giá trị nhỏ nhất là cực tiểu.

::: example ex:lag-circle (Tích trên một đường tròn)
Lấy $f(x, y) = xy$ và $g(x, y) = x^2 + y^2 = 2$. Đường tròn là compact, nên $f$ có giá trị lớn nhất và giá trị nhỏ nhất trên đó. Gradient $\nabla g = (2x, 2y)$ chỉ bằng không tại gốc tọa độ, mà gốc tọa độ không nằm trên đường tròn. Hệ @eq:lag-system là
$$ y = 2\lambda x , \qquad x = 2\lambda y , \qquad x^2 + y^2 = 2 . $$
Thế phương trình thứ nhất vào phương trình thứ hai: $x = 4\lambda^2 x$. Nếu $x = 0$, thì $y = 0$ theo phương trình thứ nhất, và $(0, 0)$ không nằm trên đường tròn. Vậy $x \ne 0$ và $\lambda^2 = \tfrac14$. Với $\lambda = \tfrac12$ ta được $y = x$, nên $2x^2 = 2$ và các điểm là $(1, 1)$ và $(-1, -1)$, với $f = 1$. Với $\lambda = -\tfrac12$ ta được $y = -x$ và các điểm $(1, -1)$ và $(-1, 1)$, với $f = -1$. Vậy giá trị lớn nhất là 1 và giá trị nhỏ nhất là $-1$, như tham số hóa đã cho thấy trong @sec:lag-curve.
:::

::: example ex:lag-quartic (Một đường cong không có tham số hóa đơn giản)
Tìm các giá trị cực trị của $f(x, y) = x^2 + y^2$ trên đường cong $x^4 + y^4 = 1$, tức là bình phương khoảng cách đến gốc tọa độ. Đường cong đóng và bị chặn, vì $x^4 \le 1$ và $y^4 \le 1$ trên đó. Gradient $\nabla g = (4x^3, 4y^3)$ chỉ bằng không tại gốc tọa độ, mà gốc tọa độ không nằm trên đường cong. Hệ phương trình là $2x = 4\lambda x^3$, $2y = 4\lambda y^3$, $x^4 + y^4 = 1$.

Nếu $x = 0$, thì $y^4 = 1$ và các điểm là $(0, \pm 1)$ với $f = 1$; trường hợp $y = 0$ cho $(\pm 1, 0)$ với $f = 1$. Nếu $x \ne 0$ và $y \ne 0$, thì $x^2 = y^2 = 1/(2\lambda)$. Khi đó $2x^4 = 1$, nên $x^2 = y^2 = 1/\sqrt2$ và $f = \sqrt2 \approx 1.414$. Giá trị lớn nhất của $f$ là $\sqrt2$, tại bốn điểm $(\pm 2^{-1/4}, \pm 2^{-1/4})$, và giá trị nhỏ nhất là 1, tại bốn điểm trên các trục. Đường cong là một hình vuông bo tròn: các góc của nó cách gốc tọa độ một khoảng $2^{1/4} \approx 1.189$, và các cạnh của nó cách gốc tọa độ một khoảng 1.
:::

::: pitfall pit:lag-degenerate (Gradient của ràng buộc bằng không)
Định lý cần $\nabla g(\mathbf{a}) \ne \mathbf{0}$, và bước 2 của phương pháp không phải là hình thức. Lấy $f(x, y) = x$ trên đường cong $g(x, y) = y^2 - x^3 = 0$ của @fig:lag-failure. Trên đường cong $x^3 = y^2 \ge 0$, nên $x \ge 0$, và giá trị nhỏ nhất của $f$ là 0, tại gốc tọa độ. Nhưng $\nabla f = (1, 0)$ và $\nabla g = (-3x^2, 2y)$, và tại gốc tọa độ $\nabla g = \mathbf{0}$. Phương trình $(1, 0) = \lambda (0, 0)$ vô nghiệm. Thực ra hệ @eq:lag-system hoàn toàn vô nghiệm: phương trình thứ hai $0 = 2\lambda y$ cho $\lambda = 0$ hoặc $y = 0$, và cả hai đều làm phương trình thứ nhất $1 = -3\lambda x^2$ sai. Một lời giải bỏ qua bước 2 sẽ không tìm thấy cực tiểu, mặc dù cực tiểu tồn tại.
:::

::: figure fig:lag-failure {fig=n2-lagrange-failure width=0.45}
Đường cong $y^2 = x^3$ và các đường mức $x = 0, \tfrac12, 1$ (nét đứt) của $f(x, y) = x$. Giá trị nhỏ nhất của $f$ trên đường cong nằm tại điểm lùi, nơi $\nabla g = \mathbf{0}$ và quy tắc $\nabla f = \lambda \nabla g$ không đúng. Tại $(1, 1)$ các gradient không song song, và $f$ không đạt cực trị ở đó.
:::

## Nhân tử đo cái gì

Nhân tử không chỉ là một công cụ cho chứng minh. Cho mức $c$ của ràng buộc thay đổi, và gọi $M(c)$ là giá trị lớn nhất của $f$ trên tập $g = c$. Trong @ex:lag-circle với đường tròn $x^2 + y^2 = c$, giá trị lớn nhất của $xy$ là $M(c) = c/2$, nên $M'(c) = \tfrac12$, chính là nhân tử ta đã tìm được. Đây không phải là ngẫu nhiên.

::: proposition prop:lag-multiplier-rate (Nhân tử như một tốc độ biến thiên)
Cho $f$ và $g$ thuộc lớp $C^1$ trên một tập mở $U$ của $\mathbb{R}^n$. Cho $\mathbf{a}(c)$, với $c$ thuộc một khoảng mở, là một đường cong khả vi trong $U$ với $g(\mathbf{a}(c)) = c$, sao cho $\nabla f(\mathbf{a}(c)) = \lambda(c) \nabla g(\mathbf{a}(c))$ với mỗi $c$. Khi đó
$$ \frac{d}{dc} f(\mathbf{a}(c)) = \lambda(c) . $$
:::

::: proof
Theo quy tắc dây chuyền, $\frac{d}{dc} f(\mathbf{a}(c)) = \nabla f(\mathbf{a}(c)) \cdot \mathbf{a}'(c) = \lambda(c) \, \nabla g(\mathbf{a}(c)) \cdot \mathbf{a}'(c)$. Lấy đạo hàm $g(\mathbf{a}(c)) = c$: quy tắc dây chuyền cho $\nabla g(\mathbf{a}(c)) \cdot \mathbf{a}'(c) = 1$.
:::

::: lean prop:lag-multiplier-rate
:::

Vậy $\lambda$ là tốc độ thay đổi của giá trị tốt nhất khi ràng buộc được nới lỏng. Trong kinh tế học, khi $f$ là lợi nhuận và $g \le c$ là ngân sách, $\lambda$ là giá trị của thêm một đơn vị ngân sách, và nó được gọi là giá bóng.

::: check chk:lag-theorem
1. Dùng phương pháp để tìm các giá trị cực trị của $f(x, y) = x + 2y$ trên elip $x^2 + 4y^2 = 8$.
2. Trong phần 1, cho vế phải là $c$ thay cho 8. Tìm giá trị lớn nhất $M(c)$ và kiểm tra rằng $M'(8)$ là nhân tử của điểm cực đại.
:::
