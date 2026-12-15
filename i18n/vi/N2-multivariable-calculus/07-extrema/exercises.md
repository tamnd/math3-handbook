---
title: Bài tập
source: content/N2-multivariable-calculus/07-extrema/exercises.md
source_hash: "9aaef259"
translator: agent
reviewed_by: ""
---

::: exercise exr:ext-critical-practice {level=1}
Tìm các điểm tới hạn của mỗi hàm, và phân loại mỗi điểm thành điểm cực tiểu địa phương, điểm cực đại địa phương hay điểm yên ngựa.

1. $f(x, y) = x^2 + xy + y^2 - 3y$.
2. $f(x, y) = x^3 + y^3 - 3xy$.
3. $f(x, y) = x^3 - 12x + y^2 + 4y$.
:::

::: exercise exr:ext-definiteness-practice {level=1}
Xác định xem mỗi ma trận đối xứng sau là xác định dương, xác định âm, không xác định dấu hay nửa xác định.

1. $\begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}$
2. $\begin{bmatrix} -1 & 2 \\ 2 & -5 \end{bmatrix}$
3. $\begin{bmatrix} 1 & 3 \\ 3 & 4 \end{bmatrix}$
4. $\begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$
:::

::: exercise exr:ext-compact-practice {level=1}
1. Tìm giá trị lớn nhất và giá trị nhỏ nhất của $f(x, y) = x^2 + y^2 - 2x$ trên hình tròn đóng $x^2 + y^2 \le 4$, và các điểm tại đó $f$ đạt các giá trị này.
2. Làm tương tự với $f(x, y) = x + 2y$ trên hình tròn đơn vị đóng.
:::

::: exercise exr:ext-convex-practice {level=1}
Trong các hàm sau trên $\mathbb{R}^2$, hàm nào lồi, và hàm nào lồi ngặt?

1. $x^2 + xy + y^2$.
2. $e^{x + y}$.
3. $x^2 - y^2$.
4. $\sqrt{x^2 + y^2}$.
:::

::: exercise exr:ext-descent-practice {level=1}
Cho $f(x, y) = x^2 + 3y^2$.

1. Thực hiện hai bước của phương pháp hạ gradient với bước cố định $t = 0.1$ từ $(1, 1)$.
2. Với những bước cố định $t > 0$ nào thì phương pháp hội tụ về $(0, 0)$ từ mọi điểm xuất phát?
3. Bước cố định nào là tốt nhất theo nghĩa của @eq:ext-descent-rate, và khi đó hệ số bằng bao nhiêu?
:::

::: exercise exr:ext-triangle {level=2}
Cho $T$ là tam giác đóng với các đỉnh $(0, 0)$, $(6, 0)$ và $(0, 6)$, và cho $f(x, y) = xy(4 - x - y)$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của $f$ trên $T$, và các điểm tại đó $f$ đạt các giá trị này.
:::

::: exercise exr:ext-two-by-two-from-general {level=2}
Bài tập này suy ra @prop:two-by-two-test từ @thm:second-derivative-test-rn bằng các giá trị riêng, thay cho phép bù bình phương của @prop:ext-two-by-two-forms.

1. Cho $H = \begin{bmatrix} a & b \\ b & c \end{bmatrix}$ có các giá trị riêng $\lambda_1$ và $\lambda_2$. Chứng minh rằng $\lambda_1 \lambda_2 = ac - b^2$ và $\lambda_1 + \lambda_2 = a + c$.
2. Cho $D = ac - b^2 > 0$. Chứng minh rằng $a$ và $c$ cùng dấu, và cả hai giá trị riêng đều có dấu này.
3. Suy ra các phần 1 đến 3 của @prop:two-by-two-test.
:::

::: exercise exr:ext-degenerate {level=2}
Mỗi hàm sau có một điểm tới hạn tại gốc tọa độ với $D = 0$. Trong mỗi trường hợp, xác định xem gốc tọa độ là một điểm cực tiểu địa phương ngặt, một điểm cực tiểu địa phương không ngặt, hay một điểm yên ngựa.

1. $x^2 y^2$.
2. $x^4 + y^4 - 4x^2$.
3. $(x + y)^2 + y^4$.
4. $x^3 + y^3$.
:::

::: exercise exr:ext-descent-quadratic {level=2}
Cho $A$ là một ma trận đối xứng xác định dương cỡ $n \times n$, cho $\mathbf{b} \in \mathbb{R}^n$, và cho $f(\mathbf{x}) = \tfrac12 \mathbf{x}^{\mathsf T} A \mathbf{x} - \mathbf{b}^{\mathsf T}\mathbf{x}$, với điểm cực tiểu $\mathbf{x}^* = A^{-1}\mathbf{b}$.

1. Chứng minh rằng phương pháp hạ gradient với một bước cố định $t$ thỏa mãn $\mathbf{x}_{k+1} - \mathbf{x}^* = (I - tA)(\mathbf{x}_k - \mathbf{x}^*)$.
2. Suy ra rằng phương pháp hội tụ từ mọi điểm xuất phát đúng khi $0 < t < 2/\lambda_{\max}$.
3. Cho $A = \operatorname{diag}(2, 8)$. Tìm miền các bước hội tụ, bước tốt nhất, và hệ số của nó. Cần bao nhiêu bước để sai số giảm đi $10^{6}$ lần?
:::

::: exercise exr:ext-hessian-necessary {level=2}
Cho $U \subseteq \mathbb{R}^n$ mở, cho $f \colon U \to \mathbb{R}$ thuộc lớp $C^2$, và cho $f$ có một cực tiểu địa phương tại $\mathbf{a}$.

1. Chứng minh rằng $\nabla f(\mathbf{a}) = \mathbf{0}$ và $H_f(\mathbf{a})$ nửa xác định dương. Dùng $\varphi(t) = f(\mathbf{a} + t\mathbf{h})$.
2. Chứng tỏ bằng $x^2 + y^3$ rằng chiều ngược lại không đúng: một điểm tới hạn có ma trận Hesse nửa xác định dương không nhất thiết là một điểm cực tiểu địa phương.
:::

::: exercise exr:ext-distance-lines {level=2}
Cho $L_1$ là đường thẳng gồm các điểm $t(1, 1, 0)$ và $L_2$ là đường thẳng gồm các điểm $(1, 0, 0) + s(0, 1, 1)$ trong $\mathbb{R}^3$, với $s, t \in \mathbb{R}$.

1. Tìm khoảng cách nhỏ nhất giữa một điểm của $L_1$ và một điểm của $L_2$, bằng cách cực tiểu hóa bình phương khoảng cách như một hàm của $(s, t)$.
2. Chứng minh rằng đoạn thẳng nối hai điểm gần nhau nhất trực giao với cả hai đường thẳng.
3. Giải thích vì sao điểm tới hạn là một cực tiểu toàn cục, mà không dùng tiêu chuẩn đạo hàm cấp hai.
:::

::: exercise exr:ext-second-test-full {level=3}
Bài tập này chứng minh lại các phần 1 và 3 của @thm:second-derivative-test-rn, với phần dư dạng Lagrange (@eq:hder-taylor-lagrange) thay cho phần dư dạng Peano. Cho $f$, $\mathbf{a}$ và $H = H_f(\mathbf{a})$ như trong định lý. Với một ma trận $B$, viết $\lVert B \rVert_F = \big(\sum_{i,j} b_{ij}^2\big)^{1/2}$.

1. Chứng minh rằng $|\mathbf{h}^{\mathsf T} B \mathbf{h}| \le \lVert B \rVert_F \lVert \mathbf{h} \rVert^2$ với mỗi ma trận $B$ cỡ $n \times n$. Dùng @prop:operator-norm-bound và bất đẳng thức Cauchy-Schwarz.
2. Cho $H$ xác định dương, với $m$ như trong @lem:ext-definite-bound. Chứng minh rằng có một $\delta > 0$ với $\mathbf{h}^{\mathsf T} H_f(\mathbf{c}) \mathbf{h} \ge \tfrac{m}{2} \lVert \mathbf{h} \rVert^2$ với mọi $\mathbf{h}$ và mọi $\mathbf{c} \in B(\mathbf{a}, \delta)$.
3. Suy ra $f(\mathbf{a} + \mathbf{h}) - f(\mathbf{a}) \ge \tfrac{m}{4} \lVert \mathbf{h} \rVert^2$ với $\lVert \mathbf{h} \rVert < \delta$.
4. Cho $H$ không xác định dấu, với $\mathbf{u}^{\mathsf T} H \mathbf{u} > 0$. Chứng minh theo cùng cách đó, không dùng tiêu chuẩn của N1, rằng $f(\mathbf{a} + t\mathbf{u}) > f(\mathbf{a})$ với mọi $t \ne 0$ đủ nhỏ.
5. Phần 2 cho biết gì về ma trận Hesse trên toàn bộ hình cầu $B(\mathbf{a}, \delta)$? Kết luận rằng $f$ lồi ngặt trên hình cầu này.
:::

::: exercise exr:ext-least-squares-line {level=3}
Cho bốn điểm $(t_i, y_i)$ là $(0, 1)$, $(1, 2)$, $(2, 2)$ và $(3, 4)$.

1. Cho $E(c, d) = \sum_{i=1}^{4} (c + dt_i - y_i)^2$. Viết các phương trình $\partial E/\partial c = 0$ và $\partial E/\partial d = 0$, và chứng minh rằng chúng là các phương trình chuẩn $A^{\mathsf T}A\mathbf{x} = A^{\mathsf T}\mathbf{y}$ của A1 với ma trận $A$ có các hàng $(1, t_i)$.
2. Giải chúng, và tìm giá trị nhỏ nhất của $E$.
3. Chứng minh bằng @prop:two-by-two-test rằng điểm tới hạn là một điểm cực tiểu địa phương ngặt, và giải thích vì sao nó là cực tiểu toàn cục.
4. Kiểm tra kết quả với các công thức của A1 cho đường hồi quy (@prop:regression-line).
:::

::: exercise exr:ext-one-critical-point {level=3}
Cho $f(x, y) = x^2 + y^2(1 + x)^3$ trên $\mathbb{R}^2$.

1. Chứng minh rằng gốc tọa độ là điểm tới hạn duy nhất của $f$, và đó là một điểm cực tiểu địa phương ngặt.
2. Chứng minh rằng gốc tọa độ không phải là một điểm cực tiểu toàn cục.
3. Cho $g \colon \mathbb{R} \to \mathbb{R}$ khả vi, có đúng một điểm tới hạn $c$, tại đó $g$ có một cực tiểu địa phương ngặt. Chứng minh rằng $g(x) > g(c)$ với mọi $x \ne c$. Vậy tình huống của các phần 1 và 2 không thể xảy ra với hàm một biến.
:::

::: exercise exr:ext-strongly-convex {level=3}
Cho $f \colon \mathbb{R}^n \to \mathbb{R}$ thuộc lớp $C^2$, và cho $m > 0$ với $\mathbf{h}^{\mathsf T} H_f(\mathbf{x}) \mathbf{h} \ge m \lVert \mathbf{h} \rVert^2$ với mọi $\mathbf{x}$ và $\mathbf{h}$.

1. Chứng minh rằng $f(\mathbf{y}) \ge f(\mathbf{x}) + \nabla f(\mathbf{x}) \cdot (\mathbf{y} - \mathbf{x}) + \tfrac{m}{2} \lVert \mathbf{y} - \mathbf{x} \rVert^2$ với mọi $\mathbf{x}$ và $\mathbf{y}$.
2. Chứng minh rằng $f$ bức, và nó có đúng một điểm cực tiểu $\mathbf{x}^*$.
3. Chứng minh rằng $\lVert \mathbf{x} - \mathbf{x}^* \rVert \le \lVert \nabla f(\mathbf{x}) \rVert / m$ với mỗi $\mathbf{x}$. Vậy gradient nhỏ có nghĩa là $\mathbf{x}$ gần điểm cực tiểu.
4. Hàm $x^4 + y^4$ lồi ngặt. Chứng minh rằng không có $m$ như vậy cho hàm này, và cận của phần 3 không đúng với nó gần gốc tọa độ.
:::

::: exercise exr:ext-mountain-pass {level=4 source=courant1950}
Cho $f \colon \mathbb{R}^n \to \mathbb{R}$ thuộc lớp $C^1$ và bức, có các cực tiểu địa phương ngặt tại hai điểm $\mathbf{p} \ne \mathbf{q}$. Hãy xem $f$ như độ cao của mặt đất. Để đi từ thung lũng này sang thung lũng kia bạn phải vượt qua một dãy núi, và chỗ thấp nhất để vượt qua là một đèo. Bài tập này chứng tỏ rằng $f$ có một điểm tới hạn thứ ba, ở độ cao của đèo. Cho $\Gamma$ là tập các đường đi liên tục $\boldsymbol{\gamma} \colon [0, 1] \to \mathbb{R}^n$ với $\boldsymbol{\gamma}(0) = \mathbf{p}$ và $\boldsymbol{\gamma}(1) = \mathbf{q}$, và đặt
$$ c = \inf_{\boldsymbol{\gamma} \in \Gamma} \ \max_{0 \le s \le 1} f\big(\boldsymbol{\gamma}(s)\big) . $$

1. Chọn $r > 0$ với $r < \lVert \mathbf{q} - \mathbf{p} \rVert$ và $f(\mathbf{x}) > f(\mathbf{p})$ với $0 < \lVert \mathbf{x} - \mathbf{p} \rVert \le r$. Chứng minh rằng mỗi đường đi trong $\Gamma$ gặp mặt cầu $\lVert \mathbf{x} - \mathbf{p} \rVert = r$. Suy ra $c > \max\big(f(\mathbf{p}), f(\mathbf{q})\big)$.
2. Chứng minh rằng tập $K = \{\mathbf{x} : f(\mathbf{x}) \le c + 1\}$ là compact, và mỗi đường đi với $\max f \circ \boldsymbol{\gamma} \le c + 1$ nằm trong $K$.
3. Giả sử $f$ không có điểm tới hạn nào với giá trị $c$. Chứng minh rằng có $\varepsilon > 0$ và $\alpha > 0$ với $\lVert \nabla f(\mathbf{x}) \rVert \ge \alpha$ mỗi khi $|f(\mathbf{x}) - c| \le \varepsilon$. Dùng @thm:bolzano-weierstrass-rn.
4. Dưới cùng giả thiết đó, biến dạng một đường đi với $\max f \circ \boldsymbol{\gamma} < c + \eta$ bằng ánh xạ $\mathbf{x} \mapsto \mathbf{x} - \tau \rho(\mathbf{x}) \nabla f(\mathbf{x})$. Ở đây $\rho$ liên tục với giá trị trong $[0, 1]$, bằng 1 tại những nơi $f \ge c - \varepsilon/2$ và bằng 0 tại những nơi $f \le c - \varepsilon$, còn $\tau, \eta > 0$ nhỏ. Chứng minh rằng đường đi mới nằm trong $\Gamma$ và có $\max f < c$. Điều này mâu thuẫn với định nghĩa của $c$, nên $f$ có một điểm tới hạn với giá trị $c$, và điểm này khác $\mathbf{p}$ và $\mathbf{q}$.
5. Tìm ba điểm tới hạn của $f(x, y) = (x^2 - 1)^2 + y^2$, giá trị $c$, và loại của điểm thứ ba.
:::

## Cùng trao đổi

- Quy tắc Fermat trong $\mathbb{R}^n$ đến từ quy tắc Fermat cho hàm một biến dọc theo mỗi trục. Tiêu chuẩn đạo hàm cấp hai cần mọi hướng cùng một lúc. Chính xác thì chứng minh dùng nhiều hơn một hướng ở chỗ nào?
- Ví dụ của Peano có một cực tiểu ngặt trên mỗi đường thẳng qua gốc tọa độ, nhưng không có cực tiểu. Ví dụ đó dạy bạn điều gì về việc kiểm tra một khẳng định trong nhiều biến bằng cách xét từng đường thẳng một?
- Trên một tập compact bạn có thể tìm các cực trị bằng cách so sánh các giá trị, mà không cần tiêu chuẩn đạo hàm cấp hai. Khi nào việc phân loại các điểm tới hạn vẫn hữu ích?
- Phương pháp hạ gradient chỉ dùng gradient. Vì sao nó chậm trong một thung lũng hẹp, và thông tin thêm nào sẽ giúp nó đi thẳng xuống đáy?
