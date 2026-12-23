---
title: Tính khả nghịch địa phương
source: content/N2-multivariable-calculus/08-inverse-implicit/01-inv-local.md
source_hash: "28d9c31c"
translator: agent
reviewed_by: ""
---

Ta bắt đầu với các ánh xạ tuyến tính, ở đó câu trả lời là trọn vẹn. Cho $T \colon \mathbb{R}^n \to \mathbb{R}^n$ tuyến tính, với ma trận $A$. Theo định lý ma trận khả nghịch của A1 (@thm:invertible-matrix), các khẳng định sau tương đương: $T$ là đơn ánh, $T$ là toàn ánh, $A$ khả nghịch, $\det A \ne 0$. Khi đó ánh xạ ngược là tuyến tính, với ma trận $A^{-1}$. Một ánh xạ afin $\mathbf{x} \mapsto \mathbf{c} + A\mathbf{x}$ khả nghịch với cùng điều kiện, và ánh xạ ngược của nó là $\mathbf{y} \mapsto A^{-1}(\mathbf{y} - \mathbf{c})$.

Với một ánh xạ tuyến tính, điều kiện mang tính toàn cục: nếu $A$ khả nghịch, thì $T$ là một song ánh của toàn bộ không gian $\mathbb{R}^n$ lên chính nó. Một ánh xạ chỉ khả vi thì gần với một ánh xạ tuyến tính gần một điểm, và ta chỉ có thể chờ đợi một ánh xạ ngược gần điểm đó. Mục này đặt tên cho một ánh xạ ngược địa phương như vậy và tìm một điều kiện mà nó cần.

## Vi phôi

Ánh xạ ngược của một ánh xạ khả vi không nhất thiết khả vi. Hàm $x \mapsto x^3$ là một song ánh từ $\mathbb{R}$ lên $\mathbb{R}$, và hàm ngược $y \mapsto y^{1/3}$ của nó không có đạo hàm tại $0$. Ta muốn những ánh xạ ngược tốt như chính ánh xạ đó.

::: definition def:local-diffeomorphism (Vi phôi địa phương)
Cho $V$ và $W$ là các tập mở của $\mathbb{R}^n$. Một ánh xạ $\mathbf{f} \colon V \to W$ là một vi phôi từ $V$ lên $W$ khi $\mathbf{f}$ là một song ánh, $\mathbf{f}$ thuộc lớp $C^1$, và ánh xạ ngược $\mathbf{f}^{-1} \colon W \to V$ thuộc lớp $C^1$.

Cho $U \subseteq \mathbb{R}^n$ mở, cho $\mathbf{f} \colon U \to \mathbb{R}^n$ thuộc lớp $C^1$, và cho $\mathbf{a} \in U$. Ánh xạ $\mathbf{f}$ là một **vi phôi địa phương** tại $\mathbf{a}$ khi có các tập mở $V \subseteq U$ và $W$ với $\mathbf{a} \in V$ và $\mathbf{f}(\mathbf{a}) \in W$, sao cho thu hẹp của $\mathbf{f}$ trên $V$ là một vi phôi từ $V$ lên $W$.
:::

::: lean def:local-diffeomorphism
:::

Ánh xạ ngược của thu hẹp của $\mathbf{f}$ trên $V$ là một ánh xạ ngược địa phương của $\mathbf{f}$ gần $\mathbf{a}$. Một ánh xạ afin khả nghịch của $\mathbb{R}^n$ là một vi phôi từ $\mathbb{R}^n$ lên chính nó, vì cả ánh xạ đó và ánh xạ ngược của nó đều có ma trận Jacobi hằng. Hàm $x^3$ là một song ánh thuộc lớp $C^1$, nhưng nó không là một vi phôi từ $\mathbb{R}$ lên $\mathbb{R}$, và nó không là một vi phôi địa phương tại $0$.

## Một điều kiện từ quy tắc dây chuyền

Nếu $\mathbf{f}$ có một ánh xạ ngược khả vi $\mathbf{g}$, thì $\mathbf{g} \circ \mathbf{f}$ là ánh xạ đồng nhất, và quy tắc dây chuyền biến điều này thành một phương trình cho các ma trận Jacobi. Đây là quy tắc $(f^{-1})'(f(a)) = 1/f'(a)$ của N1 (@thm:inverse-derivative), bây giờ với ma trận.

::: proposition prop:inverse-derivative-rn (Đạo hàm của ánh xạ ngược)
Cho $V$ và $W$ là các tập mở của $\mathbb{R}^n$, và cho $\mathbf{f} \colon V \to W$ là một song ánh với ánh xạ ngược $\mathbf{g} \colon W \to V$. Cho $\mathbf{a} \in V$ và $\mathbf{b} = \mathbf{f}(\mathbf{a})$. Nếu $\mathbf{f}$ khả vi tại $\mathbf{a}$ và $\mathbf{g}$ khả vi tại $\mathbf{b}$, thì ma trận $D\mathbf{f}(\mathbf{a})$ khả nghịch, và
$$ D\mathbf{g}(\mathbf{b}) = D\mathbf{f}(\mathbf{a})^{-1} . $$ {#eq:inv-inverse-derivative}
:::

::: proof
Với mọi $\mathbf{x}$ thuộc $V$ ta có $\mathbf{g}(\mathbf{f}(\mathbf{x})) = \mathbf{x}$. Ánh xạ $\mathbf{f}$ khả vi tại $\mathbf{a}$, và $\mathbf{g}$ khả vi tại $\mathbf{f}(\mathbf{a})$, nên quy tắc dây chuyền (@thm:chain-rule-rn) cho $D\mathbf{g}(\mathbf{b}) \, D\mathbf{f}(\mathbf{a}) = I$, ma trận Jacobi của ánh xạ đồng nhất. Tương tự, $\mathbf{f}(\mathbf{g}(\mathbf{y})) = \mathbf{y}$ trên $W$ cho $D\mathbf{f}(\mathbf{a}) \, D\mathbf{g}(\mathbf{b}) = I$. Vậy hai ma trận vuông này là nghịch đảo của nhau.
:::

::: lean prop:inverse-derivative-rn
:::

Vậy một ánh xạ chỉ có thể có một ánh xạ ngược địa phương khả vi gần $\mathbf{a}$ khi $\det D\mathbf{f}(\mathbf{a}) \ne 0$. Định thức này là định thức Jacobi của Chương 5. Với $x^3$ tại $0$, đạo hàm bằng $0$, và hàm ngược không thể khả vi tại $0$. Mệnh đề không nói rằng điều kiện này là đủ. Định lý hàm ngược của @sec:inv-inverse nói rằng nó đủ với các ánh xạ thuộc lớp $C^1$.

## Các ví dụ trong mặt phẳng

Các ví dụ sau cho thấy định thức cho biết điều gì, và không cho biết điều gì.

::: example ex:inv-square-map (Ánh xạ bình phương)
Cho $\mathbf{f}(x, y) = (x^2 - y^2, \ 2xy)$. Với $z = x + iy$, đây là ánh xạ $z \mapsto z^2$, vì $(x + iy)^2 = x^2 - y^2 + 2ixy$. Ma trận Jacobi và định thức của nó là
$$ D\mathbf{f}(x, y) = \begin{bmatrix} 2x & -2y \\ 2y & 2x \end{bmatrix}, \qquad \det D\mathbf{f}(x, y) = 4(x^2 + y^2) . $$
Định thức chỉ bằng không tại gốc tọa độ. Gần mỗi điểm khác, @fig:inv-local-inverse cho thấy một ánh xạ ngược địa phương. Một hình vuông nhỏ $V$ quanh $\mathbf{a} = (1, 0.5)$ biến một đối một lên một miền cong $W$ quanh $\mathbf{f}(\mathbf{a}) = (0.75, 1)$. Nhưng $\mathbf{f}(-x, -y) = \mathbf{f}(x, y)$, nên hình vuông $-V$ biến lên cùng miền $W$. Ánh xạ $\mathbf{f}$ không là đơn ánh trên mặt phẳng, và nó không có ánh xạ ngược toàn cục. Nó có hai ánh xạ ngược địa phương gần $(0.75, 1)$: hai căn bậc hai của một số phức.
:::

::: figure fig:inv-local-inverse {fig=n2-local-inverse width=0.95}
Ánh xạ bình phương $\mathbf{f}(x, y) = (x^2 - y^2, 2xy)$. (a) Một hình vuông nhỏ $V$ quanh $\mathbf{a} = (1, 0.5)$ và hình vuông đối xứng $-V$. (b) Ánh xạ biến mỗi hình vuông một đối một lên cùng miền cong $W$ quanh $\mathbf{f}(\mathbf{a}) = (0.75, 1)$. Vậy $\mathbf{f}$ có một ánh xạ ngược địa phương gần $\mathbf{a}$, nhưng không có ánh xạ ngược trên mặt phẳng.
:::

Ánh xạ tọa độ cực $\mathbf{P}(r, \theta) = (r\cos\theta, r\sin\theta)$ của Chương 5 (@def:polar-map) cũng như vậy. Định thức Jacobi của nó là $r > 0$, nhưng $\mathbf{P}(r, \theta + 2\pi) = \mathbf{P}(r, \theta)$, nên nó không là đơn ánh.

::: example ex:inv-fold (Phép gấp)
Cho $\mathbf{f}(x, y) = (x^2, y)$. Định thức Jacobi của nó là $2x$, bằng không trên đường thẳng $x = 0$. Gần một điểm với $x > 0$, ánh xạ có ánh xạ ngược địa phương $(u, v) \mapsto (\sqrt{u}, v)$, và gần một điểm với $x < 0$ nó có ánh xạ ngược địa phương $(u, v) \mapsto (-\sqrt{u}, v)$. Gần một điểm $(0, b)$ của đường thẳng đó, không có ánh xạ ngược địa phương: mỗi hình tròn quanh $(0, b)$ chứa hai điểm $(\pm t, b)$ với $t > 0$ nhỏ, và $\mathbf{f}$ biến cả hai thành $(t^2, b)$. @fig:inv-fold-map cho thấy $\mathbf{f}$ gấp mặt phẳng dọc theo đường thẳng $x = 0$ lên nửa mặt phẳng $u \ge 0$ như thế nào.
:::

::: figure fig:inv-fold-map {fig=n2-fold-map width=0.9}
Phép gấp $\mathbf{f}(x, y) = (x^2, y)$. (a) Mặt phẳng, với đường thẳng $x = 0$ (nét đứt), nơi $\det D\mathbf{f} = 2x$ bằng không. (b) Ảnh là nửa mặt phẳng $u \ge 0$. Các đường thẳng $x = \pm\tfrac12$ cùng biến thành đường thẳng $u = \tfrac14$, các đường thẳng $x = \pm 1$ cùng biến thành $u = 1$, và đường thẳng $x = 0$ biến thành biên $u = 0$.
:::

Định thức bằng không không phải lúc nào cũng có nghĩa là không có ánh xạ ngược địa phương. Ánh xạ $(x, y) \mapsto (x^3, y)$ là một song ánh của mặt phẳng, với ánh xạ ngược liên tục $(u, v) \mapsto (u^{1/3}, v)$, nhưng định thức Jacobi $3x^2$ của nó bằng không trên đường thẳng $x = 0$. Theo @prop:inverse-derivative-rn, ánh xạ ngược không khả vi tại các điểm của đường thẳng này.

::: pitfall pit:inv-local-global
Định thức Jacobi khác không tại mọi điểm không làm cho một ánh xạ trở thành đơn ánh. Ánh xạ bình phương trên mặt phẳng bỏ đi gốc tọa độ, ánh xạ tọa độ cực và ánh xạ $(x, y) \mapsto (e^x \cos y, e^x \sin y)$ của @exr:inv-exp-map đều là vi phôi địa phương tại mỗi điểm của miền xác định, và không ánh xạ nào trong số đó là đơn ánh. Định thức cho thông tin địa phương. Để chứng minh một ánh xạ là đơn ánh trên một tập lớn, bạn cần một lập luận khác, chẳng hạn tính ánh xạ ngược, hoặc lập luận về tính lồi của @exr:inv-global-lipschitz. Với một biến, tình hình khác hẳn, như @exr:inv-one-variable cho thấy.
:::

::: check chk:inv-local
1. Tìm các điểm mà tại đó ánh xạ $\mathbf{f}(x, y) = (x + y, \ xy)$ có định thức Jacobi bằng không. Chứng tỏ rằng $\mathbf{f}(x, y) = \mathbf{f}(y, x)$, và giải thích vì sao $\mathbf{f}$ không có ánh xạ ngược địa phương gần một điểm của đường thẳng $y = x$.
2. Ánh xạ $\mathbf{f}$ là một song ánh từ $V$ lên $W$, nó khả vi tại $\mathbf{a}$ với $D\mathbf{f}(\mathbf{a}) = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$, và ánh xạ ngược $\mathbf{g}$ của nó khả vi tại $\mathbf{f}(\mathbf{a})$. Tìm $D\mathbf{g}(\mathbf{f}(\mathbf{a}))$.
:::
