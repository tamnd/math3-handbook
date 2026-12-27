---
title: "Lời giải"
source: content/N24-integral-equations/03-hilbert-schmidt-kernels/solutions.md
source_hash: "f5c50f94"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hske-opening
1. Ta cần $(n - \frac12)^2 \pi^2 > 1000$, nên $n - \frac12 > 10.07$. Số $n$ đầu tiên như vậy là 11.
2. Sai số trong $f$ là $10^{-6} / s_4 = 10^{-6} / (3.69 \cdot 10^{-4}) = 0.0027$.
3. Ta có $(K f)(x) = x \int_0^1 y f(y) \, dy$, nên mọi hàm $K f$ là bội của $x$. Với $f = x$, tích phân là $\frac13$. Vậy $\frac13$ là trị riêng khác 0 duy nhất.
:::

::: answer chk:hske-expansion
1. Nhân là $1 \cdot 1$, và hằng số 1 có chuẩn 1. Vậy có một giá trị kỳ dị $s_1 = 1$, với $e_1 = \tilde e_1 = 1$.
2. Ta có $s = 2$, $e_n = e$ và $\tilde e_n = -e$, vì $K e = -2 e = 2 \cdot (-e)$.
3. Cả hai, vì $\min q = \max q = c$. Vậy $\lambda_n = n^2 \pi^2 + c$.
:::

::: answer chk:hske-schmidt
1. Trong $L^2$, sai số là $\big( \sum_{n \ge 2} s_n^2 \big)^{1/2} = 0.0491$. Tổng của mọi $s_n^2$ là $\lVert k \rVert^2 = \frac16$, nên sai số này cũng là $\big( \frac16 - \frac{16}{\pi^4} \big)^{1/2}$. Theo chuẩn toán tử, sai số là $s_2 = \frac{4}{9 \pi^2} = 0.0450$.
2. Dùng phần 3 với $A = B = T$ và $m = n$.
3. Phần 2 với $A = K_1$, $B = K_2$, $m = 3$ và $n - 1$ ở vị trí của $n$ cho ta $s_{n+3}(K) \le s_4(K_1) + s_n(K_2) = s_n(K_2)$.
:::

::: answer chk:hske-smooth
1. Với $y$ cố định, hàm $\min(x, y)$ liên tục tuyệt đối theo $x$, với đạo hàm bằng 1 khi $x < y$ và bằng 0 khi $x > y$. Vậy có thể dùng $r = 1$, và $n^{3/2} s_n \to 0$. Đạo hàm này có bước nhảy, nên không thể dùng $r = 2$. Các giá trị chính xác $\frac{1}{(n - \frac12)^2 \pi^2}$ giảm nhanh hơn, như $n^{-2}$.
2. Mỗi đạo hàm theo $x$ cấp $r$ có môđun không vượt quá $|b(y)|$, nên thuộc $L^2$. Vậy $n^r s_n \to 0$ với mọi $r$. Việc $b$ không trơn không ảnh hưởng gì.
3. Hạng của $P$ không vượt quá $r$, nên $s_{r+1}(P) = 0$. Khi đó phần 2 của @lem:hske-approximation-numbers cho $s_{r+j}(K) \le s_j(V^r D)$.
:::

::: answer chk:hske-analytic
1. Các bán trục là $\frac12 (2 + \frac12) = 1.25$ và $\frac12 (2 - \frac12) = 0.75$. Vậy $1.2$ thuộc $E_2$, còn $1.3$ và $0.8 i$ thì không.
2. Cực điểm theo $x$ nằm tại $y + 2 \in [2, 3]$. Nếu bán trục $\frac12 (\rho + \frac1\rho)$ nhỏ hơn 2, tức là $\rho < 2 + \sqrt3 = 3.73$, thì nhân bị chặn trên $E_\rho$ bởi cùng một hằng số với mọi $y$, và áp dụng được định lý. Với $\rho = 2 + \sqrt3$, điểm 2 nằm trên biên của $E_\rho$. Vậy $M(y) \ge \frac1y$, và $M$ không thuộc $L^2[0, 1]$. Với $\rho$ lớn hơn, cực điểm thuộc $E_\rho$ khi $y$ nhỏ. Vậy câu trả lời là $\rho < 2 + \sqrt3$.
3. Nhân này là một tổng của 6 tích $x^j b_j(y)$. Vậy hạng của nó không vượt quá 6, và $s_n = 0$ với $n \ge 7$.
:::

::: answer chk:hske-weyl
1. Nếu có một trị riêng $\mu \ne 0$, thì $|\mu_1|$ là bán kính phổ, vì mọi điểm khác 0 của phổ đều là trị riêng. Ngoài ra, $s_1 = \lVert T \rVert$.
2. Theo @thm:hske-smooth với $r = 2$, ta có $n^{5/2} s_n \to 0$. Vậy $s_n \le C n^{-5/2}$, và @cor:hske-weyl-sums cho $|\mu_n| \le C e^{5/2} n^{-5/2}$.
3. Ma trận $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ có $\mu_1 = \mu_2 = 1$ và $s_1 s_2 = |\det A| = 1$. Vì $s_1^2 + s_2^2 = 3$, hai giá trị kỳ dị khác nhau. Vậy $s_1 > 1 > s_2$.
:::

::: answer chk:hske-picard
1. Ta có $(K f)(x) = x \int_0^1 y f(y) \, dy$. Vậy có nghiệm khi và chỉ khi $g = c x$. Không gian $N(K)^\perp$ gồm các bội của $y$, và $f^\dagger(y) = 3 c y$, vì $\int_0^1 y \cdot 3 c y \, dy = c$.
2. Sai số là $\sum_{n \le 5} \frac{\delta_n}{s_n} e_n$ với $\sum |\delta_n|^2 \le 10^{-6}$. Chuẩn của nó không vượt quá $\frac{10^{-3}}{s_5} = 0.032$, và một sai số theo hướng $\tilde e_5$ đạt tới giá trị này.
3. Cả hai khẳng định đều sai. Tổng trong @eq:hske-picard là hữu hạn, nên có nghiệm với mỗi $g \perp N(K^*)$. Nếu $s_N$ là giá trị kỳ dị cuối cùng, thì $\lVert f \rVert \le \frac{1}{s_N} \lVert K f \rVert$ với mọi $f \in N(K)^\perp$.
:::

::: answer chk:hske-tikhonov
1. Ở đây $s_1 = 1$ và $e_1 = \tilde e_1 = 1$. Vậy $f_\alpha = \frac{1}{1 + \alpha}$, và hàm này tiến tới 1.
2. Có: $\delta^{1/2} \to 0$ và $\delta^2 / \alpha = \delta^{3/2} \to 0$. Cận là $\frac12 \delta^{3/4} + \frac12 \lVert w \rVert \, \delta^{1/4}$. Vậy tốc độ là $\delta^{1/4}$, chậm hơn tốc độ $\delta^{1/2}$ ứng với $\alpha = \delta$.
3. Không. Hàm $(V^* w)(y) = \int_y^1 w(x) \, dx$ liên tục và bằng 0 tại $y = 1$.
:::

::: answer chk:hske-jentzsch
1. Với $f = 1$, ta có $1 \le (K 1)(x) \le 2$. Vậy phần 1 của @prop:hske-iteration cho $1 \le \rho \le 2$.
2. Toán tử này tự liên hợp, nên $\mu$ là số thực, và phần thực và phần ảo của một hàm riêng thỏa mãn cùng một phương trình. Cho $w \ne 0$ là một hàm riêng thực. Nếu $w \ge 0$ hoặc $-w \ge 0$, thì $\mu = \rho$ theo phần 3 của @thm:hske-jentzsch. Vậy $w$ có cả giá trị dương và giá trị âm.
3. Ở hai chỗ. Một hàm liên tục không âm và có tích phân bằng 0 thì bằng 0 khắp nơi. Từ đó ta được $K |w| = \rho |w|$. Ngoài ra, hai hàm liên tục bằng nhau hầu khắp nơi thì bằng nhau khắp nơi. Từ đó ta được $w = \zeta |w|$ tại mỗi điểm.
:::

## Bài tập

::: solution exr:hske-sum
1. Ta có $(K f)(x) = x \int f + \int y f(y) \, dy$, nên một hàm riêng ứng với $\mu \ne 0$ có dạng $u = a + bx$. Khi đó $\int u = a + \frac b2$ và $\int y u = \frac a2 + \frac b3$, và $K u = \mu u$ nói rằng
$$ \mu a = \frac a2 + \frac b3 , \qquad \mu b = a + \frac b2 . $$
Hệ này có một nghiệm khác 0 nếu $(\mu - \frac12)^2 = \frac13$. Vậy $\mu = \frac12 \pm \frac{1}{\sqrt3}$, tức là $1.0774$ và $-0.0774$. Nhân đối xứng, nên các giá trị kỳ dị là các môđun $s_1 = \frac{1}{\sqrt3} + \frac12 = 1.0774$ và $s_2 = \frac{1}{\sqrt3} - \frac12 = 0.0774$.
2. Ta có $s_1^2 + s_2^2 = 2 \big( \frac14 + \frac13 \big) = \frac76$, và $\int_0^1 \int_0^1 (x^2 + 2xy + y^2) \, dx \, dy = \frac13 + \frac12 + \frac13 = \frac76$.
:::

::: solution exr:hske-bridge
1. Theo bước 2 của chứng minh của @prop:hske-potential, toán tử $G$ với nhân này là nghịch đảo của $u \mapsto -u''$ với $u(0) = u(1) = 0$. Vậy các hàm riêng của nó là $e_n = \sqrt2 \sin n \pi x$, với các trị riêng $\frac{1}{n^2 \pi^2}$, và
$$ \min(x, y) - xy = \sum_{n=1}^\infty \frac{2}{n^2 \pi^2} \sin n\pi x \, \sin n\pi y . $$
Đẳng thức này đúng trong $L^2([0, 1]^2)$ theo @eq:hske-hermitian. Các số hạng không vượt quá $\frac{2}{n^2 \pi^2}$ về giá trị tuyệt đối, nên chuỗi hội tụ đều, và tổng của nó liên tục. Hai hàm liên tục bằng nhau hầu khắp nơi thì bằng nhau tại mỗi điểm.
2. Vế trái là $\frac12 - \frac14 = \frac14$. Ở vế phải, $\sin^2 \frac{n\pi}{2}$ bằng 1 với $n$ lẻ và bằng 0 với $n$ chẵn. Vậy $\frac14 = \frac{2}{\pi^2} \sum_{n \text{ lẻ}} \frac{1}{n^2}$, và $\sum_{m \ge 1} \frac{1}{(2m - 1)^2} = \frac{\pi^2}{8}$.
:::

::: solution exr:hske-cosine
1. Ta có $\cos(x - y) = \cos x \cos y + \sin x \sin y$. Các hàm $\cos$ và $\sin$ độc lập tuyến tính trên mỗi đoạn có độ dài dương, nên hạng là 2.
2. Trên $[0, 2\pi]$, các hàm $\frac{\cos x}{\sqrt\pi}$ và $\frac{\sin x}{\sqrt\pi}$ là trực chuẩn. Vậy công thức trong phần 1 là một khai triển theo giá trị kỳ dị với $s_1 = s_2 = \pi$ (phần 2 của @prop:hske-kernel-expansion).
3. Với mỗi $\theta \in [0, \pi)$,
$$ \cos(x - y) = \cos(x - \theta) \cos(y - \theta) + \sin(x - \theta) \sin(y - \theta) , $$
và hai tích này có chuẩn $\pi$. Vậy tích thứ nhất là một nhân có hạng 1 với sai số $\pi = s_2$, và theo @thm:hske-schmidt, không có nhân nào có hạng 1 tốt hơn. Các $\theta$ khác nhau cho các nhân khác nhau. Điều này không mâu thuẫn với tính duy nhất trong định lý, vì $s_1 = s_2$.
:::

::: solution exr:hske-gram
1. Toán tử $V$ có nhân $v(x, y) = 1$ với $y < x$ và bằng 0 với $y > x$. Vậy $V^* V$ có nhân
$$ \int_0^1 v(x, y) v(x, z) \, dx = \int_{\max(y, z)}^1 dx = 1 - \max(y, z) , $$
và $V V^*$ có nhân $\int_0^1 v(x, y) v(z, y) \, dy = \min(x, z)$.
2. Ta có $\int_0^1 (1 - x) \, dx = \frac12$ và $\int_0^1 x \, dx = \frac12$. Cả hai số đều là $\int_0^1 \int_0^1 |v(x, y)|^2 \, dx \, dy = \sum s_n^2$. Với $V^* V$, ta lấy tích phân theo $x$ trước, còn với $V V^*$, ta lấy tích phân theo $y$ trước.
:::

::: solution exr:hske-min-error
1. Theo @thm:hske-schmidt, $E_N^2 = \frac{1}{\pi^4} \sum_{n > N} (n - \frac12)^{-4}$. Hàm $x^{-4}$ lồi, nên giá trị của nó tại điểm giữa của một đoạn không vượt quá giá trị trung bình của nó trên đoạn ấy. Do đó
$$ \sum_{n > N} \Big( n - \frac12 \Big)^{-4} \le \int_N^\infty x^{-4} \, dx = \frac{1}{3 N^3} . $$
Hàm này giảm, nên $(n - \frac12)^{-4} \ge \int_{n - 1/2}^{n + 1/2} x^{-4} \, dx$, và tổng ít nhất bằng $\int_{N + 1/2}^\infty x^{-4} \, dx = \frac{1}{3 (N + \frac12)^3}$.
2. Với $N = 1507$, cận trên là $0.99993 \cdot 10^{-6}$. Với $N = 1506$, cận dưới là $1.000428 \cdot 10^{-6}$. Sai số $E_N$ giảm theo $N$.
:::

::: solution exr:hske-circle
1. Đặt $\varphi_n(x) = e^{2\pi i n x}$. Các hàm này là một hệ trực chuẩn đầy đủ của $L^2[0, 1]$, và $k \in L^2([0, 1]^2)$ vì $\int_0^1 \int_0^1 |c(x - y)|^2 \, dx \, dy = \lVert c \rVert^2$. Với $t = x - y$ và chu kỳ 1,
$$ (K \varphi_n)(x) = \int_0^1 c(t) e^{2\pi i n (x - t)} \, dt = \hat c(n) \varphi_n(x) . $$
Nếu $K f = \mu f$ với $\mu \ne 0$ và $f \ne 0$, thì $(\hat c(n) - \mu) \langle \varphi_n, f \rangle = 0$ với mọi $n$, và có một $\langle \varphi_n, f \rangle$ khác 0. Vậy $\mu$ là một trong các số $\hat c(n)$. Viết $\hat c(n) = |\hat c(n)| \zeta_n$ với $|\zeta_n| = 1$. Khi đó
$$ k(x, y) = \sum_{\hat c(n) \ne 0} |\hat c(n)| \cdot \zeta_n \varphi_n(x) \cdot \overline{\varphi_n(y)} $$
trong $L^2$, vì hai vế ứng với cùng một toán tử. Các hàm $\zeta_n \varphi_n$ là trực chuẩn. Vậy phần 2 của @prop:hske-kernel-expansion cho các giá trị kỳ dị.
2. Toán tử $K$ có dạng đường chéo trong hệ $(\varphi_n)$. Vậy nó tự liên hợp khi và chỉ khi mọi $\hat c(n)$ là số thực. Điều này có nghĩa là $c(-t) = \overline{c(t)}$ với hầu khắp $t$.
3. Phép lấy tích phân từng phần cho $\hat c(n) = \frac{i}{2\pi n}$ với $n \ne 0$, và $\hat c(0) = 0$. Vậy $s_{2m-1} = s_{2m} = \frac{1}{2\pi m}$, và $n s_n \to \frac1\pi$. Trên hình vuông, $k(x, y) = x - y + \frac12$ với $y > x$, và nhân bằng $x - y - \frac12$ với $y < x$. Vậy bước nhảy là $-1$, và @eq:hske-jump với $r = 0$, $a = -1$ và $b = 1$ cũng cho $\frac1\pi$.
:::

::: solution exr:hske-abs
1. Đặt $x = 2x' - 1$ và $y = 2y' - 1$. Ánh xạ $f \mapsto \sqrt2 f(2x' - 1)$ từ $L^2[-1, 1]$ vào $L^2[0, 1]$ là unita, và biến $K$ thành toán tử với nhân $2 |2x' - 2y'| = 4 |x' - y'|$ trên $[0, 1]^2$. Toán tử này có cùng các giá trị kỳ dị. Với mỗi $y'$, hàm $x' \mapsto 4|x' - y'|$ liên tục tuyệt đối, và đạo hàm của nó là $4$ hoặc $-4$. Vậy áp dụng được định lý với $r = 1$.
2. Toán tử $W^2$ có nhân $(x - y)_+$. Vậy $K = 2 W^2 - R$, trong đó $R$ có nhân $x - y$ và có hạng 2. Ánh xạ trong phần 1 biến $W$ thành $2V$, nên $s_n(W) = \frac{2}{(n - \frac12) \pi}$. Bây giờ $2n + 1 = 2 + (2n - 2) + 1$. Phần 2 của @lem:hske-approximation-numbers với $s_3(R) = 0$, rồi phần 3 với $n - 1$ thay cho cả hai số, cho ta
$$ s_{2n+1}(K) \le s_{2n-1}(2 W^2) \le 2 s_n(W)^2 = \frac{8}{(n - \frac12)^2 \pi^2} . $$
:::

::: solution exr:hske-equality
1. Một ma trận chuẩn tắc có dạng $A = U D U^*$ với $U$ là ma trận unita và $D$ là ma trận đường chéo. Vậy $A^* A = U |D|^2 U^*$, và các giá trị kỳ dị là $|\mu_1| \ge |\mu_2| \ge \cdots$. Các tích bằng nhau.
2. Các giá trị kỳ dị của khối $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ thỏa mãn $s^2 + s'^2 = 3$ và $s s' = 1$, nên $s = \frac{\sqrt5 + 1}{2} = 1.618$ và $s' = \frac{\sqrt5 - 1}{2} = 0.618$. Ma trận $A$ có các giá trị kỳ dị $s$, $s'$ và $c$, và các trị riêng 1, 1 và $c$. Với $n = 2$, vế trái của @eq:hske-weyl là 1, và vế phải là $s \cdot \max(s', c)$. Vế phải bằng 1 khi và chỉ khi $c \le \frac{\sqrt5 - 1}{2}$. Ma trận này không chuẩn tắc: phần tử đầu tiên của $A A^*$ là 2, còn phần tử đầu tiên của $A^* A$ là 1. Vậy có dấu bằng với một $n$ chưa đủ để một ma trận là chuẩn tắc.
:::

::: solution exr:hske-picard-volterra
1. Ta có $(V^* h)(y) = \int_y^1 h(x) \, dx$. Nếu tích phân này bằng 0 với mọi $y$, thì $h = 0$ hầu khắp nơi. Vậy $N(V^*) = \{0\}$, và @thm:hske-picard nói rằng tổng hữu hạn khi và chỉ khi $V f = g$ có một nghiệm $f \in L^2[0, 1]$. Theo định lý cơ bản cho các hàm liên tục tuyệt đối (@thm:ldiff-ftc), điều này có nghĩa là $g$ bằng hầu khắp nơi một hàm liên tục tuyệt đối với $g(0) = 0$ và $g' = f \in L^2[0, 1]$. Ngoài ra, $N(V) = \{0\}$. Vậy nghiệm là $f^\dagger = g'$, và tổng là $\lVert f^\dagger \rVert^2 = \int_0^1 |g'|^2$.
2. Với $g = 1$, ta có $\langle \tilde e_n, g \rangle = \sqrt2 \, \frac{1 - \cos \omega_n}{\omega_n} = \frac{\sqrt2}{\omega_n}$. Vậy mỗi số hạng của tổng là 2, và tổng là vô hạn: $g(0) \ne 0$. Với $g = x$, phép lấy tích phân từng phần cho $\langle \tilde e_n, g \rangle = \sqrt2 \, \frac{\sin \omega_n}{\omega_n^2} = \pm \frac{\sqrt2}{\omega_n^2}$. Các số hạng là $\frac{2}{\omega_n^2}$, và tổng của chúng là $\frac{8}{\pi^2} \sum \frac{1}{(2n - 1)^2} = 1 = \int_0^1 |g'|^2$.
:::

::: solution exr:hske-tikhonov-unique
1. Trong một không gian Hilbert, đẳng thức hình bình hành cho $\frac12 \lVert a \rVert^2 + \frac12 \lVert b \rVert^2 - \lVert \frac{a + b}{2} \rVert^2 = \frac14 \lVert a - b \rVert^2$. Dùng đẳng thức này cho $a = Kf - g$, $b = Kh - g$, và cho $a = \sqrt\alpha f$, $b = \sqrt\alpha h$. Cộng hai đẳng thức lại.
2. Đặt $m = \inf_C \Phi_\alpha \ge 0$, và cho $f_j \in C$ với $\Phi_\alpha(f_j) \to m$. Điểm giữa $\frac12 (f_i + f_j)$ thuộc $C$, nên $\Phi_\alpha$ tại đó ít nhất bằng $m$. Theo phần 1,
$$ \frac\alpha4 \lVert f_i - f_j \rVert^2 \le \frac12 \Phi_\alpha(f_i) + \frac12 \Phi_\alpha(f_j) - m \to 0 \qquad (i, j \to \infty) . $$
Vậy $(f_j)$ là một dãy Cauchy. Giới hạn $f$ của nó thuộc tập đóng $C$, và $\Phi_\alpha(f) = m$, vì $\Phi_\alpha$ liên tục. Nếu $h \in C$ là một điểm cực tiểu thứ hai, thì cũng bất đẳng thức ấy, áp dụng cho $f$ và $h$, cho ta $\frac\alpha4 \lVert f - h \rVert^2 \le m - m = 0$.
3. Đặt $c = \int_0^1 f$. Khi đó $\Phi_\alpha(f) = |c + 1|^2 + \alpha \lVert f \rVert^2$. Trên $L^2[0, 1]$, công thức @eq:hske-tikhonov với $s_1 = 1$ cho hằng số $f = -\frac{1}{1 + \alpha}$. Với $f \ge 0$, ta có $c \ge 0$, nên $\Phi_\alpha(f) \ge 1$, và dấu bằng chỉ xảy ra với $f = 0$. Vậy điểm cực tiểu trên tập này là 0. Ở đây ta cũng được điểm này từ nghiệm thứ nhất bằng cách thay các giá trị âm bằng 0. Với các nhân khác, nói chung điều này không đúng.
:::

::: solution exr:hske-landweber
1. Ảnh của $K^*$ là tập con của bao tuyến tính đóng của các $e_n$, nên mọi $f_m$ thuộc bao tuyến tính đóng này. Đặt $x_m = \langle e_n, f_m \rangle$, $s = s_n$ và $c = \langle \tilde e_n, g \rangle$. Khi đó $x_0 = 0$ và $x_{m+1} = (1 - s^2) x_m + s c$. Bằng quy nạp, $x_m = \frac{1 - (1 - s^2)^m}{s} \, c$.
2. Theo chứng minh của @thm:hske-picard, $\langle \tilde e_n, g \rangle = s_n \langle e_n, f^\dagger \rangle$. Vậy
$$ f^\dagger - f_m = \sum_n (1 - s_n^2)^m \langle e_n, f^\dagger \rangle \, e_n . $$
Vì $0 < s_n \le \lVert K \rVert < 1$, mỗi thừa số thuộc $[0, 1)$ và tiến tới 0. Theo định lý hội tụ trội cho các tổng, $\lVert f^\dagger - f_m \rVert \to 0$.
3. Hàm $f_m^\delta - f_m$ có các hệ số $\varphi(s_n) \langle \tilde e_n, g^\delta - g \rangle$ với $\varphi(s) = \frac{1 - (1 - s^2)^m}{s}$. Theo bất đẳng thức Bernoulli, $(1 - s^2)^m \ge 1 - m s^2$. Vậy $\varphi(s) \le \min(\frac1s, ms) \le \sqrt m$, và bất đẳng thức Bessel cho cận cần tìm. Sai số toàn phần không vượt quá $\sqrt m \, \delta + \lVert f_m - f^\dagger \rVert$. Sai số này tiến tới 0 nếu $m(\delta) \to \infty$ và $m(\delta) \, \delta^2 \to 0$, chẳng hạn với $m$ gần $\frac1\delta$. Số bước đóng vai trò của $\frac1\alpha$.
:::

::: solution exr:hske-one-plus-xy
1. Ta có $K u = \int u + x \int y u$, nên $u = a + bx$ và $\mu a = a + \frac b2$, $\mu b = \frac a2 + \frac b3$. Từ đó $(\mu - 1)(\mu - \frac13) = \frac14$, nên $\mu = \frac{4 \pm \sqrt{13}}{6}$, tức là $1.26759$ và $0.06574$. Với $a = 1$, ta có $b = 2 (\mu - 1)$. Các hàm riêng là $1 + 0.5352 x$ và $1 - 1.8685 x$. Hàm thứ nhất dương trên $[0, 1]$. Hàm thứ hai đổi dấu tại $x = 0.5352$.
2. Với $f_0 = 1$, ta được $f_1 = K 1 = 1 + \frac x2$, và thương nằm giữa $m_0 = 1$ và $M_0 = \frac32$. Tiếp theo,
$$ (K f_1)(x) = \int_0^1 \Big( 1 + \frac y2 \Big) dy + x \int_0^1 \Big( y + \frac{y^2}{2} \Big) dy = \frac54 + \frac23 x . $$
Thương $\big( \frac54 + \frac23 x \big) / \big( 1 + \frac x2 \big)$ đơn điệu theo $x$. Vậy $m_1 = \frac54 = 1.25$ và $M_1 = \frac{23}{18} = 1.2778$.
:::

::: solution exr:hske-hoelder
1. Đặt $d_N(x, y) = N \int_Z d(x', y) \, dx'$ với $x$ thuộc đoạn $Z$ của phép chia. Đây là một tổng của $N$ tích, mỗi tích gồm hàm chỉ thị của một đoạn $Z$ và một hàm của $y$. Các hàm của $y$ này thuộc $L^2(I)$, theo bất đẳng thức Cauchy-Schwarz và định lý Fubini. Vậy toán tử $D_N$ có hạng không vượt quá $N$. Hai điểm của $Z$ có khoảng cách không vượt quá $\frac1N$, nên $|d(x, y) - d_N(x, y)| \le L(y) N^{-\alpha}$, và $\lVert d - d_N \rVert \le \lVert L \rVert N^{-\alpha}$. Theo phần 2 của @lem:hske-approximation-numbers với $s_{N+1}(D_N) = 0$,
$$ s_{2N}(D) \le s_N(D - D_N) \le \frac{\lVert d - d_N \rVert}{\sqrt N} \le \lVert L \rVert \, N^{-1/2 - \alpha} , $$
vì $N s_N(T)^2 \le \sum_j s_j(T)^2$.
2. Ta lấy $K = P + V^r D$ từ chứng minh của @thm:hske-smooth, và dùng phần 3 của bổ đề $r$ lần. Vì $(r + 2) n = r + r (n - 1) + 2n$,
$$ s_{(r + 2) n}(K) \le s_{r(n - 1) + 2n}(V^r D) \le s_n(V)^r \, s_{2n}(D) \le \Big( \frac{2}{\pi n} \Big)^r \lVert L \rVert \, n^{-1/2 - \alpha} . $$
Với $m \ge r + 2$, lấy $n$ sao cho $(r + 2) n \le m < (r + 2)(n + 1) \le 2 (r + 2) n$. Khi đó $s_m(K) \le s_{(r+2)n}(K) \le C n^{-r - 1/2 - \alpha} \le C' m^{-r - 1/2 - \alpha}$.
:::

::: solution exr:hske-tikhonov-order
Giả sử $f^\dagger \ne 0$.

1. Từ $\alpha f_\alpha + K^* K f_\alpha = K^* g = K^* K f^\dagger$, ta được $(\alpha I + K^* K)(f^\dagger - f_\alpha) = \alpha f^\dagger$. Vậy $\alpha \lVert f^\dagger \rVert \le (\alpha + \lVert K \rVert^2) \lVert f_\alpha - f^\dagger \rVert$. Ta được phép chọn $g^\delta = g$, nên $\lVert f_{\alpha(\delta)} - f^\dagger \rVert = o(\delta^{2/3})$. Do đó $\frac{\alpha(\delta)}{\alpha(\delta) + \lVert K \rVert^2} = o(\delta^{2/3})$. Vậy $\alpha(\delta) \to 0$, và khi đó $\alpha(\delta) = o(\delta^{2/3})$.
2. Có vô hạn giá trị kỳ dị, nên $\delta = s_j^3 \to 0$ khi $j \to \infty$. Với $g^\delta = g + \delta \tilde e_j$, công thức @eq:hske-tikhonov cho
$$ f_\alpha^\delta - f_\alpha = \frac{s_j \delta}{s_j^2 + \alpha} \, e_j . $$
Ở đây $\alpha = o(\delta^{2/3}) = o(s_j^2)$. Vậy $\alpha \le s_j^2$ với mọi $j$ đủ lớn, và chuẩn ít nhất bằng $\frac{\delta}{2 s_j} = \frac12 s_j^2 = \frac12 \delta^{2/3}$. Nhưng theo giả thiết, cả $f_\alpha^\delta$ và $f_\alpha$ đều cách $f^\dagger$ một khoảng $o(\delta^{2/3})$. Đây là một mâu thuẫn.

Vậy $f^\dagger = 0$. Với mọi nghiệm khác, không có quy tắc chọn $\alpha$ nào cho một tốc độ tốt hơn $\delta^{2/3}$. Cận trong phần 2 của @prop:hske-rates là điều tốt nhất mà phương pháp này làm được.
:::

::: solution exr:hske-schur
1. Ta sắp xếp danh sách sao cho các trị riêng bằng nhau đứng cạnh nhau. Mỗi không gian $E(\nu)$ có số chiều hữu hạn và bất biến. Theo @thm:spec-schur, nó có một cơ sở mà trong đó $T$ có dạng tam giác trên với $\nu$ trên đường chéo. Ta xếp các cơ sở này nối tiếp nhau, theo thứ tự của danh sách. Kết quả là một dãy $x_1, x_2, \dots$ các vectơ độc lập tuyến tính (@thm:jor-decomposition) sao cho $T x_n - \mu_n x_n$ thuộc bao tuyến tính $M_{n-1}$ của $x_1, \dots, x_{n-1}$. Quá trình Gram-Schmidt cho các vectơ trực chuẩn $\varphi_n$ với cùng các bao tuyến tính $M_n$, và $\varphi_n - c_n x_n \in M_{n-1}$ với một số $c_n$. Các bao tuyến tính này bất biến. Vậy $T \varphi_n - \mu_n \varphi_n \in M_{n-1}$, và $\langle \varphi_n, T \varphi_n \rangle = \mu_n$.
2. Bổ sung vào $(\varphi_n)$ một hệ trực chuẩn $(z_m)$ để được một hệ đầy đủ. Khi đó
$$ \lVert T \rVert_{\mathrm{HS}}^2 = \sum_n \lVert T \varphi_n \rVert^2 + \sum_m \lVert T z_m \rVert^2 \ge \sum_n |\langle \varphi_n, T \varphi_n \rangle|^2 = \sum_n |\mu_n|^2 . $$
3. Giả sử có dấu bằng. Khi đó $T z_m = 0$ với mọi $m$. Ngoài ra, $\lVert T \varphi_n \rVert = |\mu_n|$. Vectơ $T \varphi_n - \mu_n \varphi_n$ trực giao với $\varphi_n$, nên $\lVert T \varphi_n \rVert^2 = |\mu_n|^2 + \lVert T \varphi_n - \mu_n \varphi_n \rVert^2$, và $T \varphi_n = \mu_n \varphi_n$. Vậy $T$ có dạng đường chéo trong một hệ trực chuẩn đầy đủ, và $T T^* = T^* T$.

Bây giờ cho $T$ chuẩn tắc. Khi đó $T - \mu$ chuẩn tắc, và $\lVert (T - \mu) x \rVert = \lVert (T^* - \bar\mu) x \rVert$ với mọi $x$. Vậy $T x = \mu x$ kéo theo $T^* x = \bar\mu x$. Bằng quy nạp, ta chỉ ra rằng $T \varphi_n = \mu_n \varphi_n$. Với $j < n$, ta đã biết $T^* \varphi_j = \bar\mu_j \varphi_j$, nên $\langle \varphi_j, T \varphi_n \rangle = \langle T^* \varphi_j, \varphi_n \rangle = \mu_j \langle \varphi_j, \varphi_n \rangle = 0$. Nhưng $T \varphi_n - \mu_n \varphi_n$ thuộc bao tuyến tính của các $\varphi_j$ này, nên bằng 0.

Còn phải chỉ ra rằng $T = 0$ trên không gian $Z$ gồm mọi vectơ trực giao với mọi $\varphi_n$. Cũng như trên, $T$ và $T^*$ biến $Z$ vào $Z$. Gọi $S$ là thu hẹp của $T$ lên $Z$. Toán tử này compact, và không có trị riêng $\nu \ne 0$ nào, vì $E(\nu)$ là tập con của bao tuyến tính của các $\varphi_n$. Nếu $S \ne 0$, thì $S^* S$ có một trị riêng $s^2 > 0$, và không gian riêng $F$ của trị riêng này có số chiều hữu hạn. Vì $S$ giao hoán với $S^* S$, nó biến $F$ vào $F$. Vậy $S$ có một vectơ riêng trong $F$, với một trị riêng $\nu$. Vì $\lVert S z \rVert = s \lVert z \rVert$ trên $F$, ta có $|\nu| = s \ne 0$, mâu thuẫn. Vậy $S = 0$, và có dấu bằng.
:::

::: solution exr:hske-heat
1. Ta có $g = K f$ với nhân $k(x, y) = \frac2\pi \sum_{n \ge 1} e^{-n^2 T} \sin nx \, \sin ny$. Các $e_n$ là trực chuẩn, nên đây là khai triển theo giá trị kỳ dị, với $s_n = e^{-n^2 T}$ và $\tilde e_n = e_n$.
2. Các $e_n$ là một hệ trực chuẩn đầy đủ của $L^2(0, \pi)$, nên $N(K^*) = \{0\}$. Theo tiêu chuẩn Picard, có một $f$ khi và chỉ khi $g$ thỏa mãn $\sum_n e^{2 n^2 T} |\langle e_n, g \rangle|^2 < \infty$. Đây là một điều kiện mạnh đối với $g$: nó cho $n^m \langle e_n, g \rangle \to 0$ với mọi $m$.
3. Thừa số là $\frac{1}{s_{10}} = e^{100 \cdot 0.1} = e^{10} = 22026$. Theo hướng $e_n$, sai số không vượt quá $10^{-3} e^{n^2 T}$. Số này không vượt quá $0.1$ nếu $0.1 \, n^2 \le \ln 100$, nên $n \le 6.79$. Ta có thể lấy 6 số hạng. Số hạng thứ sáu cho một sai số không vượt quá $0.0366$, còn số hạng thứ bảy có thể cho $0.134$.
4. Toán tử $K$ tự liên hợp. Điều kiện $f = K^* w = K w$ nói rằng bản thân $f$ là nhiệt độ sau thời gian $T$, với một nhiệt độ ban đầu $w \in L^2$. Viết theo các hệ số, đó là $\sum e^{2 n^2 T} |\langle e_n, f \rangle|^2 < \infty$. Điều kiện $f = K^* K w$ nói rằng $f$ là nhiệt độ sau thời gian $2T$. Vậy thanh phải đã nguội dần trong một khoảng thời gian $T$ hoặc $2T$ trước thời điểm 0. Một nhiệt độ ban đầu $f$ có bước nhảy không thỏa mãn điều kiện nào trong hai điều kiện ấy.
:::

::: solution exr:hske-power
1. Nhân $k_p$ liên tục, và nhân của $(K^{\mathsf T})^p$ là nhân chuyển vị của $k_p$. Vậy @thm:hske-jentzsch đúng cho $K^p$. Định lý cho $\rho_p > 0$, $u > 0$ và $v > 0$ với $K^p u = \rho_p u$ và $(K^{\mathsf T})^p v = \rho_p v$.

*Sự tồn tại.* Ta có $K^p (K u) = K (K^p u) = \rho_p K u$. Vì $\rho_p$ là một trị riêng đơn của $K^p$, ta có $K u = \rho u$ với một $\rho \in \mathbb{C}$ nào đó. Từ $k \ge 0$ và $u > 0$, ta được $\rho \ge 0$, và $\rho^p = \rho_p > 0$. Vậy $\rho > 0$. Cũng như vậy, $K^{\mathsf T} v = \rho' v$ với $\rho' > 0$, và $\rho'^p = \rho_p$. Vậy $\rho' = \rho$.

*Khẳng định 1.* Nếu $(\rho - K)^m w = 0$, thì $(\rho^p - K^p)^m w = 0$, vì $\rho^p - K^p$ là tích của $\rho - K$ và một đa thức của $K$. Vậy $w$ là một bội của $u$.

*Khẳng định 2.* Cho $K w = \mu w$ với $w \ne 0$. Khi đó $K^p w = \mu^p w$, và $|\mu|^p \le \rho^p$. Nếu $|\mu| = \rho$, thì $\mu^p$ là một trị riêng của $K^p$ có môđun $\rho_p$. Vậy $\mu^p = \rho_p$, và $w$ là một bội của $u$. Khi đó $\mu = \rho$.

*Khẳng định 3.* Nếu $w \ge 0$ và $w \ne 0$, thì $K^p w = \mu^p w$ cho $\mu^p = \rho_p$ và $w = tu$. Vậy $\mu = \rho$.

2. Ta có $k_2(x, y) = \int_{-1}^1 |x - z| \, |z - y| \, dz > 0$, vì hàm dưới dấu tích phân liên tục, không âm, và chỉ bằng 0 tại nhiều nhất hai giá trị của $z$. Vậy áp dụng được phần 1 với $p = 2$.

Nếu $\rho u = \int_{-1}^1 |x - y| u(y) \, dy$, thì $\rho u'' = 2u$. Vậy ta thử $u(x) = \cosh \kappa x$ với $\kappa^2 = \frac2\rho$. Đặt $w = K u$. Hàm này là hàm chẵn, và $w'' = 2 \cosh \kappa x$. Vậy $w = \frac{2}{\kappa^2} \cosh \kappa x + C$, và $K u = \rho u$ khi và chỉ khi $C = 0$. Tại $x = 1$, ta có $w(1) = \int_{-1}^1 (1 - y) \cosh \kappa y \, dy = \frac{2 \sinh \kappa}{\kappa}$. Vậy $C = 0$ có nghĩa là $\kappa \tanh \kappa = 1$. Vế trái tăng từ 0 đến $\infty$, nên có đúng một nghiệm $\kappa = 1.19968$, và $\rho = \frac{2}{\kappa^2} = 1.3896$. Hàm $u = \cosh \kappa x$ dương. Theo khẳng định 3, trị riêng của nó là trị riêng lớn nhất.
:::

::: solution exr:hske-blur
Hàm `Midpoint(100, 0, 1)` cho công thức cầu phương và `Singular` cho các giá trị kỳ dị và các hàm kỳ dị. Hàm `System.Tikhonov` tính $f_\alpha^\delta$. Các phép kiểm thử `TestBlur` và `TestBestAlpha` chứa chương trình.

1. Các giá trị kỳ dị là $s_1 = 0.989$, $s_5 = 0.760$, $s_{10} = 0.335$, $s_{15} = 0.0866$, $s_{20} = 0.0135$, $s_{25} = 0.0013$ và $s_{30} = 0.000078$. Chuẩn của $g$ là $0.494$. Với ba giá trị của $\varepsilon$, sai số tương đối $\delta / \lVert g \rVert$ là $0.11$, $0.011$ và $0.0011$. Có lần lượt 14, 20 và 25 giá trị kỳ dị lớn hơn sai số này.
2. Các số ngẫu nhiên trong gói chương trình cho các sai số $\lVert f_\alpha^\delta - f \rVert$ sau đây. Chuẩn của $f$ là $0.548$.

| $\varepsilon$ | $\delta$ | $\alpha = \delta$ | $\alpha = \delta^2$ | $\alpha = 10^{-8}$ | sai số nhỏ nhất, cùng $\alpha$ của nó |
| --- | --- | --- | --- | --- | --- |
| 0.1 | 0.0550 | 0.142 | 0.169 | 22.8 | 0.137, 0.032 |
| 0.01 | 0.00550 | 0.116 | 0.112 | 2.30 | 0.104, 0.00018 |
| 0.001 | 0.000550 | 0.103 | 0.129 | 0.257 | 0.096, 0.00001 |

3. Các giá trị kỳ dị giảm nhanh. Vậy dữ kiện tốt hơn 100 lần chỉ cho thêm 11 hàm kỳ dị. Nhưng $f$ có hai bước nhảy, và các hệ số của nó giảm chậm. Phần của $f$ ứng với các $s_n$ có $n > 25$ vẫn có chuẩn $0.089$. Sai số tập trung ở gần hai bước nhảy, nơi một tổng trơn không thể theo kịp $f$. Ở đây không có điều kiện nguồn nào đúng, vì mọi hàm $K^* w$ đều trơn.
:::

::: solution exr:hske-lean-diagonal
Chứng minh của phần 1 là chứng minh của @lem:hske-approximation-numbers. Ánh xạ tuyến tính $P$ biến $x$ thành các phần tử $x_i$ của nó với $i > N$. Ánh xạ $x \mapsto (F x, P x)$ đi từ một không gian có số chiều $n$ vào một không gian có số chiều không vượt quá $N + (n - 1 - N) < n$. Vậy có một $x \ne 0$ với $F x = 0$ và $x_i = 0$ với $i > N$. Với các phần tử còn lại, $d_N |x_i| \le |d_i x_i|$. Chỉ số bắt đầu từ 0, nên $d_N$ là $s_{N+1}$. Bổ đề đầu tiên so sánh hai chuẩn theo từng phần tử, và cả hai phần đều dùng nó.

```lean
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

open Module

abbrev E (n : ℕ) := EuclideanSpace ℝ (Fin n)

/-- The operator `x ↦ (d i * x i)`. -/
def diag {n : ℕ} (d : Fin n → ℝ) (x : E n) : E n :=
  WithLp.toLp 2 fun i => d i * x i

theorem norm_le_of_abs_le {n : ℕ} {a b : E n} (h : ∀ i, |a i| ≤ |b i|) : ‖a‖ ≤ ‖b‖ := by
  rw [EuclideanSpace.norm_eq, EuclideanSpace.norm_eq]
  refine Real.sqrt_le_sqrt (Finset.sum_le_sum fun i _ => ?_)
  simpa [sq_abs] using pow_le_pow_left₀ (abs_nonneg _) (h i) 2

/-- Part 1: no map of rank at most `N` is closer to `diag d` than `d N`. -/
theorem le_norm_diag_sub {n N : ℕ} (d : Fin n → ℝ) (hd : Antitone d) (h0 : ∀ i, 0 ≤ d i)
    (hN : N < n) (F : E n →ₗ[ℝ] E n) (hF : finrank ℝ (LinearMap.range F) ≤ N) :
    ∃ x : E n, x ≠ 0 ∧ d ⟨N, hN⟩ * ‖x‖ ≤ ‖diag d x - F x‖ := by
  -- the coordinates with an index larger than `N`
  let P : E n →ₗ[ℝ] (Set.Ioi (⟨N, hN⟩ : Fin n) → ℝ) :=
    { toFun := fun x i => x i
      map_add' := fun _ _ => rfl
      map_smul' := fun _ _ => rfl }
  have hlt : finrank ℝ (LinearMap.range F × (Set.Ioi (⟨N, hN⟩ : Fin n) → ℝ))
      < finrank ℝ (E n) := by
    rw [finrank_prod, finrank_fintype_fun_eq_card, finrank_euclideanSpace_fin,
      Fintype.card_ofFinset, Fin.card_Ioi]
    simp only
    omega
  obtain ⟨x, hx, hx0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot
    (LinearMap.ker_ne_bot_of_finrank_lt (f := F.rangeRestrict.prod P) hlt)
  have hpair := LinearMap.mem_ker.mp hx
  have hFx : F x = 0 := congrArg Subtype.val (congrArg Prod.fst hpair)
  have hPx : ∀ i, (⟨N, hN⟩ : Fin n) < i → x i = 0 := fun i hi =>
    congrFun (congrArg Prod.snd hpair) ⟨i, hi⟩
  refine ⟨x, hx0, ?_⟩
  rw [hFx, sub_zero, ← abs_of_nonneg (h0 ⟨N, hN⟩), ← Real.norm_eq_abs, ← norm_smul]
  refine norm_le_of_abs_le fun i => ?_
  rcases lt_or_ge (⟨N, hN⟩ : Fin n) i with hi | hi
  · simp [diag, hPx i hi]
  · simp only [diag, PiLp.smul_apply, smul_eq_mul, abs_mul]
    exact mul_le_mul_of_nonneg_right (abs_le_abs_of_nonneg (h0 _) (hd hi)) (abs_nonneg _)

/-- Part 2: the first `N` entries of `diag d` reach this distance. -/
theorem norm_diag_sub_le {n N : ℕ} (d : Fin n → ℝ) (hd : Antitone d) (h0 : ∀ i, 0 ≤ d i)
    (hN : N < n) (x : E n) :
    ‖diag d x - diag (fun i => if i.1 < N then d i else 0) x‖ ≤ d ⟨N, hN⟩ * ‖x‖ := by
  rw [← abs_of_nonneg (h0 ⟨N, hN⟩), ← Real.norm_eq_abs, ← norm_smul]
  refine norm_le_of_abs_le fun i => ?_
  by_cases hi : i.1 < N
  · simp only [diag, hi, ite_true, PiLp.sub_apply, sub_self, abs_zero]
    exact abs_nonneg _
  · have hle : (⟨N, hN⟩ : Fin n) ≤ i := not_lt.mp hi
    simp only [diag, hi, ite_false, zero_mul, PiLp.sub_apply, sub_zero, PiLp.smul_apply,
      smul_eq_mul, abs_mul]
    exact mul_le_mul_of_nonneg_right (abs_le_abs_of_nonneg (h0 _) (hd hle)) (abs_nonneg _)
```
:::
