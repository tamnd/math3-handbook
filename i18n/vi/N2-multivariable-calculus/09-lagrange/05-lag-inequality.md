---
title: Ràng buộc bất đẳng thức
source: content/N2-multivariable-calculus/09-lagrange/05-lag-inequality.md
source_hash: "8a03c1c0"
translator: agent
reviewed_by: ""
---

Nhiều bài toán cho phép cả một miền, không chỉ mép của nó: thu nhập lớn nhất với ngân sách không quá $c$, hay nhiệt độ cao nhất trên một tấm phẳng đóng. Lấy một miền $D = \{\mathbf{x} \in U : g(\mathbf{x}) \le c\}$. Một điểm cực trị của $f$ trên $D$ hoặc là một điểm bên trong với $g < c$, nơi Chương 7 áp dụng được và $\nabla f = \mathbf{0}$, hoặc là một điểm của mép $g = c$, nơi định lý Lagrange áp dụng được. Tại một điểm trên mép, nhân tử còn có dấu xác định.

::: proposition prop:lag-boundary-sign (Dấu của nhân tử)
Cho $f$ và $g$ thuộc lớp $C^1$ trên một tập mở $U$ của $\mathbb{R}^n$, và đặt $D = \{\mathbf{x} \in U : g(\mathbf{x}) \le c\}$. Giả sử $f$ có cực đại địa phương trên $D$ tại một điểm $\mathbf{a}$ với $g(\mathbf{a}) = c$ và $\nabla g(\mathbf{a}) \ne \mathbf{0}$. Khi đó $\nabla f(\mathbf{a}) = \lambda \nabla g(\mathbf{a})$ với $\lambda \ge 0$. Tại một cực tiểu địa phương trên $D$, điều tương tự đúng với $\lambda \le 0$.
:::

::: proof
Một cực đại địa phương trên $D$ là một cực đại địa phương trên tập nhỏ hơn $\{g = c\}$, nên @thm:lagrange-one-constraint cho số $\lambda$. Giả sử $\lambda < 0$, và đi từ $\mathbf{a}$ vào trong miền theo $-\nabla g(\mathbf{a})$: đặt $\mathbf{x}(t) = \mathbf{a} - t \nabla g(\mathbf{a})$, $\psi(t) = g(\mathbf{x}(t))$ và $\varphi(t) = f(\mathbf{x}(t))$. Theo quy tắc dây chuyền,
$$ \psi'(0) = -\lVert \nabla g(\mathbf{a}) \rVert^2 < 0 , \qquad \varphi'(0) = -\nabla f(\mathbf{a}) \cdot \nabla g(\mathbf{a}) = -\lambda \lVert \nabla g(\mathbf{a}) \rVert^2 > 0 . $$
Một hàm có đạo hàm âm tại 0 thì nhỏ hơn giá trị của nó tại 0 với $t > 0$ nhỏ, và có đạo hàm dương thì lớn hơn. Vậy với $t > 0$ nhỏ, ta có $g(\mathbf{x}(t)) < c$, nên $\mathbf{x}(t)$ nằm trong $D$, và $f(\mathbf{x}(t)) > f(\mathbf{a})$. Điều này sai tại một cực đại địa phương trên $D$, nên $\lambda \ge 0$. Với cực tiểu, dùng $-f$.
:::

::: lean prop:lag-boundary-sign
:::

Dấu này có ý nghĩa đơn giản. Gradient $\nabla g$ hướng ra ngoài miền, vì $g$ tăng theo hướng của nó. Tại một cực đại trên mép, $f$ không được tăng khi đi vào trong miền, nên $\nabla f$ cũng hướng ra ngoài miền, hoặc bằng không.

Với một miền compact, phương pháp trở thành:

1. Tìm các điểm tới hạn của $f$ bên trong, nơi $g < c$.
2. Tìm các điểm trên mép tại đó $\nabla g = \mathbf{0}$.
3. Giải các phương trình Lagrange trên mép, và ghi lại dấu của $\lambda$ cho mỗi nghiệm.
4. So sánh các giá trị. Dấu của $\lambda$ kiểm tra kết quả: một cực đại trên mép phải có $\lambda \ge 0$, và một cực tiểu trên mép phải có $\lambda \le 0$.

::: example ex:lag-disc (Một hàm trên hình tròn)
Tìm các giá trị cực trị của $f(x, y) = x^2 + 2y^2 - x$ trên hình tròn đơn vị đóng $x^2 + y^2 \le 1$.

Bên trong, $\nabla f = (2x - 1, 4y) = \mathbf{0}$ chỉ tại $(\tfrac12, 0)$, với $f = -\tfrac14$. Mép là đường tròn, nơi $\nabla g = (2x, 2y) \ne \mathbf{0}$. Các phương trình trên mép là
$$ 2x - 1 = 2\lambda x , \qquad 4y = 2\lambda y , \qquad x^2 + y^2 = 1 . $$
Phương trình thứ hai cho $y = 0$ hoặc $\lambda = 2$.

- Nếu $y = 0$, thì $x = \pm 1$. Tại $(1, 0)$ phương trình thứ nhất cho $\lambda = \tfrac12$, và $f = 0$. Tại $(-1, 0)$ nó cho $\lambda = \tfrac32$, và $f = 2$.
- Nếu $\lambda = 2$, thì $2x - 1 = 4x$, nên $x = -\tfrac12$ và $y = \pm \sqrt3/2$, với $f = \tfrac14 + \tfrac32 + \tfrac12 = \tfrac94$.

Vậy giá trị lớn nhất là $\tfrac94$, tại $(-\tfrac12, \pm\sqrt3/2)$, với $\lambda = 2 \ge 0$ như mệnh đề đòi hỏi. Giá trị nhỏ nhất là $-\tfrac14$, tại điểm bên trong $(\tfrac12, 0)$. Điểm trên mép $(1, 0)$ là nghiệm của các phương trình nhưng có $\lambda = \tfrac12 > 0$, nên nó không thể là cực tiểu trên hình tròn: $f$ giảm khi ta đi từ nó vào trong hình tròn. @fig:lag-disc vẽ các đường mức.
:::

::: figure fig:lag-disc {fig=n2-lagrange-disc width=0.5}
Các đường mức của $f(x, y) = x^2 + 2y^2 - x$ và đường tròn đơn vị. Giá trị nhỏ nhất $-\tfrac14$ trên hình tròn đạt tại điểm bên trong $(\tfrac12, 0)$. Đường mức $f = \tfrac94$ tiếp xúc với đường tròn từ bên ngoài tại hai điểm mà $f$ lớn nhất. Đường mức $f = 0$ tiếp xúc với nó từ bên trong tại $(1, 0)$, nơi nhân tử dương.
:::

## Nhiều bất đẳng thức

Các bài toán quy hoạch và kinh tế có nhiều ràng buộc $g_1 \le c_1, \dots, g_m \le c_m$. Tại một điểm $\mathbf{a}$ cho trước của miền, một ràng buộc là tích cực nếu $g_i(\mathbf{a}) = c_i$, và không tích cực nếu $g_i(\mathbf{a}) < c_i$. Gần $\mathbf{a}$, một ràng buộc không tích cực hoàn toàn không hạn chế các điểm.

::: remark rem:lag-kkt (Các điều kiện của Karush, Kuhn và Tucker)
Cho $f$ có cực đại địa phương tại $\mathbf{a}$ trên miền mà $g_i \le c_i$ với $i = 1, \dots, m$, và giả sử các gradient của các ràng buộc tích cực tại $\mathbf{a}$ độc lập tuyến tính. Khi đó có các số $\lambda_1, \dots, \lambda_m$ với
$$ \nabla f(\mathbf{a}) = \sum_{i=1}^{m} \lambda_i \nabla g_i(\mathbf{a}) , \qquad \lambda_i \ge 0 , \qquad \lambda_i \big( g_i(\mathbf{a}) - c_i \big) = 0 . $$
Điều kiện cuối nói rằng $\lambda_i = 0$ với mỗi ràng buộc không tích cực. Đây là các **điều kiện Karush-Kuhn-Tucker**. William Karush viết ra chúng trong luận văn thạc sĩ năm 1939 của ông [@karush1939], và Harold Kuhn và Albert Tucker tìm lại chúng vào năm 1951 [@kuhn1951]. Với điều kiện độc lập, chứng minh kết hợp @thm:lagrange-several-constraints cho các ràng buộc tích cực với lập luận của @prop:lag-boundary-sign, dùng cho từng ràng buộc tích cực một. Các điều kiện yếu hơn cần đến các kết quả về hệ bất phương trình tuyến tính, và chúng thuộc về tập C4 Tối ưu hóa.
:::

::: check chk:lag-inequality
1. Tìm các giá trị cực trị của $f(x, y) = xy$ trên hình tròn đóng $x^2 + y^2 \le 2$. Điểm bên trong nào là một ứng viên, và nó là loại điểm gì?
2. Tại các điểm cực đại của phần 1, kiểm tra dấu của nhân tử.
:::
