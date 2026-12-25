---
title: "Lời giải"
source: content/N11-elliptic-equations/05-maximum-principles/solutions.md
source_hash: "4cbab7f7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:emx-opening
1. Với $m = u(x_0)$ ta có $-\Delta u(x_0) \le 0$, nên vế trái của @eq:emx-at-maximum không vượt quá $cm$.
2. Không. Tại một điểm cực đại ở bên trong, $u' = 0$ và $u'' \le 0$, nên $-u'' + 5u' \ge 0$. Nhưng vế phải là $-1$.
3. $u = \sin x \sin y$: mỗi đạo hàm cấp hai cho thừa số $-1$, nên $-\Delta u = 2u$.
:::

::: answer chk:emx-weak
1. Hàm liên tục $w$ có giá trị lớn nhất trên $\bar U$ vì $\bar U$ compact. Hơn nữa $\max_{\bar U} e^{k x_1}$ phải hữu hạn.
2. Với $c \ge 0$: $u \le \max u_+ = 2$ và $u \ge -\max u_- = -3$. Vậy với các số này $-3 \le u \le 2$, và $c = 0$ không cho gì tốt hơn. Với các giá trị biên nằm giữa $1$ và $2$, trường hợp $c \ge 0$ chỉ cho $0 \le u \le 2$, còn $c = 0$ cho $1 \le u \le 2$.
3. $u' = -4x^3$ và $u'' = -12 x^2$. Vậy $-a u'' = 4 |x|^3$ và $b u' = -4 |x|^3$ với $x \ne 0$. Tại $0$ cả hai số hạng bằng $0$. Toán tử này không eliptic đều: $a(x) \to 0$ khi $x \to 0$, nên không có $a_0 > 0$ nào.
4. $-\Delta u + cu = 0$ với $c = u^2 \ge 0$. Vậy $\max_{\bar U} |u| = \max_{\partial U} |u|$.
:::

::: answer chk:emx-strong
1. Bất đẳng thức $L_+ h < 0$ cần một cận dưới của $|x|$, vì số hạng tốt là $-4k^2 a_0 |x|^2$. Tại tâm, $h$ có một cực đại, và $L_+ h \ge 0$ ở đó.
2. Ở đây $-\Delta u = -2 < 0$, nên $u$ không phải là một nghiệm trên với $c = 0$. Để có $-\Delta u + cu \ge 0$ ta cần $c \ge 2 / x_1^2$, và hàm này không bị chặn ở gần đường thẳng.
3. $u = 1$ trong một hình cầu và $u = 0$ trong hình cầu kia.
4. $w = 1 - u \ge 0$ thỏa mãn $-\Delta w = -u (1 - u)(1 + u)$, nên $-\Delta w + u(1 + u) w = 0$ với một hệ số bị chặn. Theo @cor:emx-positive, $w > 0$ hoặc $w = 0$ trong $U$. Cùng lập luận đó đúng với $1 + u$, vì $-u$ cũng là một nghiệm.
:::

::: answer chk:emx-negative
1. Với $\mu = \pi^2$, hàm $w = \sin \pi x$ dương trong $U$ và $Lw = 0$. Nhưng $u = \sin \pi x$ thỏa mãn $Lu \le 0$ và $u \le 0$ tại hai đầu, mà $u > 0$ ở bên trong.
2. Với $n = 2$ ta có $C_2^2 = \frac18$, và $\gamma = 1$. Vậy ta cần $|U| < 8$, tức là $r < \sqrt{8 / \pi} = 1.596$. Ngưỡng thật là $r = \sqrt{5.783} = 2.405$.
3. Ở đây $k = 1$, và $100 ( e^d - 1 ) < 1$ cho $d < \ln 1.01 = 0.00995$. Hàm cosin cho phép $d < \frac{\pi}{10} = 0.314$.
:::

::: answer chk:emx-weak-solutions
1. Có. Hàm $u_+$ thuộc $H^1(U)$, liên tục trên $\bar U$ và bằng $0$ trên $\partial U$. Vậy nó thuộc $H_0^1(U)$ theo @prop:esb-zero-boundary.
2. Trong $c u v_k \ge 0$: ở nơi $v_k > 0$ ta có $u > k \ge 0$.
3. Có. Theo @cor:emx-solvability, $L$ là một song ánh từ $H_0^1(U)$ lên $H^{-1}(U)$, với ánh xạ ngược bị chặn. Ánh xạ chuyển vị của ánh xạ này là $L^*$, vì dạng của nó là $a^*(v, u) = a(u, v)$. Vậy $L^*$ có cùng tính chất đó.
4. Với $\beta = -B$, công thức cho $u(0) = \frac{e^{-B} - 1 + B}{B^2} \approx \frac1B$. Dòng trôi về phía tâm mang cái lạnh của biên vào trong.
:::

::: answer chk:emx-bernstein
1. Với $F = G = 0$, vế phải là $\frac{2n + 16}{R^2} M^2 \to 0$. Vậy $\nabla u = 0$, và $u$ là hằng số. Đây là định lý Liouville.
2. Theo @eq:emx-bochner, $\Delta |\nabla u|^2 \ge -2 f'(u) |\nabla u|^2 \ge 0$. Dùng @thm:emx-weak trong $U$ với $L = -\Delta$.
3. Phương trình cho $\nabla u$ có được bằng cách lấy đạo hàm phương trình của $u$, và các đạo hàm của $A$ xuất hiện trong đó.
:::

::: answer chk:emx-moving-planes
1. Với $0.4 \le x_1 \le 1$. Tại $x_1 = 1$ giá trị là $4 \cdot 0.4 \cdot 0.6 = 0.96$.
2. Trên phần cong của $\partial \Sigma_\lambda$. Ở đó $u(x) = 0$ và $u(x^\lambda) > 0$, nên $w_\lambda$ không âm và không bằng $0$ ở mọi nơi.
3. Cho $m$ là một điểm mà $u$ lớn nhất. Hàm $u(2m - x)$ thỏa mãn cùng phương trình với cùng giá trị và cùng đạo hàm $0$ tại $m$. Theo tính duy nhất của bài toán giá trị ban đầu, $u(x) = u(2m - x)$. Nếu $m > 0$, thì $u(2m - 1) = u(1) = 0$ tại một điểm bên trong, điều này mâu thuẫn với $u > 0$. Cũng như vậy, $m < 0$ là không thể, nên $m = 0$. Lập luận này chỉ dùng $u'(m) = 0$. Vậy $0$ là điểm duy nhất trong $(-1, 1)$ với $u' = 0$, và $u' < 0$ với $x > 0$.
4. Có, nếu $f(0) < 0$. Trên $(-\pi, \pi)$ hàm $u = 1 + \cos x$ là một nghiệm với $f(s) = s - 1$, và $u'(\pi) = 0$. Nếu $f(0) \ge 0$, thì $-\Delta u + cu = f(0) \ge 0$ với hàm bị chặn $c = -\frac{f(u) - f(0)}{u}$, và @cor:emx-positive cho $\varphi'(R) < 0$.
:::

::: answer chk:emx-iteration
1. $f$ giảm trên $[\frac12, 1]$. Vậy từ $u_{k-1} \le u_k$ ta không thể kết luận $f(u_{k-1}) \le f(u_k)$.
2. $\underline u = 0$ và $\bar u = 1$, vì $f(0) = 1 \ge 0$, $f(1) = 0$, và $0 \le 1$ trên $\partial U$. Vậy có một nghiệm với $0 \le u \le 1$. Nó khác $0$, vì $f(0) \ne 0$.
3. Đồng nhất thức trở thành $(\lambda_1 - \mu) \int u \varphi_1 \, dx = |\mu| \int u^2 \varphi_1 \, dx$. Cả hai vế đều dương, và đây không phải là mâu thuẫn. Với $\mu < 0$ ta có $f(u) = |\mu| u (u - 1) > 0$ khi $u > 1$, và có thể có các nghiệm nhận giá trị lớn.
4. Với $\mu' > \mu$ ta có $-u'' = \mu u (1 - u) \le \mu' u (1 - u)$. Cùng với nghiệm trên $1$, ta được một nghiệm ứng với $\mu'$, và nghiệm này không nhỏ hơn $u$. Vậy trong một cái hồ tốt hơn, mật độ ở mọi nơi ít nhất cũng lớn bằng trước, một khi ta biết rằng nghiệm dương là duy nhất.
:::

::: answer chk:emx-computing
1. Các hàng là $16 \cdot (-1, 2, -1, 0, 0)$, $16 \cdot (0, -1, 2, -1, 0)$ và $16 \cdot (0, 0, -1, 2, -1)$. Ngoài đường chéo, các dấu đều đúng, các tổng bằng $0$, và từ mỗi hàng ta có thể đi sang điểm kề bên trái cho tới khi đến điểm $x = 0$.
2. $h \le \frac{1}{50}$, nên cần ít nhất $50$ khoảng. Lớp có bề rộng $\frac{1}{100}$, nhỏ hơn $h$. Vậy lưới không có điểm nào trong lớp. Với $h = \frac1{50}$, lược đồ cho $0$ tại điểm bên trong cuối cùng, còn nghiệm ở đó vào khoảng $e^{-2} = 0.135$. Dấu đúng không bảo đảm độ chính xác.
3. Bốn đỉnh của hình vuông. Không có điểm bên trong nào kề với một đỉnh.
:::

## Bài tập

::: solution exr:emx-ellipse
Đặt $u = s \big( 1 - \frac{x^2}{a^2} - \frac{y^2}{b^2} \big)$. Khi đó $-\Delta u = 2s \big( \frac{1}{a^2} + \frac1{b^2} \big)$, nên $s = \frac{a^2 b^2}{2 (a^2 + b^2)}$. Đây là nghiệm duy nhất theo @cor:emx-comparison. Giá trị lớn nhất của nó là $s$, tại tâm. Khi $a \to \infty$, nó tiến tới $\frac{b^2}2$, giá trị lớn nhất với dải $|y| < b$.
:::

::: solution exr:emx-signs
Các hệ số $c$ là $3$, $-1$, $x_1$, $|x|^2$ và $u^2$. Trong 1, 4 và 5 ta có $c \ge 0$, và @thm:emx-weak cho $u$ và $-u$ cho ta $u = 0$. Trong 2 và 3 ta chỉ có $c \ge -1$. Hình cầu nằm giữa hai mặt phẳng cách nhau một khoảng $2$, và $2 < \pi$. Theo @exr:emx-narrow với $\gamma = 1$ và $a_0 = 1$, ta lại có $u = 0$.
:::

::: solution exr:emx-not-unique
Trong hình vuông $(0, \pi \sqrt2)^2$, hàm $\sin \frac{x}{\sqrt2} \, \sin \frac{y}{\sqrt2}$ bằng $0$ trên biên, và $-\Delta u = (\frac12 + \frac12) u$. Trong $\mathbb{R}^3$ cho $u = \frac{\sin r}{r}$ với $r = |x|$. Với một hàm xuyên tâm, $\Delta u = \frac1r (ru)''$, nên $-\Delta u = \frac{\sin r}{r} = u$. Hàm này trơn tại $0$, vì chuỗi lũy thừa của nó chỉ có các lũy thừa chẵn của $r$. Nó bằng $0$ khi $r = \pi$. Vậy trong hình cầu $B_\pi$, các hàm $u$ và $0$ là hai nghiệm.
:::

::: solution exr:emx-two-domains
Theo @cor:emx-comparison, $u \ge 0$ trong $U$. Vậy trên $\partial V$ ta có $v = 0 \le u$, và trong $V$ hai vế phải bằng nhau. Do đó $v \le u$ trong $V$. Trong một đĩa bán kính $r$, nghiệm là $\frac14 (r^2 - |x|^2)$. Đĩa bán kính $1$ nằm trong hình vuông, và đĩa bán kính $\sqrt2$ chứa hình vuông. Vậy $\frac14 \le u(0) \le \frac12$. Giá trị thật vào khoảng $0.295$.
:::

::: solution exr:emx-narrow
*Phần 1.* Đặt $\kappa = \sqrt{\gamma / a_0}$ và $w = \cos \big( \kappa (x_1 - \frac d2) \big)$. Trong dải đóng, $\kappa |x_1 - \frac d2| \le \frac{\kappa d}2 < \frac\pi2$, nên $w > 0$ trên $\bar U$. Ta có $Lw = (a_{11} \kappa^2 + c) w \ge (a_0 \kappa^2 - \gamma) w = 0$. Dùng @prop:emx-supersolution.

*Phần 2.* Với $n = 1$ lấy $U = (0, \pi / \sqrt\gamma)$ và $u = \sin \sqrt\gamma x$. Với $n \ge 2$ lấy $U = (0, d') \times (0, \ell)^{n-1}$ với $\pi / \sqrt\gamma < d' < d$, và $u = \sin \frac{\pi x_1}{d'} \prod_{j \ge 2} \sin \frac{\pi x_j}{\ell}$. Khi đó $u > 0$ trong $U$, $u = 0$ trên $\partial U$ và $Lu = \big( \frac{\pi^2}{d'^2} + \frac{(n-1) \pi^2}{\ell^2} - \gamma \big) u$. Vì $\frac{\pi^2}{d'^2} < \gamma$, biểu thức này không dương với $\ell$ lớn.
:::

::: solution exr:emx-strip
Cho $0 < \kappa < \frac\pi d$, $m = \kappa / \sqrt{n - 1}$ và
$$ w(x) = \cos \big( \kappa (x_1 - \tfrac d2) \big) \prod_{j = 2}^n \cosh (m x_j) . $$
Khi đó $\Delta w = ( -\kappa^2 + (n - 1) m^2 ) w = 0$. Cosin ít nhất là $\delta = \cos \frac{\kappa d}2 > 0$ trong $\bar S$, nên $w \ge \delta \cosh (m \max_{j \ge 2} |x_j|)$. Cho $u \le M$ và $\varepsilon > 0$. Chọn $\rho$ với $\varepsilon \delta \cosh (m \rho) \ge M$. Trong hình hộp $S \cap \{ |x_j| < \rho, \ j \ge 2 \}$, hàm $u - \varepsilon w$ thỏa mãn $-\Delta (u - \varepsilon w) \le 0$, và nó không dương trên biên. Vậy $u \le \varepsilon w$ trong hình hộp. Điều này đúng với mọi $\rho$ lớn, nên $u \le \varepsilon w$ trong $S$. Cho $\varepsilon \to 0$ tại mỗi điểm.

Hàm $\sin \frac{\pi x_1}d \, \cosh \frac{\pi x_2}d$ điều hòa, dương trong $S$ và bằng $0$ trên $\partial S$. Nó không bị chặn.
:::

::: solution exr:emx-corner
*Phần 1.* Với $\nu = -(\cos \theta, \sin \theta)$ và $0 < \theta < \frac\pi2$, thương là $\frac{0 - u(-t\nu)}{t} = t \cos \theta \sin \theta \to 0$.

*Phần 2.* Đặt $\alpha = \frac\pi\omega$. Hàm $u = -r^\alpha \sin \alpha \theta$ điều hòa và âm trong hình quạt, và bằng $0$ trên các cạnh của nó. Thương là $t^{\alpha - 1} \sin \alpha \theta$. Nó tiến tới $0$ với $\alpha > 1$, tới $\sin \theta > 0$ với $\alpha = 1$, và tới $\infty$ với $\alpha < 1$. Vậy giới hạn dương khi và chỉ khi $\omega \ge \pi$. Đây là các hình quạt có một hình cầu trong tại $0$.
:::

::: solution exr:emx-cubic
Với hai nghiệm $u, v$, hiệu $w = u - v$ thỏa mãn
$$ -\Delta w + (u^2 + uv + v^2) w = 0 , \qquad u^2 + uv + v^2 \ge 0 , $$
và $w = 0$ trên $\partial U$. Theo @thm:emx-weak, $w = 0$. Định lý này không đòi hỏi $c$ bị chặn.

Cho $C$ là hằng số ở vế phải của cận. Khi đó $-\Delta C + C^3 = C^3 \ge f$ và $C \ge g$. Với $w = u - C$ ta được $-\Delta w + (u^2 + uC + C^2) w = f - C^3 \le 0$ và $w \le 0$ trên $\partial U$. Vậy $u \le C$. Cùng lập luận đó với $-u$ cho $u \ge -C$.

Số hạng $u^3$ lấy nhiệt đi tại mỗi điểm, và nó lớn bằng $f$ khi $u = f^{1/3}$. Vậy sự cân bằng không cần đến các bức tường.
:::

::: solution exr:emx-large-drift
*Phần 1.* Theo @eq:emx-exponential với $a_0 = 1$ và $k = 2\beta$ ta có $L e^{k x_1} \le -k (k - \beta) e^{k x_1} = -2 \beta^2 e^{2 \beta x_1} \le -2 \beta^2 e^{-2 \beta R}$. Vậy $z = \frac{e^{2 \beta R}}{2 \beta^2} ( e^{2 \beta R} - e^{2 \beta x_1} )$ thỏa mãn $Lz \ge 1$, và $z \ge 0$ trên $\bar U$. Phép so sánh cho $|u| \le z \le \frac{e^{2\beta R}}{2 \beta^2} ( e^{2 \beta R} - e^{-2 \beta R} )$, và đây là cận cần tìm.

*Phần 2.* Đặt $z = \frac{x_1 + R}{\beta_1}$. Khi đó $Lz = \frac{b_1}{\beta_1} \ge 1$ và $z \ge 0$, nên $|u| \le z \le \frac{2R}{\beta_1}$. Một ngọn gió thổi theo một hướng mang nhiệt ra ngoài, và gió mạnh hơn làm cho $u$ nhỏ hơn. Trong @ex:emx-outward, dòng trôi hướng ra xa tâm ở cả hai phía. Ở đó nó chỉ ngăn cái lạnh của các bức tường.
:::

::: solution exr:emx-touching
*Phần 1.* Đặt $L_+ = L + c_-$. Hệ số cuối của nó là $c + c_- = c_+ \ge 0$, và $L_+ u = Lu + c_- u \ge 0$. Vậy $L_+ (-u) \le 0$, và $-u$ có giá trị lớn nhất $M = 0$ tại $x_1$. Định lý trong trường hợp $c \ge 0$ và $M \ge 0$ cho ta $u = 0$.

*Phần 2.* Đặt $w = v - u \ge 0$. Định lý cơ bản của giải tích, dọc theo đoạn thẳng từ $(u, \nabla u)$ tới $(v, \nabla v)$, cho
$$ f(x, v, \nabla v) - f(x, u, \nabla u) = -c \, w - b \cdot \nabla w , $$
trong đó $c$ và $b$ là các tích phân của $-\partial_s f$ và $-\nabla_p f$ trên đoạn thẳng đó. Chúng liên tục trong $U$. Vậy $-\Delta w + b \cdot \nabla w + cw = 0$. Giả sử $w(x_1) = 0$, và cho $x_2 \in U$. Nối $x_1$ và $x_2$ bằng một đường cong trong $U$. Một lân cận nhỏ $V \Subset U$ của đường cong này mở và liên thông, và $b$ và $c$ bị chặn trong $V$. Theo phần 1, $w = 0$ trong $V$, nên $w(x_2) = 0$.

*Phần 3.* Tại một điểm mà $u = v$, với $u \le v$ ta cũng có $u' = v'$. Vậy $u$ và $v$ là nghiệm của cùng một bài toán giá trị ban đầu, và định lý Picard-Lindelöf cho $u = v$. Định lý này chỉ cần $u = v$ và $u' = v'$ tại một điểm, và không cần thứ tự $u \le v$. Với $n \ge 2$ điều này sai: các hàm điều hòa $x_1 x_2$ và $0$ có cùng giá trị và cùng gradient tại $0$.
:::

::: solution exr:emx-convex-direction
Đặt $\bar \lambda = \sup_U x_1$ và $\Sigma_\lambda = U \cap \{ x_1 > \lambda \}$ với $0 < \lambda < \bar \lambda$. Một đường thẳng theo hướng $e_1$ cắt $U$ thì cắt nó theo một khoảng $(-\ell, \ell)$, do tính lồi và tính đối xứng. Nếu $\lambda < x_1 < \ell$, thì $-\ell < 2\lambda - x_1 < \ell$. Vậy $x^\lambda \in U$ với $x \in \Sigma_\lambda$, và $x^\lambda \in \bar U$ với $x \in \bar \Sigma_\lambda$. Phương trình của $w_\lambda$ giống như trước.

*Giá trị biên.* Trên mặt phẳng, $w_\lambda = 0$. Một điểm $x \in \partial \Sigma_\lambda$ với $x_1 > \lambda$ nằm trên $\partial U$, nên $u(x) = 0$ và $w_\lambda(x) = u(x^\lambda) \ge 0$. Điều này là đủ cho bước 2.

*Mỗi thành phần.* Cho $V$ là một thành phần của $\Sigma_\lambda$, và giả sử $w_\lambda \ge 0$. Lấy $x \in V$ và di chuyển nó theo hướng $e_1$ tới đầu mút $y$ của khoảng chứa nó, $y_1 = \ell$. Đường đi nằm trong $V$ cho tới $y$. Vì $-\ell < 2\lambda - \ell < \ell$, ảnh $y^\lambda$ nằm trong $U$, và $w_\lambda(y) = u(y^\lambda) > 0$. Vậy $w_\lambda$ không bằng $0$ trong $V$, và @cor:emx-positive cho $w_\lambda > 0$ trong $V$. Một điểm $x_0 \in U$ của mặt phẳng là điểm biên của một nửa hình cầu nhỏ nằm trong một thành phần. Nửa hình cầu này chứa một hình cầu trong tại $x_0$, và như trước $\partial_1 u(x_0) < 0$.

*Mặt phẳng di động.* Các bước 2 và 3 chỉ dùng thể tích của $\Sigma_\lambda$, một tập compact $K$, và tính liên tục đều của $u$ trên $\bar U$. Chúng không thay đổi. Cuối cùng $w_\lambda \ge 0$ với mọi $\lambda \in (0, \bar \lambda)$. Vậy $\partial_1 u < 0$ với $x_1 > 0$, và $\lambda \to 0$ cho $u(-x_1, x') \ge u(x)$ với $x_1 > 0$. Hàm $u(-x_1, x')$ thỏa mãn cùng các giả thiết đó, nên dấu bằng xảy ra. Bước 4 với mọi hướng không dùng được ở đây.
:::

::: solution exr:emx-serrin
Đặt $\lambda = \lambda^*$, $\Sigma = \Sigma_\lambda$ và $T = \{ x_1 = \lambda \}$.

*Phần 1.* Do tính liên tục, $\bar \Sigma' \subset \bar U$, nên $w$ xác định trên $\bar \Sigma$. Nó điều hòa, vì $\Delta u = -1$ tại $x$ và tại $x^\lambda$. Theo @cor:emx-comparison, $u \ge 0$, và $u > 0$ trong $U$ theo @cor:emx-positive. Trên $T$ ta có $w = 0$, và trên phần còn lại của $\partial \Sigma$ ta có $w = u(x^\lambda) \ge 0$. Vậy $w \ge 0$, và @cor:emx-positive cho hai khả năng nói trên trong mỗi thành phần.

*Phần 2.* Cho $p \in \partial \Sigma \cap \partial U$ với $p_1 > \lambda$ và $p^\lambda \in \partial U$. Ở gần $p$, chỏm nằm về một phía của một mặt thuộc lớp $C^2$, nên $p$ là một điểm biên của một thành phần $V$ và có một hình cầu trong nằm trong $V$. Ta có $w(p) = 0$. Ở gần $p^\lambda$, tập $\Sigma'$ nằm trong $U$ và chạm vào $\partial U$, nên hai biên có cùng pháp tuyến ở đó. Do đó đạo hàm theo pháp tuyến hướng ra ngoài của $u(x^\lambda)$ tại $p$ là $\partial_\nu u (p^\lambda) = -\kappa$, và đạo hàm đó của $u$ tại $p$ cũng là $-\kappa$. Vậy $\partial_\nu w(p) = 0$. Nếu $w > 0$ trong $V$, điều này mâu thuẫn với @cor:emx-positive. Vậy $w = 0$ trong $V$.

*Phần 3, các đạo hàm.* Trên $\partial U$ ở gần $0$, gradient của $u$ bằng $\kappa$ nhân với pháp tuyến trong, nên
$$ \partial_n u = \frac{\kappa}{\sqrt{1 + |\nabla \psi|^2}} , \qquad \partial_i u = -\frac{\kappa \, \partial_i \psi}{\sqrt{1 + |\nabla \psi|^2}} \quad (i < n) \qquad \text{tại } (x', \psi(x')) . $$
Ta lấy đạo hàm theo $x_j$, $j < n$, tại $x' = 0$, nơi $\nabla \psi = 0$. Điều này cho $\partial_{nj} u(0) = 0$ và $\partial_{ij} u(0) = -\kappa \, \partial_{ij} \psi(0)$. Hàm $w(x) = u(-x_1, x_2, \dots) - u(x)$ lẻ theo $x_1$. Vậy tại $0$ chỉ các đạo hàm $\partial_1 w = -2 \partial_1 u = 0$ và $\partial_{1j} w = -2 \partial_{1j} u$ với $j \ge 2$ có thể khác $0$. Với $j = n$, đạo hàm sau bằng $0$. Với $2 \le j < n$, nó là $2 \kappa \, \partial_{1j} \psi(0)$. Ảnh của chỏm nằm trong $U$, nên $\psi(x_1, x_2, \dots) - \psi(-x_1, x_2, \dots) \ge 0$ với $x_1 > 0$ nhỏ. Theo công thức Taylor, vế trái là $2 x_1 \sum_{j = 2}^{n - 1} \partial_{1j} \psi(0) \, x_j + o(|x'|^2)$. Các $x_j$ có thể nhận cả hai dấu, nên $\partial_{1j} \psi(0) = 0$. Do đó $w(x) = o(|x|^2)$.

*Phần 3, phép so sánh.* Cho $w > 0$ trong thành phần $V$ tại $0$. Với $r$ nhỏ, hình cầu $B_r(y)$, $y = r e_n$, nằm trong $U$ và chỉ chạm vào $\partial U$ tại $0$, và nửa của nó với $x_1 > 0$ nằm trong $V$. Cho $D$ là nửa vành $x_1 > 0$, $\frac r2 < |x - y| < r$, và $h = x_1 \big( e^{-k|x-y|^2} - e^{-kr^2} \big)$. Vì $y_1 = 0$, ta được
$$ \Delta h = x_1 e^{-k|x - y|^2} \big( 4k^2 |x - y|^2 - 2kn - 4k \big) > 0 \quad \text{trong } D $$
với $k$ lớn. Trên nửa mặt cầu $|x - y| = \frac r2$, $x_1 \ge 0$, ta có $w \ge \delta x_1$ với một số $\delta > 0$: tại các điểm có $x_1 = 0$, là các điểm nằm trong $U$, đạo hàm $\partial_1 w$ dương theo @cor:emx-positive, và ở nơi khác $w > 0$. Vậy $w \ge \varepsilon h$ ở đó với $\varepsilon > 0$ nhỏ. Trên phần còn lại của $\partial D$ ta có $h = 0 \le w$. Theo phép so sánh, $w \ge \varepsilon h$ trong $D$. Tại $x = (t, 0, \dots, 0, t)$ ta có $|x - y|^2 = r^2 - 2rt + 2t^2$, nên $h(x) = t e^{-kr^2} ( e^{2krt - 2kt^2} - 1 ) \ge k r e^{-kr^2} t^2$ với $t > 0$ nhỏ. Điều này mâu thuẫn với $w = o(|x|^2)$. Vậy $w = 0$ trong $V$.

*Phần 4.* Bây giờ $w = 0$ trong một thành phần $V$ của chỏm. Trên phần của $\partial V$ nằm ngoài $T$ ta có $u(x^\lambda) = u(x) = 0$, nên $x^\lambda \in \partial U$. Cho $V'$ là ảnh của $V$ và $W = V \cup V' \cup (U \cap T \cap \partial V)$. Tập này mở: quanh một điểm của $U \cap T \cap \partial V$, một hình cầu nhỏ có một nửa nằm trong $V$ và nửa kia nằm trong $V'$. Các điểm biên của $W$ nằm trên $\partial U$, nên $W$ cũng đóng trong $U$. Vì $U$ liên thông, $W = U$, và $U$ đối xứng qua $T$.

Hướng $e_1$ là tùy ý. Vậy với mỗi hướng $e$, tập $U$ đối xứng qua một mặt phẳng trực giao với $e$. Mặt phẳng này chứa khối tâm của $U$, điểm mà ta gọi là $0$. Vậy $U$ bất biến dưới mọi phép phản xạ qua các mặt phẳng đi qua $0$, và các phép này đưa mỗi điểm của một mặt cầu tâm $0$ tới mọi điểm khác của mặt cầu đó. Vì $U$ mở và liên thông, nó là một hình cầu $B_R$ hoặc một vành $\{ \rho < |x| < R \}$. Trong một vành, ảnh của chỏm sẽ rời khỏi $U$ trước khi mặt phẳng tới $0$, cụ thể là khi $2\lambda - R < \rho$. Khi đó $\lambda^* > 0$, và mặt phẳng đối xứng sẽ không chứa $0$. Vậy $U$ là một hình cầu.
:::

::: solution exr:emx-logistic-unique
*Phần 1.* Theo @prop:emx-logistic, mỗi nghiệm như vậy thỏa mãn $0 < u < 1$. Vậy nó nằm giữa nghiệm dưới $0$ và nghiệm trên $1$, và $u \le v$ với $v = u_{\max}$. Ta lấy $v$ làm hàm thử trong phương trình của $u$, và lấy $u$ làm hàm thử trong phương trình của $v$. Hai vế trái bằng nhau, nên
$$ 0 = \mu \int_U \big( u (1 - u) v - v (1 - v) u \big) \, dx = \mu \int_U u v (v - u) \, dx . $$
Hàm dưới dấu tích phân không âm, và $uv > 0$. Vậy $u = v$.

*Phần 2.* Từ @eq:emx-logistic-test ta có $\int u^2 \varphi_1 = \big( 1 - \frac{\lambda_1}\mu \big) \int u \varphi_1$. Theo bất đẳng thức Cauchy-Schwarz, $\big( \int u \varphi_1 \big)^2 \le \int u^2 \varphi_1 \int \varphi_1$. Ta chia cho $\int u \varphi_1 > 0$. Khi $\mu \to \lambda_1$, trung bình có trọng số của $u_\mu$ tiến tới $0$: quần thể mất dần một cách liên tục, chứ không phải bằng một bước nhảy.
:::

::: solution exr:emx-cube
Đặt $Q' = Q \cap \{ x_n > 0 \}$, và cho $z$ là hàm so sánh. Ta có $|\varphi| \le M$, $|\Delta \varphi| \le F$ và $\varphi = 0$ khi $x_n = 0$. Hơn nữa
$$ -\Delta z = -\frac{M}{d^2} \big( 2 (n - 1) - 2 (n - 1) \big) + F = F . $$
Trên biên của $Q'$: với $0 \le x_n \le d$ ta có $x_n ( nd - (n - 1) x_n ) \ge 0$ và $x_n (d - x_n) \ge 0$, nên $z \ge 0$. Khi $|x_i| = d$ với $i < n$ ta có $z \ge M$. Khi $x_n = d$, biểu thức trong ngoặc ít nhất là $d^2$, nên $z \ge M$. Do đó $|\varphi| \le z$ trên $\partial Q'$, và theo @cor:emx-comparison cả trong $Q'$. (Nếu $u$ không liên tục trên $\bar Q$, hãy dùng một hình lập phương nhỏ hơn và cho nó lớn dần.) Với $x' = 0$ và $x_n \to 0$
$$ |\partial_n u(0)| = \lim \frac{|\varphi(0, x_n)|}{x_n} \le \lim \Big( \frac{M}{d^2} \big( nd - (n - 1) x_n \big) + \frac F2 (d - x_n) \Big) = \frac nd M + \frac d2 F . $$
:::

::: solution exr:emx-gidas
*Phần 1.* Đặt $\lambda_0 = \frac{\rho + R}2$ và $\lambda_0 \le \lambda < R$. Một điểm $x$ của chỏm $\Sigma_\lambda = \{ |x| < R, x_1 > \lambda \}$ có $x^\lambda_1 = 2\lambda - x_1 > 2 \lambda_0 - R = \rho$, nên $|x^\lambda| > \rho$. Như trong một hình cầu, $|x^\lambda| < |x| < R$. Vậy chỏm và ảnh của nó nằm trong $A$. Trên phần cong, $u(x) = 0$ và $x^\lambda \in A$, trừ điểm $x = R e_1$ nếu $\lambda = \lambda_0$. Vậy $w_\lambda \ge 0$ trên $\partial \Sigma_\lambda$, và nó không bằng $0$ ở mọi nơi. Các bước 1 đến 3 của chứng minh dùng được với mọi $\lambda > \lambda_0$, và do tính liên tục, $w_{\lambda_0} \ge 0$. Khẳng định trong bước 1 cho $\partial_1 u < 0$ tại các điểm của $A$ với $x_1 = \lambda$, khi $\lambda_0 \le \lambda < R$. Tại $x = r e_1$ đây là đạo hàm theo bán kính, và mỗi hướng đều có thể lấy làm $e_1$.

Vậy điểm mà $u$ lớn nhất có $|x| < \frac{\rho + R}2$. Trong @fig:emx-annulus (b), điểm đó có $1 < |x| < \frac32$.

*Phần 2.* Với $x \in \Sigma_\lambda$ và $\lambda > 0$ ta có $|x^\lambda| < |x|$, nên $f(|x^\lambda|, s) \ge f(|x|, s)$. Do đó
$$ -\Delta w_\lambda = f(|x^\lambda|, u(x^\lambda)) - f(|x|, u(x)) \ge f(|x|, u(x^\lambda)) - f(|x|, u(x)) = -c_\lambda w_\lambda $$
với $|c_\lambda| \le \gamma$. Vậy $-\Delta w_\lambda + c_\lambda w_\lambda \ge 0$. Nguyên lý cho thể tích nhỏ và @cor:emx-positive chỉ cần bất đẳng thức này. Các giá trị biên và các bước 2 đến 4 giữ nguyên.
:::

::: solution exr:emx-sliding
*Phần 1.* Đặt $D_\tau = (-a, a - \tau) \times \omega$. Trong $D_\tau$ ta có $-\Delta w_\tau + c_\tau w_\tau = 0$ với $|c_\tau| \le \gamma$, hằng số Lipschitz của $f$. Bây giờ xét biên. Với $x_1 = -a$ và $y \in \omega$ ta có $w_\tau = u(-a + \tau, y) + 1 > 0$. Với $x_1 = a - \tau$ ta có $w_\tau = 1 - v(a - \tau, y) \ge 0$. Với $y \in \partial \omega$, hai hàm có cùng các giá trị biên tăng, nên $w_\tau \ge 0$. Hàm $w_\tau$ thuộc lớp $C^2$ trên $\bar D_\tau$.

Với $\tau$ gần $2a$, thể tích của $D_\tau$ nhỏ, và @prop:emx-small-volume cho $w_\tau \ge 0$. Cho $\tau^*$ là cận dưới đúng của mọi $\tau$ sao cho $w_\sigma \ge 0$ với mọi $\sigma \in [\tau, 2a)$, và giả sử $\tau^* > 0$. Do tính liên tục, $w_{\tau^*} \ge 0$. Nó khác $0$ ở gần $x_1 = -a$, và $D_{\tau^*}$ liên thông. Vậy $w_{\tau^*} > 0$ theo @cor:emx-positive. Chọn một tập compact $K \subset D_{\tau^*}$ sao cho phần còn lại có thể tích nhỏ hơn một nửa thể tích cho phép. Với $\tau < \tau^*$ gần $\tau^*$ ta có $w_\tau > 0$ trên $K$, và $|D_\tau \setminus K|$ nhỏ hơn thể tích cho phép. Trên biên của $D_\tau \setminus K$ ta có $w_\tau \ge 0$. Vậy $w_\tau \ge 0$ trong $D_\tau$. Điều này mâu thuẫn với cách chọn $\tau^*$, và $\tau^* = 0$.

*Phần 2.* Khi $\tau \to 0$, phần 1 cho $u \ge v$. Đổi vai trò của $u$ và $v$, ta được $v \ge u$. Vậy $u = v$. Khi đó $w_\tau = u(x + \tau e_1) - u(x) \ge 0$, và theo lập luận trên, nó dương trong $D_\tau$ với mỗi $\tau > 0$. Vậy $u$ tăng ngặt theo $x_1$.
:::

::: solution exr:emx-first-mu
Với $100$ khoảng, chương trình cho $9.88$ trên $(0, 1)$. Lưới có $\lambda_1 = 40000 \sin^2 \frac{\pi}{200} = 9.869$, và khoảng có $\pi^2 = 9.870$. Với $20 \times 20$ ô vuông, chương trình cho $19.72$. Lưới có $\lambda_1 = 3200 \sin^2 \frac{\pi}{40} = 19.698$, và hình vuông có $2 \pi^2 = 19.739$.

Phép chia đôi có độ chính xác $0.01$. Với $\mu$ lớn hơn $\lambda_1$ một chút, nghiệm gần với $s \varphi_1$, và @eq:emx-logistic-test cho $s = \big( 1 - \frac{\lambda_1}\mu \big) \int \varphi_1^2 / \int \varphi_1^3$. Với $\varphi_1 = \sin \pi x$, thương của hai tích phân là $\frac{3\pi}8 = 1.178$. Vậy $s < 0.001$ nếu $\mu - \lambda_1 < 0.0084$. Trên hình vuông, thương là $1.178^2 = 1.388$, và số tương ứng là $0.014$. Câu trả lời lớn hơn giá trị đúng một lượng như vậy. Ở gần $\lambda_1$ phép lặp cũng chậm, vì mỗi bước nhân các hàm lặp với một thừa số gần $1$.
:::

::: solution exr:emx-lean-maximum
Tại một điểm cực đại địa phương, $u' = 0$. Vì $u'' > 0$, điểm này cũng là một điểm cực tiểu địa phương. Vậy $u$ là hằng số ở gần điểm đó, và $u'' = 0$ ở đó.

```lean
import Mathlib

theorem no_local_max (u : ℝ → ℝ) (hu : ContDiffOn ℝ 2 u (Set.Ioo 0 1))
    (h : ∀ x ∈ Set.Ioo (0 : ℝ) 1, -deriv (deriv u) x < 0) :
    ∀ x ∈ Set.Ioo (0 : ℝ) 1, ¬ IsLocalMax u x := by
  intro x hx hmax
  have hc : ContinuousAt u x := hu.continuousOn.continuousAt (isOpen_Ioo.mem_nhds hx)
  have hpos : 0 < deriv (deriv u) x := by linarith [h x hx]
  have hmin := isLocalMin_of_deriv_deriv_pos hpos hmax.deriv_eq_zero hc
  have heq : u =ᶠ[nhds x] fun _ => u x := by
    filter_upwards [hmax, hmin] with y h1 h2 using le_antisymm h1 h2
  have h0 : deriv (deriv u) x = 0 := by
    rw [heq.deriv.deriv_eq]
    simp
  linarith
```
:::
