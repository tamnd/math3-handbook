---
title: Đạo hàm toàn phần
source: content/N2-multivariable-calculus/04-total-derivative/03-tot-derivative.md
source_hash: "bef4e80d"
translator: agent
reviewed_by: ""
---

Trong N1 đạo hàm của $f$ tại $a$ là số $f'(a)$ sao cho
$$ f(a + h) = f(a) + f'(a) h + h \, \varepsilon(h) , \qquad \varepsilon(h) \to 0 \quad (h \to 0) , $$
theo @prop:linear-approximation. Ánh xạ $h \mapsto f'(a)h$ là tuyến tính, và sai số $h \, \varepsilon(h)$ nhỏ so với $h$. Trong $\mathbb{R}^n$ ta giữ dạng này. Số gia $\mathbf{h}$ trở thành một vectơ, số $f'(a)$ trở thành một ánh xạ tuyến tính, và giá trị tuyệt đối trở thành chuẩn.

## Định nghĩa

::: definition def:total-derivative (Đạo hàm toàn phần)
Cho $\mathbf{f} \colon U \to \mathbb{R}^m$ và $\mathbf{a} \in U$. Ánh xạ $\mathbf{f}$ khả vi tại $\mathbf{a}$ nếu có một ánh xạ tuyến tính $T \colon \mathbb{R}^n \to \mathbb{R}^m$ sao cho
$$ \lim_{\mathbf{h} \to \mathbf{0}} \frac{\lVert \mathbf{f}(\mathbf{a} + \mathbf{h}) - \mathbf{f}(\mathbf{a}) - T\mathbf{h} \rVert}{\lVert \mathbf{h} \rVert} = 0 . $$ {#eq:tot-derivative}
Khi đó $T$ là **đạo hàm toàn phần** của $\mathbf{f}$ tại $\mathbf{a}$, và ta viết $D\mathbf{f}(\mathbf{a}) = T$. Ánh xạ $\mathbf{f}$ khả vi trên $U$ nếu nó khả vi tại mọi điểm của $U$.
:::

::: lean def:total-derivative
:::

Giới hạn này là giới hạn của một hàm của $\mathbf{h}$ theo nghĩa của @def:top-function-limit. Nó được lấy trên các $\mathbf{h} \ne \mathbf{0}$ với $\mathbf{a} + \mathbf{h} \in U$, và các $\mathbf{h}$ này lấp đầy một hình cầu nhỏ quanh $\mathbf{0}$ đã bỏ tâm. Giống như trong N1, @eq:tot-derivative nói rằng
$$ \mathbf{f}(\mathbf{a} + \mathbf{h}) = \mathbf{f}(\mathbf{a}) + D\mathbf{f}(\mathbf{a})\mathbf{h} + \lVert \mathbf{h} \rVert \, \boldsymbol{\varepsilon}(\mathbf{h}) , \qquad \boldsymbol{\varepsilon}(\mathbf{h}) \to \mathbf{0} \quad (\mathbf{h} \to \mathbf{0}) , $$ {#eq:tot-remainder}
trong đó $\boldsymbol{\varepsilon}(\mathbf{h})$ là thương của sai số chia cho $\lVert \mathbf{h} \rVert$ với $\mathbf{h} \ne \mathbf{0}$ và $\boldsymbol{\varepsilon}(\mathbf{0}) = \mathbf{0}$. Đòi hỏi này đặt lên mọi $\mathbf{h}$ nhỏ cùng một lúc. Với mỗi $\varepsilon > 0$ phải có một $\delta > 0$ dùng được cho mọi hướng, như @fig:tot-linear-approximation-rn cho thấy. Đây là điều mà các đạo hàm theo hướng của @sec:tot-not-enough không cho được.

::: figure fig:tot-linear-approximation-rn {fig=n2-linear-approximation-rn width=0.8}
Sai số tương đối $|f(\mathbf{a} + \mathbf{h}) - f(\mathbf{a}) - Df(\mathbf{a})\mathbf{h}| / \lVert \mathbf{h} \rVert$ của $f(x, y) = e^x \cos y$ tại $\mathbf{a} = (0, 0)$, trong đó $Df(\mathbf{a})\mathbf{h} = h_1$. Các đường mảnh cho thấy nó dọc theo 12 hướng $\mathbf{h} = r(\cos\theta, \sin\theta)$ như các hàm của $r$, và đường đậm là giá trị lớn nhất trên mọi hướng. Tất cả đều dần tới 0 khi $r \to 0$, với tốc độ $r$.
:::

::: example ex:tot-derivative-examples (Đạo hàm từ định nghĩa)
1. Một ánh xạ tuyến tính $L \colon \mathbb{R}^n \to \mathbb{R}^m$ thỏa mãn $L(\mathbf{a} + \mathbf{h}) - L\mathbf{a} - L\mathbf{h} = \mathbf{0}$. Vậy $L$ khả vi tại mọi điểm, với $DL(\mathbf{a}) = L$. Ánh xạ $\mathbf{f}(\mathbf{x}) = A\mathbf{x} + \mathbf{b}$ có $D\mathbf{f}(\mathbf{a}) = A$ với mọi $\mathbf{a}$, và một ánh xạ hằng có đạo hàm bằng 0.
2. Cho $f(x, y) = xy$ và $\mathbf{a} = (a, b)$. Khi đó $f(a + h, b + k) - ab = bh + ak + hk$. Ta lấy $T(h, k) = bh + ak$. Vì $|hk| \le (h^2 + k^2)/2$, sai số thỏa mãn
$$ \frac{|hk|}{\lVert (h, k) \rVert} \le \frac{\lVert (h, k) \rVert}{2} \to 0 . $$
Vậy $f$ khả vi tại $(a, b)$, với $Df(a, b)(h, k) = bh + ak$.
3. Cho $f(\mathbf{x}) = \lVert \mathbf{x} \rVert^2 = \mathbf{x} \cdot \mathbf{x}$ trên $\mathbb{R}^n$. Khi đó $f(\mathbf{a} + \mathbf{h}) = \lVert \mathbf{a} \rVert^2 + 2\,\mathbf{a} \cdot \mathbf{h} + \lVert \mathbf{h} \rVert^2$, và sai số $\lVert \mathbf{h} \rVert^2$ chia cho $\lVert \mathbf{h} \rVert$ dần tới 0. Vậy $Df(\mathbf{a})\mathbf{h} = 2\,\mathbf{a} \cdot \mathbf{h}$.
:::

## Tính duy nhất và các hệ quả đầu tiên

::: theorem thm:total-derivative-unique (Đạo hàm toàn phần là duy nhất)
Cho $\mathbf{f} \colon U \to \mathbb{R}^m$ và $\mathbf{a} \in U$. Nếu các ánh xạ tuyến tính $T$ và $S$ đều thỏa mãn @eq:tot-derivative, thì $T = S$.
:::

::: proof
Cho $\mathbf{u}$ là một vectơ đơn vị. Với $t > 0$ nhỏ điểm $\mathbf{a} + t\mathbf{u}$ nằm trong $U$, và $\lVert t\mathbf{u} \rVert = t$. Đặt $\mathbf{h} = t\mathbf{u}$. Theo bất đẳng thức tam giác,
$$ \lVert (T - S)(t\mathbf{u}) \rVert \le \lVert \mathbf{f}(\mathbf{a} + \mathbf{h}) - \mathbf{f}(\mathbf{a}) - S\mathbf{h} \rVert + \lVert \mathbf{f}(\mathbf{a} + \mathbf{h}) - \mathbf{f}(\mathbf{a}) - T\mathbf{h} \rVert . $$
Vế trái bằng $t \, \lVert (T - S)\mathbf{u} \rVert$, vì $T - S$ tuyến tính. Ta chia cho $t = \lVert \mathbf{h} \rVert$ và cho $t \to 0$. Cả hai số hạng ở vế phải dần tới 0 theo @eq:tot-derivative, nên $(T - S)\mathbf{u} = \mathbf{0}$. Mỗi vectơ khác không là một bội của một vectơ đơn vị, nên $T - S$ là ánh xạ không.
:::

::: lean thm:total-derivative-unique
:::

Chứng minh dùng sự kiện $U$ mở: từ $\mathbf{a}$ ta có thể di chuyển một chút theo mọi hướng $\mathbf{u}$. Kết quả tiếp theo nối đạo hàm toàn phần với các đạo hàm theo hướng.

::: proposition prop:tot-directional-linear (Đạo hàm cho các đạo hàm theo hướng)
Cho $\mathbf{f}$ khả vi tại $\mathbf{a}$. Khi đó với mọi $\mathbf{u} \in \mathbb{R}^n$ đạo hàm theo hướng $D_{\mathbf{u}} \mathbf{f}(\mathbf{a})$ tồn tại, và
$$ D_{\mathbf{u}} \mathbf{f}(\mathbf{a}) = D\mathbf{f}(\mathbf{a})\mathbf{u} . $$ {#eq:tot-directional-linear}
Đặc biệt $\partial_i \mathbf{f}(\mathbf{a}) = D\mathbf{f}(\mathbf{a})\mathbf{e}_i$, và $\mathbf{u} \mapsto D_{\mathbf{u}} \mathbf{f}(\mathbf{a})$ tuyến tính.
:::

::: proof
Với $\mathbf{u} = \mathbf{0}$ cả hai vế đều bằng $\mathbf{0}$. Cho $\mathbf{u} \ne \mathbf{0}$, và đặt $\mathbf{h} = t\mathbf{u}$ với $t \ne 0$ nhỏ. Theo tính tuyến tính $D\mathbf{f}(\mathbf{a})(t\mathbf{u}) = t \, D\mathbf{f}(\mathbf{a})\mathbf{u}$, nên
$$ \Big\lVert \frac{\mathbf{f}(\mathbf{a} + t\mathbf{u}) - \mathbf{f}(\mathbf{a})}{t} - D\mathbf{f}(\mathbf{a})\mathbf{u} \Big\rVert = \lVert \mathbf{u} \rVert \, \frac{\lVert \mathbf{f}(\mathbf{a} + \mathbf{h}) - \mathbf{f}(\mathbf{a}) - D\mathbf{f}(\mathbf{a})\mathbf{h} \rVert}{\lVert \mathbf{h} \rVert} . $$
Khi $t \to 0$ ta có $\mathbf{h} \to \mathbf{0}$, và vế phải dần tới 0 theo @eq:tot-derivative.
:::

::: lean prop:tot-directional-linear
:::

Bây giờ các ví dụ của @sec:tot-not-enough đã được giải quyết. Hàm $f$ của @ex:tot-bad-function không khả vi tại gốc tọa độ, vì phần lớn các đạo hàm theo hướng của nó không tồn tại tại đó. Hàm $g$ của @ex:tot-all-directions cũng không khả vi tại gốc tọa độ, vì $\mathbf{u} \mapsto D_{\mathbf{u}} g(0, 0)$ không tuyến tính. Kết quả tiếp theo cho một lý do thứ ba cho cả hai.

::: proposition prop:differentiable-continuous-rn (Ánh xạ khả vi thì liên tục)
Nếu $\mathbf{f}$ khả vi tại $\mathbf{a}$, thì $\mathbf{f}$ liên tục tại $\mathbf{a}$.
:::

::: proof
Theo @eq:tot-remainder và chuẩn toán tử của @def:operator-norm,
$$ \lVert \mathbf{f}(\mathbf{a} + \mathbf{h}) - \mathbf{f}(\mathbf{a}) \rVert \le \lVert D\mathbf{f}(\mathbf{a})\mathbf{h} \rVert + \lVert \mathbf{h} \rVert \, \lVert \boldsymbol{\varepsilon}(\mathbf{h}) \rVert \le \big( \lVert D\mathbf{f}(\mathbf{a}) \rVert + \lVert \boldsymbol{\varepsilon}(\mathbf{h}) \rVert \big) \lVert \mathbf{h} \rVert , $$
và vế phải dần tới 0 khi $\mathbf{h} \to \mathbf{0}$.
:::

::: lean prop:differentiable-continuous-rn
:::

## Các quy tắc

Đạo hàm của một tổng là tổng các đạo hàm. Nếu $\mathbf{f}$ và $\mathbf{g}$ khả vi tại $\mathbf{a}$ và $c$ là một số, thì $\mathbf{f} + \mathbf{g}$ và $c\mathbf{f}$ khả vi tại $\mathbf{a}$, với
$$ D(\mathbf{f} + \mathbf{g})(\mathbf{a}) = D\mathbf{f}(\mathbf{a}) + D\mathbf{g}(\mathbf{a}) , \qquad D(c\mathbf{f})(\mathbf{a}) = c \, D\mathbf{f}(\mathbf{a}) . $$
Để thấy quy tắc thứ nhất, hãy cộng hai sai số của @eq:tot-remainder và dùng bất đẳng thức tam giác. Quy tắc tích là @exr:tot-product-rule, và quy tắc dây chuyền là chủ đề của Chương 5. Kết quả tiếp theo cho phép ta làm việc với từng tọa độ một.

::: proposition prop:tot-coordinates (Tính khả vi theo tọa độ)
Ánh xạ $\mathbf{f} = (f_1, \dots, f_m)$ khả vi tại $\mathbf{a}$ khi và chỉ khi mỗi $f_i$ khả vi tại $\mathbf{a}$. Khi đó $D\mathbf{f}(\mathbf{a})\mathbf{h} = \big(Df_1(\mathbf{a})\mathbf{h}, \dots, Df_m(\mathbf{a})\mathbf{h}\big)$.
:::

::: proof
Một ánh xạ tuyến tính $T \colon \mathbb{R}^n \to \mathbb{R}^m$ có các tọa độ tuyến tính $T_1, \dots, T_m$, và mỗi danh sách các ánh xạ tuyến tính $T_i \colon \mathbb{R}^n \to \mathbb{R}$ cho một $T$ như vậy. Với một vectơ $\mathbf{y} \in \mathbb{R}^m$ ta có $|y_i| \le \lVert \mathbf{y} \rVert \le |y_1| + \dots + |y_m|$. Ta áp dụng điều này cho $\mathbf{y} = \mathbf{f}(\mathbf{a} + \mathbf{h}) - \mathbf{f}(\mathbf{a}) - T\mathbf{h}$, với các tọa độ $y_i = f_i(\mathbf{a} + \mathbf{h}) - f_i(\mathbf{a}) - T_i\mathbf{h}$. Vậy thương trong @eq:tot-derivative dần tới 0 khi và chỉ khi cùng thương đó cho mỗi tọa độ dần tới 0.
:::

::: lean prop:tot-coordinates
:::

::: remark rem:tot-names (Các tên gọi khác)
Đạo hàm toàn phần còn được gọi là đạo hàm Fréchet hay vi phân của $\mathbf{f}$ tại $\mathbf{a}$. Một số sách viết nó là $d\mathbf{f}_{\mathbf{a}}$ hoặc $\mathbf{f}'(\mathbf{a})$. Trong Mathlib mệnh đề @eq:tot-derivative là `HasFDerivAt f T a`, và $D\mathbf{f}(\mathbf{a})$ là `fderiv ℝ f a`.
:::

::: check chk:tot-derivative
Hãy chứng minh từ @def:total-derivative rằng $f(x, y) = x^2 + y^2$ khả vi tại $(1, 2)$, và tìm $Df(1, 2)(h, k)$. Sau đó dùng @prop:differentiable-continuous-rn để chứng minh lại rằng hàm $g$ của @ex:tot-all-directions không khả vi tại gốc tọa độ.
:::
