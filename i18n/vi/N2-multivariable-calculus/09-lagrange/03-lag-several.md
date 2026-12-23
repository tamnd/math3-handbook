---
title: Nhiều ràng buộc
source: content/N2-multivariable-calculus/09-lagrange/03-lag-several.md
source_hash: "3253c969"
translator: agent
reviewed_by: ""
---

Một đường cong trong $\mathbb{R}^3$ thường được cho bởi hai phương trình, chẳng hạn một đường tròn do một mặt phẳng cắt ra từ một mặt cầu. Tổng quát, $m$ phương trình $g_1 = c_1, \dots, g_m = c_m$ trong $\mathbb{R}^n$ cắt ra một tập có số chiều $n - m$ khi chúng độc lập. Ta gom chúng vào một ánh xạ $\mathbf{g} = (g_1, \dots, g_m) \colon U \to \mathbb{R}^m$, nên ràng buộc là $\mathbf{g}(\mathbf{x}) = \mathbf{c}$. Ma trận Jacobi $D\mathbf{g}(\mathbf{a})$ (@def:jacobian-matrix) là ma trận cỡ $m \times n$ có các hàng $\nabla g_1(\mathbf{a}), \dots, \nabla g_m(\mathbf{a})$.

Với một ràng buộc, điều kiện là $\nabla g(\mathbf{a}) \ne \mathbf{0}$. Với $m$ ràng buộc, điều kiện là $m$ gradient độc lập tuyến tính, tức là $D\mathbf{g}(\mathbf{a})$ có hạng $m$. Khi đó $\mathbf{c}$ là một giá trị chính quy gần $\mathbf{a}$ theo nghĩa của Chương 8 (@def:regular-value).

## Các đường cong đi qua một điểm của tập ràng buộc

Trong @sec:lag-curve ta đã thấy rằng $\nabla f(\mathbf{a})$ trực giao với vận tốc của mỗi đường cong trong $S$ đi qua một điểm cực trị $\mathbf{a}$. Để dùng điều này, ta cần nhiều đường cong như vậy. Bổ đề sau đây nói rằng mọi vectơ thuộc hạt nhân của $D\mathbf{g}(\mathbf{a})$ đều là vận tốc của một đường cong như vậy. Chương 8 gọi hạt nhân này là không gian tiếp xúc của $S$ tại $\mathbf{a}$ (@def:tangent-space-level-set, @prop:tangent-space-kernel).

::: lemma lem:lag-tangent-curves (Các đường cong với vận tốc cho trước)
Cho $U$ là một tập mở của $\mathbb{R}^n$, $\mathbf{g} \colon U \to \mathbb{R}^m$ thuộc lớp $C^1$ với $m < n$, $S = \{\mathbf{x} \in U : \mathbf{g}(\mathbf{x}) = \mathbf{c}\}$, và $\mathbf{a}$ là một điểm của $S$ tại đó $D\mathbf{g}(\mathbf{a})$ có hạng $m$. Khi đó với mỗi $\mathbf{v}$ thỏa mãn $D\mathbf{g}(\mathbf{a}) \mathbf{v} = \mathbf{0}$, tồn tại $\delta > 0$ và một đường cong $\boldsymbol{\gamma} \colon (-\delta, \delta) \to S$ thuộc lớp $C^1$ với $\boldsymbol{\gamma}(0) = \mathbf{a}$ và $\boldsymbol{\gamma}'(0) = \mathbf{v}$.
:::

::: proof
Ma trận $D\mathbf{g}(\mathbf{a})$ có hạng $m$, nên nó có $m$ cột độc lập tuyến tính. Đánh số lại các biến sao cho đó là $m$ cột cuối, và viết $\mathbf{x} = (\mathbf{u}, \mathbf{w})$ với $\mathbf{u}$ thuộc $\mathbb{R}^{n-m}$ và $\mathbf{w}$ thuộc $\mathbb{R}^m$, và $\mathbf{a} = (\mathbf{b}, \mathbf{a}_2)$. Tách ma trận theo cùng cách đó, $D\mathbf{g}(\mathbf{a}) = (A \;\; B)$, với $A$ cỡ $m \times (n - m)$ và $B$ cỡ $m \times m$. Ma trận $B$ khả nghịch.

Theo định lý hàm ẩn (@thm:implicit-function), tồn tại một tập mở $V$ chứa $\mathbf{b}$ và một ánh xạ $\boldsymbol{\varphi} \colon V \to \mathbb{R}^m$ thuộc lớp $C^1$ với $\boldsymbol{\varphi}(\mathbf{b}) = \mathbf{a}_2$ và $\mathbf{g}(\mathbf{u}, \boldsymbol{\varphi}(\mathbf{u})) = \mathbf{c}$ với mọi $\mathbf{u}$ thuộc $V$. Quy tắc dây chuyền tại $\mathbf{u} = \mathbf{b}$ cho $A + B \, D\boldsymbol{\varphi}(\mathbf{b}) = 0$, nên $D\boldsymbol{\varphi}(\mathbf{b}) = -B^{-1} A$.

Viết $\mathbf{v} = (\mathbf{p}, \mathbf{q})$ theo cùng cách đó. Khi đó $D\mathbf{g}(\mathbf{a}) \mathbf{v} = A \mathbf{p} + B \mathbf{q} = \mathbf{0}$, nên $\mathbf{q} = -B^{-1} A \mathbf{p} = D\boldsymbol{\varphi}(\mathbf{b}) \mathbf{p}$. Chọn $\delta > 0$ sao cho $\mathbf{b} + t \mathbf{p}$ thuộc $V$ với $|t| < \delta$, và đặt
$$ \boldsymbol{\gamma}(t) = \big( \mathbf{b} + t \mathbf{p}, \; \boldsymbol{\varphi}(\mathbf{b} + t \mathbf{p}) \big) . $$
Đường cong này thuộc lớp $C^1$, nằm trong $S$, và đi qua $\mathbf{a}$ tại $t = 0$. Vận tốc của nó tại 0 là $(\mathbf{p}, D\boldsymbol{\varphi}(\mathbf{b}) \mathbf{p}) = (\mathbf{p}, \mathbf{q}) = \mathbf{v}$.
:::

::: lean lem:lag-tangent-curves
:::

## Định lý

::: theorem thm:lagrange-several-constraints (Lagrange, nhiều ràng buộc)
Cho $U$ là một tập mở của $\mathbb{R}^n$, $f \colon U \to \mathbb{R}$ và $\mathbf{g} = (g_1, \dots, g_m) \colon U \to \mathbb{R}^m$ thuộc lớp $C^1$, và $S = \{\mathbf{x} \in U : \mathbf{g}(\mathbf{x}) = \mathbf{c}\}$. Giả sử $f$ có một cực trị địa phương trên $S$ tại $\mathbf{a}$, và các gradient $\nabla g_1(\mathbf{a}), \dots, \nabla g_m(\mathbf{a})$ độc lập tuyến tính. Khi đó tồn tại duy nhất các số $\lambda_1, \dots, \lambda_m$ sao cho
$$ \nabla f(\mathbf{a}) = \lambda_1 \nabla g_1(\mathbf{a}) + \dots + \lambda_m \nabla g_m(\mathbf{a}) . $$ {#eq:lag-several-rule}
:::

::: proof
Nếu $m = n$, $n$ gradient độc lập lập thành một cơ sở của $\mathbb{R}^n$, và khẳng định là hiển nhiên. Vậy cho $m < n$, và đặt $M = D\mathbf{g}(\mathbf{a})$. Với mỗi $\mathbf{v}$ thuộc không gian null $N(M)$, @lem:lag-tangent-curves cho một đường cong trong $S$ đi qua $\mathbf{a}$ với vận tốc $\mathbf{v}$, và @prop:lag-curve-velocity cho $\nabla f(\mathbf{a}) \cdot \mathbf{v} = 0$. Vậy $\nabla f(\mathbf{a})$ thuộc $N(M)^\perp$.

Theo @prop:fundamental-orthogonality, $N(M) = C(M^T)^\perp$, và theo @thm:complement, $N(M)^\perp = (C(M^T)^\perp)^\perp = C(M^T)$. Không gian cột $C(M^T)$ là tập các tổ hợp của các hàng của $M$, tức là các gradient $\nabla g_i(\mathbf{a})$. Vậy $\nabla f(\mathbf{a})$ là một tổ hợp như vậy, và đó là @eq:lag-several-rule. Các số $\lambda_i$ là duy nhất vì các gradient độc lập.
:::

::: lean thm:lagrange-several-constraints
:::

Các số $\lambda_1, \dots, \lambda_m$ lại là các nhân tử Lagrange, mỗi số cho một ràng buộc, và hàm Lagrange là
$$ L(\mathbf{x}, \boldsymbol{\lambda}) = f(\mathbf{x}) - \sum_{i=1}^{m} \lambda_i \big( g_i(\mathbf{x}) - c_i \big) . $$
Các điểm tới hạn của nó là các nghiệm của @eq:lag-several-rule cùng với $m$ ràng buộc: $n + m$ phương trình với $n + m$ ẩn. Phương pháp của @sec:lag-theorem chuyển sang nguyên văn, với bước 2 được thay bằng: tìm các điểm của $S$ tại đó các gradient $\nabla g_i$ phụ thuộc tuyến tính.

Nói bằng lời, định lý nói rằng tại một điểm cực trị, $\nabla f$ không có phần nào dọc theo $S$. Nó trực giao với không gian tiếp xúc của $S$, nên nó nằm trong không gian pháp tuyến, là không gian sinh bởi các gradient của các ràng buộc.

::: example ex:lag-two-constraints (Điểm cao nhất của một elip)
Mặt phẳng $x + y + z = 1$ cắt mặt trụ $x^2 + y^2 = 1$ theo một elip. Tìm các điểm cao nhất và thấp nhất của nó, như trong @fig:lag-two-constraints. Ở đây $f(x, y, z) = z$, $g_1 = x^2 + y^2$ với $c_1 = 1$, và $g_2 = x + y + z$ với $c_2 = 1$.

Elip đóng và bị chặn: trên đó $|x| \le 1$, $|y| \le 1$ và $|z| = |1 - x - y| \le 3$. Vậy $f$ có giá trị lớn nhất và giá trị nhỏ nhất trên đó. Các gradient $\nabla g_1 = (2x, 2y, 0)$ và $\nabla g_2 = (1, 1, 1)$ chỉ phụ thuộc tuyến tính khi $\nabla g_1$ là một bội của $(1, 1, 1)$, điều này cần $x = y = 0$, và các điểm như vậy không nằm trên mặt trụ. Vậy bước 2 không cho ứng viên nào.

Các phương trình @eq:lag-several-rule có dạng
$$ 0 = 2\lambda_1 x + \lambda_2 , \qquad 0 = 2\lambda_1 y + \lambda_2 , \qquad 1 = \lambda_2 . $$
Vậy $\lambda_2 = 1$ và $2 \lambda_1 x = 2 \lambda_1 y = -1$. Khi đó $\lambda_1 \ne 0$ và $x = y$. Mặt trụ cho $2x^2 = 1$, nên $x = y = \pm 1/\sqrt2$, và mặt phẳng cho $z = 1 - 2x$. Hai ứng viên là
$$ \Big( -\tfrac{1}{\sqrt2}, -\tfrac{1}{\sqrt2}, 1 + \sqrt2 \Big) \quad \text{và} \quad \Big( \tfrac{1}{\sqrt2}, \tfrac{1}{\sqrt2}, 1 - \sqrt2 \Big) . $$
Điểm cao nhất có $z = 1 + \sqrt2 \approx 2.414$ và điểm thấp nhất có $z = 1 - \sqrt2 \approx -0.414$.
:::

::: figure fig:lag-two-constraints {fig=n2-two-constraints width=0.6}
Mặt trụ $x^2 + y^2 = 1$ và mặt phẳng $x + y + z = 1$ cắt nhau theo một elip. Điểm cao nhất và điểm thấp nhất của nó nằm phía trên đường chéo $x = y$, nơi gradient $(0, 0, 1)$ của độ cao là một tổ hợp của các pháp vectơ của mặt trụ và mặt phẳng.
:::

Cách thứ hai để giải ví dụ này là thế $z = 1 - x - y$ vào $f$. Bài toán trở thành tìm giá trị lớn nhất của $1 - x - y$ trên đường tròn $x^2 + y^2 = 1$, với một ràng buộc. Khử một ràng buộc theo cách này dùng được khi ràng buộc dễ giải, còn các nhân tử làm cùng công việc đó khi ràng buộc không dễ giải.

::: check chk:lag-several
1. Tìm các giá trị cực trị của $f(x, y, z) = x$ trên đường tròn là giao của mặt cầu $x^2 + y^2 + z^2 = 1$ và mặt phẳng $y + z = 1$.
2. Chứng minh rằng gradient của hai ràng buộc trong phần 1 độc lập tại mọi điểm của đường tròn.
:::
