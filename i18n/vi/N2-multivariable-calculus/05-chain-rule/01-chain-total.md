---
title: Quy tắc dây chuyền cho đạo hàm toàn phần
source: content/N2-multivariable-calculus/05-chain-rule/01-chain-total.md
source_hash: "860f2e1a"
translator: agent
reviewed_by: ""
---

Chương 4 định nghĩa đạo hàm của một ánh xạ nhiều biến là một ánh xạ tuyến tính. Cho $U \subseteq \mathbb{R}^n$ mở, $\mathbf{f} \colon U \to \mathbb{R}^m$, và $\mathbf{a} \in U$. Ánh xạ $\mathbf{f}$ khả vi tại $\mathbf{a}$ nếu có một ánh xạ tuyến tính $T \colon \mathbb{R}^n \to \mathbb{R}^m$ với
$$ \mathbf{f}(\mathbf{a} + \mathbf{h}) = \mathbf{f}(\mathbf{a}) + T\mathbf{h} + \mathbf{r}(\mathbf{h}), \qquad \frac{\lVert \mathbf{r}(\mathbf{h}) \rVert}{\lVert \mathbf{h} \rVert} \to 0 \quad (\mathbf{h} \to \mathbf{0}) $$ {#eq:chain-total-derivative}
(@def:total-derivative). Ánh xạ $T$ là duy nhất (@thm:total-derivative-unique). Ta viết nó là $D\mathbf{f}(\mathbf{a})$ và gọi $\mathbf{r}$ là phần dư. Ma trận của $D\mathbf{f}(\mathbf{a})$ trong các cơ sở chuẩn là ma trận Jacobi $J_{\mathbf{f}}(\mathbf{a})$, có phần tử ở hàng $i$ và cột $j$ là đạo hàm riêng $\partial f_i / \partial x_j (\mathbf{a})$ (@def:jacobian-matrix, @thm:jacobian-represents-derivative). Với một hàm $f \colon U \to \mathbb{R}$, ma trận Jacobi là một hàng, và chuyển vị của nó là gradient $\nabla f(\mathbf{a})$ (@def:gradient).

Với một biến, quy tắc dây chuyền nói rằng $(g \circ f)'(a) = g'(f(a)) \, f'(a)$ (@thm:chain-rule). Một thay đổi nhỏ $h$ của đầu vào của $f$ cho một thay đổi khoảng $f'(a) h$ ở đầu ra của nó, và $g$ nhân thay đổi này với khoảng $g'(f(a))$. Với nhiều biến, các số trở thành ánh xạ tuyến tính, và tích các số trở thành phép hợp các ánh xạ tuyến tính. Ta tính một ví dụ trước khi phát biểu định lý.

::: example ex:chain-first-example (Một hàm hợp, tính trực tiếp và bằng quy tắc)
Cho $\mathbf{f}(x, y) = (x + y^2, \ xy)$ và $g(u, v) = uv$, và đặt $h = g \circ \mathbf{f}$, sao cho $h(x, y) = (x + y^2) xy = x^2 y + x y^3$. Tại $\mathbf{a} = (1, 2)$ các đạo hàm riêng của $h$ là
$$ \frac{\partial h}{\partial x} = 2xy + y^3 = 12, \qquad \frac{\partial h}{\partial y} = x^2 + 3xy^2 = 13 . $$
Bây giờ ta xét lần lượt từng ánh xạ. Điểm $\mathbf{a}$ đi tới $\mathbf{b} = \mathbf{f}(1, 2) = (5, 2)$. Các ma trận Jacobi là
$$ J_{\mathbf{f}}(1, 2) = \begin{bmatrix} 1 & 2y \\ y & x \end{bmatrix} = \begin{bmatrix} 1 & 4 \\ 2 & 1 \end{bmatrix}, \qquad J_g(5, 2) = \begin{bmatrix} v & u \end{bmatrix} = \begin{bmatrix} 2 & 5 \end{bmatrix} . $$
Tích của chúng là $\begin{bmatrix} 2 & 5 \end{bmatrix} \begin{bmatrix} 1 & 4 \\ 2 & 1 \end{bmatrix} = \begin{bmatrix} 12 & 13 \end{bmatrix}$, là hàng các đạo hàm riêng của $h$. Kiểm tra bằng số, $h(1, 2) = 10$ và $h(1.01, 2) = 10.1202$. Thay đổi $0.1202$ gần với $12 \times 0.01$.
:::

Sơ đồ trong @fig:chain-diagram cho thấy quy luật. Mỗi ánh xạ mang đạo hàm của nó trên mũi tên của nó, và đạo hàm của hàm hợp là hợp của hai đạo hàm, theo cùng thứ tự như các ánh xạ.

::: figure fig:chain-diagram {fig=n2-chain-diagram width=0.8}
Quy tắc dây chuyền dưới dạng sơ đồ. Ánh xạ $\mathbf{f}$ đưa $\mathbf{a} \in \mathbb{R}^n$ tới $\mathbf{b} = \mathbf{f}(\mathbf{a}) \in \mathbb{R}^m$, và $\mathbf{g}$ đưa $\mathbf{b}$ tới $\mathbf{g}(\mathbf{b}) \in \mathbb{R}^p$. Mỗi mũi tên mang đạo hàm tại điểm đầu của nó. Mũi tên phía dưới là ánh xạ hợp, và đạo hàm của nó là $D\mathbf{g}(\mathbf{b}) \circ D\mathbf{f}(\mathbf{a})$, với ma trận $J_{\mathbf{g}}(\mathbf{b}) J_{\mathbf{f}}(\mathbf{a})$ cỡ $p \times n$.
:::

::: theorem thm:chain-rule-rn (Quy tắc dây chuyền trong $\mathbb{R}^n$)
Cho $U \subseteq \mathbb{R}^n$ và $V \subseteq \mathbb{R}^m$ mở, và cho $\mathbf{f} \colon U \to \mathbb{R}^m$ và $\mathbf{g} \colon V \to \mathbb{R}^p$ với $\mathbf{f}(U) \subseteq V$. Nếu $\mathbf{f}$ khả vi tại $\mathbf{a}$ và $\mathbf{g}$ khả vi tại $\mathbf{b} = \mathbf{f}(\mathbf{a})$ thì $\mathbf{g} \circ \mathbf{f}$ khả vi tại $\mathbf{a}$, và
$$ D(\mathbf{g} \circ \mathbf{f})(\mathbf{a}) = D\mathbf{g}(\mathbf{b}) \circ D\mathbf{f}(\mathbf{a}) . $$
:::

::: proof
Đặt $A = D\mathbf{f}(\mathbf{a})$ và $B = D\mathbf{g}(\mathbf{b})$, và viết hai phần dư như trong @eq:chain-total-derivative:
$$ \mathbf{f}(\mathbf{a} + \mathbf{h}) = \mathbf{b} + A\mathbf{h} + \mathbf{r}(\mathbf{h}), \qquad \mathbf{g}(\mathbf{b} + \mathbf{k}) = \mathbf{g}(\mathbf{b}) + B\mathbf{k} + \mathbf{s}(\mathbf{k}) , $$
với $\lVert \mathbf{r}(\mathbf{h}) \rVert / \lVert \mathbf{h} \rVert \to 0$ và $\lVert \mathbf{s}(\mathbf{k}) \rVert / \lVert \mathbf{k} \rVert \to 0$. Công thức thứ hai cho $\mathbf{s}(\mathbf{0}) = \mathbf{0}$. Với $\mathbf{h}$ nhỏ, đặt $\mathbf{k}(\mathbf{h}) = \mathbf{f}(\mathbf{a} + \mathbf{h}) - \mathbf{b} = A\mathbf{h} + \mathbf{r}(\mathbf{h})$. Khi đó
$$ \mathbf{g}(\mathbf{f}(\mathbf{a} + \mathbf{h})) = \mathbf{g}(\mathbf{b} + \mathbf{k}(\mathbf{h})) = \mathbf{g}(\mathbf{b}) + BA\mathbf{h} + B\mathbf{r}(\mathbf{h}) + \mathbf{s}(\mathbf{k}(\mathbf{h})) . $$
Ánh xạ $BA$ tuyến tính. Vậy chỉ còn phải chứng minh rằng hai số hạng cuối, chia cho $\lVert \mathbf{h} \rVert$, dần tới 0.

Với số hạng thứ nhất, @eq:rn-operator-inequality cho $\lVert B\mathbf{r}(\mathbf{h}) \rVert \le \lVert B \rVert \, \lVert \mathbf{r}(\mathbf{h}) \rVert$, và $\lVert \mathbf{r}(\mathbf{h}) \rVert / \lVert \mathbf{h} \rVert \to 0$.

Với số hạng thứ hai, chọn $\delta_0 > 0$ sao cho $\lVert \mathbf{r}(\mathbf{h}) \rVert \le \lVert \mathbf{h} \rVert$ khi $\lVert \mathbf{h} \rVert < \delta_0$. Với các $\mathbf{h}$ này,
$$ \lVert \mathbf{k}(\mathbf{h}) \rVert \le \lVert A \rVert \, \lVert \mathbf{h} \rVert + \lVert \mathbf{h} \rVert = (\lVert A \rVert + 1) \lVert \mathbf{h} \rVert . $$ {#eq:chain-k-bound}
Cho $\varepsilon > 0$. Có $\eta > 0$ sao cho $\lVert \mathbf{s}(\mathbf{k}) \rVert \le \varepsilon \lVert \mathbf{k} \rVert$ khi $\lVert \mathbf{k} \rVert < \eta$; với $\mathbf{k} = \mathbf{0}$ điều này đúng vì $\mathbf{s}(\mathbf{0}) = \mathbf{0}$. Đặt $\delta = \min(\delta_0, \eta / (\lVert A \rVert + 1))$. Với $0 < \lVert \mathbf{h} \rVert < \delta$, @eq:chain-k-bound cho $\lVert \mathbf{k}(\mathbf{h}) \rVert < \eta$, và do đó
$$ \frac{\lVert \mathbf{s}(\mathbf{k}(\mathbf{h})) \rVert}{\lVert \mathbf{h} \rVert} \le \frac{\varepsilon \lVert \mathbf{k}(\mathbf{h}) \rVert}{\lVert \mathbf{h} \rVert} \le \varepsilon (\lVert A \rVert + 1) . $$
Vì $\varepsilon$ tùy ý, thương này dần tới 0. Vậy $\mathbf{g} \circ \mathbf{f}$ khả vi tại $\mathbf{a}$ với đạo hàm $BA$.
:::

::: lean thm:chain-rule-rn
:::

Vectơ $\mathbf{k}(\mathbf{h})$ có thể bằng $\mathbf{0}$ với một số $\mathbf{h} \ne \mathbf{0}$, chẳng hạn khi $\mathbf{f}$ không đổi dọc theo một đường thẳng. Một chứng minh chia cho $\lVert \mathbf{k}(\mathbf{h}) \rVert$ sẽ thất bại tại những $\mathbf{h}$ như vậy. Chứng minh ở trên không bao giờ chia cho $\lVert \mathbf{k} \rVert$: nó nhân với đại lượng này, trong cận $\lVert \mathbf{s}(\mathbf{k}) \rVert \le \varepsilon \lVert \mathbf{k} \rVert$, cận này cũng đúng tại $\mathbf{k} = \mathbf{0}$. Chứng minh trong N1 gặp cùng khó khăn đó với một biến.

Định lý đòi hỏi đạo hàm toàn phần của $\mathbf{g}$, không chỉ các đạo hàm riêng của nó. Ví dụ tiếp theo cho thấy công thức sai nếu không có điều kiện này.

::: example ex:chain-partials-not-enough (Đạo hàm riêng là chưa đủ)
Cho $g(x, y) = x^2 y / (x^2 + y^2)$ với $(x, y) \ne (0, 0)$ và $g(0, 0) = 0$. Chương 2 đã chứng minh rằng $g$ liên tục, vì $|g(x, y)| \le |y|$. Trên hai trục $g = 0$, nên cả hai đạo hàm riêng tại gốc tọa độ bằng 0. Cho $\boldsymbol{\gamma}(t) = (t, t)$. Khi đó $g(\boldsymbol{\gamma}(t)) = t^3 / (2t^2) = t/2$ với $t \ne 0$, và $(g \circ \boldsymbol{\gamma})'(0) = 1/2$. Một công thức với các đạo hàm riêng sẽ cho $\frac{\partial g}{\partial x}(0, 0) \cdot 1 + \frac{\partial g}{\partial y}(0, 0) \cdot 1 = 0$. Vậy $g$ không khả vi tại gốc tọa độ: nếu nó khả vi, @thm:chain-rule-rn sẽ cho $(g \circ \boldsymbol{\gamma})'(0) = Dg(\mathbf{0})\boldsymbol{\gamma}'(0) = 0$.
:::

Quy tắc dây chuyền cũng cho các quy tắc của tổng và tích từ đạo hàm của hai ánh xạ đơn giản. Ánh xạ $s(u, v) = u + v$ tuyến tính, nên $Ds(u, v)(h, k) = h + k$. Tích $p(u, v) = uv$ có $p(u + h, v + k) = uv + (vh + uk) + hk$, và $|hk| \le \lVert (h, k) \rVert^2$, nên $Dp(u, v)(h, k) = vh + uk$.

::: proposition prop:chain-sum-product (Tổng và tích)
Cho $f, g \colon U \to \mathbb{R}$ khả vi tại $\mathbf{a}$. Khi đó $f + g$ và $fg$ khả vi tại $\mathbf{a}$, với
$$ \nabla(f + g)(\mathbf{a}) = \nabla f(\mathbf{a}) + \nabla g(\mathbf{a}), \qquad \nabla(fg)(\mathbf{a}) = g(\mathbf{a}) \nabla f(\mathbf{a}) + f(\mathbf{a}) \nabla g(\mathbf{a}) . $$
:::

::: proof
Ánh xạ $\mathbf{F} = (f, g) \colon U \to \mathbb{R}^2$ khả vi tại $\mathbf{a}$, vì các thành phần của nó khả vi, và ma trận Jacobi của nó có các hàng $\nabla f(\mathbf{a})^{\mathsf T}$ và $\nabla g(\mathbf{a})^{\mathsf T}$. Bây giờ $f + g = s \circ \mathbf{F}$ và $fg = p \circ \mathbf{F}$, và @thm:chain-rule-rn cho hai công thức: hàng của $s$ là $(1, 1)$ và hàng của $p$ tại $(f(\mathbf{a}), g(\mathbf{a}))$ là $(g(\mathbf{a}), f(\mathbf{a}))$.
:::

::: lean prop:chain-sum-product
:::

::: check chk:chain-rule
1. Cho $\boldsymbol{\gamma}(t) = (t, t^2)$ và $g(x, y) = xy$. Tính $(g \circ \boldsymbol{\gamma})'(1)$ từ $g(\boldsymbol{\gamma}(t)) = t^3$, rồi bằng @thm:chain-rule-rn.
2. Trong chứng minh của @thm:chain-rule-rn, vì sao cận $\lVert \mathbf{s}(\mathbf{k}) \rVert \le \varepsilon \lVert \mathbf{k} \rVert$ đúng tại $\mathbf{k} = \mathbf{0}$?
:::
