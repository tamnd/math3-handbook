---
title: Tập liên thông đường
source: content/N2-multivariable-calculus/02-open-sets-continuity/06-top-connected.md
source_hash: "52d954cf"
translator: agent
reviewed_by: ""
---

Định lý giá trị trung gian của N1 (@thm:intermediate-value) nói rằng một hàm liên tục trên một khoảng nhận mọi giá trị nằm giữa hai giá trị của nó. Trong $\mathbb{R}^n$ khoảng trở thành một tập trong đó mỗi hai điểm có thể được nối bởi một đường cong.

::: definition def:path-connected (Đường đi và tập liên thông đường)
Một **đường đi** trong một tập $A \subseteq \mathbb{R}^n$ là một ánh xạ liên tục $\boldsymbol{\gamma} \colon [0, 1] \to A$. Nó nối điểm đầu $\boldsymbol{\gamma}(0)$ với điểm cuối $\boldsymbol{\gamma}(1)$ của nó. Tập $A$ là **liên thông đường** nếu mỗi hai điểm của $A$ được nối bởi một đường đi trong $A$.
:::

::: lean def:path-connected
:::

Đoạn thẳng từ $\mathbf{a}$ tới $\mathbf{b}$ là đường đi $\boldsymbol{\gamma}(t) = (1 - t)\mathbf{a} + t\mathbf{b}$, liên tục theo @prop:top-continuity-rules. Một tập $A$ là một **tập lồi** nếu nó chứa đoạn thẳng nối mỗi hai điểm của nó. Các tập lồi là liên thông đường. Mỗi hình cầu là lồi: nếu $\mathbf{a}, \mathbf{b} \in B(\mathbf{c}, r)$ và $0 \le t \le 1$, thì
$$ \lVert (1 - t)\mathbf{a} + t\mathbf{b} - \mathbf{c} \rVert \le (1 - t)\lVert \mathbf{a} - \mathbf{c} \rVert + t \lVert \mathbf{b} - \mathbf{c} \rVert < r . $$
Các hình hộp, các nửa không gian và $\mathbb{R}^n$ cũng lồi. Hình vành khăn $\{1 < \lVert \mathbf{x} \rVert < 2\}$ trong $\mathbb{R}^2$ không lồi, nhưng nó liên thông đường: đi dọc một tia tới đường tròn bán kính $3/2$, rồi dọc đường tròn, rồi dọc một tia, như trong @fig:top-path-connected (a). Với $n \ge 2$ tập $\mathbb{R}^n \setminus \{\mathbf{0}\}$ liên thông đường theo cùng cách. Với $n = 1$ nó là $(-\infty, 0) \cup (0, \infty)$, và nó không liên thông đường, theo mệnh đề tiếp theo.

::: figure fig:top-path-connected {fig=n2-path-connected width=0.85}
(a) Một tập liên thông đường trong mặt phẳng, một hình vành khăn, với một đường đi nối hai điểm của nó vòng quanh lỗ. (b) Tập $\{(x, y) : |x| \ge 1\}$ gồm hai nửa mặt phẳng đóng không liên thông đường. Một đường đi từ một điểm có $x \le -1$ tới một điểm có $x \ge 1$ phải cắt qua dải $|x| < 1$.
:::

::: proposition prop:path-connected-ivt (Giá trị trung gian trên tập liên thông đường)
Cho $A \subseteq \mathbb{R}^n$ liên thông đường và cho $f \colon A \to \mathbb{R}$ liên tục. Nếu $\mathbf{a}, \mathbf{b} \in A$ và $c$ là một số nằm giữa $f(\mathbf{a})$ và $f(\mathbf{b})$, thì $f(\mathbf{x}) = c$ với một $\mathbf{x} \in A$ nào đó.
:::

::: proof
Cho $\boldsymbol{\gamma}$ là một đường đi trong $A$ từ $\mathbf{a}$ tới $\mathbf{b}$. Hàm $g = f \circ \boldsymbol{\gamma} \colon [0, 1] \to \mathbb{R}$ liên tục theo @prop:top-continuity-rules, với $g(0) = f(\mathbf{a})$ và $g(1) = f(\mathbf{b})$. Theo @thm:intermediate-value có một $t \in [0, 1]$ với $g(t) = c$. Lấy $\mathbf{x} = \boldsymbol{\gamma}(t)$.
:::

::: lean prop:path-connected-ivt
:::

Mệnh đề này chứng minh rằng một tập không liên thông đường. Trên tập $A = \{(x, y) : |x| \ge 1\}$ của @fig:top-path-connected (b), hàm $f(x, y) = x$ nhận các giá trị $-1$ và $1$ nhưng không nhận giá trị 0. Vậy $A$ không liên thông đường. Theo cùng cách, tập $\{(x, y) : xy \ne 0\}$, mặt phẳng bỏ đi hai trục, không liên thông đường: $f(x, y) = xy$ nhận các giá trị $\pm 1$ nhưng không nhận 0.

::: example ex:top-sphere-antipodal (Nhiệt độ trên một đường tròn)
Cho $f$ là một hàm liên tục trên đường tròn đơn vị $S^1 \subseteq \mathbb{R}^2$, chẳng hạn nhiệt độ dọc xích đạo. Khi đó có một điểm $\mathbf{x}$ với $f(\mathbf{x}) = f(-\mathbf{x})$. Đặt $g(\mathbf{x}) = f(\mathbf{x}) - f(-\mathbf{x})$. Khi đó $g(-\mathbf{x}) = -g(\mathbf{x})$, nên với mỗi điểm $\mathbf{x}_0$ các giá trị $g(\mathbf{x}_0)$ và $g(-\mathbf{x}_0)$ trái dấu hoặc bằng 0. Đường tròn liên thông đường, nên $g$ có một không điểm theo @prop:path-connected-ivt.
:::

::: remark rem:top-connected (Tập liên thông)
Một tập $A$ là [liên thông]{.idx} nếu nó không phải là hợp của hai tập khác rỗng rời nhau, mỗi tập mở tương đối trong $A$. Mỗi tập liên thông đường là liên thông, và với các tập mở của $\mathbb{R}^n$ hai khái niệm trùng nhau (@exr:top-open-connected). Phần lớn sách về tôpô bắt đầu với tính liên thông, vì nó chỉ dùng các tập mở. Trong sách này các đường đi là đủ.
:::

::: check chk:top-connected
1. Tập $\{(x, y) : y > x^2\}$ có lồi không? Nó có liên thông đường không?
2. Tập $\{(x, y) : x^2 - y^2 \ne 0\}$ có liên thông đường không? Hãy dùng hàm $x^2 - y^2$.
:::
