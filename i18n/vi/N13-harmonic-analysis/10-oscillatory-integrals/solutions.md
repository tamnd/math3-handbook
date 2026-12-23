---
title: "Lời giải"
source: content/N13-harmonic-analysis/10-oscillatory-integrals/solutions.md
source_hash: "e5b201c3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hos-opening
1. Với $|x^2 - 1| \le \frac1\lambda$, tức là trên hai khoảng có độ dài cỡ $\frac1\lambda$ tại $x = \pm 1$. Độ dài này nhỏ hơn $\lambda^{-1/2}$ rất nhiều, vì ở đó pha có đạo hàm $\pm 2$.
2. Vì $x^2 + 2x = (x + 1)^2 - 1$, tích phân là $e^{-i\lambda} \sqrt{\pi/\lambda} \, e^{i\pi/4}$.
3. Với $\lambda < 1$ cận $\frac2\lambda$ lớn hơn $2$, mà $|I(\lambda)| \le 2$ luôn đúng.
:::

::: answer chk:hos-nonstationary
1. Ở đây $v = 1$ và $Da = i a'$. Tích phân từng phần cho $\int e^{i\lambda x} a \, dx = -\frac{1}{i\lambda} \int e^{i\lambda x} a' \, dx = \frac1\lambda \int e^{i\lambda x} \, i a' \, dx$.
2. Với mọi $a \in C_c^\infty(\mathbb{R})$, vì $\varphi' \ge 1$ ở mọi nơi.
3. Tích phân là $2 \int_0^1 (1 - x) \cos(\lambda x) \, dx = \frac2\lambda \int_0^1 \sin(\lambda x) \, dx = 2\lambda^{-2} (1 - \cos\lambda)$. Lần lấy tích phân từng phần thứ nhất không có số hạng biên, vì biên độ liên tục. Trong lần thứ hai các bước nhảy của đạo hàm của nó còn lại. Vậy một bước nhảy của đạo hàm cấp $k$ chỉ cho phép sự giảm $\lambda^{-k-1}$.
4. Với $\lambda$ cố định tích phân dần tới $\int a \, dx \ne 0$ khi $s \to 0$. Nếu có một hằng số chung thì $|\int a \, dx| \le \frac{C_1}{\lambda}$ với mọi $\lambda$, và điều này sai. Gradient $|\varphi_s'| = s$ không có cận dưới chung.
:::

::: answer chk:hos-van-der-corput
1. Hàm $g$ chỉ có một dấu, nên $|g(b) - g(a)|$ là số lớn hơn trong hai số $|g(a)|$ và $|g(b)|$ trừ đi số nhỏ hơn. Điều này cho $c_1 = 2$, và với $c_{k+1} = 2c_k + 2$ ta được $c_k = 2^{k+1} - 2$.
2. Ở đây $\varphi''' = 6$, nên cận là $18 \, (6\lambda)^{-1/3} < 10 \lambda^{-1/3}$.
3. Bổ đề không áp dụng được, vì $|x|$ không có đạo hàm cấp hai tại $0$. Tuy vậy tích phân vẫn nhỏ. Nó là $2 \int_0^1 e^{i\lambda x} \, dx$, và số này không quá $\frac4\lambda$.
:::

::: answer chk:hos-stationary-phase
1. Điểm tới hạn là $0$ với $\varphi(0) = 1$ và $\varphi''(0) = -1$. Số hạng chính là $e^{i\lambda} \, e^{-i\pi/4} \, (\frac{2\pi}{\lambda})^{1/2} \, a(0)$.
2. Một bước cho $\frac{1}{2\lambda} \lVert g' \rVert_1$, và số này chỉ là $O(\lambda^{-1})$. Tích phân mới có cùng điểm tới hạn, và ta phải dùng điều nó là $O(\lambda^{-1/2})$.
3. Tích phân trên $\mathbb{R}$ được định nghĩa là giới hạn khi $v \to \infty$ với $\lambda$ cố định. Với $v$ cố định các số hạng biên khác $0$. Chúng có cấp $\frac1\lambda$, lớn hơn sai số mà ta muốn có.
:::

::: answer chk:hos-several-variables
1. Đó là $(\frac\pi\lambda)^{n/2} \, e^{i\pi n/4} \, a(0)$ và $(\frac\pi\lambda)^{n/2} \, e^{-i\pi n/4} \, a(0)$.
2. Ta có $B_0 (B_0^{-1} B - 1)^k = (B B_0^{-1} - 1)^k B_0$, và $B B_0^{-1}$ là chuyển vị của $B_0^{-1} B$. Tổng theo $k$ cho $B_0 R = R^{\mathsf T} B_0$. Vậy $R^{\mathsf T} B_0 R = B_0 R^2 = B$.
3. Phép đổi biến đưa điểm tới hạn về $y = 0$ với mỗi $z$. Khi đó pha là $Q$ với mọi $z$, và chỉ biên độ $b_z$ phụ thuộc vào $z$. Các hàm $b_z$ có các cận chung.
:::

::: answer chk:hos-surfaces
1. Vectơ pháp tuyến tại $(y, |y|^2)$ là một bội của $(-2y, 1)$. Vậy mọi hướng có $\omega_n \ne 0$ là hướng pháp tuyến tại một điểm. Với $\omega_n = 0$ và mọi hướng gần các hướng này, $\hat\mu$ giảm nhanh hơn mọi lũy thừa, vì các vectơ pháp tuyến trên $\operatorname{supp} \psi$ ở cách xa $\omega_n = 0$.
2. Theo phép co giãn biến đổi là $r^{n-1} \hat\sigma(r\xi)$. Vậy nó không quá $C r^{n-1} (1 + r|\xi|)^{-(n-1)/2}$.
3. Cho $E$ là đồ thị $X(y) = (y, h(y))$ trên $A \subseteq V$. Khối nón là ảnh của $A \times (0, 1]$ qua ánh xạ $(y, t) \mapsto t X(y)$. Định thức Jacobi của ánh xạ này là $t^{n-1} |{\det(DX, X)}|$. Vì $X$ là một vectơ đơn vị trực giao với các cột của $DX$, số này là $t^{n-1} (\det DX^{\mathsf T} DX)^{1/2} = t^{n-1} (1 + |\nabla h|^2)^{1/2}$. Tích phân theo $t$ cho thừa số $\frac1n$.
:::

::: answer chk:hos-lattice
1. Với $|\hat\rho(\xi)| \le C(1 + |\xi|)^{-2}$ sai số của $N_\delta$ là $C r \delta^{-1}$. Nó bằng $R\delta$ khi $\delta = 1$. Điều này chỉ cho cận $O(R)$ của @eq:hos-gauss-bound.
2. Hàm $\chi_R$ không liên tục, và chuỗi $\sum |k|^{-3/2}$ phân kỳ trong mặt phẳng. Vậy @thm:psum-lattice không áp dụng được.
3. Số các điểm là $(2R + 1)^2 = 4R^2 + 4R + 1$ và diện tích là $4R^2$. Sai số có cấp $R$, vì mỗi cạnh phẳng chứa $2R + 1$ điểm nguyên.
:::

::: answer chk:hos-operators
1. Với $(x - y)^2$ nó là $-2$, và định lý áp dụng được cho mọi $a$. Với $(x + y)^3$ nó là $6(x + y)$, và định lý áp dụng được nếu $x + y \ne 0$ trên $\operatorname{supp} a$.
2. Sau phép chia, gradient ít nhất là $c$ và các đạo hàm có các cận chung, kể cả khi $y'$ gần $y$. Vậy cùng một hằng số dùng được cho mọi cặp $y, y'$.
3. Nếu $|x - x_0| \le \varepsilon$, thì $\varphi(x, y) - \varphi(x_0, y)$ thay đổi trên hình cầu $|y - y_0| \le \frac\varepsilon\lambda$ không quá $C\varepsilon \cdot \frac\varepsilon\lambda$. Vậy với $\varepsilon$ nhỏ và $\lambda$ lớn không có phần nào triệt tiêu nhau, và $|T_\lambda f(x)| \ge c \, (\frac\varepsilon\lambda)^n$. Vì $\lVert f \rVert_2 = C (\frac\varepsilon\lambda)^{n/2}$, chuẩn của $T_\lambda$ ít nhất là $c_\varepsilon \lambda^{-n/2}$.
:::

::: answer chk:hos-spherical
1. Với $p = 2$ ta được $\kappa = \frac32 - 2 = -\frac12$, và với $p = \frac32$ ta được $\kappa = 0$. Vậy $p = \frac32$ là đầu mút.
2. Trong tổng của các cận $L^2$ là $2^{-j(n-2)/2}$. Với $n = 2$ chúng không trở nên nhỏ.
3. Các cận $L^2$ chỉ cho định lý với $p \ge 2$. Với $p < 2$ ta cần một cận cho một số mũ nhỏ hơn $p$, và để có nó ta chỉ có hàm cực đại $M$.
:::

## Bài tập

::: solution exr:hos-quartic
Phép đổi biến $x = \lambda^{-1/4} y$ đưa về trường hợp $\lambda = 1$. Với $\operatorname{Re} z > 0$
$$ \int_0^\infty e^{-zx^4} \, dx = \Gamma(\tfrac54) \, z^{-1/4} . $$
Với $z > 0$ đây là một phép đổi biến, và cả hai vế chỉnh hình theo $z$. Cho $z = \varepsilon - i$ và $\varepsilon \to 0$. Tích phân từng phần với $e^{-zx^4} = -\frac{1}{4zx^3} \frac{d}{dx} e^{-zx^4}$ cho thấy tích phân trên $[u, v]$ không quá $Cu^{-3}$, với cùng một $C$ cho mọi $0 \le \varepsilon \le 1$. Vậy ta có thể đổi thứ tự của giới hạn $\varepsilon \to 0$ và tích phân suy rộng, và giá trị là $\Gamma(\frac54) (-i)^{-1/4} = \Gamma(\frac54) \, e^{i\pi/8}$.
:::

::: solution exr:hos-critical-points
Các điểm tới hạn là $\pm 1$ với $\varphi''(\pm 1) = \pm 2$ và $\varphi(\pm 1) = \mp \frac23$. Với $J = (-1, 1)$ giá của $a$ không có điểm tới hạn nào, nên tích phân giảm nhanh hơn mọi lũy thừa. Với $J = (0, 2)$ cấp là $\lambda^{-1/2}$, và số hạng chính là $e^{-2i\lambda/3} \, e^{i\pi/4} \, (\frac\pi\lambda)^{1/2} \, a(1)$. Nó bằng $0$ nếu $a(1) = 0$.
:::

::: solution exr:hos-two-bounds
Đạo hàm $2x + 1$ đơn điệu và ít nhất là $1$, nên $k = 1$ cho $\frac3\lambda$. Với $\varphi'' = 2$ trường hợp $k = 2$ cho $\frac{8}{\sqrt{2\lambda}}$. Cận thứ nhất tốt hơn khi $\lambda > \frac{9}{32}$.
:::

::: solution exr:hos-saddle
Ma trận Hesse có các trị riêng $2$ và $-2$, nên ký số là $0$ và $|{\det H}| = 4$. Số hạng chính là $\frac{2\pi}{\lambda} \cdot \frac{a(0)}{2} = \frac{\pi}{\lambda} a(0)$.
:::

::: solution exr:hos-monotone
Cho $x(s) = \frac{1}{3\lambda} (2s + \sin s)$ với $0 \le s \le 2\pi\lambda$. Hàm này trơn và tăng với $x(2\pi\lambda) = \frac{4\pi}{3}$. Gọi $s(x)$ là hàm ngược của nó và $\varphi_\lambda(x) = \frac{s(x)}{\lambda}$. Khi đó $\varphi_\lambda' = \frac{3}{2 + \cos s} \ge 1$, và
$$ \int_0^{4\pi/3} e^{i\lambda\varphi_\lambda(x)} \, dx = \int_0^{2\pi\lambda} e^{is} \, \frac{2 + \cos s}{3\lambda} \, ds = \frac{\pi\lambda}{3\lambda} = \frac\pi3 . $$
Một cận $\frac C\lambda$ với một hằng số $C$ cố định là sai khi $\lambda$ lớn. Hàm $\varphi_\lambda'$ lên rồi xuống khoảng $\lambda$ lần.
:::

::: solution exr:hos-amplitude
Cho $E(x) = \int_a^x e^{i\lambda\varphi(t)} \, dt$. Theo @thm:hos-van-der-corput trên $[a, x]$ ta có $|E(x)| \le B = c_k \lambda^{-1/k}$. Hàm $E$ có đạo hàm liên tục $e^{i\lambda\varphi}$ và $E(a) = 0$. Vậy @thm:bv-parts cho phần thực và phần ảo dẫn đến
$$ \int_a^b e^{i\lambda\varphi} \, g \, dx = E(b) \, g(b) - \int_a^b E \, dg . $$
Số hạng thứ nhất không quá $B |g(b)|$. Các tổng $\sum_j E(x_j) (g(x_j) - g(x_{j-1}))$ hội tụ tới tích phân cuối và không quá $B \, V(g)$. Nếu $g$ có đạo hàm liên tục, thì $dg = g' \, dx$ và $V(g) = \int |g'| \, dx$.
:::

::: solution exr:hos-bessel
Pha $\sin\theta$ có các điểm tới hạn $\frac\pi2$ với $\varphi = 1$, $\varphi'' = -1$ và $\frac{3\pi}{2}$ với $\varphi = -1$, $\varphi'' = 1$. Cho $\eta \in C_c^\infty((0, 2\pi))$ bằng $1$ ở gần cả hai điểm. Theo @thm:hos-one-variable và một phân hoạch, tích phân với biên độ $\eta$ có số hạng chính
$$ \Big( \frac{2\pi}{r} \Big)^{1/2} \big( e^{ir - i\pi/4} + e^{-ir + i\pi/4} \big) = 2 \Big( \frac{2\pi}{r} \Big)^{1/2} \cos\big( r - \tfrac\pi4 \big) $$
với sai số $O(r^{-3/2})$. Hàm $1 - \eta$ thác triển thành một hàm trơn có chu kỳ $2\pi$ và bằng $0$ ở gần các điểm tới hạn. Vậy ta có thể lấy tích phân từng phần hai lần trên một chu kỳ như trong @thm:hos-nonstationary. Các số hạng biên triệt tiêu nhau, và phần này là $O(r^{-2})$. Chia cho $2\pi$ ta được @eq:hos-bessel.
:::

::: solution exr:hos-dirichlet
Vì $|\frac{\sin x}{x}| \le 1$, phần có $|x| \le 1$ không quá $2$. Cho $1 \le u < v$. Trên $[u, v]$ pha $x$ và biên độ $g(x) = \frac1x$ có $|g(v)| + V(g) = \frac1v + \frac1u - \frac1v = \frac1u \le 1$. Vậy @prop:hos-amplitude với $k = 1$ và $\lambda = 1$ cho cận $3$ đối với phần này. Hàm này chẵn, nên phần có $x \le -1$ cũng không quá $3$. Tổng là $8$.
:::

::: solution exr:hos-segment
Ta có $\hat\mu(\xi) = \int e^{-2\pi i t\xi_1} \, \psi(t) \, dt = \hat\psi(\xi_1)$. Biểu thức này không phụ thuộc vào $\xi_2$, nên $\hat\mu(0, \xi_2) = \int \psi \, dt$ không giảm theo hai hướng $(0, \pm 1)$. Hàm $\hat\psi$ giảm nhanh hơn mọi lũy thừa của $\frac{1}{|\xi_1|}$, và $|\xi| \le (1 + \frac1c) |\xi_1|$ trong tập đã cho.
:::

::: solution exr:hos-morse
*Điểm tới hạn.* Ánh xạ $\nabla_x \varphi$ bằng $0$ tại $(x_0, z_0)$, và đạo hàm của nó theo $x$ tại đó là $H$. Theo @thm:implicit-function có các hình cầu mở $V_1 \ni x_0$ và $Z_1 \ni z_0$ và một ánh xạ trơn $x_c \colon Z_1 \to V_1$ sao cho $x_c(z)$ là điểm tới hạn duy nhất của $\varphi(\cdot, z)$ trong $V_1$ với $z \in Z_1$.

*Công thức Taylor.* Với $x \in V_1$ và $z \in Z_1$ đoạn thẳng từ $x_c = x_c(z)$ đến $x$ nằm trong $V_1$. Vì các đạo hàm cấp một triệt tiêu tại $x_c$,
$$ \varphi(x, z) = \varphi(x_c, z) + (x - x_c) \cdot B(x, z) (x - x_c) , \quad B(x, z) = \int_0^1 (1 - t) \, D_x^2 \varphi(x_c + t(x - x_c), z) \, dt . $$
Ma trận $B$ đối xứng và trơn theo $(x, z)$. Tại $x = x_c(z)$ nó là $\frac12 D_x^2 \varphi(x_c(z), z)$. Nói riêng $B_0 = B(x_0, z_0) = \frac12 H$.

*Căn bậc hai.* Ta lấy các hình cầu nhỏ hơn, sao cho $\lVert B_0^{-1} B - 1 \rVert \le \frac12$. Chuỗi $\sum_k \binom{1/2}{k} A^k$ và mọi đạo hàm của nó theo các phần tử của $A$ hội tụ đều khi $\lVert A \rVert \le \frac12$. Vậy $R(x, z)$ trong @eq:hos-root trơn. Tích Cauchy của chuỗi của $(1 + s)^{1/2}$ với chính nó là $1 + s$, và các lũy thừa của một ma trận giao hoán với nhau. Vậy $R^2 = B_0^{-1} B$. Theo câu hỏi thứ hai của @chk:hos-several-variables, $R^{\mathsf T} B_0 R = B_0 R^2 = B$.

*Pha mẫu.* Theo @thm:spectral-real có một ma trận trực giao $O$ và một ma trận đường chéo $\Lambda$ sao cho $B_0 = O^{\mathsf T} \Lambda O$, và ta đặt các trị riêng dương ở trước. Gọi $J$ là ma trận đường chéo gồm các dấu của chúng và $P = |\Lambda|^{1/2} O$. Khi đó $B_0 = P^{\mathsf T} J P$, và $w \cdot J w = Q(w)$ là dạng @eq:hos-model với các dấu của $H$. Ta định nghĩa
$$ y(x, z) = P \, R(x, z) \, (x - x_c(z)) . $$
Khi đó $Q(y(x, z)) = (x - x_c) \cdot R^{\mathsf T} P^{\mathsf T} J P R (x - x_c) = (x - x_c) \cdot B (x - x_c)$. Đây là tính chất 3.

*Ánh xạ ngược.* Tại $x = x_c(z)$ đạo hàm của thừa số $PR$ được nhân với $x - x_c = 0$. Vậy
$$ D_x y(x_c(z), z) = P \, R(x_c(z), z) , \qquad D_x y(x_0, z_0) = P . $$
Tại $(x_0, z_0)$ ánh xạ $\Psi(x, z) = (y(x, z), z)$ có đạo hàm là một ma trận khối với các khối đường chéo khả nghịch $P$ và $1$. Theo @thm:inverse-function nó là đơn ánh trên một lân cận của $(x_0, z_0)$ và ảnh của nó ở đó là mở. Ánh xạ ngược của nó trơn (@rem:inv-ck). Ta chọn một hình cầu $V \subseteq V_1$ rồi một hình cầu $Z \subseteq Z_1$ sao cho $V \times Z$ nằm trong lân cận này và $x_c(Z) \subseteq V$. Điều này làm được vì $x_c$ liên tục với $x_c(z_0) = x_0$. Bây giờ các tính chất 1 và 2 đúng.

*Định thức.* Tại $x = x_c(z)$ ta có $(D_x y)^{\mathsf T} J \, D_x y = R^{\mathsf T} B_0 R = B = \frac12 D_x^2 \varphi$. Vì $|{\det J}| = 1$, điều này cho $|{\det D_x y}|^2 = 2^{-n} \, |{\det D_x^2 \varphi}|$, và đó là tính chất 4.
:::

::: solution exr:hos-cubic
Ta có $\hat\mu(\xi) = \int e^{i\varphi(t)} \, \psi(t) \, dt$ với $\varphi(t) = -2\pi (\xi_1 t + \xi_2 t^3)$. Vì $|\hat\mu| \le \lVert \psi \rVert_1$, ta có thể giả sử $|\xi| \ge 1$.

*Trường hợp $|\xi_2| \ge \frac16 |\xi_1|$.* Khi đó $|\xi| \le 7 |\xi_2|$. Vì $|\varphi'''| = 12\pi |\xi_2|$, @prop:hos-amplitude với $k = 3$ cho $|\hat\mu(\xi)| \le C |\xi_2|^{-1/3} \le C |\xi|^{-1/3}$.

*Trường hợp $|\xi_2| < \frac16 |\xi_1|$.* Khi đó $|\xi| \le 2 |\xi_1|$ và $|\varphi'| \ge 2\pi (|\xi_1| - 3 |\xi_2|) \ge \pi |\xi_1|$ trên $[-1, 1]$. Trên $[-1, 0]$ và trên $[0, 1]$ hàm $\varphi'$ đơn điệu. Vậy trường hợp $k = 1$ cho $|\hat\mu(\xi)| \le \frac{C}{|\xi_1|} \le C |\xi|^{-1/3}$.

*Số mũ.* Giả sử $|\hat\mu(0, s)| \le C |s|^{-\beta}$ với mọi $s \ne 0$, trong đó $\frac13 < \beta < 1$. Một số $\beta$ lớn hơn cũng cho mỗi số nhỏ hơn nó, vì $\hat\mu$ bị chặn. Cho $\kappa(s) = e^{-\pi s^2}$, vậy $\hat\kappa = \kappa$. Theo định lý Fubini
$$ \int \hat\mu(0, s) \, \delta\kappa(\delta s) \, ds = \int \psi(t) \, \kappa(t^3/\delta) \, dt = \delta^{1/3} \int \psi(\delta^{1/3} u) \, \kappa(u^3) \, du . $$
Vế trái không quá $C\delta^\beta \int |s|^{-\beta} \kappa(s) \, ds$. Sau khi chia cho $\delta^{1/3}$ nó dần tới $0$ khi $\delta \to 0$. Nhưng vế phải chia cho $\delta^{1/3}$ dần tới $\psi(0) \int \kappa(u^3) \, du \ne 0$.
:::

::: solution exr:hos-ball
Ta theo chứng minh của @thm:hos-lattice. Trong $\mathbb{R}^3$ @thm:gauss-general và @thm:hos-surface-decay cho $|\hat\chi_1(\xi)| \le C |\xi|^{-1} |\xi|^{-1}$. Ta dùng $|\hat\rho(\xi)| \le C (1 + |\xi|)^{-2}$. Vậy
$$ \big| N_\delta(r) - \tfrac{4\pi}{3} r^3 \big| \le C r^3 \sum_{k \ne 0} (r|k|)^{-2} (1 + \delta|k|)^{-2} . $$
Có không quá $C 8^j$ điểm với $2^j \le |k| < 2^{j+1}$. Phần đóng góp của chúng không quá $C r 2^j$ và cũng không quá $C r 2^{-j} \delta^{-2}$. Tổng theo $j$ không quá $C r \delta^{-1}$. Với @eq:hos-sandwich sai số không quá $C (R^2 \delta + R \delta^{-1})$, và $\delta = R^{-1/2}$ cho $O(R^{3/2})$.
:::

::: solution exr:hos-schrodinger
Hàm $\bar u(x, -t)$ là nghiệm của phương trình ứng với $\bar f$, nên ta lấy $t \ge 0$. Cho $\chi \in C_c^\infty(\mathbb{R}^n)$ bằng $1$ khi $|\xi| \le 1$ và bằng $0$ khi $|\xi| \ge 2$. Vì $\hat u(\xi, t) = e^{-4\pi^2 it|\xi|^2} \hat f(\xi)$, ta có $u(\cdot, t) = K_t * f$ với
$$ K_t(x) = \int e^{2\pi i x \cdot \xi - 4\pi^2 it|\xi|^2} \, \chi(\xi) \, d\xi = \int e^{i\lambda\varphi(\xi, v)} \, \chi(\xi) \, d\xi , \quad \lambda = 4\pi^2 t , \quad v = \frac{x}{2\pi t} , \quad \varphi(\xi, v) = v \cdot \xi - |\xi|^2 . $$
Ta phải chứng minh $|K_t(x)| \le C (1 + t)^{-n/2}$ với mọi $x$. Với $t \le 1$ ta dùng $|K_t| \le \lVert \chi \rVert_1$. Cho $t \ge 1$.

*Khi $v$ lớn.* Với $|v| \ge 8$ và $|\xi| \le 2$ ta có $|\nabla_\xi \varphi| = |v - 2\xi| \ge \frac{|v|}{2}$. Pha $\frac{\varphi}{|v|}$ có gradient ít nhất là $\frac12$ và có các đạo hàm với các cận chung. Vậy @thm:hos-nonstationary với tham số $\lambda |v| \ge \lambda$ cho $C_N \lambda^{-N}$ với mọi $v$ này.

*Khi $v$ bị chặn.* Tập mọi $(\xi, v)$ có $|\xi| \le 2$ và $|v| \le 8$ là compact. Ở gần một điểm có $v \ne 2\xi$ ta dùng @thm:hos-nonstationary. Ở gần một điểm có $v = 2\xi$ ma trận Hesse là $-2$, và phần 2 của @thm:hos-stationary-phase cho $C\lambda^{-n/2}$ với cùng một hằng số cho mọi $v$ gần điểm này. Hai phủ hữu hạn trong chứng minh của @thm:hos-surface-decay cho cùng một hằng số với $|v| \le 8$.
:::

::: solution exr:hos-spherical-needed
Cho $|x| \ge 2$. Mặt cầu có tâm $x$ và bán kính $|x|$ đi qua $0$. Phần của nó trong hình cầu đơn vị có diện tích ít nhất là $c > 0$. Vậy $M_S f(x) \ge c |x|^{1-n}$. Vì $(n - 1)p = n$, tích phân của $|x|^{-(n-1)p} = |x|^{-n}$ trên $|x| \ge 2$ là vô hạn.

Một cận yếu cũng sai. Hàm $f$ của @ex:hos-spherical thuộc $L^p$ với $p = \frac{n}{n-1}$, và $M_S f = \infty$ ở mọi nơi. Vậy $|\{M_S f > \alpha\}| = \infty$ với mỗi $\alpha$.
:::

::: solution exr:hos-huxley
Ta dùng sự triệt tiêu nhau trong tổng theo $k$, điều mà chứng minh của @thm:hos-lattice bỏ qua. Như với @eq:hos-sphere, @thm:hos-stationary-phase cho $\hat\chi_1(\xi) = |\xi|^{-3/2} \operatorname{Re}(c \, e^{2\pi i|\xi|}) + O(|\xi|^{-5/2})$ với một số $c$. Số hạng sai số đóng góp không quá $C r^{-1/2} \sum |k|^{-5/2}$ vào $N_\delta(r)$, và đại lượng này bị chặn. Vậy ta cần một cận cho các tổng của $e^{2\pi i r|k|}$ trên các $k = (t, m)$ với $M \le m < 2M$ và $|t| \le m$. Các phần khác suy ra nhờ tính đối xứng.

*Điều ta trích dẫn.* Cho $g$ là hàm thực với $\Lambda \le |g^{(5)}| \le h\Lambda$ trên một khoảng có độ dài $L \ge 1$. Khi đó $|\sum_t e^{2\pi i g(t)}| \le C (h^{1/8} \Lambda^{1/30} L + \Lambda^{-1/30} L^{7/8})$. Đây là phương pháp van der Corput cho các tổng với năm đạo hàm [@titchmarsh1986, Theorem 5.13].

*Một lớp vỏ.* Cho $g(t) = r \sqrt{t^2 + m^2}$. Đạo hàm cấp năm của nó là $r m^{-4} q(\frac tm)$ với $q(s) = 15 s (3 - 4s^2) (1 + s^2)^{-9/2}$. Ta bỏ các $t$ có $|q(\frac tm)| \le R^{-\varepsilon}$. Có không quá $C(M R^{-\varepsilon} + 1)$ số như vậy với mỗi $m$. Với các số khác ta lấy $\Lambda = c R^{1-\varepsilon} M^{-4}$ và $h = CR^\varepsilon$. Nếu $R^{1/3 - \varepsilon} \le M \le R^{1/3 + \varepsilon}$ và $\varepsilon$ nhỏ, thì $\Lambda$ gần với $R^{-1/3}$. So với $M$, số hạng thứ nhất được lợi gần $R^{-1/90}$, và số hạng thứ hai được lợi gần $R^{-1/24 + 1/90}$. Vậy có $\tau > 0$ sao cho tổng trên lớp vỏ không quá $C M^2 R^{-\tau}$ với mọi $M$ này. Khi lấy tổng từng phần theo $t$, cận này vẫn đúng cho các tổng có thừa số trơn $|k|^{-3/2} \hat\rho(\delta k)$, và tổng khi đó không quá $C M^{1/2} R^{-\tau} (1 + \delta M)^{-2}$.

*Tổng trên các lớp vỏ.* Cho $\delta = R^{-1/3 - \nu}$ với $0 < \nu < \min(\varepsilon, \tau)$ và $r = R \pm \delta$. Các lớp vỏ có $M \le R^{1/3 - \varepsilon}$ cho không quá $C R^{1/2} R^{1/6 - \varepsilon/2}$. Các lớp vỏ có $M$ đến $R^{1/3 + \varepsilon}$ cho không quá $C R^{1/2 - \tau} \delta^{-1/2} = C R^{2/3 + \nu/2 - \tau}$. Với $M$ lớn hơn, thừa số $(1 + \delta M)^{-N}$ có $N$ lớn làm cho phần còn lại nhỏ hơn mọi lũy thừa. Sai số $R\delta$ là $R^{2/3 - \nu}$. Mọi số mũ đều nhỏ hơn $\frac23$. Số mũ của Huxley cần nhiều hơn thế rất nhiều.
:::

::: solution exr:hos-stein-wainger
*Phần 1.* Phần ảo cho tích phân của $\frac{\sin P(x)}{x}$. Ta dùng quy nạp theo $d$. Với $d = 0$ tích phân bằng $0$, vì $\frac1x$ lẻ. Cho $d \ge 1$, và cho $P$ có hệ số cao nhất $\gamma \ne 0$ tại $x^d$. Phép thế $x = |\gamma|^{-1/d} y$ không làm thay đổi $\frac{dx}{x}$, nên ta có thể giả sử $|\gamma| = 1$. Trên một khoảng $[u, v]$ có $u \ge 1$ ta có $|P^{(d)}| = d! \ge 1$, và với $d = 1$ đạo hàm $P'$ là hằng số. Biên độ $\frac1x$ có $\frac1v + V(\frac1x) = \frac1u \le 1$. Vậy @prop:hos-amplitude với $\lambda = 1$ chặn tích phân trên $[u, v]$ bởi $c_d$, và trên $[-v, -u]$ cũng vậy. Với $|x| \le 1$ ta so sánh $P$ với $P_1 = P - \gamma x^d$. Vì $|e^{iP} - e^{iP_1}| \le |x|^d$, sự thay đổi này tốn không quá $2 \int_0^1 x^{d-1} \, dx = \frac2d$. Tích phân với $P_1$ không quá $C_{d-1}$. Vậy $C_d \le 2c_d + \frac2d + C_{d-1}$.

*Phần 2.* Theo định lý Fubini $\widehat{H_{a,b} f}(\xi) = m(\xi) \hat f(\xi)$ với
$$ m(\xi) = \int_{a < |t| < b} e^{-2\pi i(\xi_1 t + \xi_2 t^2)} \, \frac{dt}{t} . $$
Phần 1 cho các đa thức có bậc không quá $2$ suy ra $|m(\xi)| \le C_2$ với mọi $\xi$, $a$ và $b$. Định lý Plancherel cho cận cần tìm. Nguồn xét mọi $1 < p < \infty$.
:::

::: solution exr:hos-best-constant
Cho $\varphi'' = \pm 2\gamma$ với $\gamma \ge \frac12$. Ta đưa pha về dạng bình phương đủ và đặt $t = \sqrt{\lambda\gamma} \, (x - x_0)$. Sai khác một thừa số có môđun $1$ và một phép liên hợp phức, tích phân là $(\lambda\gamma)^{-1/2} (F(v) - F(u))$, trong đó $u < v$ tùy ý. Trường hợp xấu nhất là $\gamma = \frac12$, và $C = \sqrt2 \sup |F(v) - F(u)|$.

Đây là khoảng cách lớn nhất giữa hai điểm của đường xoắn ốc trong @fig:hos-opening. Ta tính $F$ trên một lưới, từ chuỗi lũy thừa của nó và, khi $u$ lớn, từ khai triển của nó ở vô cực. Việc tìm kiếm này không phải là một chứng minh. Khoảng cách lớn nhất trên lưới là $2.379$, với $v = -u = 1.516$. Điều này cho $C = 3.364$, nhỏ hơn một nửa của $c_2 = 8$. Bài kiểm thử của gói `examples/N13/oscillatory` chứa việc tìm kiếm này.
:::

::: solution exr:hos-lean
Mọi điểm của hình tròn nằm trong hình vuông $|x|, |y| \le 10$. Vậy tập này là một tập hữu hạn mà Lean đếm được.

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.Data.Set.Card
import Mathlib.Data.Int.Interval
import Mathlib.Tactic.Linarith

/-- The number of integer points in the closed disc of radius 10 is 317. -/
theorem disc_ten : {p : ℤ × ℤ | p.1 ^ 2 + p.2 ^ 2 ≤ 100}.ncard = 317 := by
  have h : {p : ℤ × ℤ | p.1 ^ 2 + p.2 ^ 2 ≤ 100} =
      ↑((Finset.Icc (-10 : ℤ) 10 ×ˢ Finset.Icc (-10 : ℤ) 10).filter
        (fun p => p.1 ^ 2 + p.2 ^ 2 ≤ 100)) := by
    ext ⟨x, y⟩
    simp only [Set.mem_ofPred_eq, Finset.coe_filter, Finset.mem_product, Finset.mem_Icc]
    constructor
    · intro hxy
      refine ⟨⟨⟨?_, ?_⟩, ?_, ?_⟩, hxy⟩ <;> nlinarith [sq_nonneg x, sq_nonneg y]
    · exact fun hxy => hxy.2
  rw [h, Set.ncard_coe_finset]
  decide +kernel
```

Đoạn mã đã được kiểm tra bằng Lean 4.36.0 và Mathlib.
:::
