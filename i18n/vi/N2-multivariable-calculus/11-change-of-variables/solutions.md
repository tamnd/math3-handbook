---
title: Lời giải
source: content/N2-multivariable-calculus/11-change-of-variables/solutions.md
source_hash: "4b36ce18"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cov-linear
1. Đặt $u = x - y$ và $v = x + 3y$. Hình bình hành là tập các điểm có ảnh qua ma trận $M = \begin{bmatrix} 1 & -1 \\ 1 & 3 \end{bmatrix}$ nằm trong hình chữ nhật $R = [0, 2] \times [0, 4]$, nên nó là $M^{-1}(R)$. Theo @eq:cov-linear-volume, diện tích của nó là $|\det M^{-1}| \, v(R) = \frac{8}{4} = 2$.
2. Một phép quay quanh gốc tọa độ biến hình tròn $D$ lên chính nó, và $|\det A| = |\cos^2\alpha + \sin^2\alpha| = 1$. Vậy @eq:cov-linear-integral trở thành $\iint_D f = \iint_D f \circ A$.
:::

::: answer chk:cov-theorem
1. Ma trận Jacobi là $\begin{bmatrix} 2u & -2v \\ 2v & 2u \end{bmatrix}$, nên $\partial(x, y)/\partial(u, v) = 4u^2 + 4v^2$.
2. Trong các biến của @ex:cov-hyperbolas, $y/x = v$, nên tích phân bằng $\int_1^2 \int_1^2 v \cdot \frac{1}{2v} \, du \, dv = \frac12$.
3. Vế trái là $\int_0^1 1 \, du = 1$, và vế phải là $\int_{-1}^1 2|u| \, du = 2$. Ánh xạ không là đơn ánh trên phần trong $(-1, 1)$, vì $u$ và $-u$ có cùng ảnh, và nó phủ $[0, 1]$ hai lần. Đạo hàm của nó cũng bằng 0 tại $u = 0$.
:::

::: answer chk:cov-polar
1. Trong tọa độ cực $x^2 + y^2 = r^2$, nên tích phân bằng $\int_0^{2\pi} \int_0^2 r^3 \, dr \, d\theta = 2\pi \cdot 4 = 8\pi$.
2. Diện tích là $\int_{-\pi/4}^{\pi/4} \int_0^{\cos 2\theta} r \, dr \, d\theta = \frac12 \int_{-\pi/4}^{\pi/4} \cos^2 2\theta \, d\theta = \frac12 \cdot \frac{\pi}{4} = \frac{\pi}{8}$.
3. $\int_0^\pi \int_0^1 r\sin\theta \cdot r \, dr \, d\theta = \frac13 \cdot 2 = \frac23$, giá trị của @ex:mult-half-disc. Ở đây tích phân là tích của hai tích phân một biến.
:::

::: answer chk:cov-spherical
1. Vật thể là $r^2 \le z \le 1$ trên hình tròn đơn vị, nên thể tích của nó là $\int_0^{2\pi} \int_0^1 (1 - r^2) \, r \, dr \, d\theta = 2\pi \big( \frac12 - \frac14 \big) = \frac{\pi}{2}$.
2. $\int_0^{2\pi} \int_0^\pi \int_0^1 \rho^2 \cdot \rho^2 \sin\varphi \, d\rho \, d\varphi \, d\theta = 2\pi \cdot 2 \cdot \frac15 = \frac{4\pi}{5}$.
3. $\int_0^{2\pi} \int_0^{\pi/2} \int_1^2 \rho^2 \sin\varphi \, d\rho \, d\varphi \, d\theta = 2\pi \cdot 1 \cdot \frac73 = \frac{14\pi}{3}$. Đây là một nửa hiệu thể tích của các quả cầu bán kính 2 và 1.
:::

::: answer chk:cov-ball
1. $\omega_4 = \frac{2\pi}{4} \omega_2 = \frac{\pi^2}{2} \approx 4.935$ và $\omega_5 = \frac{2\pi}{5} \omega_3 = \frac{8\pi^2}{15} \approx 5.264$.
2. Theo @eq:cov-ball-scaling, quả cầu bán kính $\frac12$ có thể tích $2^{-10} \omega_{10}$, nên tỉ lệ là $2^{-10} \approx 0.001$, khoảng một phần mười của một phần trăm. Gần như toàn bộ thể tích nằm gần bề mặt.
:::

::: answer chk:cov-gaussian
1. Ở đây $A = \begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix}$, nên theo @eq:cov-gauss-rn tích phân bằng $\pi / \sqrt6 \approx 1.283$. Nó cũng là tích của hai tích phân một biến $\sqrt{\pi/2}$ và $\sqrt{\pi/3}$.
2. Số mũ là $-\big( (x + y)^2 + z^2 \big)$, và ma trận của dạng toàn phương có định thức bằng 0, nên @prop:gaussian-integral-rn không áp dụng được. Tích phân bằng vô cùng. Trên đường thẳng $x = -y$, $z = 0$, hàm dưới dấu tích phân bằng 1. Với các biến mới $u = x + y$, $w = x - y$ và $z$, mà định thức Jacobi có giá trị tuyệt đối $\frac12$, tích phân trên miền $|w| \le L$ bằng $\frac12 \cdot 2L \cdot \sqrt\pi \cdot \sqrt\pi = \pi L$, dần tới vô cùng cùng với $L$.
:::

## Bài tập

::: solution exr:cov-polar-practice
1. $\int_0^{2\pi} \int_1^2 \frac{1}{r^2} \, r \, dr \, d\theta = 2\pi \ln 2 \approx 4.355$.
2. $\int_0^{2\pi} \int_0^1 r \cdot r \, dr \, d\theta = \frac{2\pi}{3}$.
3. Miền là $0 \le x \le 1$, $0 \le y \le \sqrt{1 - x^2}$, một phần tư hình tròn đơn vị trong góc phần tư thứ nhất. Trong tọa độ cực, nó là $0 \le r \le 1$, $0 \le \theta \le \frac{\pi}{2}$, và hàm dưới dấu tích phân là $r^3$. Vậy tích phân bằng $\int_0^{\pi/2} \int_0^1 r^3 \cdot r \, dr \, d\theta = \frac{\pi}{2} \cdot \frac15 = \frac{\pi}{10}$.
:::

::: solution exr:cov-space-practice
1. Vật thể là $r^2 \le z \le 4$ trên hình tròn $r \le 2$. Thể tích của nó là $\int_0^{2\pi} \int_0^2 (4 - r^2) \, r \, dr \, d\theta = 2\pi (8 - 4) = 8\pi$.
2. $\int_0^{2\pi} \int_0^\pi \int_0^2 \rho^4 \sin\varphi \, d\rho \, d\varphi \, d\theta = 2\pi \cdot 2 \cdot \frac{32}{5} = \frac{128\pi}{5}$.
3. $\iiint_H z \, dV = \int_0^{2\pi} \int_0^{\pi/2} \int_0^1 \rho\cos\varphi \cdot \rho^2 \sin\varphi \, d\rho \, d\varphi \, d\theta = 2\pi \cdot \frac12 \cdot \frac14 = \frac{\pi}{4}$. Thể tích của $H$ là $\frac{2\pi}{3}$, và do tính đối xứng, khối tâm nằm trên trục $z$, ở độ cao $\frac{\pi/4}{2\pi/3} = \frac38$.
:::

::: solution exr:cov-linear-practice
Ma trận $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ biến $(1, 0)$, $(0, 1)$ và $(1, 1)$ thành $(2, 1)$, $(1, 2)$ và $(3, 3)$, nên $T = A([0, 1]^2)$, và $\det A = 3$. Với $(x, y) = A(u, v)$ ta có $x + y = 3u + 3v$. Theo @eq:cov-linear-integral,
$$ \iint_T (x + y) \, dA = 3 \int_0^1 \int_0^1 3(u + v) \, du \, dv = 9 \cdot 1 = 9 . $$
:::

::: solution exr:cov-jacobian-practice
1. Ma trận Jacobi là $\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$, với định thức $-2$. Ánh xạ nhân diện tích lên 2 lần.
2. Ma trận Jacobi là $\begin{pmatrix} a\cos\theta & -a r \sin\theta \\ b \sin\theta & b r \cos\theta \end{pmatrix}$, với định thức $ab r(\cos^2\theta + \sin^2\theta) = abr$.
3. Ma trận Jacobi là $\begin{pmatrix} e^u \cos v & -e^u \sin v \\ e^u \sin v & e^u \cos v \end{pmatrix}$, với định thức $e^{2u} > 0$. Ánh xạ không là đơn ánh trên $\mathbb{R}^2$, vì $(u, v)$ và $(u, v + 2\pi)$ có cùng ảnh. Trên dải, nó là đơn ánh: $e^u$ là khoảng cách từ ảnh đến gốc tọa độ, nên nó xác định $u$, và $v$ là góc của ảnh, được xác định duy nhất trong $(-\pi, \pi)$. Định thức khác 0 tại mọi điểm chỉ cho một ánh xạ là đơn ánh ở gần mỗi điểm, chứ không phải trên toàn bộ tập.
:::

::: solution exr:cov-triangle
Ánh xạ ngược của ánh xạ tuyến tính là $x = \frac{u + v}{2}$, $y = \frac{v - u}{2}$, với định thức $\frac12$. Các điều kiện $x \ge 0$, $y \ge 0$ và $x + y \le 1$ trở thành $u \ge -v$, $u \le v$ và $v \le 1$. Vậy phần $T_\delta$ của $T$ có $x + y \ge \delta$ là ảnh của hình thang $\delta \le v \le 1$, $-v \le u \le v$, trên đó hàm dưới dấu tích phân $e^{u/v}$ liên tục. Theo @eq:cov-linear-integral và định lý Fubini,
$$ \iint_{T_\delta} e^{(x - y)/(x + y)} \, dA = \frac12 \int_\delta^1 \int_{-v}^{v} e^{u/v} \, du \, dv = \frac12 \int_\delta^1 v \big( e - e^{-1} \big) \, dv = \frac{e - e^{-1}}{4} \big( 1 - \delta^2 \big) . $$
Trên phần còn lại của $T$, một tam giác có diện tích $\delta^2/2$, hàm dưới dấu tích phân nằm giữa $e^{-1}$ và $e$, nên phần đóng góp của nó dần tới 0. Hàm khả tích trên $T$ theo @thm:mult-integrable-content-zero, vì nó bị chặn và liên tục trừ tại một điểm. Vậy tích phân bằng $\frac{e - e^{-1}}{4} \approx 0.588$.
:::

::: solution exr:cov-rotated-square
Ánh xạ ngược là $x = \frac{u + v}{2}$, $y = \frac{v - u}{2}$, với $\frac{\partial(x, y)}{\partial(u, v)} = \frac14 + \frac14 = \frac12$. Các đỉnh biến thành $(u, v) = (\pi, \pi)$, $(\pi, 3\pi)$, $(-\pi, 3\pi)$ và $(-\pi, \pi)$, nên $R$ là ảnh của hình chữ nhật $[-\pi, \pi] \times [\pi, 3\pi]$. Theo @thm:linear-change-volume,
$$ \iint_R (x - y)^2 \sin^2(x + y) \, dA = \frac12 \int_{-\pi}^{\pi} u^2 \, du \int_{\pi}^{3\pi} \sin^2 v \, dv = \frac12 \cdot \frac{2\pi^3}{3} \cdot \pi = \frac{\pi^4}{3} . $$
:::

::: solution exr:cov-ellipsoid
1. Ánh xạ $\boldsymbol{\Phi}(r, \theta) = (ar\cos\theta, \, br\sin\theta)$ có định thức Jacobi $abr$. Nó biến hình chữ nhật $[0, 1] \times [0, 2\pi]$ lên elip và thỏa mãn các điều kiện của @cor:cov-boundary, nên diện tích là $\int_0^{2\pi} \int_0^1 abr \, dr \, d\theta = \pi ab$, như trong @ex:cov-ellipse.
2. Ma trận chéo với các phần tử $a, b, c$ biến quả cầu đơn vị lên ellipsoid, vì $(au, bv, cw)$ thỏa mãn bất phương trình của ellipsoid khi và chỉ khi $u^2 + v^2 + w^2 \le 1$. Theo @thm:linear-change-volume, thể tích là $abc \cdot \frac43 \pi = \frac43 \pi abc$.
3. Viết $A = Q \Lambda Q^{\mathsf T}$ với $Q$ trực giao và $\Lambda$ chéo với các trị riêng $\lambda_1, \lambda_2 > 0$, và đặt $B = Q \Lambda^{-1/2}$. Với $\mathbf{x} = B\mathbf{u}$ ta được $\mathbf{x} \cdot A\mathbf{x} = \mathbf{u} \cdot \Lambda^{-1/2} \Lambda \Lambda^{-1/2} \mathbf{u} = \lVert \mathbf{u} \rVert^2$. Vậy $B$ biến hình tròn đơn vị lên elip, và diện tích là $|\det B| \, \pi = \pi / \sqrt{\lambda_1 \lambda_2} = \pi / \sqrt{\det A}$.
:::

::: solution exr:cov-ball-mass
1. $m = \int_0^{2\pi} \int_0^\pi \int_0^R \delta_0 \big( 1 - \frac{\rho}{R} \big) \rho^2 \sin\varphi \, d\rho \, d\varphi \, d\theta = 4\pi\delta_0 \Big( \frac{R^3}{3} - \frac{R^3}{4} \Big) = \frac{\pi \delta_0 R^3}{3}$.
2. Bình phương khoảng cách đến trục $z$ là $x^2 + y^2 = \rho^2 \sin^2\varphi$, và $\int_0^\pi \sin^3\varphi \, d\varphi = \frac43$. Vậy
$$ I = 2\pi \cdot \frac43 \cdot \delta_0 \int_0^R \Big( 1 - \frac{\rho}{R} \Big) \rho^4 \, d\rho = \frac{8\pi\delta_0}{3} \Big( \frac{R^5}{5} - \frac{R^5}{6} \Big) = \frac{4\pi\delta_0 R^5}{45} , $$
và $k = I / (mR^2) = \frac{4}{45} \cdot 3 = \frac{4}{15} \approx 0.267$. Giá trị này nhỏ hơn $\frac25$, vì khối lượng tập trung gần tâm nhiều hơn, tức là gần trục. Trái Đất đặc hơn ở lõi, và giá trị $k$ đo được của nó vào khoảng $0.33$.
3. Do tính đối xứng, khối tâm nằm trên trục $z$. Như trong @exr:cov-space-practice, $\iiint z \, dV = 2\pi \cdot \frac12 \cdot \frac{R^4}{4} = \frac{\pi R^4}{4}$, và thể tích là $\frac{2\pi R^3}{3}$. Vậy $\bar z = \frac38 R$.
:::

::: solution exr:cov-half-disc
1. Do tính đối xứng, $\bar x = 0$. Diện tích là $A = \frac{\pi R^2}{2}$, và trong tọa độ cực $\iint_H y \, dA = \int_0^\pi \int_0^R r \sin\theta \cdot r \, dr \, d\theta = \frac{R^3}{3} \cdot 2 = \frac{2R^3}{3}$. Vậy $\bar y = \frac{2R^3/3}{\pi R^2/2} = \frac{4R}{3\pi}$.
2. $2\pi \bar y A = 2\pi \cdot \frac{4R}{3\pi} \cdot \frac{\pi R^2}{2} = \frac43 \pi R^3$, thể tích của quả cầu (@ex:cov-ball-volume).
3. Dùng các tọa độ $(x, r, \theta) \mapsto (x, r\cos\theta, r\sin\theta)$, tức là tọa độ trụ với trục $x$ làm trục. Định thức Jacobi của chúng là $r$, như với ánh xạ của @eq:cov-cylindrical khi đổi vai trò các trục. Vật thể $S$ là ảnh của $D \times [0, 2\pi]$, trong đó $(x, r)$ chạy trên $D$ và $r$ đóng vai trò của $y$. Vậy
$$ v(S) = \int_0^{2\pi} \iint_D r \, dA \, d\theta = 2\pi \iint_D y \, dA = 2\pi \bar y \, v(D) . $$
Ánh xạ không là đơn ánh tại những điểm có $r = 0$ và những điểm có $\theta \in \{0, 2\pi\}$, nhưng các điểm này nằm trên biên của $D \times [0, 2\pi]$, một tập có thể tích không, nên @cor:cov-boundary áp dụng được.
:::

::: solution exr:cov-ball-recursion
1. Với $-1 \le t \le 1$, lát cắt của quả cầu đơn vị tại $x_n = t$ là quả cầu bán kính $\sqrt{1 - t^2}$ trong $\mathbb{R}^{n-1}$, có thể tích $\omega_{n-1} (1 - t^2)^{(n-1)/2}$ theo @eq:cov-ball-scaling. Định lý Fubini với $x_n$ là biến ngoài cho $\omega_n = \omega_{n-1} W_n$.
2. Với $t = \sin s$, $W_n = \int_{-\pi/2}^{\pi/2} \cos^n s \, ds = 2 I_n$ với $I_n = \int_0^{\pi/2} \cos^n s \, ds$. Từ $I_0 = \frac{\pi}{2}$, $I_1 = 1$ và $I_n = \frac{n-1}{n} I_{n-2}$ ta được $W_2 = \frac{\pi}{2}$, $W_3 = \frac43$, $W_4 = \frac{3\pi}{8}$ và $W_5 = \frac{16}{15}$. Vậy $\omega_2 = 2 \cdot \frac{\pi}{2} = \pi$, $\omega_3 = \frac43 \pi$, $\omega_4 = \frac43 \pi \cdot \frac{3\pi}{8} = \frac{\pi^2}{2}$ và $\omega_5 = \frac{\pi^2}{2} \cdot \frac{16}{15} = \frac{8\pi^2}{15}$, các giá trị của @thm:volume-ball.
3. Với $n = 1$: $\Gamma(\frac32) = \frac12 \Gamma(\frac12) = \frac{\sqrt\pi}{2}$, nên công thức cho $\sqrt\pi / \frac{\sqrt\pi}{2} = 2$. Với $n = 2$: $\pi / \Gamma(2) = \pi$. Nếu công thức đúng với $n - 2$, thì theo @eq:cov-ball-recursion
$$ \omega_n = \frac{2\pi}{n} \cdot \frac{\pi^{(n-2)/2}}{\Gamma\big( \frac{n}{2} \big)} = \frac{\pi^{n/2}}{\frac{n}{2} \, \Gamma\big( \frac{n}{2} \big)} = \frac{\pi^{n/2}}{\Gamma\big( \frac{n}{2} + 1 \big)} . $$
Giá trị $\Gamma(\frac12) = \int_0^\infty t^{-1/2} e^{-t} \, dt$ trở thành $2\int_0^\infty e^{-s^2} \, ds = \sqrt\pi$ với $t = s^2$, theo @prop:gaussian-integral-polar.
4. Với $s = r^2$, $\int_0^\infty e^{-r^2} r^{n-1} \, dr = \frac12 \int_0^\infty e^{-s} s^{n/2 - 1} \, ds = \frac12 \Gamma\big( \frac{n}{2} \big)$. Vậy @eq:cov-gauss-standard cho $\pi^{n/2} = n\omega_n \cdot \frac12 \Gamma\big( \frac{n}{2} \big) = \omega_n \Gamma\big( \frac{n}{2} + 1 \big)$, cùng một công thức.
:::

::: solution exr:cov-gaussian-matrix
1. Số mũ là $-\mathbf{x} \cdot A\mathbf{x}$ với $A = \begin{bmatrix} 2 & 1 \\ 1 & 5 \end{bmatrix}$. Ma trận này xác định dương, vì $2 > 0$ và $\det A = 9 > 0$. Theo @eq:cov-gauss-rn, tích phân bằng $\pi / \sqrt9 = \pi/3$.
2. Đặt $\mathbf{c} = \frac12 A^{-1}\mathbf{b}$, sao cho $2A\mathbf{c} = \mathbf{b}$, và đặt $\mathbf{x} = \mathbf{y} + \mathbf{c}$. Vì $A$ đối xứng,
$$ -\mathbf{x} \cdot A\mathbf{x} + \mathbf{b} \cdot \mathbf{x} = -\mathbf{y} \cdot A\mathbf{y} - 2\mathbf{c} \cdot A\mathbf{y} - \mathbf{c} \cdot A\mathbf{c} + \mathbf{b} \cdot \mathbf{y} + \mathbf{b} \cdot \mathbf{c} = -\mathbf{y} \cdot A\mathbf{y} + \tfrac12 \mathbf{b} \cdot \mathbf{c} , $$
vì $2\mathbf{c} \cdot A\mathbf{y} = \mathbf{b} \cdot \mathbf{y}$ và $\mathbf{c} \cdot A\mathbf{c} = \frac12 \mathbf{b} \cdot \mathbf{c}$. Ở đây $\frac12 \mathbf{b} \cdot \mathbf{c} = \frac14 \mathbf{b} \cdot A^{-1}\mathbf{b}$. Phép tịnh tiến $\mathbf{y} \mapsto \mathbf{y} + \mathbf{c}$ không làm thay đổi tích phân của một hàm dương trên $\mathbb{R}^n$. Thật vậy, quả cầu bán kính $R$ tâm $\mathbf{c}$ nằm giữa các quả cầu bán kính $R - \lVert \mathbf{c} \rVert$ và $R + \lVert \mathbf{c} \rVert$ tâm tại gốc tọa độ, nên giới hạn trên hai họ quả cầu bằng nhau. Bây giờ @eq:cov-gauss-rn cho kết quả.
3. Hàm mật độ là $\varphi(\mathbf{x}) = (2\pi)^{-n/2} (\det\Sigma)^{-1/2} e^{-\mathbf{x} \cdot \Sigma^{-1}\mathbf{x}/2}$. Áp dụng phần 2 với $A = \frac12 \Sigma^{-1}$ và $\mathbf{b} = \mathbf{t}$. Khi đó $A^{-1} = 2\Sigma$ và $\sqrt{\det A} = 2^{-n/2} (\det\Sigma)^{-1/2}$, nên
$$ \int e^{\mathbf{t} \cdot \mathbf{x}} \varphi(\mathbf{x}) \, d\mathbf{x} = \frac{1}{(2\pi)^{n/2} \sqrt{\det\Sigma}} \cdot \pi^{n/2} \, 2^{n/2} \sqrt{\det\Sigma} \cdot e^{\mathbf{t} \cdot 2\Sigma\mathbf{t}/4} = e^{\mathbf{t} \cdot \Sigma\mathbf{t}/2} . $$
:::

::: solution exr:cov-improper
1. Hàm dưới dấu tích phân dương, nên ta có thể lấy giới hạn trên các hình tròn. Trên hình tròn bán kính $R$, tích phân bằng $2\pi \int_0^R \frac{r}{(1 + r^2)^p} \, dr = \pi \int_0^{R^2} (1 + s)^{-p} \, ds$. Khi $R \to \infty$, đại lượng này hữu hạn khi và chỉ khi $p > 1$, và khi đó nó bằng $\pi/(p - 1)$.
2. Trong tọa độ cầu, tích phân trên quả cầu bán kính $R$ bằng $4\pi \int_0^R \frac{\rho^2}{(1 + \rho^2)^p} \, d\rho$. Với $\rho$ lớn, hàm dưới dấu tích phân gần với $\rho^{2 - 2p}$, nên tích phân hữu hạn khi và chỉ khi $2p - 2 > 1$, tức là $p > \frac32$.
3. Trong tọa độ cực, $E$ nằm trong hình quạt $r \ge 1$, $0 \le \theta \le \frac{\pi}{4}$, vì $x \ge 1$ cho $r \ge 1$. Nó chứa hình quạt $r \ge \sqrt2$, $0 \le \theta \le \frac{\pi}{4}$, vì ở đó $x = r\cos\theta \ge \sqrt2 \cdot \frac{\sqrt2}{2} = 1$ và $y \le x$. Trên một hình quạt $r \ge a$, $0 \le \theta \le \frac{\pi}{4}$, tích phân của $r^{-2p}$ bằng $\frac{\pi}{4} \int_a^\infty r^{1 - 2p} \, dr$, hữu hạn khi và chỉ khi $p > 1$. Vậy tích phân trên $E$ hữu hạn khi và chỉ khi $p > 1$.
:::

::: solution exr:cov-ball-monte-carlo
Tệp `examples/N2/cubature/ball_test.go` tính bảng với $N = 10^6$ điểm trong mỗi số chiều, và cả số chiều 20. Các giá trị đúng lấy từ @eq:cov-ball-recursion:

```go file=examples/N2/cubature/ball_test.go region=ballvolume
w := 1.0 // omega_0
if n%2 == 1 {
    w = 2 // omega_1
}
for k := 2 + n%2; k <= n; k += 2 {
    w *= 2 * math.Pi / float64(k)
}
return w
```
Kết quả in ra được dán dưới đây. Các cột là $n$, giá trị ước lượng cùng với sai số chuẩn, giá trị đúng, sai số tương đối, và sai số chuẩn tương đối.
```text
n=2   3.1413 +- 0.0016  exact 3.1416  error  -0.0%  se/exact  0.1%
n=4   4.9395 +- 0.0074  exact 4.9348  error  +0.1%  se/exact  0.1%
n=6   5.1301 +- 0.0174  exact 5.1677  error  -0.7%  se/exact  0.3%
n=8   4.0438 +- 0.0319  exact 4.0587  error  -0.4%  se/exact  0.8%
n=10  2.5887 +- 0.0514  exact 2.5502  error  +1.5%  se/exact  2.0%
n=12  1.3189 +- 0.0735  exact 1.3353  error  -1.2%  se/exact  5.5%
n=20  0.0000 +- 0.0000  exact 0.0258  error -100.0%  se/exact  0.0%
```
1. Cho đến $n = 12$, các sai số nằm trong khoảng hai lần sai số chuẩn. Sai số chuẩn tương đối tăng từ 0.1 phần trăm trong mặt phẳng lên 5.5 phần trăm trong chiều 12. Trong chiều 20, không một điểm nào trong số $10^6$ điểm rơi vào quả cầu, và giá trị ước lượng bằng 0.
2. Mỗi điểm rơi vào quả cầu với xác suất $p = \omega_n / 2^n$. Hàm bằng 1 trên quả cầu có trung bình $p$ và phương sai $p(1 - p)$ trên hình lập phương, nên sai số chuẩn của giá trị ước lượng là $2^n \sqrt{p(1 - p)/N}$, và sai số chuẩn tương đối là $\sqrt{(1 - p)/(pN)}$. Vì $p$ giảm nhanh theo $n$, đại lượng này tăng. Trong chiều 12, $p \approx 3.3 \cdot 10^{-4}$ và $\sqrt{1/(pN)} \approx 0.055$, như trong bảng. Trong chiều 20, $p \approx 2.5 \cdot 10^{-8}$, và một sai số tương đối 10 phần trăm cần $N \approx 1/(0.01 \, p) \approx 4 \cdot 10^9$ điểm. Một phương pháp tốt hơn lấy các điểm theo một phân phối chuẩn, hoặc dùng công thức truy hồi.
:::

::: solution exr:cov-disc-lean
Chứng minh chuyển sang tọa độ cực bằng `integral_comp_polarCoord_symm`. Trên tập đích, hàm $p.1 \cdot f(\mathbf{P}(p))$ bằng tích của $r \cdot \mathbf{1}_{r < 1}$ và hằng số 1, vì $(r\cos\theta)^2 + (r\sin\theta)^2 = r^2$. Định lý Fubini cho một tích, `setIntegral_prod_mul`, tách tích phân thành $\int_0^1 r \, dr = \frac12$ và độ dài $2\pi$ của $(-\pi, \pi)$. Tệp này biên dịch được với Mathlib:
```lean
import Mathlib.Analysis.SpecialFunctions.PolarCoord
import Mathlib.MeasureTheory.Integral.Prod
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic

open MeasureTheory Set Real

/-- The open unit disc in `ℝ × ℝ`, given by `x ^ 2 + y ^ 2 < 1`. -/
def disc : Set (ℝ × ℝ) := {p | p.1 ^ 2 + p.2 ^ 2 < 1}

example : ∫ p : ℝ × ℝ, disc.indicator (fun _ => (1 : ℝ)) p = π := by
  rw [← integral_comp_polarCoord_symm, polarCoord_target]
  have key : ∀ p ∈ Ioi (0 : ℝ) ×ˢ Ioo (-π) π,
      p.1 • disc.indicator (fun _ => (1 : ℝ)) (polarCoord.symm p)
        = (Iio (1 : ℝ)).indicator id p.1 * 1 := by
    rintro ⟨r, θ⟩ ⟨hr, -⟩
    have hr : 0 < r := hr
    have h : (r * cos θ) ^ 2 + (r * sin θ) ^ 2 = r ^ 2 := by
      nlinarith [sin_sq_add_cos_sq θ]
    by_cases h1 : r < 1
    · have : (r * cos θ, r * sin θ) ∈ disc := by
        show (r * cos θ) ^ 2 + (r * sin θ) ^ 2 < 1
        rw [h]; nlinarith
      simp [polarCoord_symm_apply, indicator_of_mem this, h1]
    · have : (r * cos θ, r * sin θ) ∉ disc := by
        show ¬ (r * cos θ) ^ 2 + (r * sin θ) ^ 2 < 1
        rw [h]; nlinarith
      simp [polarCoord_symm_apply, indicator_of_notMem this, h1]
  rw [setIntegral_congr_fun (measurableSet_Ioi.prod measurableSet_Ioo) key,
    Measure.volume_eq_prod,
    setIntegral_prod_mul (fun r : ℝ => (Iio (1 : ℝ)).indicator id r) (fun _ : ℝ => (1 : ℝ))]
  rw [setIntegral_indicator measurableSet_Iio, Ioi_inter_Iio, ← integral_Ioc_eq_integral_Ioo,
    ← intervalIntegral.integral_of_le zero_le_one, integral_id]
  simp [volume_real_Ioo_of_le (by linarith [pi_pos] : -π ≤ π)]
  ring
```
Bước `Measure.volume_eq_prod` là cần thiết vì độ đo trên `ℝ × ℝ` được viết là `volume`, trong khi `setIntegral_prod_mul` được phát biểu cho độ đo tích.
:::

::: solution exr:cov-full-proof
1. Gọi $M$ là một cận của $|h|$, và cho $\varepsilon > 0$. Mở rộng $h$ bằng 0 lên một hộp $Q$ chứa $D$ trong phần trong của nó. Vì $\partial D$ có thể tích không, với $s$ nhỏ các hình lập phương của lưới có giao với $\partial D$ có tổng thể tích nhỏ hơn $\varepsilon$. Để thấy điều này, ta phủ $\partial D$ bởi hữu hạn hộp mở có tổng thể tích nhỏ hơn $\varepsilon/2$, và lấy $s$ nhỏ hơn khoảng cách từ $\partial D$ đến phần bù của hợp của chúng, chia cho $\sqrt n$. Một hình lập phương có giao với $D$ hoặc nằm trong phần trong của $D$ hoặc có giao với $\partial D$. Trên các hình lập phương nằm trong phần trong, $h$ liên tục đều, nên với $s$ nhỏ ta có $\sup_C h - h \le \varepsilon$ trên mỗi hình lập phương đó. Vậy $S_s$ sai khác $\int_D h$ không quá $\varepsilon \, v(Q)$ trên các hình lập phương nằm trong phần trong và không quá $2M\varepsilon$ trên các hình lập phương còn lại.
2. Một vi phôi là một đồng phôi từ $U$ lên tập mở $V$, nên nó biến các tập con mở của $U$ thành các tập mở. Do đó nó biến phần trong của $D$ lên phần trong của $\boldsymbol{\Phi}(D)$. Tập $\boldsymbol{\Phi}(D)$ compact, nên nó đóng, và $\partial \boldsymbol{\Phi}(D) = \boldsymbol{\Phi}(D) \setminus \operatorname{int} \boldsymbol{\Phi}(D) = \boldsymbol{\Phi}(D \setminus \operatorname{int} D) = \boldsymbol{\Phi}(\partial D)$, vì $\boldsymbol{\Phi}$ là đơn ánh.
3. Theo @eq:cov-linear-volume, $v\big( T(C) \big) = |\det T| \, v(C)$. Một phép tịnh tiến theo $\mathbf{p}$ biến mỗi hộp lên một hộp có cùng các độ dài cạnh. Vậy nó biến một phân hoạch của một hộp thành một phân hoạch của hộp được tịnh tiến, với cùng các tổng dưới và tổng trên cho hàm chỉ thị được tịnh tiến, và thể tích không thay đổi.
4. Chứng minh của @thm:change-of-variables trong @sec:cov-theorem có ba bước, và phần 1 lấp chỗ hổng duy nhất. Với $f \ge 0$, phủ $D$ bởi các hình lập phương lưới $C$ cạnh $s$. Theo @lem:cov-near-parallelogram, $\boldsymbol{\Phi}(C)$ nằm trong $\boldsymbol{\Phi}(\mathbf{c}) + J_{\boldsymbol{\Phi}}(\mathbf{c})(C' - \mathbf{c})$ với hình lập phương $C'$ có cùng tâm $\mathbf{c}$ và cạnh $(1 + \varepsilon)s$. Theo phần 3, thể tích của nó không quá $(1 + \varepsilon)^n |\det J_{\boldsymbol{\Phi}}(\mathbf{c})| \, v(C)$. Lấy tổng của $\sup_{\boldsymbol{\Phi}(C)} f$ nhân với cận này trên các hình lập phương, rồi cho $s \to 0$ và sau đó $\varepsilon \to 0$. Theo phần 1, áp dụng cho $h = (f \circ \boldsymbol{\Phi}) \, |\det J_{\boldsymbol{\Phi}}|$, cùng với tính liên tục của $\det J_{\boldsymbol{\Phi}}$, điều này cho @eq:cov-half. Bất đẳng thức ngược lại là @eq:cov-half cho $\boldsymbol{\Phi}^{-1}$ và hàm $(f \circ \boldsymbol{\Phi}) \, |\det J_{\boldsymbol{\Phi}}|$, với quy tắc dây chuyền $\det J_{\boldsymbol{\Phi}^{-1}}(\boldsymbol{\Phi}(\mathbf{u})) \det J_{\boldsymbol{\Phi}}(\mathbf{u}) = 1$. Phần 2 và @lem:cov-lipschitz-content-zero cho thấy $\boldsymbol{\Phi}(D)$ đo được Jordan. Với $f$ có dấu bất kỳ, hãy cộng thêm một hằng số.
5. Ảnh là $\boldsymbol{\Phi}(D) = [-1, 1]^2$, có diện tích 4, và $\iint_D |3u^2| \, du \, dv = 2 \cdot 2 = 4$. Cắt $D$ thành $D_1 = [-1, 0] \times [-1, 1]$ và $D_2 = [0, 1] \times [-1, 1]$. Trên phần trong của mỗi phần $u \ne 0$, nên $\boldsymbol{\Phi}$ là đơn ánh với $\det J_{\boldsymbol{\Phi}} = 3u^2 \ne 0$, và @cor:cov-boundary cho @eq:cov-formula trên $D_1$ và trên $D_2$. Các ảnh $\boldsymbol{\Phi}(D_1)$ và $\boldsymbol{\Phi}(D_2)$ giao nhau theo một đoạn thẳng, có thể tích không, nên cộng hai công thức lại ta được công thức trên $D$.
:::

::: hint exr:cov-ball-recursion
Trong phần 2, công thức truy hồi $I_n = \frac{n-1}{n} I_{n-2}$ có được từ tích phân từng phần, như trong N1. Trong phần 3, hãy kiểm tra hai trường hợp đầu tiên và dùng quy nạp với bước nhảy 2.
:::

::: hint exr:cov-gaussian-matrix
Trong phần 2, hãy tìm một phép tịnh tiến $\mathbf{x} = \mathbf{y} + \mathbf{c}$ khử số hạng tuyến tính theo $\mathbf{y}$. Trong phần 3, ma trận $A$ là $\frac12 \Sigma^{-1}$.
:::

::: hint exr:cov-improper
Với một hàm dương, giới hạn trên các hình tròn hoặc các quả cầu cho ta tích phân. Với phần 3, hãy tìm hai hình quạt, một hình nằm trong $E$ và một hình chứa $E$.
:::

::: hint exr:cov-full-proof
Trong phần 1, một hình lập phương có giao với $D$ nhưng không nằm trong phần trong của $D$ thì có giao với $\partial D$. Trong phần 2, một vi phôi biến các tập mở thành các tập mở.
:::
