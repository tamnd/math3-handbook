---
title: Lời giải
source: content/N2-multivariable-calculus/06-higher-derivatives/solutions.md
source_hash: "c85fb8ce"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hder-hessian
1. Mọi đạo hàm riêng cấp hai của $e^x \sin y$ đều là $\pm e^x \sin y$ hoặc $\pm e^x \cos y$: $f_{xx} = e^x \sin y$, $f_{xy} = f_{yx} = e^x \cos y$ và $f_{yy} = -e^x \sin y$. Tại $(0, \pi/2)$ điều này cho
$$ H_f(0, \pi/2) = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix} . $$
2. $f_x = 2xy^3$ và $f_{xy} = 6xy^2$. Theo thứ tự kia, $f_y = 3x^2 y^2$ và $f_{yx} = 6xy^2$. Chúng bằng nhau.
:::

::: answer chk:hder-schwarz
1. $S(h, k) = hk - 0 - 0 + 0 = hk$, nên $S(h, k) / (hk) = 1$ với mọi $h, k \ne 0$. Đây là $f_{xy} = f_{yx} = 1$.
2. Cho $y \ne 0$. Khi đó $\dfrac{f(h, y) - f(0, y)}{h} = \dfrac{y(h^2 - y^2)}{h^2 + y^2}$, biểu thức này dần tới $\dfrac{y \cdot (-y^2)}{y^2} = -y$ khi $h \to 0$. Với $y = 0$ ta đã biết $f_x(0, 0) = 0 = -0$.
:::

::: answer chk:hder-classes
1. Không. Với $y \ne 0$ thương $\big(f(h, y) - f(0, y)\big) / h = |h| y / h$ bằng $y$ khi $h > 0$ và bằng $-y$ khi $h < 0$, nên $f_x(0, y)$ không tồn tại. Trên nửa mặt phẳng $x > 0$ ta có $f(x, y) = xy$, một đa thức, nên $f$ thuộc lớp $C^\infty$ ở đó.
2. Theo @prop:hder-order-free chỉ số lần lấy đạo hàm theo $x$ và theo $y$ là quan trọng. Vậy có bốn đạo hàm: $f_{xxx}$, $f_{xxy}$, $f_{xyy}$ và $f_{yyy}$.
:::

::: answer chk:hder-taylor
1. Tại gốc tọa độ $f = 0$, $f_x = \cos(x + 2y) = 1$, $f_y = 2$, và mọi đạo hàm riêng cấp hai đều chứa $\sin 0 = 0$. Vậy $T_2(x, y) = x + 2y$.
2. $\varphi(t) = (1 + t)^2 (1 + 2t) = 1 + 4t + 5t^2 + 2t^3$, nên $\varphi''(0) = 10$. Mặt khác, $f_{xx} = 2y$, $f_{xy} = 2x$ và $f_{yy} = 0$, nên tại $(1, 1)$ ta được $\mathbf{h}^{\mathsf T} H_f \mathbf{h} = 2 \cdot 1^2 + 2 \cdot 2 \cdot 1 \cdot 2 + 0 = 10$.
:::

::: answer chk:hder-multi-index
1. Sáu đa chỉ số là $(2, 0, 0)$, $(0, 2, 0)$ và $(0, 0, 2)$, với giai thừa 2, và $(1, 1, 0)$, $(1, 0, 1)$ và $(0, 1, 1)$, với giai thừa 1. Số lượng khớp với $\binom{2 + 3 - 1}{3 - 1} = 6$.
2. Số hạng với $\alpha = (2, 2)$ là $\dfrac{\partial^{(2, 2)} f(\mathbf{a})}{2! \, 2!} \, h^2 k^2$, nên hệ số là $\tfrac14 f_{xxyy}(\mathbf{a})$.
:::

::: answer chk:hder-laplacian
1. $\Delta(x^3 - 3xy^2) = 6x - 6x = 0$ và $\Delta(e^y \sin x) = -e^y \sin x + e^y \sin x = 0$, nên hai hàm này là điều hòa. $\Delta(x^3 + y^3) = 6x + 6y$, nên hàm thứ hai không điều hòa.
2. Với $u = v(r)$ số hạng $v_{\theta\theta}$ bằng 0, nên $u$ điều hòa khi và chỉ khi $v'' + v'/r = 0$, tức là $(r v')' = 0$. Vậy $r v'(r) = c$ và $v(r) = c \ln r + d$ với các hằng số $c$ và $d$.
:::

## Bài tập

::: solution exr:hder-hessian-practice
1. $f_x = 2xy$ và $f_y = x^2 + 3y^2$, nên $f_{xx} = 2y$, $f_{xy} = 2x$ và $f_{yy} = 6y$. Tại $(1, 1)$, $H_f = \begin{bmatrix} 2 & 2 \\ 2 & 6 \end{bmatrix}$.
2. $f_x = y \cos(xy)$ và $f_y = x \cos(xy)$. Khi đó $f_{xx} = -y^2 \sin(xy)$, $f_{xy} = \cos(xy) - xy \sin(xy)$ và $f_{yy} = -x^2 \sin(xy)$. Tại gốc tọa độ, $H_f = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, là ma trận Hesse của $xy$.
3. $\nabla f = (y + z, \ x + z, \ x + y)$, nên $H_f = \begin{bmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{bmatrix}$ tại mọi điểm. Hàm này là một dạng toàn phương, như trong @ex:hder-quadratic-hessian.
:::

::: solution exr:hder-mixed-practice
1. $f_x = (1 + xy) e^{xy}$, nên $f_{xy} = x e^{xy} + (1 + xy) x e^{xy} = (2x + x^2 y) e^{xy}$. Theo thứ tự kia, $f_y = x^2 e^{xy}$, nên $f_{yx} = 2x e^{xy} + x^2 y e^{xy}$, cùng một hàm.
2. $f_{xx} = 6xy^4$ cho $f_{xxy} = 24xy^3$. $f_{xy} = 12x^2 y^3$ cho $f_{xyx} = 24xy^3$. $f_{yx} = 12x^2 y^3$ cho $f_{yxx} = 24xy^3$. Hàm là một đa thức, nên nó thuộc lớp $C^\infty$, và @prop:hder-order-free cho biết thứ tự lấy đạo hàm không quan trọng.
:::

::: solution exr:hder-taylor-practice
1. Tại gốc tọa độ $f = 1$ và $\nabla f = \mathbf{0}$. Các đạo hàm riêng cấp hai là $f_{xx} = -\cos x \cos y = -1$, $f_{xy} = \sin x \sin y = 0$ và $f_{yy} = -1$. Vậy $T_2(x, y) = 1 - \tfrac12 (x^2 + y^2)$.
2. Với $w = 1 + x + 2y$ ta có $f_x = 1/w$, $f_y = 2/w$, $f_{xx} = -1/w^2$, $f_{xy} = -2/w^2$ và $f_{yy} = -4/w^2$. Tại gốc tọa độ $w = 1$, nên
$$ T_2(x, y) = x + 2y - \tfrac12 (x^2 + 4xy + 4y^2) = x + 2y - \tfrac12 (x + 2y)^2 . $$
Đây là đa thức $t - t^2/2$ của $\ln(1 + t)$ với $t = x + 2y$.
3. Tại $(1, 1)$: $f = 1$, $f_x = 1/y = 1$, $f_y = -x/y^2 = -1$, $f_{xx} = 0$, $f_{xy} = -1/y^2 = -1$ và $f_{yy} = 2x/y^3 = 2$. Vậy
$$ T_2 = 1 + h - k + \tfrac12 (0 \cdot h^2 - 2hk + 2k^2) = 1 + h - k - hk + k^2 . $$
Tích $(1 + h)(1 - k + k^2) = 1 + h - k - hk + k^2 + hk^2$ khớp với kết quả, sai khác số hạng $hk^2$ cấp ba.
:::

::: solution exr:hder-multi-index-practice
1. $|\alpha| = 3$, $\alpha! = 2! \, 0! \, 1! = 2$ và $\mathbf{h}^\alpha = 1^2 \cdot 2^0 \cdot 3^1 = 3$. Hai lần lấy đạo hàm theo $x$ và một lần theo $z$ cho $\partial^\alpha f = \partial_z (6xyz^2) = 12xyz$.
2. Có $\binom{3 + 3 - 1}{3 - 1} = 10$ đa chỉ số: $(3, 0, 0)$, $(0, 3, 0)$, $(0, 0, 3)$, $(2, 1, 0)$, $(2, 0, 1)$, $(1, 2, 0)$, $(0, 2, 1)$, $(1, 0, 2)$, $(0, 1, 2)$ và $(1, 1, 1)$.
3. Với $m = 2$, $m!/\alpha! = 1$ khi $\alpha$ có một phần tử bằng 2, và $m!/\alpha! = 2$ khi $\alpha$ có hai phần tử bằng 1. Vậy $(h_1 + h_2 + h_3)^2 = h_1^2 + h_2^2 + h_3^2 + 2h_1 h_2 + 2h_1 h_3 + 2h_2 h_3$.
:::

::: solution exr:hder-laplacian-practice
1. $\Delta = 2 + 2 + 2 = 6$. Không điều hòa.
2. $f_{xx} = 12x^2 - 12y^2$ và $f_{yy} = -12x^2 + 12y^2$, nên $\Delta f = 0$ và $f$ là điều hòa.
3. $f_{xx} = a^2 f$ và $f_{yy} = -b^2 f$, nên $\Delta f = (a^2 - b^2) e^{ax} \sin(by)$. Hàm là điều hòa khi và chỉ khi $a^2 = b^2$ hoặc $b = 0$ (khi đó $f = 0$).
:::

::: solution exr:hder-second-counterexample
1. Với $(x, y) \ne (0, 0)$ quy tắc đạo hàm thương cho
$$ \begin{gathered} f_x = \frac{3x^2 y (x^2 + y^2) - x^3 y \cdot 2x}{(x^2 + y^2)^2} = \frac{x^2 y (x^2 + 3y^2)}{(x^2 + y^2)^2} , \\[6pt] f_y = \frac{x^3 (x^2 + y^2) - x^3 y \cdot 2y}{(x^2 + y^2)^2} = \frac{x^3 (x^2 - y^2)}{(x^2 + y^2)^2} . \end{gathered} $$
Tại gốc tọa độ $f(x, 0) = 0$ và $f(0, y) = 0$, nên $f_x(0, 0) = f_y(0, 0) = 0$.
2. Đặt $r^2 = x^2 + y^2$. Vì $x^2 \le r^2$ và $x^2 + 3y^2 \le 3r^2$, ta được $|f_x| \le |y| \cdot r^2 \cdot 3r^2 / r^4 = 3|y|$. Vì $|x^2 - y^2| \le r^2$ và $x^2 \le r^2$, ta được $|f_y| \le |x| \cdot x^2 \cdot r^2 / r^4 \le |x|$. Ngoài gốc tọa độ $f_x$ và $f_y$ là thương của các hàm liên tục. Tại gốc tọa độ các cận cho $f_x \to 0$ và $f_y \to 0$, là các giá trị tại đó. Vậy $f$ thuộc lớp $C^1$.
3. Công thức của $f_x$ có thừa số $x^2$, nên $f_x(0, y) = 0$ với mọi $y$, và $f_{xy}(0, 0) = 0$. Với $x \ne 0$, $f_y(x, 0) = x^5 / x^4 = x$, và $f_y(0, 0) = 0$, nên $f_y(x, 0) = x$ với mọi $x$ và $f_{yx}(0, 0) = 1$. Theo @thm:schwarz, các đạo hàm riêng hỗn hợp không thể cùng liên tục tại gốc tọa độ.
:::

::: solution exr:hder-harmonic-examples
1. Theo quy tắc dây chuyền $\partial_i u = g'(r) \, x_i / r$, vì $\partial_i r = x_i / r$. Lại theo quy tắc đạo hàm tích và quy tắc dây chuyền,
$$ \partial_i^2 u = g''(r) \frac{x_i^2}{r^2} + g'(r) \Big( \frac1r - \frac{x_i^2}{r^3} \Big) . $$
Lấy tổng theo $i$, dùng $\sum x_i^2 = r^2$, ta được $g''(r) + g'(r) (n - 1)/r$.
2. Với $n = 2$ và $g(r) = \ln r^2 = 2\ln r$: $g' = 2/r$ và $g'' = -2/r^2$, nên $\Delta u = -2/r^2 + 2/r^2 = 0$. Với $n \ge 3$ và $g(r) = r^{2 - n}$: $g' = (2 - n) r^{1 - n}$ và $g'' = (2 - n)(1 - n) r^{-n}$, nên $\Delta u = (2 - n) r^{-n} \big( (1 - n) + (n - 1) \big) = 0$.
3. $\partial_i (uv) = (\partial_i u) v + u \, \partial_i v$, và lấy đạo hàm thêm lần nữa, $\partial_i^2 (uv) = (\partial_i^2 u) v + 2 \, \partial_i u \, \partial_i v + u \, \partial_i^2 v$. Tổng theo $i$ là công thức cần chứng minh. Nếu $u$ và $v$ điều hòa, $\Delta(uv) = 2 \nabla u \cdot \nabla v$, nên $uv$ điều hòa khi và chỉ khi $\nabla u \cdot \nabla v = 0$ tại mọi điểm. Với $x$ và $y$ các gradient $(1, 0)$ và $(0, 1)$ trực giao, và $xy$ là điều hòa. Với $x$ và $x$ ta được $\Delta(x^2) = 2 \cdot 1 = 2$.
:::

::: solution exr:hder-hessian-gradient
1. $f(\mathbf{x}) = \tfrac12 \sum_{i, j} a_{ij} x_i x_j + \sum_i b_i x_i$. Biến $x_k$ có mặt trong các số hạng với $i = k$ và trong các số hạng với $j = k$, nên
$$ \partial_k f = \tfrac12 \Big( \sum_j a_{kj} x_j + \sum_i a_{ik} x_i \Big) + b_k = \tfrac12 \big( (A + A^{\mathsf T}) \mathbf{x} \big)_k + b_k . $$
Đây là một hàm tuyến tính của $\mathbf{x}$ cộng một hằng số, nên $\partial_l \partial_k f = \tfrac12 (a_{kl} + a_{lk})$, và $H_f = \tfrac12 (A + A^{\mathsf T})$. Chỉ phần đối xứng của $A$ là quan trọng, vì $\mathbf{x}^{\mathsf T} A \mathbf{x} = \mathbf{x}^{\mathsf T} A^{\mathsf T} \mathbf{x}$.
2. Đặt $r = \lVert \mathbf{x} \rVert$. Khi đó $\partial_i r = x_i / r$ và
$$ \partial_j \partial_i r = \frac{\delta_{ij}}{r} - \frac{x_i x_j}{r^3} = \frac1r (\delta_{ij} - u_i u_j) , $$
là phần tử $(i, j)$ của $\frac1r (I - \mathbf{u}\mathbf{u}^{\mathsf T})$. Vì $\mathbf{u}^{\mathsf T} \mathbf{u} = 1$ ta được $H_f \mathbf{u} = \frac1r (\mathbf{u} - \mathbf{u}) = \mathbf{0}$, và với $\mathbf{v} \perp \mathbf{u}$ ta được $H_f \mathbf{v} = \mathbf{v} / r$. Mặt nón là một đường thẳng dọc theo mỗi tia, nên đạo hàm cấp hai theo hướng $\mathbf{u}$ bằng 0. Theo hướng cắt ngang các tia, mặt nón uốn cong như một đường tròn bán kính $r$, và đạo hàm cấp hai bằng $1/r$.
:::

::: solution exr:hder-taylor-error
1. Hàm này thuộc lớp $C^\infty$. Theo @thm:taylor-higher-order-rn với $\mathbf{a} = \mathbf{0}$, $\mathbf{h} = (x, y)$ và $k = 2$,
$$ f(x, y) - T_2(x, y) = \sum_{|\alpha| = 3} \frac{\partial^\alpha f(\mathbf{c})}{\alpha!} \, \mathbf{h}^\alpha $$
với một điểm $\mathbf{c}$ của đoạn thẳng từ $\mathbf{0}$ đến $(x, y)$. Mỗi đạo hàm riêng cấp 3 của $e^x \cos y$ là $\pm e^x \cos y$ hoặc $\pm e^x \sin y$. Tọa độ thứ nhất của $\mathbf{c}$ không vượt quá $0.1$, nên $|\partial^\alpha f(\mathbf{c})| \le e^{0.1}$. Khi đó @eq:hder-multinomial với $m = 3$ và các số $|x|$, $|y|$ cho
$$ |f(x, y) - T_2(x, y)| \le e^{0.1} \sum_{|\alpha| = 3} \frac{|x|^{\alpha_1} |y|^{\alpha_2}}{\alpha!} = \frac{e^{0.1}}{3!} (|x| + |y|)^3 . $$
2. Trên hình vuông $|x| + |y| \le 0.2$, nên cận là $1.10517 \cdot 0.008 / 6 = 0.001474 \le 0.00148$. Tại đỉnh, $f(0.1, 0.1) = 1.105171 \cdot 0.995004 = 1.099650$ và $T_2(0.1, 0.1) = 1.1$, nên sai số là $0.00035$. Cận này lớn gấp khoảng bốn lần: nó cho mọi số hạng cấp ba cùng một dấu và độ lớn lớn nhất.
:::

::: solution exr:hder-stencil-error
1. $u(\pm h, 0) = u(0, \pm h) = h^4$ và $u(\mathbf{0}) = 0$, nên thương bằng $4h^4 / h^2 = 4h^2$. Vì $\Delta u = 12x^2 + 12y^2$ bằng 0 tại gốc tọa độ, sai số là $4h^2$.
2. $u_{xxxx} = u_{yyyy} = 24$, nên $M = 24$ và $M h^2 / 6 = 4h^2$. Cận đạt được với mọi $h$, nên không có hằng số nào nhỏ hơn dùng được cho mọi hàm thuộc lớp $C^4$.
:::

::: solution exr:hder-taylor-unique
1. Viết $P = \sum_{m = 0}^k P_m$, trong đó $P_m$ là tổng các số hạng bậc $m$ của $P$. Khi đó $P(t\mathbf{v}) = \sum_m t^m P_m(\mathbf{v})$. Cố định $\mathbf{v} \ne \mathbf{0}$ và giả sử có $P_m(\mathbf{v}) \ne 0$. Cho $m_0 \le k$ là $m$ nhỏ nhất như vậy. Khi đó $P(t\mathbf{v}) / t^{m_0} \to P_{m_0}(\mathbf{v}) \ne 0$ khi $t \to 0$. Nhưng
$$ \frac{|P(t\mathbf{v})|}{|t|^{m_0}} = \frac{|P(t\mathbf{v})|}{\lVert t\mathbf{v} \rVert^k} \, \lVert \mathbf{v} \rVert^k \, |t|^{k - m_0} \to 0 , $$
vì thừa số thứ nhất dần tới 0. Mâu thuẫn này cho $P_m(\mathbf{v}) = 0$ với mọi $m$, nên $P(\mathbf{v}) = 0$ với mọi $\mathbf{v} \ne \mathbf{0}$, và $P(\mathbf{0}) = \lim P(t\mathbf{v}) = 0$. Vậy $P$ là hàm không. Các hệ số của nó là $\partial^\alpha P(\mathbf{0}) / \alpha! = 0$, nên $P$ là đa thức không.
2. Cho $T_k$ là đa thức Taylor. Theo @eq:hder-taylor-k-peano, $f(\mathbf{a} + \mathbf{h}) = T_k(\mathbf{h}) + o(\lVert \mathbf{h} \rVert^k)$. Trừ hai đẳng thức: $P - T_k$ là một đa thức bậc không quá $k$ và bằng $o(\lVert \mathbf{h} \rVert^k)$. Theo phần 1, $P = T_k$.
3. Theo N1, $e^x = p(x) + r_1(x)$ với $p(x) = 1 + x + x^2/2 + x^3/6$ và $r_1(x) = o(|x|^3)$, và $\sin y = q(y) + r_2(y)$ với $q(y) = y - y^3/6$ và $r_2(y) = o(|y|^3)$. Khi đó $e^x \sin y = pq + p r_2 + q r_1 + r_1 r_2$. Tích $pq$ bằng $P(x, y) = y + xy + \tfrac12 x^2 y - \tfrac16 y^3$ cộng các số hạng bậc 4 đến 6, là $O(\lVert \mathbf{h} \rVert^4)$. Vì $p$ và $q$ bị chặn gần 0 và $|x|, |y| \le \lVert \mathbf{h} \rVert$, ba số hạng còn lại là $o(\lVert \mathbf{h} \rVert^3)$. Vậy $e^x \sin y = P(x, y) + o(\lVert \mathbf{h} \rVert^3)$, và theo phần 2 đa thức Taylor cấp 3 là $y + xy + \tfrac12 x^2 y - \tfrac16 y^3$.
4. Cho $\mathbf{a} = \mathbf{0}$ và $\mathbf{h} \in \mathbb{R}^n$. Đoạn thẳng $[\mathbf{0}, \mathbf{h}]$ nằm trong $\mathbb{R}^n$, nên @eq:hder-taylor-k-lagrange đúng. Tổng cuối cùng của nó bằng 0, vì mọi đạo hàm riêng cấp $k + 1$ triệt tiêu. Vậy $f(\mathbf{h}) = \sum_{|\alpha| \le k} \partial^\alpha f(\mathbf{0}) \, \mathbf{h}^\alpha / \alpha!$ với mọi $\mathbf{h}$, một đa thức bậc không quá $k$.
:::

::: solution exr:hder-mean-value-property
1. Hình tròn đóng là một tập con compact của tập mở $U$, nên một hình tròn đóng lớn hơn một chút, bán kính $R' > R$, cũng nằm trong $U$. Đặt $J = (-R', R')$, $\mathbf{e}(\theta) = (\cos\theta, \sin\theta)$ và $h(r, \theta) = u(\mathbf{a} + r\mathbf{e}(\theta))$. Ở đây $\mathbf{a} + r\mathbf{e}(\theta)$ nằm trong hình tròn đóng bán kính $R'$ với $r \in J$. Theo quy tắc dây chuyền
$$ \dot h(r, \theta) = \nabla u(\mathbf{a} + r\mathbf{e}) \cdot \mathbf{e} , \qquad \ddot h(r, \theta) = \mathbf{e}^{\mathsf T} H_u(\mathbf{a} + r\mathbf{e}) \, \mathbf{e} , $$
trong đó dấu chấm là đạo hàm theo $r$. Các đạo hàm riêng cấp 2 của $u$ liên tục trên hình tròn compact bán kính $R'$, nên chúng bị chặn ở đó, và $\ddot h$ bị chặn trên $J \times [0, 2\pi]$. @lem:tech-differentiate-under cho $m'(r) = \frac{1}{2\pi} \int_0^{2\pi} \dot h(r, \theta) \, d\theta$. Áp dụng cùng bổ đề đó cho $\dot h$ thay cho $h$ cần một cận cho đạo hàm cấp ba theo $r$. Đạo hàm này là một tổng các đạo hàm riêng cấp 3 của $u$ nhân với các tích của $\cos\theta$ và $\sin\theta$, và nó bị chặn theo cùng cách đó, vì $u$ thuộc lớp $C^3$. Vậy $m''(r) = \frac{1}{2\pi} \int_0^{2\pi} \ddot h(r, \theta) \, d\theta$.
2. Trong tọa độ cực quanh $\mathbf{a}$, $v(r, \theta) = h(r, \theta)$, nên $v_r = \dot h$ và $v_{rr} = \ddot h$. Hàm $u(\mathbf{a} + \mathbf{x})$ có toán tử Laplace $\Delta u(\mathbf{a} + \mathbf{x}) = 0$, nên @eq:hder-polar-laplacian cho $\ddot h + \dot h / r + v_{\theta\theta} / r^2 = 0$ với $0 < r < R'$. Lấy tích phân theo $\theta \in [0, 2\pi]$ và chia cho $2\pi$. Số hạng cuối cho $\big( v_\theta(r, 2\pi) - v_\theta(r, 0) \big) / (2\pi r^2) = 0$, vì $v$ tuần hoàn chu kỳ $2\pi$ theo $\theta$. Vậy $m'' + m'/r = 0$, tức là $(r m')' = r m'' + m' = 0$, và $r m'(r) = C$ trên $(0, R')$ theo kết quả của N1 về hàm có đạo hàm bằng 0.
3. Cho $G$ là một cận của $\lVert \nabla u \rVert$ trên hình tròn bán kính $R$. Khi đó $|\dot h| \le G$ theo bất đẳng thức Cauchy-Schwarz, nên $|m'(r)| \le G$, và $|C| = |r m'(r)| \le rG$ với mọi $r > 0$ nhỏ. Vậy $C = 0$, $m' = 0$ trên $(0, R')$, và $m$ là hằng số ở đó. Hàm $m$ khả vi trên $J$, nên nó liên tục tại 0, và $m(0) = u(\mathbf{a})$. Do đó $m(r) = u(\mathbf{a})$ với $0 < r \le R$.
:::

::: solution exr:hder-mixed-zero
1. Cố định $x$. Hàm $y \mapsto f_x(x, y)$ có đạo hàm $f_{xy}(x, y) = 0$, nên nó là hằng: $f_x(x, y) = f_x(x, 0)$. Đặt $F(x, y) = f(x, y) - f(x, 0)$. Khi đó $F_x(x, y) = f_x(x, y) - f_x(x, 0) = 0$, nên với $y$ cố định hàm $x \mapsto F(x, y)$ là hằng, và $F(x, y) = F(0, y) = f(0, y) - f(0, 0)$. Vậy $f(x, y) = g(x) + h(y)$ với $g(x) = f(x, 0)$ và $h(y) = f(0, y) - f(0, 0)$.
2. Ánh xạ $(\xi, \eta) \mapsto (x, t)$ là tuyến tính, nên $w$ thuộc lớp $C^2$, và $\partial x / \partial \xi = \partial x / \partial \eta = \tfrac12$, $\partial t / \partial \xi = \tfrac{1}{2c}$, $\partial t / \partial \eta = -\tfrac{1}{2c}$. Theo @eq:chain-classical, $w_\xi = \tfrac12 u_x + \tfrac{1}{2c} u_t$, và lấy đạo hàm thêm lần nữa,
$$ w_{\xi\eta} = \tfrac12 \big( \tfrac12 u_{xx} - \tfrac{1}{2c} u_{xt} \big) + \tfrac{1}{2c} \big( \tfrac12 u_{tx} - \tfrac{1}{2c} u_{tt} \big) = \frac{1}{4c^2} \big( c^2 u_{xx} - u_{tt} \big) = 0 , $$
trong đó @prop:hessian-symmetric cho $u_{xt} = u_{tx}$. Theo phần 1, $w(\xi, \eta) = F(\xi) + G(\eta)$. Ánh xạ ngược là $\xi = x + ct$, $\eta = x - ct$, nên $u(x, t) = F(x + ct) + G(x - ct)$: hai sóng chuyển động sang trái và sang phải với tốc độ $c$.
:::

::: solution exr:hder-laplacian-rotation
1. Đặt $A(\mathbf{x}) = Q\mathbf{x} + \mathbf{b}$, với $J_A = Q$. Theo quy tắc dây chuyền $\nabla v(\mathbf{x})^{\mathsf T} = \nabla u(A\mathbf{x})^{\mathsf T} Q$, nên $\nabla v(\mathbf{x}) = Q^{\mathsf T} \nabla u(A\mathbf{x})$. Đây là ánh xạ $\nabla u \circ A$ theo sau bởi ánh xạ tuyến tính $Q^{\mathsf T}$. Theo @eq:hder-hessian-jacobian và lại theo quy tắc dây chuyền, $H_v(\mathbf{x}) = Q^{\mathsf T} J_{\nabla u}(A\mathbf{x}) \, Q = Q^{\mathsf T} H_u(A\mathbf{x}) \, Q$.
2. Toán tử Laplace là vết của ma trận Hesse, và $\operatorname{tr}(XY) = \operatorname{tr}(YX)$. Vậy $\Delta v(\mathbf{x}) = \operatorname{tr}(Q^{\mathsf T} H_u Q) = \operatorname{tr}(H_u Q Q^{\mathsf T}) = \operatorname{tr} H_u(A\mathbf{x}) = \Delta u(A\mathbf{x})$.
3. Đặt $Lu = u_{xx} + 2u_{yy}$, $u = x^2$, và cho $Q$ là phép quay góc $\pi/2$, $Q(x, y) = (-y, x)$. Khi đó $v(x, y) = u(-y, x) = y^2$, và $Lv = 4$, nhưng $(Lu) \circ Q = 2$.
:::

::: solution exr:hder-maximum-principle
1. $\Delta v = \Delta u + 2n\varepsilon = 2n\varepsilon > 0$ trên $U$. Tập $\overline U$ đóng và bị chặn, nên nó compact, và hàm liên tục $v$ đạt giá trị lớn nhất trên $\overline U$ tại một điểm $\mathbf{p}$. Nếu $\mathbf{p}$ thuộc $U$, nó sẽ là một cực đại địa phương của $v$ trong $U$, điều mà @prop:hder-no-interior-max loại trừ. Vậy $\mathbf{p} \in \overline U \setminus U$. Vì $U$ mở, $\overline U \setminus U = \partial U$.
2. Với $\mathbf{x} \in \overline U$,
$$ u(\mathbf{x}) \le v(\mathbf{x}) \le v(\mathbf{p}) = u(\mathbf{p}) + \varepsilon \lVert \mathbf{p} \rVert^2 \le \max_{\partial U} u + \varepsilon \rho^2 . $$
Giá trị lớn nhất trên $\partial U$ tồn tại, vì $\partial U$ đóng và bị chặn và $u$ liên tục. Cho $\varepsilon \to 0$: $\max_{\overline U} u \le \max_{\partial U} u$. Bất đẳng thức ngược lại đúng vì $\partial U \subseteq \overline U$.
3. Hàm $-u$ cũng điều hòa, nên $\max_{\overline U} (-u) = \max_{\partial U} (-u)$, và đây chính là khẳng định cho giá trị nhỏ nhất.
4. Hiệu $w$ của hai hàm liên tục trên $\overline U$, điều hòa trên $U$ và bằng 0 trên $\partial U$. Theo phần 2 và 3, giá trị lớn nhất và giá trị nhỏ nhất của nó trên $\overline U$ đều bằng 0, nên $w = 0$.

Gauss đã chứng minh năm 1840 rằng thế của các khối lượng không có cực đại và không có cực tiểu trong một miền không có khối lượng [@gauss1840]. Lập luận với $\varepsilon \lVert \mathbf{x} \rVert^2$ là chứng minh hiện đại tiêu chuẩn, như trong [@evans2010].
:::
