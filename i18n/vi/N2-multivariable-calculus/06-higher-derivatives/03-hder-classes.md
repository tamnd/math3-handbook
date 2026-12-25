---
title: Các lớp $C^k$ và $C^\infty$
source: content/N2-multivariable-calculus/06-higher-derivatives/03-hder-classes.md
source_hash: "b5d5d104"
translator: agent
reviewed_by: ""
---

Trong N1, một hàm một biến thuộc lớp $C^k$ khi nó có $k$ đạo hàm và đạo hàm cuối cùng liên tục (@def:class-ck). Với nhiều biến ta đếm các đạo hàm riêng. Một đạo hàm riêng cấp $k$ của $f$ là một hàm $\partial_{i_k} \cdots \partial_{i_2} \partial_{i_1} f$, trong đó ta lấy đạo hàm theo $x_{i_1}$ trước, rồi theo $x_{i_2}$, và cứ thế, với các chỉ số $i_1, \dots, i_k$ từ $1$ đến $n$. Một hàm $n$ biến có $n^k$ đạo hàm cấp $k$ như vậy, nếu chúng tồn tại.

::: definition def:class-ck-rn (Các lớp $C^k$ trên một tập mở)
Cho $U \subseteq \mathbb{R}^n$ mở và $k \ge 0$ là một số nguyên. Một hàm $f \colon U \to \mathbb{R}$ thuộc lớp $C^k$ trên $U$ khi mọi đạo hàm riêng cấp không quá $k$ của nó tồn tại và liên tục trên $U$. Nó thuộc lớp $C^\infty$, hay trơn, khi nó thuộc lớp $C^k$ với mọi $k$. Một ánh xạ $\mathbf{f} \colon U \to \mathbb{R}^m$ thuộc lớp $C^k$ khi mỗi thành phần của nó thuộc lớp đó. Ta viết $C^k(U)$ cho tập các hàm này.
:::

::: lean def:class-ck-rn
:::

Với $k = 0$ lớp này gồm các hàm liên tục, và với $k = 1$ nó là lớp của @def:class-c1-rn. Mỗi hàm thuộc lớp $C^1$ đều khả vi (@thm:c1-implies-differentiable), và một hàm khả vi thì liên tục. Áp dụng điều này cho các đạo hàm riêng cấp $k - 1$ cho thấy các lớp tạo thành một bậc thang, như với một biến:
$$ C^\infty(U) \subseteq \dots \subseteq C^2(U) \subseteq C^1(U) \subseteq C^0(U) . $$

::: example ex:hder-classes-examples (Các ví dụ về các lớp)
1. Một đa thức theo $x_1, \dots, x_n$ là trơn trên $\mathbb{R}^n$: mỗi đạo hàm riêng của một đa thức là một đa thức.
2. Hàm $e^x \cos y$ là trơn trên $\mathbb{R}^2$, vì mỗi đạo hàm riêng của nó là $\pm e^x \cos y$ hoặc $\pm e^x \sin y$.
3. Hàm của @ex:hder-peano-counterexample thuộc lớp $C^1$ nhưng không thuộc lớp $C^2$ trên $\mathbb{R}^2$, vì $f_{xy}$ không liên tục tại gốc tọa độ.
4. Chuẩn $\lVert \mathbf{x} \rVert$ là trơn trên $\mathbb{R}^n \setminus \{\mathbf{0}\}$, nơi nó là căn bậc hai của một đa thức dương. Nó không khả vi tại $\mathbf{0}$.
:::

Các quy tắc của N1 cho tổng, tích và hàm hợp vẫn đúng.

::: proposition prop:hder-ck-rules (Tổng, tích và hàm hợp)
Cho $k \ge 0$ hoặc $k = \infty$, và cho $U \subseteq \mathbb{R}^n$ mở.

1. Nếu $f, g \colon U \to \mathbb{R}$ thuộc lớp $C^k$, thì $f + g$ và $fg$ cũng vậy, và $f/g$ cũng vậy tại nơi $g \ne 0$.
2. Nếu $\mathbf{f} \colon U \to \mathbb{R}^m$ thuộc lớp $C^k$, $V \subseteq \mathbb{R}^m$ mở với $\mathbf{f}(U) \subseteq V$, và $\mathbf{g} \colon V \to \mathbb{R}^p$ thuộc lớp $C^k$, thì $\mathbf{g} \circ \mathbf{f}$ thuộc lớp $C^k$.
:::

::: proof
Ta dùng quy nạp theo $k$; trường hợp $k = \infty$ suy ra từ các trường hợp hữu hạn. Với $k = 0$ các khẳng định là các quy tắc cho hàm liên tục (@prop:top-continuity-rules). Cho $k \ge 1$ và giả sử các khẳng định đúng với $k - 1$.

1. Các đạo hàm riêng là $\partial_i(f + g) = \partial_i f + \partial_i g$ và $\partial_i(fg) = (\partial_i f) g + f (\partial_i g)$, theo các quy tắc của N1 đối với biến $x_i$. Các hàm ở vế phải là tổng và tích của các hàm thuộc lớp $C^{k-1}$, nên chúng thuộc lớp $C^{k-1}$ theo giả thiết quy nạp. Vậy mỗi $\partial_i$ của $f + g$ và $fg$ thuộc lớp $C^{k-1}$, nghĩa là $f + g$ và $fg$ thuộc lớp $C^k$. Với thương, $1/g$ là hợp của $g$ với hàm trơn $t \mapsto 1/t$ trên $t \ne 0$, và phần 2 áp dụng được.
2. Theo quy tắc dây chuyền ở dạng cổ điển (@eq:chain-classical), mỗi thành phần $g_l \circ \mathbf{f}$ có các đạo hàm riêng
$$ \partial_i (g_l \circ \mathbf{f}) = \sum_{q=1}^{m} \big( (\partial_q g_l) \circ \mathbf{f} \big) \, \partial_i f_q . $$
Ở đây $\partial_q g_l$ thuộc lớp $C^{k-1}$ trên $V$ và $\mathbf{f}$ thuộc lớp $C^{k-1}$, nên $(\partial_q g_l) \circ \mathbf{f}$ thuộc lớp $C^{k-1}$ theo giả thiết quy nạp. Các hàm $\partial_i f_q$ thuộc lớp $C^{k-1}$. Theo phần 1 với $k - 1$, tổng các tích thuộc lớp $C^{k-1}$. Vậy $g_l \circ \mathbf{f}$ thuộc lớp $C^k$.
:::

::: lean prop:hder-ck-rules
:::

Với các hàm thuộc lớp $C^k$, thứ tự lấy đạo hàm không quan trọng, với mọi thứ tự đến cấp $k$.

::: proposition prop:hder-order-free (Thứ tự của các đạo hàm riêng) {lean="none: Mathlib có tính đối xứng của đạo hàm cấp hai, nhưng không có kết quả cho các đạo hàm riêng cấp cao hơn"}
Cho $f$ thuộc lớp $C^k$ trên một tập mở $U \subseteq \mathbb{R}^n$, với $k \ge 2$. Khi đó một đạo hàm riêng $\partial_{i_m} \cdots \partial_{i_1} f$ cấp $m \le k$ chỉ phụ thuộc vào số lần mỗi chỉ số $1, \dots, n$ xuất hiện trong $i_1, \dots, i_m$, chứ không phụ thuộc vào thứ tự của chúng.
:::

::: proof
Mỗi thứ tự của các chỉ số nhận được từ mỗi thứ tự khác bằng một số hữu hạn lần đổi chỗ hai chỉ số kề nhau. Vậy chỉ cần chứng tỏ một lần đổi chỗ không làm thay đổi đạo hàm. Việc đổi chỗ các chỉ số ở vị trí $p$ và $p + 1$ biến $\partial_{i_{p+1}} \partial_{i_p} g$ thành $\partial_{i_p} \partial_{i_{p+1}} g$, trong đó $g = \partial_{i_{p-1}} \cdots \partial_{i_1} f$ thuộc lớp $C^{k - p + 1}$ với $k - p + 1 \ge 2$. Hai đạo hàm này bằng nhau theo @thm:schwarz, vì các đạo hàm riêng cấp hai của $g$ liên tục. Các đạo hàm còn lại $\partial_{i_m} \cdots \partial_{i_{p+2}}$ khi đó tác động lên các hàm bằng nhau.
:::

Vậy một hàm hai biến thuộc lớp $C^k$ có nhiều nhất $m + 1$ đạo hàm riêng cấp $m \le k$ khác nhau: một cho mỗi số $j$ lần lấy đạo hàm theo $x$, với $m - j$ lần lấy đạo hàm theo $y$. @sec:hder-multi-index đếm chúng với $n$ biến.

::: check chk:hder-classes
1. Hàm $f(x, y) = |x| y$ có thuộc lớp $C^1$ trên $\mathbb{R}^2$ không? Nó có thuộc lớp $C^1$ trên nửa mặt phẳng $x > 0$ không?
2. Cho $f$ thuộc lớp $C^3$ trên $\mathbb{R}^2$. Liệt kê các đạo hàm riêng cấp 3 khác nhau của $f$.
:::
