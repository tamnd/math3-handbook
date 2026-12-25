---
title: Lời giải
source: content/G4-manifolds/05-vector-fields-flows/solutions.md
source_hash: "298493e8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:vff-fields
1. Tại $p = (x, y, z)$, tích vô hướng $p \cdot (y, -x, 1) = xy - yx + z = z$ khác $0$ ngoài xích đạo, nên ánh xạ thứ nhất không tiếp xúc với $S^2$ tại mọi điểm. Với ánh xạ thứ hai, $p \cdot (-z, 0, x) = -xz + zx = 0$, nên nó tiếp xúc tại mọi điểm. Đó là trường $-Y$ của @ex:vff-sphere-rotation.
2. Xem như một vectơ của $\mathbb{R}^3$, $\partial/\partial u$ là $\mathbf{x}_u = \big( -(a + b\cos v)\sin u, \ (a + b\cos v)\cos u, \ 0 \big)$. Độ dài của nó là $a + b\cos v$, bằng $a + b$ trên xích đạo ngoài và $a - b$ trên xích đạo trong.
3. $Zf = -y \, \partial f/\partial x + x \, \partial f/\partial y = -y \cdot y + x \cdot x = x^2 - y^2$.
:::

::: answer chk:vff-integral-curves
1. Hệ phương trình là $x' = 1$, $y' = y$, nên $\gamma(t) = (x_0 + t, \ y_0 e^t)$ trên $\mathbb{R}$. Các đường cong là các đồ thị $y = c \, e^x$, mỗi hằng số $c$ cho một đồ thị, và đường thẳng $y = 0$ là trường hợp $c = 0$.
2. Có. Ở đây $\alpha = -3/4 = a/b$ với $a = -3$ và $b = 4$, nên theo @prop:vff-kronecker đường cong thỏa mãn $\gamma(t + 8\pi) = \gamma(t)$. Theo @exr:vff-kronecker-period, lần đầu tiên nó quay về điểm xuất phát là tại thời điểm $8\pi$.
3. Đường cong là $x(t) = -1/(1 + t)$, vì khi đó $x' = 1/(1 + t)^2 = x^2$ và $x(0) = -1$. Miền của nó là $(-1, \infty)$: khi $t \to -1$ đường cong chạy ra $-\infty$, và khi $t \to \infty$ nó tiến tới không điểm $0$ của trường.
:::

::: answer chk:vff-flows
1. Đường cong qua $x$ là $t \mapsto x + t$, chừng nào nó chưa chạm $0$. Với $x > 0$ miền là $(-x, \infty)$, và với $x < 0$ miền là $(-\infty, -x)$. Vậy $\mathcal{D} = \{ (t, x) : x \ne 0, \ x(x + t) > 0 \}$.
2. Hệ $x' = x$, $y' = 2y$ cho $\theta_t(x, y) = (e^t x, \ e^{2t} y)$ trên $\mathbb{R} \times \mathbb{R}^2$. Khi đó $\theta_s(\theta_t(x, y)) = (e^{s + t} x, \ e^{2(s + t)} y) = \theta_{s + t}(x, y)$.
3. $R_t Z(p) = R_t(-y, x, 0) = (-y\cos t - x\sin t, \ -y\sin t + x\cos t, \ 0)$. Mặt khác $R_t p = (x\cos t - y\sin t, \ x\sin t + y\cos t, \ z)$, và $Z$ tại điểm này là $\big( -(x\sin t + y\cos t), \ x\cos t - y\sin t, \ 0 \big)$. Hai vectơ bằng nhau.
:::

::: answer chk:vff-complete
1. Không. Đường cong qua $0$ giải $x' = 1 + x^2$, $x(0) = 0$, nên nó là $x(t) = \tan t$ trên $(-\pi/2, \pi/2)$, và nó rời khỏi mọi tập compact khi $t \to \pi/2$.
2. Trên $\mathbb{R}$ các đường cong là $x_0 e^t$ trên $\mathbb{R}$, nên trường là đầy đủ. Trên $(0, \infty)$ cùng các đường cong đó ở lại trong $(0, \infty)$, nên trường cũng đầy đủ ở đó. Trên $(0, 1)$ đường cong qua $x_0$ rời khoảng tại thời điểm $-\log x_0$, nên miền của nó là $(-\infty, -\log x_0)$ và trường không đầy đủ.
3. $\theta_0(x) = x$, $\theta_s(\theta_t(x)) = e^{s + t} x = \theta_{s + t}(x)$, và $(t, x) \mapsto e^t x$ trơn. Theo @prop:vff-one-parameter, trường của nó là $X_x = \frac{d}{dt}\big|_{t = 0} e^t x = x$, nên $X = x \, d/dx$.
:::

::: answer chk:vff-related
1. Theo @eq:vff-pushforward, $F_*(d/dx)$ tại $q$ là $dF(d/dx) = 2 \, d/dx$. Với $x \, d/dx$, điểm là $x = q/2$, và $dF(x \, d/dx) = 2x \, d/dx = q \, d/dx$. Vậy $F_*(x \, d/dx) = x \, d/dx$: phép co giãn không làm thay đổi trường.
2. Có. $dF_{(x, y)}$ biến $(a, b)$ thành $a$, nên nó biến $(1, y)$ thành $1$, tức là $d/dx$ tại $F(x, y)$.
3. Trên xích đạo $z = 0$, nên $\varphi_N(x, y, 0) = (x, y)$. Ảnh là đường tròn đơn vị.
:::

::: answer chk:vff-bracket
1. Với $X = (0, x)$ và $Y = (y, 0)$, @eq:vff-bracket-coordinates cho thành phần thứ nhất $X(y) - Y(0) = x$ và thành phần thứ hai $X(0) - Y(x) = -y$. Vậy $[x \, \partial/\partial y, \ y \, \partial/\partial x] = x \, \partial/\partial x - y \, \partial/\partial y$.
2. Chỉ còn lại số hạng $\partial(e^x)/\partial x = e^x$, nên móc là $e^x \, \partial/\partial y$. Từ gốc tọa độ, bốn chặng đi tới $(t, 0)$, $(t, te^t)$, $(0, te^t)$ và $(0, te^t - t)$. Độ lệch là $\big( 0, t(e^t - 1) \big) = \big( 0, t^2 + t^3/2 + \dots \big)$, và $t^2$ nhân với móc tại gốc tọa độ là $(0, t^2)$, đúng như @eq:vff-gap nói.
3. $[L_x, [L_x, L_y]] = [L_x, -L_z] = [L_z, L_x] = -L_y$. Với đồng nhất thức Jacobi, $[L_y, L_z] = -L_x$, $[L_z, L_x] = -L_y$ và $[L_x, L_y] = -L_z$ cho ba số hạng $[L_x, -L_x]$, $[L_y, -L_y]$ và $[L_z, -L_z]$, mỗi số hạng đều bằng $0$.
:::

::: answer chk:vff-canonical
1. Dùng lát cắt $x = 0$. Cách dựng cho $\psi(t, u) = \theta_t(0, u) = (t, u + t)$, với ánh xạ ngược $(x, y) \mapsto (x, y - x)$. Trong bản đồ $x^1 = x$, $x^2 = y - x$ ta có $\partial/\partial x^1 = \partial/\partial x + \partial/\partial y = X$, và bản đồ này dùng được trên toàn $\mathbb{R}^2$.
2. Tâm. Các đường cong $e^{tA}\mathbf{x}_0$ của nó là các đường tròn quanh gốc tọa độ, mỗi đường tròn đóng với chu kỳ $2\pi$. Các đường cong của điểm đẩy, điểm hút và điểm yên ngựa, trừ đường cong hằng tại gốc tọa độ, đều chạy ra vô cùng theo một chiều của thời gian.
3. Trên $(0, \infty)$ lấy $y = \log x$. Khi đó $dy(x \, d/dx) = (1/x) \cdot x = 1$, nên $x \, d/dx = d/dy$ ở đó, và $\log x$ là một bản đồ hộp dòng gần $1$ và trên toàn $(0, \infty)$.
:::

## Bài tập

::: solution exr:vff-saddle
Hệ $x' = x$, $y' = -y$ cho $\gamma(t) = (x_0 e^t, \ y_0 e^{-t})$ trên $\mathbb{R}$, và $\theta_t(x, y) = (e^t x, \ e^{-t} y)$. Khi đó $\theta_s \circ \theta_t = \theta_{s + t}$, vì $e^s e^t = e^{s + t}$. Tích $x(t) y(t) = x_0 y_0$ không đổi, nên một đường cong với $x_0 y_0 = c \ne 0$ chạy dọc một nhánh của hyperbol $xy = c$. Khi $c = 0$ đường cong nằm trên một trục. Có năm đường cong như vậy: đường cong hằng tại gốc tọa độ và bốn nửa trục mở. Hai nửa trục của trục $x$ chạy ra xa gốc tọa độ, và hai nửa trục của trục $y$ chạy vào gốc. Trường là đầy đủ, vì mọi đường cong đều xác định trên $\mathbb{R}$. Đây là điểm yên ngựa của @fig:vff-singular-points.
:::

::: solution exr:vff-circle-sine
1. $\partial_\theta$ là $(-y, x)$ tại $(x, y) = (\cos\theta, \sin\theta)$, nên $X = y \, (-y, x) = (-y^2, xy)$. Các không điểm của nó là các điểm có $y = \sin\theta = 0$, tức là $(1, 0)$ và $(-1, 0)$.
2. Trong bản đồ góc, phương trình là $\theta' = \sin\theta$. Với $\sin\theta = 2\sin(\theta/2)\cos(\theta/2)$,
$$ \frac{d}{dt} \tan\frac{\theta}{2} = \frac{\theta'}{2\cos^2(\theta/2)} = \frac{\sin(\theta/2)}{\cos(\theta/2)} = \tan\frac{\theta}{2} . $$
Vậy $\tan(\theta/2) = e^t \tan(\theta_0/2)$, và $\theta(t) = 2\arctan\big( e^t \tan(\theta_0/2) \big)$ nằm trong $(0, \pi)$ với mọi $t$.
3. Khi $t \to \infty$, $\tan(\theta/2) \to \infty$ và $\theta \to \pi$, nên đường cong tiến tới $(-1, 0)$. Khi $t \to -\infty$ nó tiến tới $(1, 0)$. Nửa đường tròn dưới cũng như vậy, với $\theta \to -\pi$ và $\theta \to 0$. Vậy cả hai nửa đường tròn mở đều chảy từ $(1, 0)$ tới $(-1, 0)$. Trường là đầy đủ, theo @thm:vff-compact-complete, và công thức cho thấy trực tiếp miền $\mathbb{R}$.
:::

::: solution exr:vff-plane-brackets
1. Cả hai trường đều tuyến tính: $X = A\mathbf{x}$ và $Y = \mathbf{x}$ với $A = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$. Theo @eq:vff-bracket-coordinates, $[X, Y] = DY \, X - DX \, Y = A\mathbf{x} - A\mathbf{x} = 0$. Theo @thm:vff-commuting-flows các dòng giao hoán: một phép quay giao hoán với phép co giãn $\mathbf{x} \mapsto e^s \mathbf{x}$.
2. Với $[\partial/\partial x, x^2 \, \partial/\partial y]$ chỉ còn lại $X^1 \, \partial Y^2/\partial x = 2x$, nên móc là $2x \, \partial/\partial y$. Với $X = (x, 0)$ và $Y = (0, x^2)$, thành phần thứ hai là $X^1 \, \partial Y^2/\partial x = 2x^2$, và thành phần thứ nhất là $-Y^2 \, \partial X^1/\partial y = 0$. Vậy $[x \, \partial/\partial x, \ x^2 \, \partial/\partial y] = 2x^2 \, \partial/\partial y$.
:::

::: solution exr:vff-linear-pushforward
Vi phân của $A$ tại mỗi điểm là $A$. Theo @eq:vff-pushforward, $(A_*X)_{\mathbf{q}} = A \, X(A^{-1}\mathbf{q}) = ABA^{-1}\mathbf{q}$. Với $A = \operatorname{diag}(2, 1)$ và ma trận quay $B$,
$$ ABA^{-1} = \begin{pmatrix} 0 & -2 \\ \frac12 & 0 \end{pmatrix} , \qquad A_*X = -2y \, \frac{\partial}{\partial x} + \frac{x}{2} \, \frac{\partial}{\partial y} . $$
Theo @prop:vff-related-flows, các đường cong của $A_*X$ là ảnh của các đường tròn $x^2 + y^2 = r^2$ qua $A$, tức là các elip $x^2 + 4y^2 = 4r^2$. Để kiểm tra, $A_*X$ tác động lên $x^2 + 4y^2$ cho $2x(-2y) + 8y(x/2) = 0$.
:::

::: solution exr:vff-stereographic-coordinate
1. Trên phần giao $\mathbf{u} \ne \mathbf{0}$, viết $s = \lVert \mathbf{u} \rVert^2$ và $\mathbf{w} = \mathbf{u}/s$. Theo công thức đổi cơ sở của Chương 2,
$$ \frac{\partial}{\partial u^1} = \frac{\partial w^1}{\partial u^1} \frac{\partial}{\partial w^1} + \frac{\partial w^2}{\partial u^1} \frac{\partial}{\partial w^2} , \qquad \frac{\partial w^1}{\partial u^1} = \frac{(u^2)^2 - (u^1)^2}{s^2} , \quad \frac{\partial w^2}{\partial u^1} = \frac{-2u^1 u^2}{s^2} . $$
Ánh xạ ngược của ánh xạ chuyển là $\mathbf{u} = \mathbf{w}/\lVert \mathbf{w} \rVert^2$, nên $u^i/s = w^i$, và $u^i u^j/s^2 = w^i w^j$. Từ đó ta được công thức.
2. Vế phải là một đa thức theo $\mathbf{w}$, nên nó là một trường trơn trên toàn miền $S^2 \setminus \{S\}$ của $\varphi_S$, với giá trị $0$ tại $\mathbf{w} = \mathbf{0}$, tức là cực bắc. Trên phần giao nó trùng với $\partial/\partial u^1$, là trường trơn trên $S^2 \setminus \{N\}$. Vậy hai trường gộp lại thành một trường trơn trên $S^2$. Trường này không có không điểm trên $S^2 \setminus \{N\}$, nơi nó là một trường tọa độ, nên không điểm duy nhất của nó là cực bắc. Theo số phức $w = w^1 + iw^2$, trường là $-w^2$. Nó có một không điểm, đúng như G3 nói rằng nó phải có ít nhất một, xem @sec:vff-link-g3.
:::

::: solution exr:vff-bracket-derivation
Theo quy tắc tích cho $Y$ rồi cho $X$,
$$ X\big( Y(fg) \big) = X(f \, Yg + g \, Yf) = (Xf)(Yg) + f \, X(Yg) + (Xg)(Yf) + g \, X(Yf) . $$
Đổi chỗ $X$ và $Y$ rồi trừ. Các số hạng $(Xf)(Yg) + (Xg)(Yf)$ xuất hiện ở cả hai và triệt tiêu, phần còn lại là $f \, [X, Y]g + g \, [X, Y]f$. Để có ví dụ, lấy $X = Y = d/dx$ trên $\mathbb{R}$ và $f = g = x$, tại điểm $0$. Khi đó $X(Y(x^2)) = 2$, còn $f(0) \, X(Yg)(0) + g(0) \, X(Yf)(0) = 0$. Vậy $X \circ Y$ không phải là một phép lấy đạo hàm: quy tắc tích không đúng vì các đạo hàm cấp hai.
:::

::: solution exr:vff-s3-frame
1. Viết $X_i = A_i \mathbf{x}$. Mỗi ma trận $A_i$ phản đối xứng và trực giao, và $A_1 A_2 = A_3$, $A_2 A_3 = A_1$, $A_3 A_1 = A_2$, như bạn có thể kiểm tra bằng phép nhân. Với $A$ phản đối xứng, $\mathbf{x} \cdot A\mathbf{x} = 0$, nên mỗi $X_i$ tiếp xúc với $S^3$, và nó trơn trên $S^3$ theo @prop:vff-restriction. Vì $A_i$ trực giao, $\lVert X_i \rVert = \lVert \mathbf{x} \rVert = 1$. Với $i \ne j$, $A_i\mathbf{x} \cdot A_j\mathbf{x} = -\mathbf{x} \cdot A_i A_j \mathbf{x}$, và $A_i A_j = \pm A_k$ phản đối xứng, nên tích này bằng $0$. Ba vectơ trực chuẩn trong không gian $3$ chiều $T_pS^3$ là một cơ sở.
2. $D(B\mathbf{x}) = B$ và $D(A\mathbf{x}) = A$, nên @eq:vff-bracket-coordinates cho $B A\mathbf{x} - A B\mathbf{x}$.
3. Chuyển vị của $A_1 A_2 = A_3$ là $A_2 A_1 = -A_3$. Vậy $[X_1, X_2] = (A_2 A_1 - A_1 A_2)\mathbf{x} = -2A_3\mathbf{x} = -2X_3$. Tương tự $[X_2, X_3] = -2X_1$ và $[X_3, X_1] = -2X_2$. Sai khác thừa số $-1$, đây là các quy tắc $[i, j] = 2k$ của các quaternion $i$, $j$, $k$, và Chương 12 gặp lại chúng như các trường bất biến trái trên $S^3$.
:::

::: solution exr:vff-linear-growth
Cho $\gamma \colon J \to \mathbb{R}^n$ là một đường cong tích phân cực đại, và giả sử $b = \sup J < \infty$. Với $0 \le t < b$, đặt $u(t) = 1 + \lVert \gamma(t) \rVert$. Từ $\gamma(t) = \gamma(0) + \int_0^t X(\gamma(r)) \, dr$,
$$ u(t) \le u(0) + C \int_0^t u(r) \, dr = U(t) . $$
Khi đó $U' = Cu \le CU$, nên $(e^{-Ct} U)' \le 0$, và $u(t) \le U(t) \le u(0) e^{Ct} \le u(0) e^{Cb}$. Vậy $\gamma(t)$ nằm trong quả cầu đóng bán kính $u(0)e^{Cb}$ với $0 \le t < b$, một tập compact. Điều này mâu thuẫn với @prop:vff-escape. Vậy $\sup J = \infty$. Trường $-X$ thỏa cùng cận đó, và các đường cong của nó là $t \mapsto \gamma(-t)$, nên cũng có $\inf J = -\infty$.
:::

::: solution exr:vff-reparametrize
1. $\tau$ trơn với $\tau' = f \circ \gamma > 0$, nên nó là một vi phôi từ $J$ lên một khoảng mở $J'$ chứa $0$. Từ $\gamma = \beta \circ \tau$ và quy tắc dây chuyền, $\gamma'(s) = \tau'(s) \, \beta'(\tau(s))$. Mặt khác $\gamma'(s) = f(\gamma(s)) \, X(\gamma(s))$. Chia cho $\tau'(s) = f(\gamma(s))$: $\beta'(\tau(s)) = X(\beta(\tau(s)))$. Vậy $\beta$ là một đường cong tích phân của $X$ trên $J'$.
2. Hàm $f = 1/\sqrt{1 + \lVert X \rVert^2}$ trơn và dương, và $\lVert fX \rVert < 1$. Vậy @exr:vff-linear-growth áp dụng được với $C = 1$, và $fX$ đầy đủ.
:::

::: solution exr:vff-cube
Giả sử $Y = g \, d/dy$ liên hệ $F$ với $d/dx$. Khi đó $g(x^3) = F'(x) = 3x^2$ với mọi $x$, nên $g(y) = 3y^{2/3}$, trong đó $y^{1/3}$ là căn bậc ba thực. Khi đó $(g(h) - g(0))/h = 3h^{-1/3}$ không bị chặn khi $h \to 0$, nên $g$ không khả vi tại $0$, và không có $Y$ trơn nào. Với $x \, d/dx$, $dF_x(x) = 3x^2 \cdot x = 3F(x)$, chính là giá trị của $3y \, d/dy$ tại $F(x)$. Các dòng là $\theta_t(x) = e^t x$ và $\psi_t(y) = e^{3t} y$, và $F(\theta_t(x)) = e^{3t} x^3 = \psi_t(F(x))$.
:::

::: solution exr:vff-projective
1. Với một hàm $h$, $f(gh')' - g(fh')' = fg'h' + fgh'' - gf'h' - gfh'' = (fg' - gf')h'$. Vậy $[X_0, X_1] = X_0$, $[X_0, X_2] = 2X_1$ và $[X_1, X_2] = (x \cdot 2x - x^2) \, d/dx = X_2$.
2. Dòng của $X_0$ là $x + t$, và dòng của $X_1$ là $e^t x$, cả hai trên $\mathbb{R} \times \mathbb{R}$. Với $X_2$, phương trình $x' = x^2$ cho
$$ \theta_t(x) = \frac{x}{1 - tx} , \qquad \mathcal{D} = \{ (t, x) : tx < 1 \} . $$
Cả ba đều có dạng $(ax + b)/(cx + d)$: các ma trận là $\begin{pmatrix} 1 & t \\ 0 & 1 \end{pmatrix}$, $\begin{pmatrix} e^t & 0 \\ 0 & 1 \end{pmatrix}$ và $\begin{pmatrix} 1 & 0 \\ -t & 1 \end{pmatrix}$.
3. $X_0$ và $X_1$ đầy đủ. $X_2$ thì không: đường cong qua $x > 0$ chỉ xác định với $t < 1/x$, như trong @fig:vff-escape. Ba trường sinh ra một đại số Lie số chiều $3$, và trên đường thẳng xạ ảnh $\mathbb{R}P^1$, nơi việc thoát ra vô cùng chỉ là đi tới một điểm, cả ba dòng đều đầy đủ.
:::

::: solution exr:vff-stereographic-x
1. Trên mặt cầu $u = x/(1 - z)$ và $v = y/(1 - z)$. Dọc theo $L_x$, đạo hàm của $x$, $y$, $z$ là $0$, $-z$, $y$, nên
$$ L_x u = \frac{xy}{(1 - z)^2} = uv , \qquad L_x v = \frac{-z(1 - z) + y^2}{(1 - z)^2} . $$
Với $s = u^2 + v^2$, $1 - z = 2/(1 + s)$, $z = (s - 1)/(s + 1)$ và $y = 2v/(1 + s)$, biểu thức thứ hai bằng $\big( -2(s - 1) + 4v^2 \big)/4 = \frac12(1 - u^2 + v^2)$. Theo @eq:vff-pushforward, đây là các thành phần của $(\varphi_N)_* L_x$. Một không điểm cần $uv = 0$ và $1 - u^2 + v^2 = 0$. Với $u = 0$ điều kiện thứ hai thành $1 + v^2 \ne 0$, nên $v = 0$ và $u = \pm 1$: các không điểm là $(\pm 1, 0)$, ảnh của $(\pm 1, 0, 0)$.
2. Dòng của $L_x$ là phép quay quanh trục $x$, nên mỗi đường cong nằm trên một mặt phẳng $x = c$. Theo mục 2 của @prop:vff-related-flows, $\varphi_N$ biến các đường cong này thành các đường cong của đẩy tiến. Trên mặt cầu $x = 2u/(1 + s)$. Với $c = 0$ điều kiện là $u = 0$. Với $c \ne 0$ điều kiện là $u^2 + v^2 - 2u/c + 1 = 0$, tức là $(u - 1/c)^2 + v^2 = 1/c^2 - 1$. Với $0 < |c| < 1$ đây là một đường tròn tâm $(1/c, 0)$, và với $c = \pm 1$ nó là không điểm $(\pm 1, 0)$.
3. Cho $g = u^2 + v^2 - 2u/c + 1$. Trường tác động lên $g$ cho $uv(2u - 2/c) + (1 - u^2 + v^2)v = v(u^2 + v^2 - 2u/c + 1) = vg$, bằng $0$ trên đường tròn $g = 0$.
:::

::: solution exr:vff-kronecker-period
1. Ánh xạ $\mathbf{x}$ của @eq:smf-torus thỏa mãn $\mathbf{x}(u, v) = \mathbf{x}(u', v')$ khi và chỉ khi $u - u'$ và $v - v'$ đều thuộc $2\pi\mathbb{Z}$. Vậy $\gamma(t + T) = \gamma(t)$ khi và chỉ khi $T = 2\pi k$ và $\alpha T = 2\pi m$ với các số nguyên $k$ và $m$. Điều kiện thứ hai nói rằng $ka/b$ là số nguyên, nên $b$ chia hết $ka$, và vì $a$ và $b$ không có ước chung, $b$ chia hết $k$. Số $T > 0$ nhỏ nhất là $2\pi b$. Trong khoảng thời gian này góc $u$ tăng thêm $2\pi b$ và $v$ tăng thêm $2\pi a$, nên đường cong đi $b$ vòng theo $u$ và $|a|$ vòng theo $v$.
2. Một chu kỳ $T \ne 0$ sẽ cho $T = 2\pi k$ và $\alpha T = 2\pi m$ với $k \ne 0$. Khi đó $\alpha = m/k$ là số hữu tỉ.
:::

::: solution exr:vff-rotation-derivative
Ở đây $\theta_t = R_t$ là ánh xạ tuyến tính, nên $d(\theta_{-t}) = R_{-t}$. Vectơ của @eq:vff-lie-derivative là
$$ R_{-t} \big( \mathbf{e}_1 \times R_t p \big) = R_{-t}\mathbf{e}_1 \times R_{-t} R_t p = (R_{-t}\mathbf{e}_1) \times p . $$
Vì $R_{-t}\mathbf{e}_1 = (\cos t, -\sin t, 0)$, đạo hàm của nó tại $t = 0$ là $-\mathbf{e}_2$, và đạo hàm của vectơ là $-\mathbf{e}_2 \times p = -L_y(p)$. @eq:vff-rotation-brackets cho $[L_z, L_x] = -L_y$, cùng một trường.
:::

::: solution exr:vff-commuting-local
Kế hoạch: chứng minh rằng $d\theta_t$ biến $Y$ thành $Y$ gần $p$, nên $\theta_t$ biến các đường cong của $\psi$ thành các đường cong của $\psi$, rồi chọn $U$ và $\varepsilon$ sao cho mọi ánh xạ đều xác định.

Thay $M$ bằng tập mở $W$, nơi $[X, Y] = 0$. Dòng của các thu hẹp lên $W$ trùng với $\theta$ và $\psi$ chừng nào các đường cong còn ở trong $W$. Theo @lem:vff-uniform-time áp dụng cho một lân cận compact, và theo tính mở của các miền của dòng trong @thm:vff-fundamental-flows, có một $\varepsilon > 0$ và các tập mở $U \subseteq U' \subseteq W$ với $p \in U$ và ba tính chất. Thứ nhất, $\psi_s(U) \subseteq U'$ với $|s| < \varepsilon$. Thứ hai, $\theta_t(q)$ xác định với $q \in U'$ và $|t| < \varepsilon$. Thứ ba, $\psi_s(\theta_t(q))$ xác định với $q \in U$ và $|s|, |t| < \varepsilon$.

Bước 1. Với $q \in U'$ và $|t| < \varepsilon$, $d(\theta_t)_q(Y_q) = Y_{\theta_t(q)}$. Đặt $V(r) = d(\theta_{-r})_{\theta_r(q)}\big( Y_{\theta_r(q)} \big)$ với $r$ nằm giữa $0$ và $t$. Phép tính trong chứng minh của @thm:vff-commuting-flows chỉ dùng đường cong $r \mapsto \theta_r(q)$, và nó cho $V' = 0$. Vậy $V(t) = V(0) = Y_q$, và áp dụng $d\theta_t$ vào đẳng thức này ta được khẳng định.

Bước 2. Cố định $q \in U$ và $|t| < \varepsilon$, và cho $\sigma(s) = \theta_t(\psi_s(q))$ với $|s| < \varepsilon$. Theo Bước 1 tại điểm $\psi_s(q) \in U'$, $\sigma'(s) = d\theta_t\big( Y_{\psi_s(q)} \big) = Y_{\sigma(s)}$. Vậy $\sigma$ là một đường cong tích phân của $Y$ xuất phát tại $\theta_t(q)$. Theo tính duy nhất trong @thm:vff-integral-curves, $\sigma(s) = \psi_s(\theta_t(q))$.
:::

::: solution exr:vff-two-parameter
Theo @thm:vff-fundamental-flows, $\hat{c}$ trơn gần $(0, 0)$, nên định lý Taylor cho
$$ \hat{c}(s, t) = \hat{p} + \sum_{1 \le k + l \le 2} \frac{s^k t^l}{k! \, l!} \, \partial_s^k \partial_t^l \hat{c}(0, 0) + O\big( (|s| + |t|)^3 \big) . $$
Vì $c(s, 0) = \psi_{-s}\psi_s(p) = p$ với mọi $s$, mọi đạo hàm $\partial_s^k \hat{c}(0, 0)$ đều bằng $0$, và vì $c(0, t) = \theta_{-t}\theta_t(p) = p$, mọi $\partial_t^l \hat{c}(0, 0)$ cũng vậy. Chỉ còn lại số hạng $st \, \partial_s \partial_t \hat{c}(0, 0)$. Đặt $s = t$: khi đó $\hat{c}(t, t) = \hat{p} + t^2 \, \partial_s \partial_t \hat{c}(0, 0) + O(t^3)$. Theo @eq:vff-gap, hệ số của $t^2$ là $[X, Y]^\wedge(\hat{p})$, nên $\partial_s \partial_t \hat{c}(0, 0) = [X, Y]^\wedge(\hat{p})$.
:::

::: solution exr:vff-linear-part
1. Trong hai bản đồ, vectơ $X_q$ có các thành phần $\hat{X}(\mathbf{x})$ và $\tilde{X}(\tau(\mathbf{x}))$, trong đó $\mathbf{x}$ là tọa độ của $q$ trong bản đồ thứ nhất. Theo công thức đổi cơ sở của Chương 2, các thành phần đổi theo ma trận Jacobi $D\tau(\mathbf{x})$.
2. Lấy đạo hàm mục 1 tại $\hat{p}$ theo quy tắc tích:
$$ D\tilde{X}(\tau(\hat{p})) \, D\tau(\hat{p}) = D^2\tau(\hat{p})\big( \hat{X}(\hat{p}), \cdot \big) + D\tau(\hat{p}) \, D\hat{X}(\hat{p}) . $$
Số hạng thứ nhất chứa $\hat{X}(\hat{p}) = \mathbf{0}$, nên nó triệt tiêu, và nhân bên phải với $D\tau(\hat{p})^{-1}$ ta được công thức. Khi $X_p \ne 0$, các đạo hàm cấp hai của $\tau$ vẫn còn trong công thức.
3. Ở đây $\tau(x) = e^x$ và $\tilde{X}(e^x) = e^x$, nên $\tilde{X}(y) = y$ và $X = y \, d/dy$. Khi đó $D\hat{X} = 0$ tại mọi điểm, nhưng $D\tilde{X} = 1$. Công thức của mục 2 sẽ cho $0$, nên nó sai, và điều đó phải xảy ra vì $X$ không có không điểm.
:::

::: solution exr:vff-lie
Lie viết một phép biến đổi vô cùng bé như một toán tử cấp một $Xf = \xi_1(x) \, \partial f/\partial x_1 + \dots + \xi_n(x) \, \partial f/\partial x_n$ [@lie1888]. Theo ngôn ngữ của ta, đó là một trường vectơ $X$, với các thành phần $\xi_i$, tác động lên hàm $f$ như trong @prop:vff-derivation. Một nhóm một tham số các phép biến đổi nhận được bằng cách tích phân hệ $dx_i/dt = \xi_i(x)$, và nó là dòng của $X$, như trong @prop:vff-one-parameter. Ngược lại, đạo hàm của nhóm tại $t = 0$ cho lại $Xf$. Với hai toán tử như vậy, ông lập $X(Yf) - Y(Xf)$, mà ông viết bằng dấu ngoặc tròn. Các đạo hàm cấp hai của $f$ triệt tiêu, như trong @def:vff-lie-bracket, nên kết quả lại là một toán tử cấp một. Điều kiện chính của ông nói rằng $r$ phép biến đổi vô cùng bé độc lập $X_1 f, \dots, X_r f$ sinh ra một nhóm $r$ tham số khi và chỉ khi móc của hai phép bất kỳ trong chúng là một tổ hợp $\sum_s c_{iks} X_s f$ với các hệ số hằng. Các hằng số $c_{iks}$ là các hằng số cấu trúc của đại số Lie, và các trường quay của @prop:vff-rotation-brackets là ví dụ với $r = 3$.
:::

::: solution exr:vff-jacobi
Jacobi muốn tích phân một phương trình đạo hàm riêng cấp một, và một hệ các phương trình như vậy, bằng cách tìm đủ nhiều hàm không đổi dọc theo các nghiệm [@jacobi1862]. Với hai toán tử tuyến tính cấp một $A(f) = \sum_i a_i \, \partial f/\partial x_i$ và $B(f) = \sum_i b_i \, \partial f/\partial x_i$, ông lập $A(B(f)) - B(A(f))$. Mỗi số hạng $a_i b_j \, \partial^2 f/\partial x_i \partial x_j$ xuất hiện ở cả hai và triệt tiêu, vì các đạo hàm riêng hỗn hợp bằng nhau, nên tổ hợp này lại là một toán tử tuyến tính cấp một. Đây là @eq:vff-bracket-coordinates. Sau đó ông chuyển sang móc Poisson $(f, g)$ của hai hàm theo các biến $x_i$ và $p_i$. Trong Mục 26, ông chứng minh rằng tổng của ba móc dạng $((f, g), h)$, lấy theo thứ tự vòng quanh, bằng $0$. Đó là @eq:vff-jacobi cho các toán tử $f \mapsto (g, f)$ xác định bởi các hàm $g$. Nó cho thấy móc của hai tích phân đầu lại là một tích phân đầu.
:::

::: solution exr:vff-compute
1. Phép thử `TestOrder` chạy phép tính này. Sai số vào khoảng $2.666 \times 10^{-5}$, $1.667 \times 10^{-6}$ và $1.042 \times 10^{-7}$ với $n = 10$, $20$ và $40$. Mỗi lần gấp đôi chia sai số cho $16.00 = 2^4$. Vậy sai số của phương pháp là $O(h^4)$ theo cỡ bước $h = t/n$, và phương pháp có bậc $4$.
2. Các giá trị của $\lVert \text{độ hở} \rVert / t^2$ vào khoảng $0.6712$, $0.6292$, $0.6067$, $0.5950$, $0.5891$ và $0.5861$. Chúng tiến tới $\lVert L_z(\mathbf{q}) \rVert = \sqrt{0.34} \approx 0.583095$, vì $[L_x, L_y] = -L_z$ theo @eq:vff-rotation-brackets. Hiệu giữa chúng và số này vào khoảng $0.088$, $0.046$, $0.024$, $0.012$, $0.006$ và $0.003$, nên chúng giảm một nửa cùng với $t$, đó là $O(t^3)$ của @eq:vff-gap sau khi chia cho $t^2$. Độ lệch chia cho $t^2$ tiến tới vectơ $-L_z(\mathbf{q}) = (y, -x, 0) = (-0.5, -0.3, 0)$; tại $t = 0.00625$ nó bằng $(-0.5022, -0.3022, -0.0006)$.
:::

::: solution exr:vff-lean
Bổ đề `VectorField.lieBracket_swap` của Mathlib chính là phát biểu này cho mọi không gian định chuẩn.

```lean
example (V W : ℝ × ℝ → ℝ × ℝ) (x : ℝ × ℝ) :
    VectorField.lieBracket ℝ V W x = - VectorField.lieBracket ℝ W V x :=
  VectorField.lieBracket_swap
```

Chứng minh của nó khai triển định nghĩa: hai vế là $DW \, V - DV \, W$ và $-(DV \, W - DW \, V)$, và chúng bằng nhau. Móc của các trường trên một đa tạp là `VectorField.mlieBracket`, được định nghĩa qua các bản đồ, và `VectorField.mlieBracket_swap` là cùng quy tắc đó trên đa tạp.
:::
