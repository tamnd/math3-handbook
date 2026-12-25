---
title: "Lời giải"
source: content/N13-harmonic-analysis/04-singular-integrals/solutions.md
source_hash: "514abc39"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hcz-opening
1. Ta có $|\xi_i \xi_j| \le \frac12 (\xi_i^2 + \xi_j^2) \le \frac12 |\xi|^2$ với $i \ne j$. Vậy nhân tử không quá $\frac12$.
2. Cho $u(x) = v(x_1) w(s x_2)$ với $v, w \ne 0$ và $s \to 0$. Khi đó $\Delta u = \partial_1^2 u + s^2 v(x_1) w''(s x_2)$. Chuẩn của $\partial_1^2 u$ là $s^{-1/2} \lVert v'' \rVert_2 \lVert w \rVert_2$, và chuẩn của số hạng cuối nhỏ hơn bởi một thừa số cỡ $s^2$. Vậy thương của các chuẩn tiến tới $1$.
3. Chỉ có $a = n$. Lũy thừa khả tích ở gần $0$ với $a < n$, và khả tích ở xa $0$ với $a > n$. Vậy $a = n$ hỏng ở cả hai đầu.
:::

::: answer chk:hcz-decomposition
1. Với $\alpha = 3$ hình lập phương dừng duy nhất là $[0, \frac14)$ với trung bình $4$. Vậy $g = 4$ ở đó, và $b$ bằng $4$ trên $[0, \frac18)$ và $-4$ trên $[\frac18, \frac14)$. Với $\alpha = 9$ không có hình lập phương dừng nào, nên $g = f$ và $b = 0$.
2. Không có trung bình nào lớn hơn $\alpha$, nên $g = f$ và $b = 0$.
3. Có, $g$ nhận các giá trị của $f$ và của các trung bình của $f$. Không: tại những điểm của $Q_k$ mà $f = 0$, $b = -m_k$. Nhưng $|b| \le \max(f, m_k)$ trên $Q_k$.
:::

::: answer chk:hcz-weak
1. Trong @eq:hcz-bad-part, ở đó $K(x, z_k) \int b_k \, dy = 0$ được trừ đi. Không có nó ta chỉ dùng được $|K(x, y)| \le A |x - y|^{-n}$, và hàm này không khả tích ở xa $Q_k$. Khi đó không thể lấy tổng theo $k$.
2. Nhân là $K = 0$. Khẳng định là $|\{|af| > \alpha\}| \le \frac{C}{\alpha} \lVert f \rVert_1$ với $C = \sup |a|$, tức là bất đẳng thức Markov.
3. Lúc đầu $T$ chỉ được xác định trên $L^2$. Với $f \in L^1 \cap L^2$ mọi $b_k$ và $g$ thuộc $L^2$, và $\sum_k Tb_k$ hội tụ trong $L^2$ tới $Tb$. Với các $f \in L^1$ khác, ký hiệu $Tf$ không có nghĩa trước @lem:hcz-extension.
:::

::: answer chk:hcz-main
1. Với $|x|^{-n}$ điều kiện @eq:hcz-cancel không đúng. Với $|x|^{-n} \sin |x|$ các tích phân $n\omega_n \int_r^R \frac{\sin t}{t} dt$ bị chặn, nhưng @eq:hcz-smooth không đúng. Nếu $|y| = 1$, độ thay đổi của sin không trở nên nhỏ khi $|x|$ lớn, nên tích phân phân kỳ như $\int \frac{dt}{t}$.
2. Ta có $|K_t(x)| \le A t^{-n} |x/t|^{-n} = A |x|^{-n}$. Trong hai tích phân đặt $x = tx'$ và $y = ty'$.
3. Ánh xạ $x \mapsto -x$ đổi dấu của $\int_{r < |x| < R} K \, dx$, nên tích phân này bằng $0$ với mọi $r < R$.
:::

::: answer chk:hcz-homogeneous
1. Hai điểm $\theta = \pm 1$ cho $-\frac{i\pi}{2} \big( \frac1\pi \operatorname{sgn} \omega + \frac1\pi \operatorname{sgn} \omega \big) = -i \operatorname{sgn} \xi$, vì $\log 1 = 0$.
2. Ta có $\int m(\omega) \, d\sigma(\omega) = \int \Omega(\theta) c \, d\sigma(\theta) = 0$, vì tích phân $c$ của biểu thức trong ngoặc theo $\omega$ không phụ thuộc vào $\theta$. Toán tử đồng nhất có ký hiệu $1$. Nó không phải là tích phân kỳ dị của một nhân như vậy.
3. Trong dạng thứ hai của $T_\varepsilon f$, ở đó $\Omega(-\theta) = -\Omega(\theta)$ cho dấu trừ.
:::

::: answer chk:hcz-riesz
1. Nhân tử thỏa mãn $\overline{-i \xi_j / |\xi|} = i \xi_j / |\xi|$, nên định lý Plancherel cho đẳng thức. Nhân là thực, nên các tích phân bị cắt của một $f$ thực là thực.
2. Nhân tử của $\partial_j$ là $2\pi i \xi_j = -(-i \xi_j / |\xi|) \, 2\pi |\xi|$. Ta cũng có $\sum_j (-i \xi_j / |\xi|) (2\pi i \xi_j) = 2\pi |\xi|$.
3. Theo định lý Plancherel nó là $\int \sum_j \frac{\xi_j^2}{|\xi|^2} |\hat f|^2 \, d\xi = \lVert f \rVert_2^2$.
:::

::: answer chk:hcz-truncations
1. Nhân là $K = 0$, nên $T_\varepsilon = 0$ với mọi $\varepsilon$, và $T^* f = 0$, trong khi $Tf = f$.
2. Bất đẳng thức Kolmogorov, mà hằng số $\frac{1}{1 - r}$ của nó trở thành vô hạn. Một hàm trong $L^1$ yếu không nhất thiết khả tích trên $B$.
3. Ta có $|Tf(x)| = \lim |T_\varepsilon f(x)| \le \sup_\varepsilon |T_\varepsilon f(x)|$ với hầu khắp $x$.
:::

::: answer chk:hcz-vector
1. Theo phần 3 của @chk:hcz-riesz chuẩn đó là $1$. Nhân là vectơ $c_n x |x|^{-n-1}$ có độ dài $c_n |x|^{-n}$, nên $\big\lVert (\sum_j |R_j f|^2)^{1/2} \big\rVert_p \le C_n \max(p, p') \lVert f \rVert_p$.
2. Vế trái không quá $\sum_j \lVert T f_j \rVert_p \le C \sum_j \lVert f_j \rVert_p$, và tổng này không quá $CN$ lần chuẩn ở vế phải. Vậy hằng số sẽ tăng theo $N$.
3. Ta có $\partial_1 \partial_2 (x_1 x_2 u) = u + x_1 \partial_1 u + x_2 \partial_2 u + x_1 x_2 \partial_1 \partial_2 u$. Tại $0$ giá trị này là $u_\varepsilon(0) = \log \varepsilon^2$.
:::

::: answer chk:hcz-computing
1. Trung bình của $|a_j|$ trên toàn bảng là $1$. Trên hai số đầu nó là $2 > \frac32$, nên chúng tạo thành một hình lập phương dừng với $g = 1$. Trên hai số cuối nó là $0$. Vậy $g = (1, 1, 0, 0)$ và $b = (2, -2, 0, 0)$.
2. Các trung bình trên $1$, $4$ và $16$ số là $1$, $\frac14$ và $\frac{1}{16}$. Vậy bảng được mở rộng thành $16$ số, và hình lập phương dừng là hình vuông $[0, 2)^2$.
3. Ở đây $k = \pm(3, 4)$ và $|k| = 5$, nên $R_1 f = \frac35 \sin 2\pi (3x_1 + 4x_2)$.
:::

## Lời giải

::: solution exr:hcz-block
Các trung bình trên $[0, 1)$, $[0, 2)$, $[0, 4)$, $[0, 8)$ là $1$, $\frac12$, $\frac14$, $\frac18$. Số cuối không lớn hơn $\alpha$, nên hình lập phương dừng duy nhất là $[0, 4)$. Ở đó $g = \frac14 = 2\alpha$, và $b$ bằng $\frac34$ trên $[0, 1)$ và $-\frac14$ trên $[1, 4)$.
:::

::: solution exr:hcz-mean-zero
Nhân thứ nhất và nhân thứ ba là lẻ, nên chúng có trung bình $0$. Nhân thứ tư là $\frac{x_1^2 - x_2^2}{|x|^4}$, vì $x_1^4 - x_2^4 = (x_1^2 - x_2^2)|x|^2$, và nó cũng có trung bình $0$. Trên đường tròn nhân thứ hai là $\cos^2 \varphi$ với trung bình $\frac12$. Vậy $\frac{x_1^2}{|x|^4} - \frac{1}{2|x|^2}$ có trung bình $0$.
:::

::: solution exr:hcz-r1r2
Ký hiệu là $(-i)^2 \frac{\xi_1 \xi_2}{|\xi|^2} = -\frac{\xi_1 \xi_2}{|\xi|^2}$. Theo @ex:hcz-symbol nhân trong mặt phẳng là $\frac{x_1 x_2}{\pi |x|^4}$.
:::

::: solution exr:hcz-scaling
Phép thế $y = \frac{y'}{r}$ trong $T_\varepsilon$ cho $T(f_r) = (Tf)_r$ với $f_r(x) = f(rx)$. Vì $\lVert f_r \rVert_p = r^{-n/p} \lVert f \rVert_p$, cận cho $f_r$ nói rằng $\lVert Tf \rVert_q \le C r^{n/q - n/p} \lVert f \rVert_p$ với mọi $r > 0$. Nếu $p \ne q$, cho $r \to 0$ hoặc $r \to \infty$ sao cho vế phải tiến tới $0$. Khi đó $Tf = 0$ với mọi $f$ này, và chúng trù mật trong $L^2$.
:::

::: solution exr:hcz-gradient
Cho $|x - z| > 2|y - z|$. Đoạn thẳng từ $x - z$ đến $x - y$ có độ dài $|y - z| < \frac12 |x - z|$, nên các điểm của nó cách $0$ ít nhất $\frac12 |x - z|$. Tích phân của $\nabla k$ dọc theo đoạn thẳng cho
$$ |k(x - y) - k(x - z)| \le |y - z| \, A \Big( \frac{|x - z|}{2} \Big)^{-n-1} = 2^{n+1} A \, \frac{|y - z|}{|x - z|^{n+1}} . $$
Đây là điều kiện 2, và điều kiện 3 là cùng cận đó cho $k(x - y) - k(w - y)$. Bây giờ dùng @eq:hcz-kernel-hormander.
:::

::: solution exr:hcz-riesz-lower
Theo @eq:hcz-riesz-squares $f = -\sum_j R_j (R_j f)$. Vậy $\lVert f \rVert_p \le \lVert H \rVert_p \sum_j \lVert R_j f \rVert_p$ theo @cor:hcz-riesz-norm.
:::

::: solution exr:hcz-ball
Cho $x = (1 + h, 0)$ với $0 < h < \frac1{10}$. Điểm này nằm ngoài hình tròn đóng, nên $R_1 1_B(x) = \frac{1}{2\pi} \int_B \frac{x_1 - y_1}{|x - y|^3} dy$, và hàm dưới dấu tích phân dương. Cho $y = x - r(\cos \varphi, \sin \varphi)$ với $|\varphi| \le \frac\pi4$ và $5h \le r \le \frac45$. Khi đó $2(1 + h) r \cos \varphi \ge 1.4 \, r \ge 3h + r^2$, nên $|y|^2 = (1 + h)^2 - 2(1 + h) r \cos \varphi + r^2 \le 1$. Do đó $y \in B$, và
$$ R_1 1_B(x) \ge \frac{1}{2\pi} \int_{-\pi/4}^{\pi/4} \cos \varphi \, d\varphi \int_{5h}^{4/5} \frac{dr}{r} = \frac{\sqrt2}{2\pi} \log \frac{4}{25h} . $$
Biểu thức này tiến tới $\infty$ khi $h \to 0$. Ở ngoài hình tròn đóng $R_1 1_B$ liên tục, nên nó không bị chặn trên các tập có độ đo dương.
:::

::: solution exr:hcz-not-l1
Cho $m = \int f \, dx$ và $s > 0$. Chọn $\rho$ sao cho $f_2 = f 1_{\{|x| > \rho\}}$ có $\lVert f_2 \rVert_1 \le \min(s, \frac m2)$, và cho $f_1 = f - f_2$. Với $R \ge 4\rho$ gọi $E_R$ là tập mà trên đó $R < |x| < 2R$ và $x_1 \ge \frac12 |x|$. Độ đo của nó là $\kappa R^n$ với $\kappa > 0$. Với $x \in E_R$ và $|y| \le \rho$ ta có $x_1 - y_1 \ge \frac14 |x|$ và $|x - y| \le 2|x|$. Vậy theo @prop:hcz-kernel-formula, hầu khắp nơi trên $E_R$
$$ R_1 f_1(x) \ge c_n \frac{|x| / 4}{(2|x|)^{n+1}} \int f_1 \, dy \ge 2 c' m R^{-n} $$
với $c' > 0$ chỉ phụ thuộc vào $n$. Theo cận yếu, $|R_1 f_2| > c' m R^{-n}$ đúng trên một tập có độ đo không quá $\frac{C s}{c' m} R^n$. Chọn $s$ nhỏ đến mức số này không quá $\frac\kappa2 R^n$. Khi đó $R_1 f \ge c' m R^{-n}$ trên một phần của $E_R$ có độ đo ít nhất $\frac\kappa2 R^n$, nên $\int_{E_R} |R_1 f| \, dx \ge \frac12 \kappa c' m$. Các tập $E_R$ với $R = 4\rho, 8\rho, 16\rho, \dots$ rời nhau, nên tích phân của $|R_1 f|$ bằng vô hạn.
:::

::: solution exr:hcz-cauchy-riemann
Cho $f = \partial_1 u + i \partial_2 u$, nên $\hat f = 2\pi i (\xi_1 + i \xi_2) \hat u$. Khi đó
$$ \widehat{\partial_j u} = \frac{\xi_j}{\xi_1 + i\xi_2} \hat f = \frac{\xi_j (\xi_1 - i \xi_2)}{|\xi|^2} \hat f , \qquad \partial_j u = -R_j (R_1 - i R_2) f . $$
Vậy $C_p = 2 \lVert H \rVert_p^2$ là một hằng số dùng được.
:::

::: solution exr:hcz-l2
Với $\xi = 0$ dùng @eq:hcz-cancel. Cho $\xi \ne 0$ và $\rho = \frac{1}{|\xi|}$.

*Khi $|x|$ nhỏ.* Phần của tích phân trên $\varepsilon < |x| < \min(\rho, R)$ bằng $0$ hoặc không quá
$$ \Big| \int K(x) \, dx \Big| + \int_{|x| < \rho} \frac{A}{|x|^n} \, 2\pi |x| |\xi| \, dx \le A + 2\pi n \omega_n A , $$
vì $|e^{-2\pi i x \cdot \xi} - 1| \le 2\pi |x| |\xi|$.

*Khi $|x|$ lớn.* Cho $a = \max(\varepsilon, \rho)$. Nếu $a \ge R$, không còn lại gì. Nếu không, cho $\kappa = K 1_{\{a < |x| < R\}}$ và $I = \int \kappa(x) e^{-2\pi i x \cdot \xi} dx$. Cho $z = \frac{\xi}{2|\xi|^2}$, nên $|z| = \frac\rho2$ và $z \cdot \xi = \frac12$. Nếu ta thay $x$ bằng $x - z$, ta được $I = -\int \kappa(x - z) e^{-2\pi i x \cdot \xi} dx$. Trung bình của hai dạng cho
$$ 2|I| \le \int_{|x| > 2|z|} |\kappa(x) - \kappa(x - z)| \, dx + \int_{|x| \le \rho} |\kappa(x - z)| \, dx , $$
vì $\kappa(x) = 0$ với $|x| \le \rho \le a$. Tích phân thứ nhất không quá $(1 + 2n\omega_n \log 3) A$ theo @lem:hcz-truncated. Trong tích phân thứ hai $\rho \le a < |x - z| \le \frac32 \rho$ tại những điểm mà hàm dưới dấu tích phân khác $0$, nên nó không quá $A n\omega_n \log \frac32$.

Tổng của các cận là $C_n A$. Theo bất đẳng thức Young và định lý tích chập, $T_{\varepsilon,R}$ có nhân tử @eq:hcz-l2, và định lý Plancherel cho khẳng định.
:::

::: solution exr:hcz-riesz-rotation
*Các nhân tử.* Gọi $m_j$ là nhân tử của $T_j$. Biến đổi của $f_\rho$ là $\hat f(\rho\xi)$. Vậy các biến đổi của hai vế của @eq:hcz-covariance là $m_j(\xi) \hat f(\rho\xi)$ và $\sum_k \rho_{kj} m_k(\rho\xi) \hat f(\rho\xi)$. Với một hàm Gauss $f$ điều này cho $m(\rho\xi) = \rho \, m(\xi)$ với hầu khắp $\xi$. Tương tự $m(r\xi) = m(\xi)$ với mỗi $r > 0$ và hầu khắp $\xi$. Với $m(\xi) = -i \xi / |\xi|$ cả hai đều đúng, nên các $R_j$ thỏa mãn các điều kiện.

*Hướng.* Các tập có độ đo không ở đây phụ thuộc vào $\rho$, nên ta làm trơn $m$. Cho $m^t = m * \varphi_t$ với một hàm xuyên tâm $\varphi \in C_c^\infty(\mathbb{R}^n)$ có tích phân $1$ và $\varphi_t(x) = t^{-n} \varphi(x/t)$. Khi đó $m^t$ liên tục, và $m^t(\rho\xi) = \rho \, m^t(\xi)$ với mọi $\xi$ và $\rho$. Cho $\xi \ne 0$ và cho $e$ là một vectơ đơn vị trực giao với $\xi$. Phép phản xạ $x \mapsto x - 2(x \cdot e)e$ cố định $\xi$, nên nó cố định $m^t(\xi)$, và $m^t(\xi) \cdot e = 0$. Do đó $m^t(\xi) = c_t(\xi) \, \xi / |\xi|$. Nếu $|\xi'| = |\xi|$, có một $\rho$ với $\rho\xi = \xi'$, nên $c_t(\xi') = c_t(\xi)$. Bây giờ cho $t \to 0$. Tại hầu khắp $\xi$ ta có $m^t(\xi) \to m(\xi)$ (@thm:ldiff-lebesgue-differentiation). Vậy $m(\xi) = c(|\xi|) \, \xi / |\xi|$ hầu khắp nơi, với một hàm Borel bị chặn $c$ trên $(0, \infty)$.

*Độ dài.* Với mỗi $r > 0$ ta có $c(rs) = c(s)$ với hầu khắp $s$, theo tọa độ cực. Theo định lý Tonelli có một $s$ sao cho $c(rs) = c(s)$ với hầu khắp $r$. Vậy $c$ là hằng số hầu khắp nơi, và $m_j(\xi) = c \, \xi_j / |\xi|$. Đây là nhân tử của $ic R_j$.
:::

::: solution exr:hcz-sequence
1. Các số $\int_{\varepsilon < |x| < 1} K \, dx$ bị chặn bởi $A$, nên với một dãy $\varepsilon_k \to 0$ nào đó chúng hội tụ. Trong chứng minh phần 2 của @thm:hcz-main giới hạn chỉ được dùng trong @eq:hcz-three-parts. Vậy chứng minh đúng với dãy này.
2. Theo @eq:hcz-imaginary số hạng cuối trong @eq:hcz-three-parts là $\frac{n\omega_n}{is}(1 - \varepsilon^{is}) f(x)$. Với $\varepsilon_k$ ta có $\varepsilon_k^{is} = e^{-2\pi i k} = 1$, nên số hạng này bằng $0$. Với $\varepsilon_k'$ nó là $\frac{n\omega_n}{is}(1 - e^{-i\psi}) f(x)$. Các số hạng khác có cùng giới hạn. Vậy giới hạn thứ hai là giới hạn thứ nhất cộng với $\frac{n\omega_n}{is}(1 - e^{-i\psi})$ lần toán tử đồng nhất.
:::

::: solution exr:hcz-holder
Cho $h = |x - w| > 0$. Với $R$ lớn đến mức $f = 0$ ngoài $B_{R/2}(x)$ và $B_{R/2}(w)$,
$$ Tf(x) = \int_{|x - y| < R} K(x - y) \big( f(y) - f(x) \big) \, dy + f(x) L_R , \qquad L_R = \lim_{\varepsilon \to 0} \int_{\varepsilon < |y| < R} K \, dy . $$
Tích phân hội tụ vì $|y|^{a-n}$ khả tích ở gần $0$. Vậy các tích phân bị cắt hội tụ tại mỗi $x$, và ta lấy giới hạn này làm $Tf(x)$. Theo @eq:hcz-cancel, $|f(x) - f(w)| |L_R| \le A h^a$. Ta so sánh hai tích phân.

*Gần $x$.* Các phần trên $|x - y| < 3h$ không quá $A \int_{|y| < 4h} |y|^{a-n} dy = C h^a$ với $x$ và với $w$.

*Xa $x$.* Cho $3h \le |x - y| < R$. Hiệu của các hàm dưới dấu tích phân là
$$ \big( K(x - y) - K(w - y) \big) \big( f(y) - f(x) \big) + K(w - y) \big( f(w) - f(x) \big) . $$
Theo điều kiện 3 của @def:hcz-kernel số hạng thứ nhất không quá $A h^\delta |x - y|^{a - n - \delta}$, và tích phân của nó không quá $C h^a$ vì $a < \delta$. Trong số hạng thứ hai, ta so sánh tích phân của $K(w - y)$ trên $3h \le |x - y| < R$ với tích phân trên $3h \le |w - y| < R$. Chúng chỉ khác nhau trong các lớp vỏ mà ở đó $|w - y|$ nằm giữa $2h$ và $4h$ hoặc giữa $R - h$ và $R + h$. Vậy tích phân thứ nhất trong hai tích phân này không quá $CA$, và số hạng thứ hai cho không quá $C h^a$. Nếu ta cũng đổi miền $|w - y| < R$ của tích phân cho $w$ thành $|x - y| < R$, sai số không quá $|f(w)|$ lần tích phân của $A |w - y|^{-n}$ trên lớp vỏ cuối. Nó tiến tới $0$ khi $R \to \infty$.
:::

::: solution exr:hcz-doubling
*Các hình lập phương.* Nếu $\mu(Q) = 0$ với một hình lập phương, thì $\mu(2^k Q) = 0$ với mọi $k$ và $\mu = 0$. Vậy $\mu(Q) > 0$ với mọi hình lập phương. Cho $Q \in \mathcal{D}$ có cha $\widehat{Q}$. Vì $\widehat{Q} \subseteq 4Q$, $\mu(\widehat{Q}) \le A^2 \mu(Q)$. Cho $Q' \ne Q$ là một con khác của $\widehat{Q}$. Tương tự $\mu(Q) \le A^2 \mu(Q')$, nên $\mu(\widehat{Q}) \ge (1 + A^{-2}) \mu(Q)$. Do đó $\mu \to \infty$ dọc theo mỗi dãy tăng các hình lập phương nhị phân, và các trung bình của $|f|$ trên chúng tiến tới $0$. Vậy mỗi hình lập phương nhị phân có trung bình của $|f|$ lớn hơn $\alpha$ nằm trong một hình lớn nhất. Gọi $Q_1, Q_2, \dots$ là các hình lớn nhất này. Chúng rời nhau.

*Các phần.* Cho $g$ là trung bình $m_k$ của $f$ theo $\mu$ trên $Q_k$, và $g = f$ ở ngoài, và $b_k = (f - m_k) 1_{Q_k}$. Cha của $Q_k$ có trung bình không quá $\alpha$, nên $|m_k| \le \frac{\mu(\widehat{Q_k})}{\mu(Q_k)} \alpha \le A^2 \alpha$. Cho $x$ ở ngoài mọi $Q_k$. Một hình lập phương nhị phân $Q \ni x$ có cạnh $\ell$ nằm trong hình cầu $B$ quanh $x$ có bán kính $\sqrt n \, \ell$. Hình cầu $B$ nằm trong một hình lập phương $2^i Q$, ở đó $i$ chỉ phụ thuộc vào $n$. Vậy trung bình của $|f - f(x)|$ trên $Q$ không quá $A^i$ lần trung bình trên $B$. Theo @cor:hmx-differentiation nó tiến tới $0$ khi $\ell \to 0$ tại $\mu$-hầu khắp $x$. Các trung bình của $|f|$ trên $Q$ không quá $\alpha$, nên $|f(x)| \le \alpha$.

Phần còn lại như với độ đo Lebesgue: $\int b_k \, d\mu = 0$, $\int |b_k| \, d\mu \le 2 \int_{Q_k} |f| \, d\mu$, $\sum_k \mu(Q_k) \le \frac1\alpha \lVert f \rVert_1$, $\lVert g \rVert_1 \le \lVert f \rVert_1$ và $\lVert g \rVert_2^2 \le A^2 \alpha \lVert f \rVert_1$. Vậy $A^2$ thay thế $2^n$.
:::

::: solution exr:hcz-dini
Ta kiểm tra các điều kiện của @thm:hcz-main. Cho $M = \sup |\Omega|$. Khi đó @eq:hcz-size đúng với $M$, và tích phân trong @eq:hcz-cancel bằng $0$. Cho $|x| > 2|y|$ và $z = x - y$, nên $|z| \ge \frac12 |x|$. Khi đó
$$ \bigg| \frac{x}{|x|} - \frac{z}{|z|} \bigg| \le \frac{|x - z|}{|x|} + |z| \, \bigg| \frac{1}{|x|} - \frac{1}{|z|} \bigg| \le \frac{2|y|}{|x|} . $$
Theo định lý giá trị trung bình cho $t^{-n}$ trên $t \ge \frac12 |x|$,
$$ |K(z) - K(x)| \le w\Big( \frac{2|y|}{|x|} \Big) \frac{1}{|z|^n} + M \, \bigg| \frac{1}{|z|^n} - \frac{1}{|x|^n} \bigg| \le 2^n w\Big( \frac{2|y|}{|x|} \Big) \frac{1}{|x|^n} + 2^{n+1} n M \frac{|y|}{|x|^{n+1}} . $$
Trong tọa độ cực, tích phân trên $|x| > 2|y|$ của số hạng thứ nhất là $2^n n\omega_n \int_{2|y|}^\infty w\big( \frac{2|y|}{r} \big) \frac{dr}{r} = 2^n n \omega_n \int_0^1 w(t) \frac{dt}{t}$, và của số hạng thứ hai là $2^n n^2 \omega_n M$. Cả hai hữu hạn và không phụ thuộc vào $y$. Vậy @eq:hcz-smooth đúng, và @thm:hcz-main cho hai loại cận. Về sự hội tụ hầu khắp nơi, xin xem bài báo.
:::

::: solution exr:hcz-llogl
*Phần 1.* Theo chứng minh của @prop:hcz-symbol các tích phân bị cắt không quá $\int |\Omega(\theta)| \big( 2 \log \frac{1}{|\omega \cdot \theta|} + C \big) d\sigma$. Với $a \ge 0$ và $b \ge 0$ ta có $ab \le a \log(1 + a) + e^b$. Để thấy điều này, chú ý rằng với $a > 0$ cố định, giá trị lớn nhất của $ab - e^b$ theo $b$ đạt tại $b = \log a$, và nó là $a \log a - a$. Với $a = 4|\Omega|$ và $b = \frac12 \log \frac{1}{|\omega \cdot \theta|}$ tích phân không quá
$$ \int 4|\Omega| \log(1 + 4|\Omega|) \, d\sigma + \int |\omega \cdot \theta|^{-1/2} \, d\sigma + C \int |\Omega| \, d\sigma . $$
Tích phân thứ hai không phụ thuộc vào $\omega$. Nó hữu hạn, vì $|x_1|^{-1/2}$ khả tích trên hình cầu đơn vị. Vậy các tích phân bị cắt có một cận không phụ thuộc vào $\varepsilon$, $R$ và $\xi$. Giới hạn và sự hội tụ trên $L^2$ suy ra theo hội tụ bị trội, như trong mệnh đề.

*Phần 2.* Cho $1 < p < \infty$ và $f \in L^2 \cap L^p$. Theo @thm:hcz-rotations $\lVert R_j T f \rVert_p \le \frac\pi2 \lVert H \rVert_p \lVert \Omega_j \rVert_1 \lVert f \rVert_p$. Trên $L^2$ ta có $T = -\sum_j R_j (R_j T)$. Vậy theo @cor:hcz-riesz-norm và theo tính trù mật
$$ \lVert Tf \rVert_p \le \frac\pi2 \, \lVert H \rVert_p^2 \sum_{j=1}^n \lVert \Omega_j \rVert_1 \, \lVert f \rVert_p . $$
:::

::: solution exr:hcz-compute
Hàm `Ratios` của gói chương trình tính $\partial_1 \partial_2 u = -R_1 R_2 \Delta u$ trên một lưới $256^2$ điểm. Một lưới $128^2$ điểm cho cùng các số đó với sai lệch không quá $0.003$.

| $\varepsilon$ | $f_\varepsilon$: $p = 1.1$ | $p = 2$ | $p = 8$ | $h_\varepsilon$: $p = 1.1$ | $p = 2$ | $p = 8$ |
| --- | --- | --- | --- | --- | --- | --- |
| $0.4$ | $0.406$ | $0.310$ | $0.158$ | $0.486$ | $0.487$ | $0.625$ |
| $0.2$ | $0.567$ | $0.342$ | $0.157$ | $0.477$ | $0.481$ | $0.732$ |
| $0.1$ | $0.728$ | $0.351$ | $0.157$ | $0.470$ | $0.477$ | $0.838$ |

Với $p = 2$ mỗi tỉ số không quá $\frac12$, vì $|\xi_1 \xi_2| \le \frac12 |\xi|^2$. Gần $0$ hàm $f_\varepsilon$ giống như $\Delta u_\varepsilon$ trong @ex:hcz-endpoints, một đỉnh cao, và tỉ số của nó tăng với $p$ gần $1$. Hàm $h_\varepsilon$ giống như $\Delta v_\varepsilon$, một hàm bị chặn có một điểm gãy, và tỉ số của nó tăng với $p$ lớn. Với mỗi $p$ cố định mà $1 < p < \infty$ các tỉ số vẫn bị chặn. Chương 6 chuyển các cận như vậy từ $\mathbb{R}^n$ sang xuyến.
:::

::: solution exr:hcz-lean
Khối có số thứ tự $k$ và độ dài $2^m$ chứa các $a_j$ với $2^m k \le j < 2^m (k + 1)$. Ta so sánh các tổng chứ không so sánh các trung bình. Cận $2\alpha$ đi xuống theo cây. Nếu tổng trên một khối không quá $\alpha 2^{m+1}$ và mọi $a_j \ge 0$, thì tổng trên mỗi nửa không quá $2\alpha \cdot 2^m$.

```lean
import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

variable (a : ℕ → ℚ) (α : ℚ)

/-- The sum of `a` over the `k`-th block of length `2 ^ m`. -/
def S : ℕ → ℕ → ℚ
  | 0, k => a k
  | m + 1, k => S m (2 * k) + S m (2 * k + 1)

/-- The largest blocks in the `k`-th block of length `2 ^ m` with a mean above `α`. -/
def cut : ℕ → ℕ → List (ℕ × ℕ)
  | 0, k => if α < a k then [(0, k)] else []
  | m + 1, k => if α * 2 ^ (m + 1) < S a (m + 1) k then [(m + 1, k)]
      else cut m (2 * k) ++ cut m (2 * k + 1)

theorem lt_of_mem {m k : ℕ} {q : ℕ × ℕ} (h : q ∈ cut a α m k) : α * 2 ^ q.1 < S a q.1 q.2 := by
  induction m generalizing k with
  | zero => by_cases c : α < a k <;> simp_all [cut, S]
  | succ m ih =>
    by_cases c : α * 2 ^ (m + 1) < S a (m + 1) k
    · simp only [cut, ite_eq_left c, List.mem_singleton] at h; subst h; exact c
    · simp only [cut, ite_eq_right c, List.mem_append] at h
      exact h.elim ih ih

theorem S_nonneg (ha : ∀ j, 0 ≤ a j) (m k : ℕ) : 0 ≤ S a m k := by
  induction m generalizing k with
  | zero => exact ha k
  | succ m ih => exact add_nonneg (ih _) (ih _)

theorem le_of_mem (ha : ∀ j, 0 ≤ a j) {m k : ℕ} {q : ℕ × ℕ} (h : q ∈ cut a α m k)
    (hr : S a m k ≤ α * 2 ^ m) : S a q.1 q.2 ≤ 2 * α * 2 ^ q.1 := by
  suffices H : ∀ m k, q ∈ cut a α m k → S a m k ≤ 2 * α * 2 ^ m → S a q.1 q.2 ≤ 2 * α * 2 ^ q.1 by
    refine H m k h (hr.trans ?_)
    have := (S_nonneg a ha m k).trans hr
    linarith
  intro m
  induction m with
  | zero =>
    intro k h hk
    by_cases c : α < a k
    · simp only [cut, ite_eq_left c, List.mem_singleton] at h; subst h; exact hk
    · simp [cut, ite_eq_right c] at h
  | succ m ih =>
    intro k h hk
    by_cases c : α * 2 ^ (m + 1) < S a (m + 1) k
    · simp only [cut, ite_eq_left c, List.mem_singleton] at h; subst h; exact hk
    · simp only [cut, ite_eq_right c, List.mem_append] at h
      have h1 := S_nonneg a ha m (2 * k)
      have h2 := S_nonneg a ha m (2 * k + 1)
      have h3 : S a m (2 * k) + S a m (2 * k + 1) ≤ α * 2 ^ (m + 1) := not_lt.mp c
      rw [pow_succ] at h3
      exact h.elim (fun h => ih _ h (by linarith)) (fun h => ih _ h (by linarith))

theorem le_or_mem {m k j : ℕ} (hj : j / 2 ^ m = k) :
    a j ≤ α ∨ ∃ q ∈ cut a α m k, j / 2 ^ q.1 = q.2 := by
  induction m generalizing k with
  | zero =>
    simp only [pow_zero, Nat.div_one] at hj; subst hj
    by_cases c : α < a j
    · exact Or.inr ⟨(0, j), by simp [cut, c], by simp⟩
    · exact Or.inl (not_lt.mp c)
  | succ m ih =>
    by_cases c : α * 2 ^ (m + 1) < S a (m + 1) k
    · exact Or.inr ⟨(m + 1, k), by simp [cut, c], hj⟩
    · rw [pow_succ, ← Nat.div_div_eq_div_mul] at hj
      have h : j / 2 ^ m = 2 * k ∨ j / 2 ^ m = 2 * k + 1 := by omega
      simp only [cut, ite_eq_right c, List.mem_append]
      rcases h with h | h
      · exact (ih h).imp_right fun ⟨q, hq, e⟩ => ⟨q, Or.inl hq, e⟩
      · exact (ih h).imp_right fun ⟨q, hq, e⟩ => ⟨q, Or.inr hq, e⟩

example : cut (fun j => if j = 0 then 8 else 0) 1 3 0 = [(2, 0)] := by decide +kernel
```

Dòng cuối là @ex:hcz-one-cube với các ô có độ dài $\frac18$: khối lớn nhất có $2^2$ ô, nên nó là $[0, \frac12)$.
:::
