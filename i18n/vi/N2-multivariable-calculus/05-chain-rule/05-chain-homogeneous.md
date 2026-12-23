---
title: Hàm thuần nhất và đồng nhất thức Euler
source: content/N2-multivariable-calculus/05-chain-rule/05-chain-homogeneous.md
source_hash: "45be78d5"
translator: agent
reviewed_by: ""
---

Lấy $f(x, y) = x^3 - 3xy^2$ và nhân đôi cả hai biến. Mỗi số hạng có bậc 3, nên $f(2x, 2y) = 8 f(x, y)$, và với mỗi $t > 0$ ta được $f(tx, ty) = t^3 f(x, y)$. Bây giờ tính $x \, \partial f / \partial x + y \, \partial f / \partial y$:
$$ x(3x^2 - 3y^2) + y(-6xy) = 3x^3 - 9xy^2 = 3 f(x, y) . $$
Thừa số 3 lại là bậc. Mục này chứng tỏ rằng hai sự kiện đó là một, nhìn qua quy tắc dây chuyền.

Một tập $C \subseteq \mathbb{R}^n$ là một nón nếu $t\mathbf{x} \in C$ với mọi $\mathbf{x} \in C$ và mọi $t > 0$. Các ví dụ về nón mở là $\mathbb{R}^n$, $\mathbb{R}^n \setminus \{\mathbf{0}\}$, và góc phần tư mở $\{x > 0, \ y > 0\}$.

::: definition def:homogeneous-function (Hàm thuần nhất)
Cho $C \subseteq \mathbb{R}^n$ là một nón và $k$ là một số thực. Một hàm $f \colon C \to \mathbb{R}$ là **thuần nhất** bậc $k$ nếu
$$ f(t\mathbf{x}) = t^k f(\mathbf{x}) \quad \text{với mọi } \mathbf{x} \in C \text{ và } t > 0 . $$
:::

::: lean def:homogeneous-function
:::

Trên mỗi tia $\{t\mathbf{x} : t > 0\}$, một hàm thuần nhất bậc $k$ là một bội của $t^k$. Vậy các giá trị của nó trên mặt cầu đơn vị xác định nó ở mọi nơi: $f(\mathbf{x}) = \lVert \mathbf{x} \rVert^k f(\mathbf{x} / \lVert \mathbf{x} \rVert)$ với $\mathbf{x} \ne \mathbf{0}$.

::: example ex:chain-homogeneous-examples (Các hàm thuần nhất)
1. Một đa thức có mọi số hạng cùng bậc $k$, như $x^2 y + y^3$ hoặc $x^3 - 3xy^2$, là thuần nhất bậc $k$ trên $\mathbb{R}^n$. Một đa thức như vậy là một dạng bậc $k$; các dạng toàn phương của A1 là trường hợp $k = 2$ (@def:quadratic-form).
2. Chuẩn $\lVert \mathbf{x} \rVert$ là thuần nhất bậc 1, và $1 / \lVert \mathbf{x} \rVert$, thế năng của một chất điểm, là thuần nhất bậc $-1$ trên $\mathbb{R}^3 \setminus \{\mathbf{0}\}$.
3. Hàm $x/y$ trên nửa mặt phẳng $y > 0$ là thuần nhất bậc 0. Nó không đổi trên mỗi tia xuất phát từ gốc tọa độ.
4. Trong kinh tế học, sản lượng của một doanh nghiệp với vốn $K > 0$ và lao động $L > 0$ thường được mô hình hóa bởi $F(K, L) = K^{\alpha} L^{1 - \alpha}$ với $0 < \alpha < 1$, một hàm Cobb-Douglas. Nó thuần nhất bậc 1: gấp đôi vốn và gấp đôi lao động cho gấp đôi sản lượng.
:::

::: proposition prop:euler-homogeneous (Đồng nhất thức Euler)
Cho $C \subseteq \mathbb{R}^n$ là một nón mở và $f \colon C \to \mathbb{R}$ khả vi. Khi đó $f$ thuần nhất bậc $k$ khi và chỉ khi
$$ \mathbf{x} \cdot \nabla f(\mathbf{x}) = \sum_{i=1}^{n} x_i \frac{\partial f}{\partial x_i}(\mathbf{x}) = k f(\mathbf{x}) \quad \text{với mọi } \mathbf{x} \in C . $$ {#eq:chain-euler}
:::

::: proof
Cố định $\mathbf{x} \in C$. Đường cong $t \mapsto t\mathbf{x}$ với $t > 0$ có vận tốc $\mathbf{x}$, nên theo @eq:chain-along-curve
$$ \frac{d}{dt} f(t\mathbf{x}) = \nabla f(t\mathbf{x}) \cdot \mathbf{x} . $$
Trước hết giả sử $f$ thuần nhất bậc $k$. Khi đó $f(t\mathbf{x}) = t^k f(\mathbf{x})$, có đạo hàm theo $t$ là $k t^{k-1} f(\mathbf{x})$. Tại $t = 1$ hai đạo hàm cho @eq:chain-euler.

Ngược lại, giả sử có @eq:chain-euler. Đặt $\psi(t) = t^{-k} f(t\mathbf{x})$ với $t > 0$. Theo quy tắc tích và @eq:chain-euler tại điểm $t\mathbf{x}$,
$$ \psi'(t) = -k t^{-k-1} f(t\mathbf{x}) + t^{-k} \, \nabla f(t\mathbf{x}) \cdot \mathbf{x} = t^{-k-1} \big( (t\mathbf{x}) \cdot \nabla f(t\mathbf{x}) - k f(t\mathbf{x}) \big) = 0 . $$
Theo @prop:zero-derivative-constant, $\psi$ không đổi trên $(0, \infty)$, nên $\psi(t) = \psi(1) = f(\mathbf{x})$, tức là $f(t\mathbf{x}) = t^k f(\mathbf{x})$.
:::

::: lean prop:euler-homogeneous
:::

::: example ex:chain-cobb-douglas (Đồng nhất thức Euler trong kinh tế học)
Với $F(K, L) = K^{\alpha} L^{1 - \alpha}$ bậc 1, @eq:chain-euler trở thành
$$ K \frac{\partial F}{\partial K} + L \frac{\partial F}{\partial L} = F(K, L) . $$
Các đạo hàm riêng là các sản phẩm cận biên: phần sản lượng tăng thêm khi có thêm một đơn vị vốn hoặc một đơn vị lao động. Nếu mỗi đơn vị vốn được trả bằng sản phẩm cận biên của nó, và mỗi đơn vị lao động cũng vậy, thì tổng các khoản chi trả bằng toàn bộ sản lượng. Với $\alpha = 0.3$, vốn nhận $K \cdot 0.3 F / K = 0.3 F$ và lao động nhận $0.7 F$.
:::

Các đạo hàm riêng của một hàm thuần nhất cũng thuần nhất, với bậc nhỏ hơn một đơn vị. Lấy đạo hàm $f(t\mathbf{x}) = t^k f(\mathbf{x})$ theo $x_i$ với $t$ cố định. Quy tắc dây chuyền cho một thừa số $t$ ở vế trái, nên $t \, \frac{\partial f}{\partial x_i}(t\mathbf{x}) = t^k \frac{\partial f}{\partial x_i}(\mathbf{x})$, và
$$ \frac{\partial f}{\partial x_i}(t\mathbf{x}) = t^{k-1} \frac{\partial f}{\partial x_i}(\mathbf{x}) . $$
Với $f = \lVert \mathbf{x} \rVert$ bậc 1, gradient $\mathbf{x} / \lVert \mathbf{x} \rVert$ có bậc 0: nó là cùng một vectơ đơn vị dọc theo mỗi tia.

::: check chk:chain-homogeneous
1. Hàm $f(x, y) = \sqrt{x^4 + y^4}$ thuần nhất bậc mấy? Kiểm tra @eq:chain-euler cho nó tại $(1, 1)$.
2. Một hàm bậc 0 trên $\mathbb{R}^2 \setminus \{\mathbf{0}\}$ không đổi trên mỗi tia. Vì sao @eq:chain-euler nói rằng gradient của nó trực giao với $\mathbf{x}$?
:::
