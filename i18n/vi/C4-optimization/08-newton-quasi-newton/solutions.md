---
title: "Lời giải"
source: content/C4-optimization/08-newton-quasi-newton/solutions.md
source_hash: "fdcab9a8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:qnwt-newton
Ở đây $\nabla f(x, y) = (4x^3, 2y)$ và $\nabla^2 f(x, y) = \operatorname{diag}(12x^2, 2)$. Tại $(1, 1)$ gradient là $(4, 2)$ và ma trận Hesse là $\operatorname{diag}(12, 2)$, nên bước Newton là $p = (-\frac{4}{12}, -\frac22) = (-\frac13, -1)$ và $x_1 = (\frac23, 0)$. Tại một điểm $(x, 0)$ với $x \ne 0$, bước theo tọa độ thứ nhất là $-4x^3 / (12x^2) = -\frac{x}{3}$, và tọa độ thứ hai giữ nguyên $0$. Vậy $x_{k+1} = \frac23 x_k$ và $x_k = ((\frac23)^k, 0)$ với $k \ge 1$. Sai số $\lVert x_k - 0 \rVert = (\frac23)^k$ giảm theo hệ số cố định $\frac23$ ở mỗi bước: sự hội tụ là tuyến tính, không phải bậc hai. Ma trận Hesse Lipschitz trên mỗi hình cầu, nên giả thiết đó đúng. Giả thiết bị vi phạm là $\nabla^2 f(x^*) \succeq \mu I$ với $\mu > 0$: ở đây $\nabla^2 f(0) = \operatorname{diag}(0, 2)$ suy biến. Theo tọa độ thứ nhất, mô hình được khớp với $x^4$, có độ cong tiến về không tại điểm cực tiểu, và mỗi bước chỉ đi được một phần ba quãng đường.
:::

::: answer chk:qnwt-damped
Ở đây $f'(x) = 1 - \frac1x$ và $f''(x) = \frac{1}{x^2}$. Tại $x_0 = 3$ ta có $f'(3) = \frac23$ và $f''(3) = \frac19$, nên bước Newton là $p = -f'(3) / f''(3) = -6$, và $\lambda(x_0)^2 = f'(3)^2 / f''(3) = \frac49 \cdot 9 = 4$, nên $\lambda(x_0) = 2$. Tìm kiếm quay lui bắt đầu với $t = 1$, tại điểm $3 - 6 = -3$, nơi $f = +\infty$, nên phép thử thất bại. Bước $t = \frac12$ cho điểm $0$, nơi lại có $f = +\infty$. Bước $t = \frac14$ cho $x_1 = \frac32$. Phép thử đòi $f(\frac32) \le f(3) - \alpha t \lambda^2 = f(3) - \frac14 \cdot \frac14 \cdot 4 = f(3) - \frac14$. Vì $f(3) = 3 - \log 3 \approx 1.901388$ và $f(\frac32) = \frac32 - \log \frac32 \approx 1.094535 \le 1.651388$, phép tìm kiếm theo đường chấp nhận $t = \frac14$. Tại $x_1 = \frac32$ ta có $f'(x_1) = \frac13$ và $f''(x_1) = \frac49$, nên $\lambda(x_1)^2 = \frac19 \cdot \frac94 = \frac14$ và $\frac12 \lambda(x_1)^2 = 0.125$. Điểm cực tiểu là $x^* = 1$ với $f^* = 1$, nên khoảng cách giá trị thực là $f(x_1) - f^* \approx 0.094535$. Ước lượng $\frac12 \lambda^2$ lớn hơn khoảng $30$ phần trăm, nhưng có đúng cỡ. Nó không tốn gì thêm ngoài chính bước Newton, và không cần giá trị của $f^*$.
:::

::: answer chk:qnwt-modified
Ở đây $g = (-1.5, -2)$, $\lVert g \rVert = 2.5$ và $B = \operatorname{diag}(1, 4)$. Vì $\lVert p^U \rVert = 0.856 \ge 0.5 = \Delta$, đường dogleg lấy điểm Cauchy $p^C = -0.5 \, g / 2.5 = (0.3, 0.4)$. Giá trị mô hình của nó là $g^{\mathsf T} p^C + \frac12 (p^C)^{\mathsf T} B p^C = -1.25 + 0.365 = -0.885$. Mức giảm $0.885$ lớn hơn cận $\frac12 \cdot 2.5 \cdot \min(0.5, 2.5/4) = 0.625$ của @eq:qnwt-cauchy-decrease.
:::

::: answer chk:qnwt-bfgs
Theo @eq:qnwt-bfgs-b, $b_{k+1} = 2 - 4/2 + 9/3 = 3 = y_k / s_k$. Theo @eq:qnwt-bfgs-h với $\sigma_k = \frac13$ và $h_k = \frac12$, $h_{k+1} = (1 - 1)^2 \cdot \frac12 + \frac13 = \frac13 = 1 / b_{k+1}$. Nếu $y_k = -1$ thì $b_{k+1} = 2 - 2 - 1 = -1 < 0$: bước tiếp theo $-f'(x_{k+1}) / b_{k+1}$ đi lên dốc. Điều kiện độ cong @eq:qnwt-curvature cho $s_k y_k > 0$ và ngăn điều đó.
:::

::: answer chk:qnwt-lbfgs
Ở đây $\sigma_1 = \frac12$ và $\gamma = 2/5$. Vòng lặp thứ nhất cho $a_1 = \frac12 s_1^{\mathsf T} g = \frac12$ và $q_0 = (1, 1) - \frac12 (2, 1) = (0, \frac12)$. Khi đó $r_0 = (0, 0.2)$, $\sigma_1 y_1^{\mathsf T} r_0 = 0.1$ và $r_1 = (0, 0.2) + 0.4 \, (1, 0) = (0.4, 0.2)$. Viết tường minh, $V = I - \sigma_1 y_1 s_1^{\mathsf T}$ có các hàng $(0, 0)$ và $(-\frac12, 1)$, và $H = 0.4 \, V^{\mathsf T} V + \frac12 s_1 s_1^{\mathsf T}$ có các hàng $(0.6, -0.2)$ và $(-0.2, 0.4)$. Vậy $H g = (0.4, 0.2) = r_1$, và $H y_1 = (1, 0) = s_1$ như phương trình cát tuyến đòi hỏi.
:::

::: answer chk:qnwt-gauss-newton
Tại $x_0 = 1$, $r = (-3, -1)$ và $J = (2, 1)^{\mathsf T}$, nên $J^{\mathsf T} J = 5$ và $J^{\mathsf T} r = -7$. Bước Gauss-Newton là $d = 7/5$ và cho $x_1 = 2.4$, với $f = \frac12 (1.76^2 + 0.4^2) = 1.6288$. Bước Levenberg-Marquardt là $d = 7/(5 + 5) = 0.7$ và cho $x_1 = 1.7$, với $f = \frac12 (1.11^2 + 0.3^2) = 0.66105$. Cả hai đều hạ $f(1) = 5$, và ở đây bước ngắn hơn hạ nhiều hơn, vì bước Gauss-Newton vượt quá $x^* = 2$. Tại $x^* = 2$ phần dư bằng không, nên $\nu = 0$ trong @thm:qnwt-gauss-newton, và sự hội tụ là bậc hai.
:::

::: answer chk:qnwt-link-systems
Ở đây $f'(x) = x^3 - 1$ và $f''(x) = 3x^2$, với điểm cực tiểu $x^* = 1$. Cát tuyến của $f'$ qua $f'(2) = 7$ và $f'(1.5) = 2.375$ có hệ số góc $9.25$, nên $x_2 = 1.5 - 2.375/9.25 \approx 1.2432$. Bước Newton từ $1.5$ dùng $f''(1.5) = 6.75$ và cho $1.5 - 2.375/6.75 \approx 1.1481$, gần $1$ hơn. Một ma trận BFGS đặc với $n = 10^5$ có $n^2 = 10^{10}$ phần tử, tức $8 \cdot 10^{10}$ byte hay $80$ GB (một nửa nếu dùng tính đối xứng). L-BFGS với $m = 10$ lưu $2mn = 2 \cdot 10^6$ số, tức $16$ MB.
:::

## Bài tập

::: solution exr:qnwt-one-step
Ở đây $f'(x) = 4x^3 - 3$ và $f''(x) = 12x^2$, nên $x_1 = 1 - 1/12 = 11/12 \approx 0.91667$. Điểm cực tiểu là $x^* = (3/4)^{1/3} \approx 0.90856$, và sai số giảm từ $0.091$ xuống $0.0081$. Giá trị giảm từ $f(1) = -2$ xuống $f(11/12) = 14641/20736 - 11/4 \approx -2.04393$, gần $f^* \approx -2.04426$. Từ $x_0 = 0$ ta có $f''(0) = 0$: mô hình là tuyến tính, không có điểm cực tiểu, và bước Newton không xác định. Từ $x_0 = -1$ các điểm lặp là $-5/12$, $1.1622$, $0.9599$, $0.91126$, $0.90857$. Gần $0$ độ cong $12x^2$ nhỏ, nên bước thứ hai dài. Sau đó sự hội tụ là bậc hai.
:::

::: solution exr:qnwt-quadratic-one-step
Ở đây $\nabla f(x) = Ax - b$ và $\nabla^2 f(x) = A$. Vậy $x_1 = x_0 - A^{-1}(A x_0 - b) = A^{-1} b = x^*$. Các cận dưới của Chương 7 đúng cho các phương pháp thuộc mô hình @def:nest-first-order-model, có các điểm lặp nằm trong $x_0$ cộng bao tuyến tính của các gradient cho tới lúc đó. Bước Newton áp dụng $A^{-1}$, mà nói chung không nằm trong bao tuyến tính đó. Nó tốn một phép phân tích khoảng $n^3/3$ phép toán dấu phẩy động, nên một bước như vậy không so sánh được với một bước gradient.
:::

::: solution exr:qnwt-decrement-quadratic
Theo @def:qnwt-decrement, $\lambda(x)^2 = (Ax - b)^{\mathsf T} A^{-1} (Ax - b) = \lVert Ax - b \rVert_{A^{-1}}^2$. Vì $Ax - b = A(x - x^*)$, đại lượng này bằng $(x - x^*)^{\mathsf T} A (x - x^*)$. Ngoài ra $f(x) - f^* = \frac12 (x - x^*)^{\mathsf T} A (x - x^*)$, vì $f(x) = f^* + \frac12 (x - x^*)^{\mathsf T} A (x - x^*)$ với một hàm bậc hai có điểm cực tiểu $x^*$. Vậy $\lambda(x)^2/2 = f(x) - f^*$: mô hình là chính xác.
:::

::: solution exr:qnwt-sqrt-diverge
Ta có $f'(x) = x (1 + x^2)^{-1/2}$ và $f''(x) = (1 + x^2)^{-3/2}$, nên $x - f'(x)/f''(x) = x - x(1 + x^2) = -x^3$. Do đó $\lvert x_k \rvert = \lvert x_0 \rvert^{3^k}$. Với $\lvert x_0 \rvert < 1$ các điểm lặp hội tụ về $x^* = 0$ với bậc $3$, vì $\lvert x_{k+1} \rvert = \lvert x_k \rvert^3$. Với $\lvert x_0 \rvert = 1$ chúng đi theo chu trình giữa $1$ và $-1$, và với $\lvert x_0 \rvert > 1$ chúng phân kỳ.

Từ $x_0 = 2$ bước Newton là $p = -2 - 8 = -10$ và $\lambda^2 = -f'(2) p = 20/\sqrt5 \approx 8.944$, với $f(2) = \sqrt5 \approx 2.236$. Phép tìm kiếm theo đường loại $t = 1$ ($f(-8) \approx 8.06$) và $t = \frac12$ ($f(-3) \approx 3.16 > 2.236 - 1.118$). Nó chấp nhận $t = \frac14$: $f(-0.5) \approx 1.118 \le 2.236 - 0.559$. Từ $-0.5$ bước đầy đủ tới $0.125$ qua được phép thử, và các bước đầy đủ sau đó cũng vậy. Sau đó các điểm lặp hội tụ với bậc $3$. Hàm này lồi nhưng không lồi mạnh trên $\mathbb{R}$, nên @thm:qnwt-damped không áp dụng được; dù vậy phép tìm kiếm theo đường vẫn hoạt động.
:::

::: solution exr:qnwt-bfgs-positive-b
Viết $B = B_k$, $s = s_k$, $y = y_k$. Với $z \ne 0$, @eq:qnwt-bfgs-b cho
$$ z^{\mathsf T} B_{k+1} z = \Bigl( z^{\mathsf T} B z - \frac{(s^{\mathsf T} B z)^2}{s^{\mathsf T} B s} \Bigr) + \frac{(y^{\mathsf T} z)^2}{y^{\mathsf T} s} . $$
Theo bất đẳng thức Cauchy-Schwarz cho $\langle u, v \rangle = u^{\mathsf T} B v$, $(s^{\mathsf T} B z)^2 \le (s^{\mathsf T} B s)(z^{\mathsf T} B z)$. Vậy biểu thức trong ngoặc ít nhất bằng $0$, và nó bằng $0$ chỉ khi $z = c s$ với $c \ne 0$. Trong trường hợp đó số hạng cuối là $c^2 (y^{\mathsf T} s)^2 / (y^{\mathsf T} s) = c^2 y^{\mathsf T} s > 0$. Trong trường hợp còn lại số hạng cuối ít nhất bằng $0$ và biểu thức trong ngoặc dương. Vậy $z^{\mathsf T} B_{k+1} z > 0$. Ngược lại, nếu $B_{k+1}$ xác định dương và $B_{k+1} s = y$ với $s \ne 0$, thì $s^{\mathsf T} y = s^{\mathsf T} B_{k+1} s > 0$.
:::

::: solution exr:qnwt-secant-one-dim
Trong một biến $B_{k+1}$ là một số $b_{k+1}$, và @eq:qnwt-secant xác định nó: $b_{k+1} = (f'(x_{k+1}) - f'(x_k))/(x_{k+1} - x_k)$. Bước đơn vị là
$$ x_{k+2} = x_{k+1} - f'(x_{k+1}) \frac{x_{k+1} - x_k}{f'(x_{k+1}) - f'(x_k)} , $$
chính là @eq:nle-secant cho hàm $f'$. Áp dụng @thm:nle-secant-order cho $f'$. Định lý cần $f'$ khả vi liên tục hai lần, tức $f$ thuộc lớp $C^3$, gần $x^*$. Nó cần $\lvert f'' \rvert \ge m > 0$ và $\lvert f''' \rvert \le M$ trên một khoảng $I$ quanh $x^*$, và các điểm xuất phát trong $I$ với $\frac{M}{2m} \max(\lvert e_0 \rvert, \lvert e_1 \rvert) < 1$. Tại một điểm cực tiểu với $f''(x^*) > 0$ các điều kiện này đúng trên một khoảng nhỏ, và bậc là $(1 + \sqrt5)/2$.
:::

::: solution exr:qnwt-sr1
1. $B_{k+1} s_k = B_k s_k + v (v^{\mathsf T} s_k)/(v^{\mathsf T} s_k) = B_k s_k + v = y_k$.
2. Nếu $(B_k + c u u^{\mathsf T}) s_k = y_k$, thì $c (u^{\mathsf T} s_k) u = v$. Nếu $v \ne 0$, thì $u = \alpha v$ với một $\alpha \ne 0$ nào đó, và $c \alpha^2 (v^{\mathsf T} s_k) v = v$ cho $c \alpha^2 = 1/(v^{\mathsf T} s_k)$. Vậy $c u u^{\mathsf T} = v v^{\mathsf T} / (v^{\mathsf T} s_k)$.
3. Trong một biến $b_{k+1} = b_k + (y_k - b_k s_k)^2 / ((y_k - b_k s_k) s_k) = y_k/s_k$, hệ số góc cát tuyến, mỗi khi $y_k \ne b_k s_k$. Chẳng hạn $b_k = 1$, $s_k = 1$ và $y_k = 2$ cho $b_{k+1} = 1 + 1/1 = 2$. Trong hai biến lấy $B_k = I$, $s_k = (1, 0)$ và $y_k = (\frac12, 2)$. Khi đó $s_k^{\mathsf T} y_k = \frac12 > 0$, $v = (-\frac12, 2)$ và $v^{\mathsf T} s_k = -\frac12$, nên
$$ B_{k+1} = I - 2 v v^{\mathsf T} = \begin{bmatrix} 1/2 & 2 \\ 2 & -7 \end{bmatrix} , $$
với định thức $-7.5 < 0$. Ma trận này không xác định, dù $s_k^{\mathsf T} y_k > 0$. Điều này xảy ra vì $v^{\mathsf T} s_k < 0$.
:::

::: solution exr:qnwt-gn-exp
Hàng $i$ của $J(x)$ là $(e^{x_2 t_i}, \, x_1 t_i e^{x_2 t_i})$. Tại $(1, 0)$ nó là $(1, t_i)$, và $r_i = 1 - y_i$. Mô hình tuyến tính của $r_i(x + d)$ là $(1 + d_1) + d_2 t_i - y_i$. Vậy bước Gauss-Newton cực tiểu hóa $\sum_i (a + b t_i - y_i)^2$ với $a = 1 + d_1$ và $b = d_2$, và $x_1 = (a, b)$ là đường hồi quy của dữ liệu. Với $\sum t_i = 45$, $\sum t_i^2 = 285$, $\sum y_i \approx 5.07874$ và $\sum t_i y_i \approx 7.39011$,
$$ J^{\mathsf T} J = \begin{bmatrix} 10 & 45 \\ 45 & 285 \end{bmatrix} , \qquad J^{\mathsf T} r \approx \begin{bmatrix} 4.92126 \\ 37.60989 \end{bmatrix} , $$
nên $d \approx (0.35138, -0.18745)$ và $x_1 \approx (1.35138, -0.18745)$, với $f$ giảm từ $3.149$ xuống $0.604$. Từ $(1, -1)$ mô hình $e^{-t}$ gần $0$ với $t \ge 2$. Mô hình tuyến tính thay $e^{(x_2 + d_2) t}$ bởi $e^{x_2 t}(1 + t d_2)$, chỉ chính xác khi $t \lvert d_2 \rvert$ còn nhỏ. Bước đòi $d_2 \approx 1.6$, nên với $t = 9$ mô hình sai rất xa, và điểm mới là một hàm mũ tăng.
:::

::: solution exr:qnwt-affine-decrement
1. Với $H = \nabla^2 f(x)$, ta có $\nabla g(y) = A^{\mathsf T} \nabla f(x)$ và $\nabla^2 g(y) = A^{\mathsf T} H A$. Vậy $\lambda_g(y)^2 = \nabla f^{\mathsf T} A (A^{\mathsf T} H A)^{-1} A^{\mathsf T} \nabla f = \nabla f^{\mathsf T} H^{-1} \nabla f = \lambda_f(x)^2$.
2. Các bước Newton thỏa mãn $q = A^{-1} p$ theo chứng minh của @prop:qnwt-affine-invariance, nên $g(y + tq) = f(x + tp)$ với mọi $t$. Phép thử Armijo $f(x + tp) \le f(x) - \alpha t \lambda^2$ là cùng một bất đẳng thức cho $g$, vì $\lambda$ như nhau. Vậy phép tìm kiếm chấp nhận cùng $t$, phép thử dừng $\lambda^2/2 \le \varepsilon$ như nhau, và bằng quy nạp $x_k = A y_k + b$.
3. Không: $\lVert \nabla g(y) \rVert = \lVert A^{\mathsf T} \nabla f(x) \rVert$, nói chung khác $\lVert \nabla f(x) \rVert$. Đẳng thức với mọi $f$ cần $\lVert A^{\mathsf T} v \rVert = \lVert v \rVert$ với mọi $v$, tức $A$ trực giao.
:::

::: solution exr:qnwt-local-quadratic-proof
Viết $e = x_k - x^*$ và $A_k = \nabla^2 f(x_k)$, và giả sử $x_k \in \bar B$, nên $\lVert e \rVert \le \mu / (2L)$. Với một ma trận đối xứng $A$ và một vectơ đơn vị $v$ ta có $\lvert v^{\mathsf T} A v \rvert \le \lVert A \rVert$. Cả $x_k$ và $x^*$ đều nằm trong $\bar B$, nên với mỗi vectơ đơn vị $v$
$$ v^{\mathsf T} A_k v = v^{\mathsf T} \nabla^2 f(x^*) v + v^{\mathsf T} \big( A_k - \nabla^2 f(x^*) \big) v \ge \mu - L \lVert e \rVert \ge \frac{\mu}{2} . $$
Vậy $A_k \succeq \frac{\mu}{2} I$. Khi đó $A_k$ khả nghịch, bước Newton tại $x_k$ xác định, và $\lVert A_k^{-1} \rVert \le \frac{2}{\mu}$, vì các trị riêng của $A_k^{-1}$ nằm trong $(0, \frac{2}{\mu}]$.

Hình cầu $\bar B$ lồi, nên đoạn thẳng từ $x^*$ tới $x_k$ nằm trong $\bar B$. Vì $\nabla f(x^*) = 0$, định lý cơ bản của giải tích cho $\nabla f(x_k) = \int_0^1 \nabla^2 f(x^* + s e) \, e \, ds$. Do đó
$$ x_{k+1} - x^* = e - A_k^{-1} \nabla f(x_k) = A_k^{-1} \int_0^1 \big( A_k - \nabla^2 f(x^* + s e) \big) e \, ds . $$
Điểm $x^* + s e$ cách $x_k$ một khoảng $(1 - s) \lVert e \rVert$, nên điều kiện Lipschitz chặn hàm dưới dấu tích phân bởi $L (1 - s) \lVert e \rVert^2$. Tích phân có chuẩn không quá $L \lVert e \rVert^2 \int_0^1 (1 - s) \, ds = \frac{L}{2} \lVert e \rVert^2$. Với $\lVert A_k^{-1} \rVert \le \frac{2}{\mu}$ ta được
$$ \lVert x_{k+1} - x^* \rVert \le \frac{2}{\mu} \cdot \frac{L}{2} \lVert e \rVert^2 = \frac{L}{\mu} \lVert x_k - x^* \rVert^2 , $$
chính là @eq:qnwt-quadratic.

Bây giờ cho $x_0 \in \bar B$ và đặt $r_k = \frac{L}{\mu} \lVert x_k - x^* \rVert$. Ta chứng minh bằng quy nạp rằng $x_k \in \bar B$ với mọi $k$. Nếu $x_k \in \bar B$, thì $r_k \le \frac12$, và @eq:qnwt-quadratic cho $\lVert x_{k+1} - x^* \rVert \le r_k \lVert x_k - x^* \rVert \le \frac12 \lVert x_k - x^* \rVert$, nên $x_{k+1} \in \bar B$. Nhân @eq:qnwt-quadratic với $\frac{L}{\mu}$ để được $r_{k+1} \le r_k^2$. Bằng quy nạp $r_k \le r_0^{2^k}$, và $r_0 \le \frac12$ cho $r_k \le 2^{-2^k}$.
:::

::: solution exr:qnwt-damped-proof
Cố định một bước $k$ và viết $x = x_k$, $g = \nabla f(x)$, $H = \nabla^2 f(x)$ và $p = -H^{-1} g$, để $\lambda^2 = g^{\mathsf T} H^{-1} g = p^{\mathsf T} H p$ và $g^{\mathsf T} p = -\lambda^2$. Các trị riêng của $H^{-1}$ nằm trong $[\frac1M, \frac1\mu]$, nên
$$ \frac{\lVert g \rVert^2}{M} \le \lambda^2 \le \frac{\lVert g \rVert^2}{\mu} , \qquad \lVert p \rVert \le \frac{\lVert g \rVert}{\mu} , \qquad \lVert p \rVert^2 \le \frac{p^{\mathsf T} H p}{\mu} = \frac{\lambda^2}{\mu} . $$
Nếu $g = 0$, thì $p = 0$, phép thử chấp nhận $t = 1$, và cả hai phần đều đúng. Vậy giả sử $g \ne 0$.

Phần 1. Cận $\nabla^2 f \preceq M I$ cho, như trong bổ đề giảm (@thm:cvxf-descent-lemma),
$$ f(x + t p) \le f(x) + t g^{\mathsf T} p + \frac{M}{2} t^2 \lVert p \rVert^2 \le f(x) - t \lambda^2 + \frac{M}{2\mu} t^2 \lambda^2 . $$
Vế phải không quá $f(x) - \alpha t \lambda^2$ khi $t \le 2 (1 - \alpha) \mu / M$. Vì $\alpha < \frac12$, điều này đúng với mọi $t \le \mu / M$. Vậy phép tìm kiếm theo đường dừng. Nếu nó chấp nhận $t = 1$, thì $t \ge \beta \mu / M$. Nếu không, bước bị loại cuối cùng $t / \beta$ lớn hơn $\mu / M$, nên lại có $t > \beta \mu / M$. Bước được chấp nhận cho
$$ f(x_{k+1}) \le f(x) - \alpha t \lambda^2 \le f(x) - \alpha \beta \frac{\mu}{M} \cdot \frac{\lVert g \rVert^2}{M} \le f(x) - \alpha \beta \eta^2 \frac{\mu}{M^2} = f(x) - \gamma $$
khi $\lVert g \rVert \ge \eta$.

Phần 2. Cho $\lVert g \rVert < \eta$ và đặt $\varphi(t) = f(x + t p)$. Khi đó $\varphi(0) = f(x)$, $\varphi'(0) = g^{\mathsf T} p = -\lambda^2$, và $\varphi''(t) = p^{\mathsf T} \nabla^2 f(x + t p) \, p$. Với $t \ge 0$ điều kiện Lipschitz cho
$$ \varphi''(t) \le p^{\mathsf T} H p + \lVert \nabla^2 f(x + t p) - H \rVert \, \lVert p \rVert^2 \le \lambda^2 + t L \lVert p \rVert^3 \le \lambda^2 + t \frac{L \lambda^3}{\mu^{3/2}} . $$
Lấy tích phân hai lần từ $0$ để được $\varphi'(t) \le -\lambda^2 + t \lambda^2 + t^2 \frac{L \lambda^3}{2 \mu^{3/2}}$ rồi
$$ \varphi(1) \le f(x) - \frac{\lambda^2}{2} + \frac{L \lambda^3}{6 \mu^{3/2}} . $$
Phép thử tại $t = 1$ đòi $\varphi(1) \le f(x) - \alpha \lambda^2$. Theo cận trên, điều đó đúng khi $\frac{L \lambda^3}{6 \mu^{3/2}} \le (\frac12 - \alpha) \lambda^2$, tức là khi $\lambda \le 3 (1 - 2\alpha) \mu^{3/2} / L$. Điều này đúng, vì
$$ \lambda \le \frac{\lVert g \rVert}{\sqrt{\mu}} < \frac{\eta}{\sqrt{\mu}} \le 3 (1 - 2\alpha) \frac{\mu^2}{L \sqrt{\mu}} = 3 (1 - 2\alpha) \frac{\mu^{3/2}}{L} . $$
Vậy phép tìm kiếm theo đường lấy $t = 1$ và $x_{k+1} = x + p$. Vì $g + H p = 0$,
$$ \nabla f(x + p) = \nabla f(x + p) - g - H p = \int_0^1 \big( \nabla^2 f(x + s p) - H \big) p \, ds , $$
và hàm dưới dấu tích phân có chuẩn không quá $L s \lVert p \rVert^2$. Vậy $\lVert \nabla f(x_{k+1}) \rVert \le \frac{L}{2} \lVert p \rVert^2 \le \frac{L}{2\mu^2} \lVert g \rVert^2$. Nhân với $\frac{L}{2\mu^2}$ để được cận bình phương của phần 2. Vì $\eta \le \mu^2 / L$, ta có $\frac{L}{2\mu^2} \lVert g \rVert < \frac12$, nên $\lVert \nabla f(x_{k+1}) \rVert < \frac12 \lVert g \rVert < \eta$.

Số bước. Hàm $f$ lồi mạnh, nên theo @eq:cvxf-strong-lower nó tăng ít nhất như $\frac{\mu}{2} \lVert x \rVert^2$ khi $\lVert x \rVert$ lớn, và nó có một điểm cực tiểu, với giá trị $f^*$. Theo phần 2, một khi $\lVert \nabla f(x_k) \rVert < \eta$, điều này còn đúng ở mọi bước sau. Vậy các bước với $\lVert \nabla f(x_k) \rVert \ge \eta$ là $k = 0, \dots, K - 1$ với một $K \ge 0$ nào đó. Theo phần 1 mỗi bước đó hạ $f$ ít nhất $\gamma$, nên $K \gamma \le f(x_0) - f(x_K) \le f(x_0) - f^*$, và $K \le (f(x_0) - f^*) / \gamma$.

Với $l \ge 0$ đặt $r_l = \frac{L}{2\mu^2} \lVert \nabla f(x_{K + l}) \rVert$. Khi đó $r_0 < \frac12$ và $r_{l+1} \le r_l^2$ theo phần 2, nên $r_l < 2^{-2^l}$. Theo @eq:cvxf-pl,
$$ f(x_{K + l}) - f^* \le \frac{1}{2\mu} \lVert \nabla f(x_{K + l}) \rVert^2 = \frac{1}{2\mu} \Big( \frac{2\mu^2}{L} \Big)^2 r_l^2 = \varepsilon_0 \, r_l^2 < \varepsilon_0 \, 2^{-2^{l+1}} . $$
Vế phải không quá $\varepsilon$ khi $2^{l+1} \ge \log_2 (\varepsilon_0 / \varepsilon)$, tức là khi $l \ge \log_2 \log_2 (\varepsilon_0 / \varepsilon) - 1$. Điều kiện $\varepsilon \le \varepsilon_0 / 2$ làm cho $\log_2 \log_2 (\varepsilon_0 / \varepsilon) \ge 0$. Bây giờ cho $k$ ít nhất bằng số @eq:qnwt-count. Khi đó $k \ge K$, và $l = k - K \ge \log_2 \log_2 (\varepsilon_0 / \varepsilon)$, nên $f(x_k) - f^* \le \varepsilon$.
:::

::: solution exr:qnwt-wolfe-exists-proof
Cho $\varphi(t) = f(x + tp)$. Hàm này khả vi liên tục với $\varphi'(t) = \nabla f(x + tp)^{\mathsf T} p$ và $\varphi'(0) < 0$. Cho $\ell(t) = \varphi(0) + c_1 t \varphi'(0)$ và $h = \varphi - \ell$.

Bước 1. Ta có $h(0) = 0$ và $h'(0) = (1 - c_1) \varphi'(0) < 0$, nên có $\delta > 0$ với $h < 0$ trên $(0, \delta]$. Vì $\varphi$ bị chặn dưới và $\ell(t) \to -\infty$, $h(T) > 0$ với một $T > \delta$ nào đó. Theo định lý giá trị trung gian, tập $Z = \{ t > 0 : h(t) = 0 \}$ khác rỗng. Nó đóng và nằm trong $(\delta, \infty)$, nên có phần tử nhỏ nhất $t'$. Trên $(0, t')$ hàm $h$ không có không điểm và $h(\delta) < 0$, nên $h < 0$ trên $(0, t')$.

Bước 2. Theo định lý giá trị trung bình có $t'' \in (0, t')$ với
$$ \varphi'(t'') = \frac{\varphi(t') - \varphi(0)}{t'} = \frac{\ell(t') - \varphi(0)}{t'} = c_1 \varphi'(0) . $$
Vì $c_1 < c_2$ và $\varphi'(0) < 0$, ta được $c_2 \varphi'(0) < \varphi'(t'') < 0$, nên $\lvert \varphi'(t'') \rvert < c_2 \lvert \varphi'(0) \rvert$.

Bước 3. Tại $t''$ cả hai điều kiện Wolfe mạnh đều đúng ngặt: $h(t'') < 0$ theo Bước 1, và $\lvert \varphi'(t'') \rvert < c_2 \lvert \varphi'(0) \rvert$ theo Bước 2. Các hàm $h$ và $\lvert \varphi' \rvert$ liên tục, nên có $\varepsilon > 0$ sao cho cả hai bất đẳng thức ngặt đúng trên $(t'' - \varepsilon, t'' + \varepsilon) \subset (0, t')$. Mỗi $t$ như vậy cũng thỏa mãn các điều kiện Wolfe, vì $\varphi'(t) \ge -\lvert \varphi'(t) \rvert \ge -c_2 \lvert \varphi'(0) \rvert = c_2 \varphi'(0)$.
:::

::: solution exr:qnwt-two-loop-proof
Viết $V_i = I - \sigma_i y_i s_i^{\mathsf T}$, $H^{(0)} = \gamma I$ và $H^{(i)} = V_i^{\mathsf T} H^{(i-1)} V_i + \sigma_i s_i s_i^{\mathsf T}$ với $i = 1, \dots, m$, để $H = H^{(m)}$. Đặt $W_i = V_{i+1} V_{i+2} \cdots V_m$ với $0 \le i \le m$, với $W_m = I$, để $V_i W_i = W_{i-1}$.

Khai triển. Ta chứng minh bằng quy nạp lùi theo $j$ rằng
$$ H = W_j^{\mathsf T} H^{(j)} W_j + \sum_{i=j+1}^m \sigma_i W_i^{\mathsf T} s_i s_i^{\mathsf T} W_i . $$
Với $j = m$ đây là $H = H^{(m)}$. Nếu nó đúng với $j$, thay $H^{(j)} = V_j^{\mathsf T} H^{(j-1)} V_j + \sigma_j s_j s_j^{\mathsf T}$ vào và dùng $V_j W_j = W_{j-1}$. Điều này cho khẳng định với $j - 1$. Với $j = 0$,
$$ H g = W_0^{\mathsf T} (\gamma W_0 g) + \sum_{i=1}^m \sigma_i (s_i^{\mathsf T} W_i g) \, W_i^{\mathsf T} s_i . $$

Vòng lặp thứ nhất. Ta chứng minh $q_i = W_i g$ và $a_i = \sigma_i s_i^{\mathsf T} W_i g$ với $i = m, \dots, 1$, và $q_0 = W_0 g$. Trước hết $q_m = g = W_m g$. Nếu $q_i = W_i g$, thì $a_i = \sigma_i s_i^{\mathsf T} q_i = \sigma_i s_i^{\mathsf T} W_i g$, và
$$ q_{i-1} = q_i - \sigma_i y_i (s_i^{\mathsf T} q_i) = V_i q_i = V_i W_i g = W_{i-1} g . $$
Do đó $H g = W_0^{\mathsf T} (\gamma q_0) + \sum_{i=1}^m a_i W_i^{\mathsf T} s_i$.

Vòng lặp thứ hai. Vì $V_j^{\mathsf T} r = r - \sigma_j (y_j^{\mathsf T} r) s_j$, vòng lặp thứ hai là $r_j = V_j^{\mathsf T} r_{j-1} + a_j s_j$. Ta chứng minh bằng quy nạp theo $j$ rằng
$$ r_j = V_j^{\mathsf T} \cdots V_1^{\mathsf T} (\gamma q_0) + \sum_{i=1}^j a_i V_j^{\mathsf T} \cdots V_{i+1}^{\mathsf T} s_i . $$
Với $j = 0$ đây là $r_0 = \gamma q_0$. Áp dụng $V_j^{\mathsf T}$ vào công thức của $r_{j-1}$ và cộng $a_j s_j$ cho công thức của $r_j$. Với $j = m$ ta có $V_m^{\mathsf T} \cdots V_1^{\mathsf T} = W_0^{\mathsf T}$ và $V_m^{\mathsf T} \cdots V_{i+1}^{\mathsf T} = W_i^{\mathsf T}$. Vậy $r_m = H g$.

Số phép tính. Khi đã có $\sigma_i$ và $\gamma$, một bước của vòng lặp thứ nhất tốn $n$ phép nhân cho $s_i^{\mathsf T} q_i$, một cho $a_i$ và $n$ cho $a_i y_i$. Một bước của vòng lặp thứ hai tốn $n$ cho $y_i^{\mathsf T} r_{i-1}$, một cho thừa số $\sigma_i$ và $n$ cho bội của $s_i$. Phép co giãn $\gamma q_0$ tốn $n$. Tổng là $2m(2n + 1) + n = 4mn + n + 2m$, tức $O(mn)$.
:::

::: solution exr:qnwt-four-papers
1. Bài toán thay đổi ít nhất của [@nocedal2006, Section 6.1] là cực tiểu hóa $\lVert W^{1/2} (H - H_k) W^{1/2} \rVert_F$ trên các $H$ đối xứng với $H y_k = s_k$, trong đó $W$ là một ma trận đối xứng xác định dương bất kỳ với $W s_k = y_k$. Nghiệm của nó là @eq:qnwt-bfgs-h. Để kiểm tra phương trình cát tuyến, chú ý $(I - \sigma_k y_k s_k^{\mathsf T}) y_k = y_k - \sigma_k y_k (s_k^{\mathsf T} y_k) = 0$. Vậy số hạng đầu của @eq:qnwt-bfgs-h đưa $y_k$ về $0$, và $H_{k+1} y_k = \sigma_k s_k (s_k^{\mathsf T} y_k) = s_k$.
2. Tương tự $(I - \sigma_k s_k y_k^{\mathsf T}) s_k = 0$, nên $B^{\mathrm{DFP}} s_k = \sigma_k y_k (y_k^{\mathsf T} s_k) = y_k$. Từ @eq:qnwt-bfgs-b, $B^{\mathrm{BFGS}} s_k = B_k s_k - B_k s_k + y_k = y_k$. Phương trình cát tuyến tuyến tính theo ma trận, nên mọi tổ hợp $\phi B^{\mathrm{DFP}} + (1 - \phi) B^{\mathrm{BFGS}}$ đều thỏa mãn nó. Giá trị $\phi = 0$ cho BFGS và $\phi = 1$ cho DFP. Đây là lớp Broyden [@nocedal2006, Section 6.3].
3. Bước là $p_k = -H_k \nabla f(x_k)$. Nếu $H_k$ có số điều kiện xấu, các sai số nhỏ trong gradient và sai số làm tròn thay đổi bước một lượng lớn, và các bước ngắn theo một số hướng và dài theo các hướng khác. Khi đó phép tìm kiếm theo đường phải sửa chúng. Shanno so sánh các phần tử của một họ như vậy theo số điều kiện của các ma trận, và điều này dẫn ông tới cùng cập nhật đó [@shanno1970].
:::

::: solution exr:qnwt-levenberg
Viết $J^{\mathsf T} J = Q \operatorname{diag}(\theta_i) Q^{\mathsf T}$ và $c = Q^{\mathsf T} J^{\mathsf T} r$ như trong chứng minh của @prop:qnwt-levenberg-marquardt, và đặt $w_i = 1/(\theta_i + \lambda)$ và $a_j = \sum_i c_i^2 w_i^j$.

1. Cho $\lambda_1 < \lambda_2$. Theo phần 3 của mệnh đề, $\lVert d(\lambda_2) \rVert \le \lVert d(\lambda_1) \rVert$. Theo phần 2, $d(\lambda_1)$ cực tiểu hóa $\lVert J d + r \rVert$ trên hình cầu bán kính $\lVert d(\lambda_1) \rVert$, hình cầu này chứa $d(\lambda_2)$. Vậy $\lVert J d(\lambda_1) + r \rVert \le \lVert J d(\lambda_2) + r \rVert$.
2. Ở đây $-\nabla f = -Q c$ và $d(\lambda) = -Q \operatorname{diag}(w_i) c$, nên côsin của góc là $a_1 / (\lVert c \rVert \sqrt{a_2})$. Vì $dw_i/d\lambda = -w_i^2$, ta được $a_1' = -a_2$ và $a_2' = -2 a_3$, và
$$ \frac{d}{d\lambda} \frac{a_1}{\sqrt{a_2}} = \frac{a_1 a_3 - a_2^2}{a_2^{3/2}} \ge 0 , $$
theo bất đẳng thức Cauchy-Schwarz $a_2^2 = \bigl( \sum (c_i w_i^{1/2})(c_i w_i^{3/2}) \bigr)^2 \le a_1 a_3$. Vậy côsin tăng và góc giảm. Khi $\lambda \to \infty$, $\lambda w_i \to 1$ và côsin tiến tới $\lVert c \rVert^2 / \lVert c \rVert^2 = 1$. Khi $\lambda \to 0$ với hạng cột đầy đủ, $d(\lambda)$ tiến tới bước Gauss-Newton và góc tiến tới góc của bước đó.
3. Cho $x = S z$. Ma trận Jacobi theo $z$ là $J S$, gradient là $S J^{\mathsf T} r$, và đường chéo của $S J^{\mathsf T} J S$ là $S D S$. Vậy bước theo $z$ là
$$ d_z = -(S J^{\mathsf T} J S + \lambda S D S)^{-1} S J^{\mathsf T} r = -S^{-1} (J^{\mathsf T} J + \lambda D)^{-1} J^{\mathsf T} r , $$
và $S d_z$ là bước theo $x$. Điều này cần $D$ khả nghịch, tức $J$ không có cột bằng không. Với $I$ thay cho $D$ thừa số $S$ không triệt tiêu.
:::

::: solution exr:qnwt-rosenbrock-counts
Để đạt $\lVert \nabla f \rVert < 10^{-8}$, phương pháp hạ gradient với tìm kiếm quay lui cần $19435$ bước, BFGS $33$, phương pháp Newton tắt dần $21$ và phương pháp vùng tin cậy dogleg $24$ (`TestRosenbrock`). Phương pháp Newton tắt dần dùng $50$ giá trị của $f$ trong $21$ bước. Lần chạy BFGS được ghi lại đi tiếp tới $10^{-10}$ và dùng $99$ giá trị trong $34$ bước. Các số đếm này tính mọi lần gọi $f$ trong mã, kể cả các lần gọi lặp lại tại cùng một điểm. Trong hai biến, một ma trận Hesse và một phép phân tích Cholesky $2 \times 2$ tốn khoảng bằng một gradient. Vậy thời gian theo số giá trị, và phương pháp hạ gradient chậm nhất rất xa. Với $n$ lớn, một bước Newton tốn khoảng $n^3/3$ phép toán dấu phẩy động và một bước BFGS tốn $O(n^2)$, và khi đó ít bước hơn không nhất thiết nghĩa là ít thời gian hơn. Thời gian phụ thuộc vào máy.
:::

::: solution exr:qnwt-lbfgs-memory
Với bộ nhớ $m = 3$, $10$ và $30$, L-BFGS cần $74$, $59$ và $49$ bước và $151$, $124$ và $103$ giá trị của $f$ và gradient. Phương pháp hạ gradient với tìm kiếm quay lui cần $6988$ bước (`TestLBFGSLogistic`). Tất cả đều đạt $f^* \approx 0.3039082522$. Một gradient tốn khoảng hai phép nhân với ma trận dữ liệu, ma trận này có $2000 \cdot 20 = 40\,000$ phần tử khác không. Phép đệ quy hai vòng tốn khoảng $4mn$ phép nhân: $1.2 \cdot 10^5$ với $m = 3$ và $1.2 \cdot 10^6$ với $m = 30$. Với $m = 30$ phép đệ quy tốn hơn một gradient rất nhiều, nên $49$ bước với $m = 30$ có thể lâu hơn $74$ bước với $m = 3$. Thời gian phụ thuộc vào máy.
:::

::: solution exr:qnwt-lean-newton-linear
Khử mẫu số, khác không vì $a \ne 0$, rồi so sánh các đa thức.

```lean
import Mathlib

theorem qnwt_newton_linear (a b x : ℝ) (ha : a ≠ 0) :
    x - (a * x - b) / a = b / a := by
  field_simp
  ring
```
:::
