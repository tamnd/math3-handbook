---
title: Lời giải
source: content/N2-multivariable-calculus/08-inverse-implicit/solutions.md
source_hash: "918935b2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:inv-local
1. $D\mathbf{f}(x, y) = \begin{bmatrix} 1 & 1 \\ y & x \end{bmatrix}$, với định thức $x - y$. Định thức bằng không đúng trên đường thẳng $y = x$. Vì $x + y$ và $xy$ không đổi khi đổi chỗ $x$ và $y$, nên $\mathbf{f}(x, y) = \mathbf{f}(y, x)$. Mỗi hình tròn quanh một điểm $(c, c)$ chứa hai điểm $(c + t, c - t)$ và $(c - t, c + t)$ với $t > 0$ nhỏ, và $\mathbf{f}$ biến cả hai thành cùng một điểm. Vậy $\mathbf{f}$ không là đơn ánh gần $(c, c)$.
2. Theo @prop:inverse-derivative-rn, $D\mathbf{g}(\mathbf{f}(\mathbf{a})) = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}^{-1} = -\frac12 \begin{bmatrix} 4 & -2 \\ -3 & 1 \end{bmatrix} = \begin{bmatrix} -2 & 1 \\ 1.5 & -0.5 \end{bmatrix}$.
:::

::: answer chk:inv-contraction
1. Theo @prop:operator-norm-bound, $\lVert A \rVert \le (0.09 + 0.16 + 0.09)^{1/2} = \sqrt{0.34} \approx 0.583 < 1$. Vậy $\mathbf{g}$ là một ánh xạ co của $\mathbb{R}^2$, vì $\lVert \mathbf{g}(\mathbf{x}) - \mathbf{g}(\mathbf{y}) \rVert = \lVert A(\mathbf{x} - \mathbf{y}) \rVert$. Điểm bất động là nghiệm của $(I - A)\mathbf{x} = \mathbf{b}$, tức là $0.7x - 0.4y = 1$ và $0.7y = 1$. Vậy $y = \tfrac{10}{7}$ và $x = \tfrac{110}{49}$.
2. Cận là $0.5^k \cdot 2/0.5 = 4 \cdot 2^{-k}$. Cận này nhỏ hơn $10^{-3}$ khi $2^k > 4000$, tức là với $k \ge 12$.
:::

::: answer chk:inv-inverse
1. $D\mathbf{f}(x, y) = \begin{bmatrix} 1 & 2y \\ 2x & 1 \end{bmatrix}$ là ma trận đơn vị tại gốc tọa độ. Theo @thm:inverse-function có một ánh xạ ngược địa phương $\mathbf{g}$ gần $(0, 0)$, và $D\mathbf{g}(0, 0) = I$. Vậy $\mathbf{g}(0.01, 0.02) \approx (0.01, 0.02)$. Một lần hiệu chỉnh từ các phương trình $x = 0.01 - y^2$ và $y = 0.02 - x^2$ cho $(0.0096, 0.0199)$.
2. Tập $V$ phải mở, và $\mathbf{f}$ phải biến $V$ lên $W$. Ta định nghĩa $V$ bên trong quả cầu mở, và vì vậy ta cần mỗi nghiệm $\mathbf{x}$ với $\mathbf{f}(\mathbf{x})$ thuộc $W$ nằm trong quả cầu mở. Một nghiệm nằm trên mặt cầu $\lVert \mathbf{x} - \mathbf{a} \rVert = r$ sẽ bị mất.
:::

::: answer chk:inv-implicit-two
1. Với $F(x, y) = y^5 + y - x$, $F_y = 5y^4 + 1 > 0$. Với mỗi $x$, hàm $y \mapsto y^5 + y$ tăng ngặt với các giới hạn $\pm\infty$, nên nó nhận giá trị $x$ đúng một lần, tại $y = \varphi(x)$. Gần mỗi điểm của đường cong, @thm:implicit-function-two-variables cho một hàm thuộc lớp $C^1$ có đồ thị là đường cong, và hàm này trùng với $\varphi$. Vậy $\varphi$ thuộc lớp $C^1$ trên $\mathbb{R}$, và $\varphi'(2) = -F_x/F_y = 1/(5 + 1) = \tfrac16$.
2. Với $F(x, y) = e^y + xy - 1$, tại $(0, 0)$ ta có $F_x = y = 0$ và $F_y = e^y + x = 1$. Hệ số góc là $-0/1 = 0$.
:::

::: answer chk:inv-implicit
1. Với $F = xyz + \sin(x + y + z)$, tại gốc tọa độ $F_z = xy + \cos(x + y + z) = 1 \ne 0$, nên $z$ là một hàm thuộc lớp $C^1$ của $(x, y)$ gần đó. Tại đó cũng có $F_x = yz + \cos(x + y + z) = 1$ và $F_y = 1$. Vậy $\partial z / \partial x = -1$ và $\partial z / \partial y = -1$.
2. Hai ẩn là tự do, và ba ẩn là hàm của chúng: $n - m = 5 - 3 = 2$.
:::

::: answer chk:inv-level-sets
1. $\nabla F = (3x^2 - 3, \ -2y)$ bằng không tại $(\pm 1, 0)$, với $F(1, 0) = -2$ và $F(-1, 0) = 2$. Các giá trị tới hạn là $\pm 2$. Với $c \ne \pm 2$, giá trị đó là chính quy, và tập mức là một đường cong trơn tại mỗi điểm của nó.
2. $D\mathbf{F} = \begin{bmatrix} 2x & 2y & -2z \\ 0 & 0 & 1 \end{bmatrix}$ có hạng $2$ trừ khi $x = y = 0$. Một điểm với $x = y = 0$ và $\mathbf{F} = (0, \sqrt2)$ sẽ có $z = \sqrt2$ và $-z^2 = 0$, điều này không thể xảy ra. Vậy $(0, \sqrt2)$ là một giá trị chính quy. Tại $(1, 1, \sqrt2)$, hạt nhân được cho bởi $2v_1 + 2v_2 - 2\sqrt2 v_3 = 0$ và $v_3 = 0$. Không gian tiếp xúc là đường thẳng sinh bởi $(1, -1, 0)$. Tập mức là đường tròn $x^2 + y^2 = 2$ trong mặt phẳng $z = \sqrt2$.
:::

::: answer chk:inv-newton
1. $\mathbf{F}(1, 0) = (-3, -1)$ và $D\mathbf{F}(1, 0) = \begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix}$. Bước lặp giải $2s_1 = 3$, $s_2 = 1$, nên $\mathbf{x}_1 = (2.5, 1)$.
2. Một bước. Xấp xỉ affine của $A\mathbf{x} - \mathbf{b}$ chính là ánh xạ đó, nên bước thứ nhất rơi đúng vào nghiệm $A^{-1}\mathbf{b}$.
:::

## Bài tập

::: solution exr:inv-exp-map
1. $D\mathbf{f}(x, y) = \begin{bmatrix} e^x \cos y & -e^x \sin y \\ e^x \sin y & e^x \cos y \end{bmatrix}$, và $\det D\mathbf{f} = e^{2x}(\cos^2 y + \sin^2 y) = e^{2x} > 0$. Theo @thm:inverse-function, $\mathbf{f}$ là một vi phôi địa phương tại mọi điểm.
2. $\mathbf{f}(x, y + 2\pi) = \mathbf{f}(x, y)$.
3. $D\mathbf{f}(0, \pi/2) = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$, nên $D\mathbf{g}(0, 1) = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$. Để kiểm tra, gần $(0, 1)$ ánh xạ ngược là $\mathbf{g}(u, v) = (\ln \sqrt{u^2 + v^2}, \theta)$ với góc cực $\theta$ gần $\pi/2$, và các đạo hàm riêng của nó tại $(0, 1)$ khớp với kết quả trên.
:::

::: solution exr:inv-implicit-apply
1. $F_x = 3x^2 - 3y = \tfrac{27}{4} - \tfrac92 = \tfrac94$ và $F_y = 3y^2 - 3x = \tfrac94$. Vì $F_y \ne 0$, định lý áp dụng được, và $\varphi'(\tfrac32) = -1$.
2. Tại gốc tọa độ $F_x = F_y = 0$, nên định lý không cho biết gì. Thực ra đường cong, lá Descartes, tự cắt tại gốc tọa độ. Gần gốc tọa độ nó có một nhánh gần $y = x^2/3$ và một nhánh gần $x = y^2/3$. Vậy phía trên một $x > 0$ nhỏ nó có ba điểm gần gốc tọa độ, và nó không là đồ thị của một hàm của $x$.
3. $F = xe^y + y$ có $F_y = xe^y + 1 = 1$ và $F_x = e^y = 1$ tại $(0, 0)$. Vậy $\varphi'(0) = -1$.
:::

::: solution exr:inv-regular-values
1. $\nabla F = (2x, -2y)$ chỉ bằng không tại gốc tọa độ, điểm tới hạn duy nhất. Giá trị tới hạn duy nhất là $F(0, 0) = 0$, và mọi $c \ne 0$ đều là giá trị chính quy.
2. $F = 1$ là một hyperbol có hai nhánh, mở sang trái và sang phải. $F = -1$ là một hyperbol mở lên trên và xuống dưới. $F = 0$ là cặp đường thẳng $y = \pm x$. Các mức $\pm 1$ là các đường cong trơn tại mỗi điểm. Mức $0$ không trơn tại gốc tọa độ, nơi hai đường thẳng cắt nhau.
3. $\nabla F(\sqrt2, 1) = (2\sqrt2, -2)$, nên không gian tiếp xúc là $\{\mathbf{v} : 2\sqrt2 v_1 - 2v_2 = 0\}$, đường thẳng sinh bởi $(1, \sqrt2)$. Tiếp tuyến là $(\sqrt2, 1) + t(1, \sqrt2)$.
:::

::: solution exr:inv-contraction-practice
1. $D\mathbf{g}(x, y) = \tfrac14 \begin{bmatrix} 0 & -\sin y \\ \cos x & 0 \end{bmatrix}$. Với $\mathbf{h} = (h_1, h_2)$, $\lVert D\mathbf{g}\,\mathbf{h} \rVert^2 = \tfrac{1}{16}(h_2^2 \sin^2 y + h_1^2 \cos^2 x) \le \tfrac{1}{16} \lVert \mathbf{h} \rVert^2$. Vậy $\lVert D\mathbf{g} \rVert \le \tfrac14$, và theo bất đẳng thức giá trị trung bình trên tập lồi $\mathbb{R}^2$, $\mathbf{g}$ là một ánh xạ co với $L = \tfrac14$.
2. $\mathbf{x}_1 = \mathbf{g}(0, 0) = (\tfrac12, \tfrac12)$ và $\mathbf{x}_2 = \big(\tfrac14(1 + \cos 0.5), \ \tfrac14 \sin 0.5 + \tfrac12\big) \approx (0.46940, 0.61986)$. Điểm bất động xấp xỉ $(0.45493, 0.60985)$.
3. $\lVert \mathbf{x}_1 - \mathbf{x}_0 \rVert = \sqrt2/2$, nên cận là $4^{-k} (\sqrt2/2)/(3/4) \approx 0.9428 \cdot 4^{-k}$. Cận này nhỏ hơn $10^{-6}$ khi $4^k > 942809$, tức là với $k \ge 10$.
:::

::: solution exr:inv-newton-one-step
1. $\mathbf{F}(2, 0) = (0, -1)$ và $D\mathbf{F}(2, 0) = \begin{bmatrix} 4 & 0 \\ 0 & 2 \end{bmatrix}$, nên $\mathbf{s} = (0, 0.5)$ và $\mathbf{x}_1 = (2, 0.5)$, cùng điểm như khi xuất phát từ $(2, 1)$ trong @ex:inv-newton-circle.
2. $D\mathbf{F}(1, 1) = \begin{bmatrix} 2 & 2 \\ 1 & 1 \end{bmatrix}$ suy biến, nên hệ tuyến tính của @alg:newton-rn không có nghiệm duy nhất. Trên đường thẳng $y = x$, các gradient $(2x, 2y)$ và $(y, x)$ của hai thành phần song song với nhau. Vậy tại mỗi điểm của đường thẳng này, đường tròn $x^2 + y^2 = r^2$ và hyperbol $xy = c$ đi qua điểm đó tiếp xúc với nhau, và các đường không điểm của hai xấp xỉ affine song song với nhau. Chúng không gặp nhau ở đâu cả hoặc trùng nhau hoàn toàn. Đường tròn bán kính $2$ và hyperbol $xy = 1$ cắt đường thẳng $y = x$ tại hai điểm khác nhau $(\sqrt2, \sqrt2)$ và $(1, 1)$, và bốn điểm chung của chúng nằm ngoài đường thẳng này, thành từng cặp đối xứng qua nó.
:::

::: solution exr:inv-second-derivative
1. Theo @eq:inv-implicit-derivative, $\varphi'(x) = -F_x(x, \varphi(x))/F_y(x, \varphi(x))$. Vì $F$ thuộc lớp $C^2$ và $\varphi$ thuộc lớp $C^1$, vế phải thuộc lớp $C^1$ theo quy tắc dây chuyền, nên $\varphi$ thuộc lớp $C^2$. Đạo hàm của $x \mapsto F_x(x, \varphi(x))$ và $x \mapsto F_y(x, \varphi(x))$ là $F_{xx} + F_{xy}\varphi'$ và $F_{xy} + F_{yy}\varphi'$. Quy tắc đạo hàm của thương cho
$$ \varphi'' = -\frac{(F_{xx} + F_{xy}\varphi') F_y - F_x (F_{xy} + F_{yy}\varphi')}{F_y^2} . $$
Thay $\varphi' = -F_x/F_y$: tử số trở thành $(F_{xx}F_y^2 - 2F_{xy}F_xF_y + F_{yy}F_x^2)/F_y$, và ta được công thức.
2. Tại $(0.6, 0.8)$: $F_x = 1.2$, $F_y = 1.6$, $F_{xx} = F_{yy} = 2$, $F_{xy} = 0$. Công thức cho $-(2 \cdot 2.56 + 2 \cdot 1.44)/4.096 = -8/4.096 = -1.953125$. Từ $\varphi(x) = \sqrt{1 - x^2}$, $\varphi''(x) = -(1 - x^2)^{-3/2}$, và $\varphi''(0.6) = -1/0.512 = -1.953125$.
:::

::: solution exr:inv-not-c1
1. Với $x \ne 0$, $f$ khả vi theo quy tắc đạo hàm của tích và quy tắc dây chuyền. Tại $0$, $\big(f(h) - f(0)\big)/h = 1 + 2h\sin(1/h)$, và $|2h \sin(1/h)| \le 2|h| \to 0$. Vậy $f'(0) = 1$.
2. Với $x \ne 0$, $f'(x) = 1 + 4x\sin(1/x) - 2\cos(1/x)$. Tại $x = 1/(2\pi k)$, $\sin(1/x) = 0$ và $\cos(1/x) = 1$, nên $f'(x) = -1$. Tại $x = 1/((2k + 1)\pi)$, $\cos(1/x) = -1$, nên $f'(x) = 3$.
3. Giả sử $f$ là đơn ánh trên $(-\delta, \delta)$. Nó liên tục, nên nó đơn điệu ngặt ở đó (@prop:int-injective-monotone). Nếu nó tăng thì $f' \ge 0$ tại mỗi điểm của khoảng, nhưng $f'(1/(2\pi k)) = -1$ với mỗi $k$ mà $1/(2\pi k) < \delta$. Nếu nó giảm thì $f'(0) \le 0$, nhưng $f'(0) = 1$. Vậy $f$ không là đơn ánh. Giả thiết không thỏa mãn là lớp $C^1$: $f'$ nhận giá trị $-1$ tại những điểm gần $0$ tùy ý, nên nó không liên tục tại $0$.
:::

::: solution exr:inv-polar-inverse
1. $D\mathbf{P}(r, \theta) = \begin{bmatrix} \cos\theta & -r\sin\theta \\ \sin\theta & r\cos\theta \end{bmatrix}$ với định thức $r$. Ma trận Jacobi của ánh xạ ngược địa phương $(x, y) \mapsto (r, \theta)$ là ma trận nghịch đảo của nó:
$$ \begin{bmatrix} \partial r/\partial x & \partial r/\partial y \\ \partial \theta/\partial x & \partial \theta/\partial y \end{bmatrix} = \begin{bmatrix} \cos\theta & \sin\theta \\ -\sin\theta/r & \cos\theta/r \end{bmatrix} = \begin{bmatrix} x/r & y/r \\ -y/r^2 & x/r^2 \end{bmatrix} . $$
2. $\partial \sqrt{x^2 + y^2}/\partial x = x/\sqrt{x^2 + y^2} = x/r$.
3. $\partial x/\partial \theta = -r\sin\theta = -y$, nên $1/(\partial x/\partial \theta) = -1/y$, trong khi $\partial \theta/\partial x = -y/r^2$. Hai đại lượng chỉ bằng nhau khi $y^2 = r^2$, tức là $x = 0$. Hai đạo hàm riêng giữ cố định những biến khác nhau: $\partial \theta/\partial x$ giữ $y$ cố định, còn $\partial x/\partial \theta$ giữ $r$ cố định. Quy tắc của ánh xạ ngược đúng cho toàn bộ ma trận Jacobi, không đúng cho từng phần tử.
:::

::: solution exr:inv-space-curve
1. $D\mathbf{F}(1, 1, 1) = \begin{bmatrix} 2 & 2 & 2 \\ 2 & -2 & 1 \end{bmatrix}$. Hai hàng không tỉ lệ, nên hạng bằng $2$.
2. Hạt nhân được sinh bởi tích có hướng của hai hàng, $(2, 2, 2) \times (2, -2, 1) = (6, 2, -8)$, hoặc bởi $(3, 1, -4)$. Tiếp tuyến là $(1, 1, 1) + t(3, 1, -4)$.
3. Các định thức con cỡ $2 \times 2$ của các cột $(y, z)$, $(x, z)$, $(x, y)$ là $6$, $-2$ và $-8$, đều khác không. Vậy mỗi biến $x$, $y$, $z$ đều có thể dùng làm tham số. Dọc theo hướng tiếp xúc $(3, 1, -4)$, $dy/dx = \tfrac13$ và $dz/dx = -\tfrac43$. Công thức $-B^{-1}A$ với $A = \begin{bmatrix} 2 \\ 2 \end{bmatrix}$ và $B = \begin{bmatrix} 2 & 2 \\ -2 & 1 \end{bmatrix}$ cho cùng kết quả.
:::

::: solution exr:inv-one-variable
Đạo hàm $f'$ liên tục và không bao giờ bằng không, nên theo định lý giá trị trung gian nó có một dấu. Giả sử $f' > 0$. Theo định lý giá trị trung bình, $f$ tăng ngặt, nên nó là đơn ánh. Ảnh $J$ của nó là một khoảng (@cor:int-image-interval). Khoảng này không có phần tử lớn nhất, vì $f(x + 1) > f(x)$, và không có phần tử nhỏ nhất, nên $J$ mở. Ánh xạ ngược $g \colon J \to \mathbb{R}$ liên tục (@thm:continuous-inverse) và khả vi với $g'(y) = 1/f'(g(y))$ (@thm:inverse-derivative), hàm này liên tục. Vậy $f$ là một vi phôi từ $\mathbb{R}$ lên $J$.

Trong mặt phẳng, lập luận không có chỗ dựa. Dấu của $f'$ cho biết $f$ di chuyển theo chiều nào dọc theo đường thẳng, và định lý giá trị trung bình biến điều này thành một khẳng định toàn cục. Dấu của $\det D\mathbf{f}$ chỉ nói rằng $\mathbf{f}$ giữ nguyên định hướng gần mỗi điểm. Ánh xạ mũ có $\det D\mathbf{f} > 0$ ở mọi nơi, và nó quấn mỗi đường thẳng đứng quanh gốc tọa độ vô số lần.
:::

::: solution exr:inv-cusp
1. $D\mathbf{f}(x, y) = \begin{bmatrix} 1 & 0 \\ y & 3y^2 + x \end{bmatrix}$, nên $\det D\mathbf{f} = 3y^2 + x$. Định thức bằng không trên parabol $x = -3y^2$, mở sang trái.
2. $\mathbf{f}(-t^2, y) = (-t^2, \ y(y - t)(y + t))$, nên ba điểm $(-t^2, 0)$ và $(-t^2, \pm t)$ có ảnh $(-t^2, 0)$. Chúng dần tới gốc tọa độ khi $t \to 0$, nên mỗi hình tròn quanh gốc tọa độ chứa ba điểm có cùng một ảnh.
3. Nếu $\mathbf{f}(x, y) = \mathbf{f}(x', y')$, thì $x = x'$ và $y^3 + xy = y'^3 + xy'$. Với $x > 0$, hàm $y \mapsto y^3 + xy$ có đạo hàm $3y^2 + x > 0$, nên nó tăng ngặt, và $y = y'$.
:::

::: solution exr:inv-perturbation
1. Với mỗi $\mathbf{h}$, $\mathbf{h} = A^{-1}N\mathbf{h} - A^{-1}(N - A)\mathbf{h}$, nên $\lVert \mathbf{h} \rVert \le \lVert A^{-1} \rVert \, \lVert N\mathbf{h} \rVert + \theta \lVert \mathbf{h} \rVert$, và
$$ \lVert \mathbf{h} \rVert \le \frac{\lVert A^{-1} \rVert}{1 - \theta} \, \lVert N\mathbf{h} \rVert . $$
Nếu $N\mathbf{h} = \mathbf{0}$ thì $\mathbf{h} = \mathbf{0}$, nên $N$ khả nghịch (@thm:invertible-matrix). Với $\mathbf{h} = N^{-1}\mathbf{k}$, bất đẳng thức cho cận của $\lVert N^{-1} \rVert$.
2. $N^{-1} - A^{-1} = N^{-1}(A - N)A^{-1}$, như ta thấy khi nhân ra. Theo @prop:rn-operator-norm-rules và phần 1, $\lVert N^{-1} - A^{-1} \rVert \le \lVert N^{-1} \rVert \, \lVert A - N \rVert \, \lVert A^{-1} \rVert \le \lVert A^{-1} \rVert^2 \lVert N - A \rVert/(1 - \theta)$. Nếu $N \to A$, vế phải dần tới $0$, với $\theta = \tfrac12$ khi $N$ gần $A$. Vậy $N^{-1} \to A^{-1}$.
:::

::: solution exr:inv-newton-compute
1. Từ $(2, 2, 0)$ các điểm lặp hội tụ tới $(1, 2, 1)$. Từ $(2, 1, 1)$ chúng hội tụ tới khoảng $(1.94823, 0.80282, 1.24895)$, một nghiệm khác: tổng các tọa độ của nó bằng $4$, tổng bình phương bằng $6$, và $1.24895^3 \approx 1.94823$.
2. Các sai số là:

| $k$ | từ $(2, 2, 0)$ | từ $(2, 1, 1)$ |
| --- | --- | --- |
| 0 | $1.414$ | $3.218 \cdot 10^{-1}$ |
| 1 | $1.871$ | $1.683 \cdot 10^{-1}$ |
| 2 | $7.071 \cdot 10^{-1}$ | $1.706 \cdot 10^{-2}$ |
| 3 | $1.700 \cdot 10^{-1}$ | $1.969 \cdot 10^{-4}$ |
| 4 | $1.539 \cdot 10^{-2}$ | $2.577 \cdot 10^{-8}$ |
| 5 | $1.496 \cdot 10^{-4}$ | |
| 6 | $1.446 \cdot 10^{-8}$ | |

Từ $(2, 2, 0)$, bước thứ nhất làm sai số tăng lên: điểm xuất phát quá xa đối với @thm:newton-rn. Từ đó trở đi, số mũ của sai số tăng khoảng gấp đôi sau mỗi bước, và đồ thị của $\log_{10} e_k$ cong xuống giống như đồ thị trong @fig:inv-newton-rn-steps.
3. Tại $(1.5, 1.5, 1.5)$, ma trận Jacobi có các hàng $(3, 3, 3)$, $(1, 1, 1)$ và $(1, 0, -6.75)$. Hai hàng đầu tỉ lệ, nên ma trận suy biến, và hàm Go trả về lỗi của một phần tử trụ bằng không.
:::

::: solution exr:inv-from-implicit
Đặt $\mathbf{b} = \mathbf{f}(\mathbf{a})$. Ánh xạ $\mathbf{F}(\mathbf{y}, \mathbf{x}) = \mathbf{f}(\mathbf{x}) - \mathbf{y}$ thuộc lớp $C^1$ trên tập mở $\mathbb{R}^n \times U$ của $\mathbb{R}^{2n}$, với $\mathbf{F}(\mathbf{b}, \mathbf{a}) = \mathbf{0}$, và ma trận Jacobi của nó là $\begin{bmatrix} -I & D\mathbf{f}(\mathbf{x}) \end{bmatrix}$. Khối của $\mathbf{x}$ tại $(\mathbf{b}, \mathbf{a})$ là $D\mathbf{f}(\mathbf{a})$, khả nghịch. Theo @thm:implicit-function, có một tập mở $V'$ của $\mathbb{R}^n$ với $\mathbf{b} \in V'$, một tập mở $W'$ với $(\mathbf{b}, \mathbf{a}) \in W'$, và một ánh xạ $\boldsymbol{\varphi} \colon V' \to \mathbb{R}^n$ thuộc lớp $C^1$ với
$$ \{ (\mathbf{y}, \mathbf{x}) \in W' : \mathbf{f}(\mathbf{x}) = \mathbf{y} \} = \{ (\mathbf{y}, \boldsymbol{\varphi}(\mathbf{y})) : \mathbf{y} \in V' \} . $$
Đặt $V = \{\mathbf{x} \in U : (\mathbf{f}(\mathbf{x}), \mathbf{x}) \in W'\}$ và $W = V'$. Tập $V$ mở, vì nó là nghịch ảnh của $W'$ qua ánh xạ liên tục $\mathbf{x} \mapsto (\mathbf{f}(\mathbf{x}), \mathbf{x})$ trên $U$, và nó chứa $\mathbf{a}$.

Với $\mathbf{x}$ thuộc $V$, điểm $(\mathbf{f}(\mathbf{x}), \mathbf{x})$ nằm trong tập ở vế trái, nên $\mathbf{f}(\mathbf{x}) \in V'$ và $\mathbf{x} = \boldsymbol{\varphi}(\mathbf{f}(\mathbf{x}))$. Vậy $\mathbf{f}$ là đơn ánh trên $V$, và $\mathbf{f}(V) \subseteq W$. Với $\mathbf{y}$ thuộc $W$, điểm $(\mathbf{y}, \boldsymbol{\varphi}(\mathbf{y}))$ nằm trong $W'$ và $\mathbf{f}(\boldsymbol{\varphi}(\mathbf{y})) = \mathbf{y}$. Vậy $\boldsymbol{\varphi}(\mathbf{y})$ nằm trong $V$, và $\mathbf{y} = \mathbf{f}(\boldsymbol{\varphi}(\mathbf{y}))$ nằm trong $\mathbf{f}(V)$. Vậy $\mathbf{f}$ biến $V$ một đối một lên $W$, với ánh xạ ngược $\boldsymbol{\varphi}$ thuộc lớp $C^1$. Công thức @eq:inv-implicit-jacobian cho $D\boldsymbol{\varphi}(\mathbf{y}) = -D\mathbf{f}(\mathbf{x})^{-1}(-I) = D\mathbf{f}(\mathbf{x})^{-1}$ với $\mathbf{x} = \boldsymbol{\varphi}(\mathbf{y})$, như trong @eq:inv-ift-derivative. Vậy hai định lý tương đương: mỗi định lý suy ra từ định lý kia.
:::

::: solution exr:inv-system-near
1. Theo thứ tự $(x, y, z, u)$, ma trận Jacobi tại gốc tọa độ là $\begin{bmatrix} 1 & 1 & 1 & 0 \\ 1 & -1 & 1 & 1 \end{bmatrix}$. Khối của $(x, y)$ là $B = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$ với $\det B = -2$, và khối của $(z, u)$ là $A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \end{bmatrix}$. Với $B^{-1} = \tfrac12 \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$,
$$ -B^{-1}A = -\frac12 \begin{bmatrix} 2 & 1 \\ 0 & -1 \end{bmatrix} = \begin{bmatrix} -1 & -\tfrac12 \\ 0 & \tfrac12 \end{bmatrix} . $$
Vậy $\partial x/\partial z = -1$, $\partial x/\partial u = -\tfrac12$, $\partial y/\partial z = 0$ và $\partial y/\partial u = \tfrac12$.
2. Ước lượng là $x \approx -0.1 - 0.1 = -0.2$ và $y \approx 0.1$. Hệ tuyến tính theo $x$ và $y$: tổng và hiệu của hai phương trình cho $x = -\tfrac12(2z + u + u^2 + z^3) = -0.2205$ và $y = \tfrac12(u - u^2 + z^3) = 0.0805$.
3. Các cột là $(1, 1)$ của $x$, $(1, -1)$ của $y$, $(1, 1)$ của $z$ và $(0, 1)$ của $u$. Mỗi cặp cột tạo thành một ma trận khả nghịch, trừ cặp của $x$ và $z$, hai cột này bằng nhau. Vậy định lý áp dụng cho mọi cặp trừ $(x, z)$. Giả sử $x = \psi_1(y, u)$ và $z = \psi_2(y, u)$ thuộc lớp $C^1$ gần gốc tọa độ, với $\psi_1(0, 0) = \psi_2(0, 0) = 0$, và là nghiệm của hệ. Lấy đạo hàm cả hai phương trình theo $y$ tại gốc tọa độ, nơi $z = 0$:
$$ \partial_y \psi_1 + 1 + \partial_y \psi_2 = 0, \qquad \partial_y \psi_1 - 1 + \partial_y \psi_2 = 0 . $$
Trừ hai phương trình cho $2 = 0$, mâu thuẫn. Vậy không có các hàm như vậy.
:::

::: solution exr:inv-global-lipschitz
1. Cố định $\mathbf{y}$. Phương trình $\mathbf{f}(\mathbf{x}) = \mathbf{y}$ có nghĩa là $\mathbf{x} = \mathbf{y} - \mathbf{g}(\mathbf{x})$. Ánh xạ $\mathbf{x} \mapsto \mathbf{y} - \mathbf{g}(\mathbf{x})$ là một ánh xạ co của tập đóng $\mathbb{R}^n$ với hằng số $L$, nên theo @thm:contraction-rn nó có đúng một điểm bất động. Vậy $\mathbf{f}$ là một song ánh. Với mọi $\mathbf{x}, \mathbf{x}'$,
$$ \lVert \mathbf{x} - \mathbf{x}' \rVert \le \lVert \mathbf{f}(\mathbf{x}) - \mathbf{f}(\mathbf{x}') \rVert + \lVert \mathbf{g}(\mathbf{x}) - \mathbf{g}(\mathbf{x}') \rVert \le \lVert \mathbf{f}(\mathbf{x}) - \mathbf{f}(\mathbf{x}') \rVert + L \lVert \mathbf{x} - \mathbf{x}' \rVert , $$
nên $\lVert \mathbf{x} - \mathbf{x}' \rVert \le \lVert \mathbf{f}(\mathbf{x}) - \mathbf{f}(\mathbf{x}') \rVert/(1 - L)$. Với $\mathbf{x} = \mathbf{f}^{-1}(\mathbf{y})$ và $\mathbf{x}' = \mathbf{f}^{-1}(\mathbf{y}')$, đây là điều cần chứng minh.
2. Với mỗi $\mathbf{h}$, $D\mathbf{g}(\mathbf{x})\mathbf{h}$ là giới hạn của $\big(\mathbf{g}(\mathbf{x} + t\mathbf{h}) - \mathbf{g}(\mathbf{x})\big)/t$ khi $t \to 0^+$, và các thương này có chuẩn không quá $L\lVert \mathbf{h} \rVert$. Vậy $\lVert D\mathbf{g}(\mathbf{x}) \rVert \le L$. Nếu $D\mathbf{f}(\mathbf{x})\mathbf{h} = \mathbf{h} + D\mathbf{g}(\mathbf{x})\mathbf{h} = \mathbf{0}$, thì $\lVert \mathbf{h} \rVert \le L\lVert \mathbf{h} \rVert$, nên $\mathbf{h} = \mathbf{0}$, và $D\mathbf{f}(\mathbf{x})$ khả nghịch. Theo @thm:inverse-function, mỗi điểm $\mathbf{x}$ có một tập mở $V$ quanh nó, mà $\mathbf{f}$ biến lên một tập mở $W$ với ánh xạ ngược thuộc lớp $C^1$. Vì $\mathbf{f}$ là đơn ánh trên $\mathbb{R}^n$, ánh xạ ngược địa phương này là thu hẹp của $\mathbf{f}^{-1}$ lên $W$. Vậy $\mathbf{f}^{-1}$ có các đạo hàm riêng liên tục gần mỗi điểm, và $\mathbf{f}$ là một vi phôi từ $\mathbb{R}^n$ lên $\mathbb{R}^n$.
:::

::: solution exr:inv-open-map
Cho $O \subseteq U$ mở và $\mathbf{a} \in O$, với $\mathbf{c} = \mathbf{F}(\mathbf{a})$. Ta tìm một quả cầu quanh $\mathbf{c}$ nằm trong $\mathbf{F}(O)$. Nếu $m = n$, ma trận $D\mathbf{F}(\mathbf{a})$ khả nghịch, và @thm:inverse-function áp dụng cho $\mathbf{F}$ trên $O$ cho một tập mở $W \subseteq \mathbf{F}(O)$ chứa $\mathbf{c}$.

Cho $m < n$. Đánh số lại các tọa độ sao cho $m$ cột cuối của $D\mathbf{F}(\mathbf{a})$ tạo thành một ma trận khả nghịch, và viết $\mathbf{a} = (\mathbf{b}, \mathbf{a}_2)$. Như trong chứng minh của @thm:implicit-function, ánh xạ $\mathbf{G}(\mathbf{u}, \mathbf{w}) = (\mathbf{u}, \mathbf{F}(\mathbf{u}, \mathbf{w}))$ trên $O$ có ma trận Jacobi khả nghịch tại $\mathbf{a}$. Vậy nó biến một tập mở $W_0 \subseteq O$ với $\mathbf{a} \in W_0$ lên một tập mở $W'$ chứa $(\mathbf{b}, \mathbf{c})$. Chọn $\varepsilon > 0$ với $B((\mathbf{b}, \mathbf{c}), \varepsilon) \subseteq W'$. Với $\mathbf{z}$ thuộc $\mathbb{R}^m$ mà $\lVert \mathbf{z} - \mathbf{c} \rVert < \varepsilon$, điểm $(\mathbf{b}, \mathbf{z})$ nằm trong quả cầu này, nên $(\mathbf{b}, \mathbf{z}) = \mathbf{G}(\mathbf{x})$ với một $\mathbf{x}$ nào đó thuộc $W_0$, và khi đó $\mathbf{z} = \mathbf{F}(\mathbf{x})$. Vậy quả cầu $B(\mathbf{c}, \varepsilon)$ nằm trong $\mathbf{F}(O)$. Vì $\mathbf{a}$ là một điểm bất kỳ của $O$, tập $\mathbf{F}(O)$ mở.
:::

::: solution exr:inv-kantorovich
1. Đặt $\mathbf{d} = \mathbf{y} - \mathbf{x}$ và $\mathbf{R} = \mathbf{F}(\mathbf{y}) - \mathbf{F}(\mathbf{x}) - D\mathbf{F}(\mathbf{x})\mathbf{d}$. Nếu $\mathbf{R} = \mathbf{0}$ thì không có gì phải chứng minh. Nếu không, đặt $\mathbf{w} = \mathbf{R}/\lVert \mathbf{R} \rVert$. Đoạn thẳng từ $\mathbf{x}$ đến $\mathbf{y}$ nằm trong tập lồi $\bar B$. Theo quy tắc dây chuyền, $\psi'(t) = \mathbf{w} \cdot \big(D\mathbf{F}(\mathbf{x} + t\mathbf{d}) - D\mathbf{F}(\mathbf{x})\big)\mathbf{d}$, hàm này liên tục, và theo bất đẳng thức Cauchy-Schwarz $|\psi'(t)| \le \gamma t \lVert \mathbf{d} \rVert^2$. Vậy
$$ \lVert \mathbf{R} \rVert = \psi(1) - \psi(0) = \int_0^1 \psi'(t) \, dt \le \int_0^1 \gamma t \lVert \mathbf{d} \rVert^2 \, dt = \frac{\gamma}{2} \lVert \mathbf{d} \rVert^2 . $$
2. $\lVert D\mathbf{F}(\mathbf{x}_0)^{-1} \rVert \, \lVert D\mathbf{F}(\mathbf{x}) - D\mathbf{F}(\mathbf{x}_0) \rVert \le \beta\gamma t = Kt < 1$. @exr:inv-perturbation với $A = D\mathbf{F}(\mathbf{x}_0)$ và $\theta = Kt$ cho điều cần chứng minh.
3. Các nghiệm của $p$ là $(1 \pm \sqrt{1 - 2h})/K$, nên $0 < t^* \le 1/K$, và $p'(t) = Kt - 1 < 0$ với $t < 1/K$. Cho $t_k < t^*$. Khi đó $p(t_k) > p(t^*) = 0$, vì $p$ giảm trên $[t_k, t^*]$, và $p'(t_k) < 0$, nên $t_{k+1} = t_k - p(t_k)/p'(t_k) > t_k$. Tiếp tuyến $\ell(t) = p(t_k) + p'(t_k)(t - t_k)$ thỏa mãn $p(t) - \ell(t) = \tfrac{K}{2}(t - t_k)^2$, nên $\ell(t^*) < p(t^*) = 0$. Vì $\ell$ giảm và $\ell(t_{k+1}) = 0$, ta được $t_{k+1} < t^*$. Vậy $(t_k)$ tăng và bị chặn bởi $t^*$, và nó có một giới hạn $s \le t^*$. Từ $p(t_k) = (t_{k+1} - t_k)(1 - Kt_k)$ và $t_{k+1} - t_k \to 0$ ta được $p(s) = 0$, nên $s = t^*$, nghiệm nhỏ hơn. Lưu ý thêm đẳng thức $p(t_{k+1}) = p(t_{k+1}) - p(t_k) - p'(t_k)(t_{k+1} - t_k) = \tfrac{K}{2}(t_{k+1} - t_k)^2$.
4. Ta có $t_1 = \eta$ và $\lVert \mathbf{x}_1 - \mathbf{x}_0 \rVert = \lVert D\mathbf{F}(\mathbf{x}_0)^{-1}\mathbf{F}(\mathbf{x}_0) \rVert \le \eta$, nên các khẳng định đúng với $k = 0$ và $\mathbf{x}_1$ nằm trong $\bar B$. Giả sử chúng đúng đến $\mathbf{x}_k$ với $k \ge 1$. Vì $\lVert \mathbf{x}_k - \mathbf{x}_0 \rVert \le t_k < t^* \le 1/K$, phần 2 cho $D\mathbf{F}(\mathbf{x}_k)$ khả nghịch với $\lVert D\mathbf{F}(\mathbf{x}_k)^{-1} \rVert \le \beta/(1 - Kt_k)$, nên $\mathbf{x}_{k+1}$ được xác định. Bước Newton từ $\mathbf{x}_{k-1}$ cho $\mathbf{F}(\mathbf{x}_{k-1}) + D\mathbf{F}(\mathbf{x}_{k-1})(\mathbf{x}_k - \mathbf{x}_{k-1}) = \mathbf{0}$, nên theo phần 1
$$ \lVert \mathbf{F}(\mathbf{x}_k) \rVert = \lVert \mathbf{F}(\mathbf{x}_k) - \mathbf{F}(\mathbf{x}_{k-1}) - D\mathbf{F}(\mathbf{x}_{k-1})(\mathbf{x}_k - \mathbf{x}_{k-1}) \rVert \le \frac{\gamma}{2}(t_k - t_{k-1})^2 . $$
Khi đó, với đẳng thức của phần 3,
$$ \lVert \mathbf{x}_{k+1} - \mathbf{x}_k \rVert \le \frac{\beta}{1 - Kt_k} \cdot \frac{\gamma}{2} (t_k - t_{k-1})^2 = \frac{p(t_k)}{1 - Kt_k} = t_{k+1} - t_k , $$
và $\lVert \mathbf{x}_{k+1} - \mathbf{x}_0 \rVert \le \lVert \mathbf{x}_{k+1} - \mathbf{x}_k \rVert + \lVert \mathbf{x}_k - \mathbf{x}_0 \rVert \le t_{k+1}$.
5. Với $j > k$, $\lVert \mathbf{x}_j - \mathbf{x}_k \rVert \le t_j - t_k \le t^* - t_k \to 0$, nên $(\mathbf{x}_k)$ là một dãy Cauchy. Nó hội tụ tới một điểm $\mathbf{p}$ (@prop:top-cauchy-complete), nằm trong quả cầu đóng $\bar B$, với $\lVert \mathbf{p} - \mathbf{x}_k \rVert \le t^* - t_k$. Theo phần 4, $\lVert \mathbf{F}(\mathbf{x}_k) \rVert \le \tfrac{\gamma}{2}(t_k - t_{k-1})^2 \to 0$, và $\mathbf{F}$ liên tục, nên $\mathbf{F}(\mathbf{p}) = \mathbf{0}$.
:::
