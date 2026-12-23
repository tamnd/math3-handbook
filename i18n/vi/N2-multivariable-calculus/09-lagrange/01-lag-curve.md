---
title: Cực trị trên một đường cong
source: content/N2-multivariable-calculus/09-lagrange/01-lag-curve.md
source_hash: "aea8a36b"
translator: agent
reviewed_by: ""
---

Chương 7 đã tìm giá trị lớn nhất và nhỏ nhất của một hàm trên một tập mở. Ở đó mỗi điểm có một quả cầu bao quanh nằm trong tập, và tại một điểm cực trị mọi hướng đều mở, nên gradient bằng không. Nhiều bài toán lại giới hạn các điểm trên một đường cong hoặc một mặt: chiếc lon rẻ nhất với một thể tích cho trước, điểm của một quỹ đạo gần mặt trời nhất, thu nhập lớn nhất với một ngân sách cho trước. Khi đó tập các điểm được phép không có phần trong, và gradient không nhất thiết bằng không tại điểm tốt nhất.

::: definition def:constrained-extremum (Cực trị có điều kiện)
Cho $S$ là một tập con của $\mathbb{R}^n$, $f$ là một hàm thực xác định trên một tập chứa $S$, và $\mathbf{a}$ là một điểm của $S$. Khi đó $f$ có cực đại địa phương trên $S$ tại $\mathbf{a}$ nếu tồn tại $r > 0$ sao cho $f(\mathbf{x}) \le f(\mathbf{a})$ với mọi $\mathbf{x}$ thuộc $S \cap B(\mathbf{a}, r)$. Một cực tiểu địa phương trên $S$ thì có $f(\mathbf{x}) \ge f(\mathbf{a})$ thay vào đó. Cả hai đều là **cực trị có điều kiện**. Khi $S$ là tập $\{\mathbf{x} : g(\mathbf{x}) = c\}$, ta gọi $g(\mathbf{x}) = c$ là ràng buộc.
:::

::: lean def:constrained-extremum
:::

Các từ địa phương và toàn cục giữ nguyên nghĩa của chúng từ Chương 7. Một cực đại toàn cục trên $S$ có $f(\mathbf{x}) \le f(\mathbf{a})$ với mọi $\mathbf{x}$ thuộc $S$, và nó cũng là một cực đại địa phương trên $S$.

## Khi đường cong có một tham số hóa

Ta hãy tìm các giá trị cực trị của $f(x, y) = xy$ trên đường tròn $x^2 + y^2 = 2$ của @fig:lag-tangency. Đường tròn là ảnh của $\boldsymbol{\gamma}(t) = (\sqrt2 \cos t, \sqrt2 \sin t)$, và
$$ f(\boldsymbol{\gamma}(t)) = 2 \cos t \sin t = \sin 2t . $$
Đây là một hàm một biến. Giá trị lớn nhất 1 của nó đạt được tại $t = \pi/4$ và $t = 5\pi/4$, là các điểm $(1, 1)$ và $(-1, -1)$. Giá trị nhỏ nhất $-1$ của nó đạt được tại $t = 3\pi/4$ và $t = 7\pi/4$, là các điểm $(-1, 1)$ và $(1, -1)$.

Phương pháp này có hai điểm yếu. Phần lớn các ràng buộc không có tham số hóa đơn giản: hãy thử với $x^4 + y^4 = 1$ hoặc với $x^3 + y^3 - 3xy = 1$. Và khi đã có một tham số hóa, ta vẫn cần đạo hàm của $f(\boldsymbol{\gamma}(t))$, mà quy tắc dây chuyền cho theo $\nabla f$. Mệnh đề sau đây thực hiện bước cuối cùng này một lần cho tất cả.

::: proposition prop:lag-curve-velocity (Cực trị dọc theo một đường cong)
Cho $U$ là một tập mở của $\mathbb{R}^n$, $f \colon U \to \mathbb{R}$ khả vi, và $S \subseteq U$. Giả sử $f$ có một cực trị địa phương trên $S$ tại $\mathbf{a}$. Cho $\boldsymbol{\gamma} \colon (-\delta, \delta) \to \mathbb{R}^n$ là một đường cong nhận giá trị trong $S$, khả vi tại 0, với $\boldsymbol{\gamma}(0) = \mathbf{a}$. Khi đó
$$ \nabla f(\mathbf{a}) \cdot \boldsymbol{\gamma}'(0) = 0 . $$ {#eq:lag-velocity}
:::

::: proof
Xét một cực đại địa phương; với cực tiểu, dùng $-f$. Chọn $r > 0$ sao cho $f(\mathbf{x}) \le f(\mathbf{a})$ với $\mathbf{x}$ thuộc $S \cap B(\mathbf{a}, r)$. Đường cong liên tục tại 0, nên tồn tại $\eta$ thuộc $(0, \delta)$ sao cho $\boldsymbol{\gamma}(t)$ thuộc $B(\mathbf{a}, r)$ với $|t| < \eta$. Khi đó $\varphi(t) = f(\boldsymbol{\gamma}(t))$ thỏa mãn $\varphi(t) \le \varphi(0)$ với $|t| < \eta$, nên $\varphi$ có cực đại địa phương tại 0. Theo quy tắc dây chuyền (@thm:chain-rule-rn), $\varphi'(0) = \nabla f(\mathbf{a}) \cdot \boldsymbol{\gamma}'(0)$. Theo quy tắc Fermat cho một biến (@thm:fermat-extremum), $\varphi'(0) = 0$.
:::

::: lean prop:lag-curve-velocity
:::

## Các gradient thẳng hàng

Bây giờ cho ràng buộc là $g(x, y) = c$ trong mặt phẳng, với $g$ thuộc lớp $C^1$. Cho $\boldsymbol{\gamma}$ là một đường cong trong tập $g = c$ đi qua $\mathbf{a}$, với $\boldsymbol{\gamma}(0) = \mathbf{a}$ và $\boldsymbol{\gamma}'(0) \ne \mathbf{0}$. Khi đó $g(\boldsymbol{\gamma}(t)) = c$ với mọi $t$, và quy tắc dây chuyền cho
$$ \nabla g(\mathbf{a}) \cdot \boldsymbol{\gamma}'(0) = 0 . $$
Vậy $\nabla g(\mathbf{a})$ trực giao với vectơ tiếp tuyến $\boldsymbol{\gamma}'(0)$, và nếu $f$ có một cực trị địa phương trên đường cong tại $\mathbf{a}$, thì $\nabla f(\mathbf{a})$ cũng trực giao với nó theo @eq:lag-velocity. Trong mặt phẳng, các vectơ trực giao với một vectơ khác không lập thành một đường thẳng. Nếu $\nabla g(\mathbf{a}) \ne \mathbf{0}$, đường thẳng này được sinh bởi $\nabla g(\mathbf{a})$, và
$$ \nabla f(\mathbf{a}) = \lambda \, \nabla g(\mathbf{a}) \quad \text{với một số } \lambda . $$

@fig:lag-gradients cho thấy hai trường hợp với $f = xy$ và $g = x^2 + y^2$. Tại $\mathbf{a} = (1, 1)$ các gradient $\nabla f = (y, x) = (1, 1)$ và $\nabla g = (2x, 2y) = (2, 2)$ nằm trên một đường thẳng, với $\lambda = \tfrac12$. Tại $\mathbf{b} = (\sqrt2, 0)$ chúng là $(0, \sqrt2)$ và $(2\sqrt2, 0)$, vuông góc với nhau. Ở đó $\nabla f$ hướng dọc theo đường tròn, nên $f$ tăng khi ta đi lên trên đường tròn từ $\mathbf{b}$, và $f$ giảm khi ta đi xuống. Vậy $\mathbf{b}$ không phải là điểm cực trị. Tổng quát, phần của $\nabla f$ dọc theo tiếp tuyến cho ta biết $f$ tăng theo hướng nào dọc theo đường cong. Tại một điểm cực trị phần này phải bằng không.

::: figure fig:lag-gradients {fig=n2-lagrange-gradients width=0.55}
Các gradient của $f = xy$ và $g = x^2 + y^2$ tại hai điểm của đường tròn $g = 2$, vẽ với một nửa độ dài của chúng. Tại $\mathbf{a} = (1, 1)$ chúng nằm trên một đường thẳng, và đường mức $xy = 1$ (nét đứt) tiếp xúc với đường tròn. Tại $\mathbf{b} = (\sqrt2, 0)$ chúng vuông góc với nhau, và $\nabla f$ hướng dọc theo đường tròn, về phía các giá trị lớn hơn của $f$.
:::

Lập luận này cần một đường cong $\boldsymbol{\gamma}$ trong tập $g = c$ đi qua $\mathbf{a}$ với vận tốc khác không. Định lý hàm ẩn của Chương 8 cho một đường cong như vậy mỗi khi $\nabla g(\mathbf{a}) \ne \mathbf{0}$: gần $\mathbf{a}$, tập $g = c$ là đồ thị của một hàm thuộc lớp $C^1$ theo $x$ hoặc theo $y$ (@thm:implicit-function-two-variables). Mục tiếp theo biến điều này thành một chứng minh, trong $\mathbb{R}^n$.

::: check chk:lag-curve
1. Tìm giá trị lớn nhất và nhỏ nhất của $f(x, y) = x + y$ trên đường tròn $x^2 + y^2 = 1$ bằng tham số hóa $(\cos t, \sin t)$.
2. Tại điểm $(1, 0)$ của đường tròn này, tính $\nabla f$ và $\nabla g$ với $g = x^2 + y^2$. Chúng có nằm trên một đường thẳng không? Theo hướng nào dọc theo đường tròn thì $f$ tăng?
:::
