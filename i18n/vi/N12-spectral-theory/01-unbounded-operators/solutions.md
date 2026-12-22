---
title: "Lời giải"
source: content/N12-spectral-theory/01-unbounded-operators/solutions.md
source_hash: "8b2487dc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ubd-opening
1. Với $f(x) = e^{-x^2/2}$, $P f = -i f' = i x f$, nên $Q P f = i x^2 f$ và $P Q f = -i (x f)' = -i f + i x^2 f$. Hiệu là $-i f$.
2. Ở bất đẳng thức $\lVert P Q^n - Q^n P \rVert \le 2 \lVert P \rVert \lVert Q \rVert \lVert Q^{n-1} \rVert$, vốn cần các chuẩn hữu hạn, và ở các tích $P Q^n$ và $Q^n P$, vốn cần $P$ và $Q$ được định nghĩa trên toàn bộ không gian.
3. $B = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$, nên $Q_2 = \frac{1}{\sqrt 2} \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ và $P_2 = \frac{i}{\sqrt 2} \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$. Khi đó $P_2 Q_2 = \frac i2 \operatorname{diag}(-1, 1)$ và $Q_2 P_2 = \frac i2 \operatorname{diag}(1, -1)$, và $P_2 Q_2 - Q_2 P_2 = -i \operatorname{diag}(1, -1)$, đúng như công thức với $m = 2$.
:::

::: answer chk:ubd-domains
1. $\Gamma(A) \subseteq \Gamma(B)$ nói rằng mỗi $x \in D(A)$ có $(x, A x) \in \Gamma(B)$, tức là $x \in D(B)$ và $B x = A x$. Đây là $A \subset B$.
2. $(1 + x^2)^{-s}$ nằm trong $L^2(\mathbb{R})$ với $s > \frac14$, và $x (1 + x^2)^{-s}$ xử sự như $|x|^{1 - 2s}$ ở vô cùng, hàm này bình phương khả tích với $s > \frac34$. Vậy đáp số là $s > \frac34$.
3. $\sqrt x$ liên tục tuyệt đối trên $[0, 1]$, nhưng đạo hàm $\frac{1}{2\sqrt x}$ của nó không nằm trong $L^2(0, 1)$, nên $\sqrt x \notin H^1(0, 1)$. Đạo hàm của $x^{3/4}$ là $\frac34 x^{-1/4}$, có bình phương $\frac{9}{16} x^{-1/2}$ khả tích, nên $x^{3/4} \in H^1(0, 1)$.
:::

::: answer chk:ubd-closed
1. $\ker A$ là nghịch ảnh của $\Gamma(A)$ qua ánh xạ liên tục $x \mapsto (x, 0)$. Ảnh không nhất thiết đóng: $M_x$ trên $L^2(0, 1)$ bị chặn nên đóng, và ảnh của nó trù mật nhưng không chứa $1$, vì $1/x \notin L^2$.
2. $\lVert e^x \rVert_{A_{max}}^2 = \int_0^1 e^{2x} \, dx + \int_0^1 e^{2x} \, dx = e^2 - 1$, nên chuẩn đồ thị là $\sqrt{e^2 - 1} \approx 2.53$.
:::

::: answer chk:ubd-closable
1. Không. Nếu $A$ đóng, thì $\overline{A} = A$.
2. Bao đóng chứa $(0, h)$ và $(0, 0)$, hai cặp có cùng tọa độ thứ nhất.
3. Có. Cho $f \in D(M_x)$. Theo hội tụ bị trội, $\mathbf{1}_{[-R, R]} f \to f$ theo chuẩn đồ thị. Với $f$ triệt tiêu bên ngoài $[-R, R]$, làm trơn như trong @prop:ftr-schwartz-dense với một bán kính dưới $1$: điều này cho $\varphi_n \in C_c^\infty$ triệt tiêu bên ngoài $[-R - 1, R + 1]$ với $\varphi_n \to f$ trong $L^2$, và $\lVert x (\varphi_n - f) \rVert \le (R + 1) \lVert \varphi_n - f \rVert \to 0$.
:::

::: answer chk:ubd-spectrum
1. Một toán tử không đóng hóa được thì không đóng, nên $\sigma(A) = \mathbb{C}$ theo @prop:ubd-not-closed.
2. $R(z)$ là nghịch đảo của song ánh $z - A$ từ $D(A)$ lên $\mathcal{H}$, nên nó là một song ánh từ $\mathcal{H}$ lên $D(A)$.
3. $z - (A_0 + 5) = (z - 5) - A_0$ là một song ánh từ $D(A_0)$ lên $L^2$ với mọi $z$, vì $\sigma(A_0) = \varnothing$. Vậy $\sigma(A_0 + 5) = \varnothing$.
:::

::: answer chk:ubd-multiplication
1. $g$ nhận các giá trị $0, 1, 2$ trên các khoảng có độ dài $1$. Vậy $\sigma(M_g) = \{ 0, 1, 2 \}$, và mỗi điểm là một trị riêng với không gian riêng vô hạn chiều là $L^2$ của khoảng tương ứng.
2. $0$ nằm trong miền giá trị cốt yếu $[0, 1]$, nên $0 \in \sigma(M_x)$. Nó không là một trị riêng, vì $\{ x = 0 \}$ là một tập có độ đo 0.
3. Không. $g(x) = x$ trên $(0, 1)$ có $\operatorname{Re} g > 0$, và $0 \in \sigma(M_g) = [0, 1]$. Giải thức $1/(0 - g)$ sẽ không bị chặn.
:::

::: answer chk:ubd-algebra
1. $(x_n, (A + 3i) x_n)$ hội tụ khi và chỉ khi $(x_n, A x_n)$ hội tụ, và các giới hạn tương ứng với nhau. Vậy $\Gamma(A + 3i)$ đóng cùng với $\Gamma(A)$.
2. Không. Hằng số $1$ nằm trong cả hai miền xác định và có đạo hàm $0$.
3. $D(A_0 T) = \{ x : 0 \in D(A_0) \} = L^2(0, 1)$, và $A_0 T = 0$ trên toàn bộ $L^2(0, 1)$.
:::

::: answer chk:ubd-computing
1. Đa thức đặc trưng của một ma trận có một nghiệm trong $\mathbb{C}$. Với $A_0$ không có đa thức nào, và $z - A_0$ khả nghịch với mọi $z$.
2. $\lambda_k = 4 (1 - i^k)$, tức là $0$, $4 - 4i$, $8$ và $4 + 4i$.
3. Chúng nằm trên đường tròn bán kính $N e^{1/N}$ tâm $N$. Với $k$ cố định, $\lambda_k = N (1 - e^{(1 + 2\pi i k)/N}) \to -1 - 2 \pi i k$, nên chúng tiến gần tới $-1 + 2 \pi i \mathbb{Z}$. Đây là phổ của $A_e$ của @exr:ubd-boundary-spectrum, đạo hàm với $u(0) = e \, u(1)$.
:::

## Lời giải

::: solution exr:ubd-one-over-x
$\int_0^1 x^{2s - 2} \, dx$ hữu hạn đúng khi $2s - 2 > -1$, tức là $s > \frac12$. Nếu $f = 0$ trên $(0, \delta)$, thì $|f(x)/x| \le |f(x)|/\delta$, nên $f/x \in L^2$. Hàm $1/x$ không nằm trong $L^2(0, 1)$, nên $1 \notin D(M_g)$. Theo @prop:ubd-multiplication-dense, $D(M_g)$ trù mật, và nó không phải toàn bộ $L^2$, nên nó không đóng.
:::

::: solution exr:ubd-c1-not-closed
Vì $\sqrt{t^2 + \varepsilon^2} - |t| \le \varepsilon$, $u_n \to u = |x - \frac12|$ đều. Các đạo hàm $u_n'(x) = (x - \frac12) / \sqrt{(x - \frac12)^2 + n^{-2}}$ có giá trị tuyệt đối không quá $1$ và dần tới $\operatorname{sgn}(x - \frac12)$ với $x \ne \frac12$, nên chúng hội tụ trong $L^2$ theo hội tụ bị trội. Giới hạn $u$ không nằm trong $C^1[0, 1]$, nên $B$ không đóng. Nó đóng hóa được, vì $B \subset A_{max}$ và $A_{max}$ đóng. Thực ra $\overline{B} = A_{max}$: xấp xỉ $u'$ bởi các hàm liên tục $v_n$ rồi lấy tích phân.
:::

::: solution exr:ubd-graph-norm-h2
Theo định lý Plancherel, với $t = \xi^2$, $\lVert u \rVert_A^2 = \int (1 + 16 \pi^4 t^2) |\hat u|^2 \, d\xi$ và $\lVert u \rVert_{H^2}^2 = \int (1 + t)^2 |\hat u|^2 \, d\xi$. Đặt $r(t) = (1 + 16 \pi^4 t^2)/(1 + t)^2$. Đạo hàm của nó có dấu của $16 \pi^4 t - 1$, nên giá trị nhỏ nhất là $r(t_0) = 16\pi^4/(1 + 16\pi^4)$ tại $t_0 = 1/(16 \pi^4)$, và cận trên đúng là $\lim_{t \to \infty} r(t) = 16 \pi^4 > r(0)$. Cả hai đều chặt: lấy $\hat u$ tập trung ở gần $|\xi| = \sqrt{t_0}$, hoặc ở gần một $|\xi|$ lớn.
:::

::: solution exr:ubd-rationals-range
$\mathbf{1}_{\mathbb{Q}} = 0$ hầu khắp nơi, nên miền giá trị cốt yếu của nó là của hàm $0$, tức là $\{ 0 \}$. Toán tử nhân tương ứng là $0$, với phổ $\{ 0 \}$. Với phần thứ hai, $\{ |g - z| < \varepsilon \} \supseteq \{ g = z \}$, tập này có độ đo dương với mọi $\varepsilon$.
:::

::: solution exr:ubd-closed-inverse
$\Gamma(A^{-1})$ là ảnh của $\Gamma(A)$ qua phép đổi chỗ $(x, y) \mapsto (y, x)$, một đẳng cự của $\mathcal{H} \oplus \mathcal{H}$, nên nó đóng. Nếu $\operatorname{ran} A$ đóng, thì nó là một không gian Hilbert, và $A$ là một song ánh bị chặn từ không gian Hilbert $(D(A), \lVert \cdot \rVert_A)$ lên nó (@prop:ubd-closed-graph-norm). Theo @thm:omap-bounded-inverse nghịch đảo của nó bị chặn, nên $\lVert x \rVert \le \lVert x \rVert_A \le C \lVert A x \rVert$. Điều này bao gồm $\operatorname{ran} A = \mathcal{H}$. Ví dụ: trên $\ell^2$ cho $A e_k = k e_{k+1}$, với $D(A) = \{ x : \sum k^2 |x_k|^2 < \infty \}$. Nó đóng, vì $A = S M$ với $M$ là toán tử đường chéo đóng $M e_k = k e_k$ và $S$ là phép dịch phải đẳng cự. Ảnh của nó là $\{ y : y_1 = 0 \}$, và $A^{-1} y = \sum_k y_{k+1} e_k / k$ có chuẩn $1$.
:::

::: solution exr:ubd-closed-sum
$\lVert \Phi(x, y) \rVert \le (1 + \lVert T \rVert) \lVert (x, y) \rVert$, và $\Phi^{-1}(x, y) = (x, y - T x)$ bị chặn theo cùng cách. Theo định nghĩa $\Phi(\Gamma(A)) = \{ (x, A x + T x) : x \in D(A) \} = \Gamma(A + T)$. Một phép đồng phôi biến các tập đóng và các bao đóng thành các tập đóng và các bao đóng. Nếu $A$ đóng hóa được, $\overline{\Gamma(A + T)} = \Phi(\overline{\Gamma(A)}) = \Phi(\Gamma(\overline{A})) = \Gamma(\overline{A} + T)$, một đồ thị, nên $A + T$ đóng hóa được với bao đóng $\overline{A} + T$. Với các chuẩn, $\lVert x \rVert_{A + T}^2 \le \lVert x \rVert^2 + 2 \lVert A x \rVert^2 + 2 \lVert T \rVert^2 \lVert x \rVert^2 \le (2 + 2 \lVert T \rVert^2) \lVert x \rVert_A^2$, và cận ngược lại suy ra từ $A = (A + T) + (-T)$.
:::

::: solution exr:ubd-closure-cc
$A_{00}$ đóng như trong @ex:ubd-derivative-closed: các giá trị tại điểm hội tụ theo chuẩn đồ thị, nên $u_n(0) = u_n(1) = 0$ chuyển qua giới hạn. Vì $A_c \subset A_{00}$, $\overline{A_c} \subset A_{00}$. Đảo lại, cho $u \in D(A_{00})$ và $w = u'$, nên $\int_0^1 w = u(1) - u(0) = 0$. Theo @ex:ubd-dense-domains có các $\psi_n \in C_c^\infty(0, 1)$ với $\psi_n \to w$ trong $L^2$. Cố định $\theta \in C_c^\infty(0, 1)$ với $\int \theta = 1$, và đặt $\varphi_n = \psi_n - (\int \psi_n) \theta$. Vì $\int \psi_n \to \int w = 0$, $\varphi_n \to w$ trong $L^2$, và $\int \varphi_n = 0$. Đặt $v_n(x) = \int_0^x \varphi_n$. Nó trơn, nó triệt tiêu ở gần $0$, và ở gần $1$ nó bằng $\int_0^1 \varphi_n = 0$, nên $v_n \in C_c^\infty(0, 1)$. Khi đó $v_n' = \varphi_n \to u'$ và $|v_n - u| \le \lVert \varphi_n - w \rVert_1 \to 0$ đều. Vậy $(u, u') \in \overline{\Gamma(A_c)}$.
:::

::: solution exr:ubd-boundary-spectrum
$A_\alpha$ đóng như trong @ex:ubd-derivative-closed, vì các giá trị tại điểm hội tụ. Nếu $(z - A_\alpha) u = 0$, thì $u = c e^{z x}$, và điều kiện cho $c = \alpha c e^z$. Vậy $z$ là một trị riêng đúng khi $\alpha e^z = 1$. Cho $\alpha e^z \ne 1$ và cho $R_0$ là giải thức của $A_0$ từ @eq:ubd-volterra-resolvent. Các nghiệm của $(z - A_{max}) u = f$ là $u = R_0 f + c e^{z x}$, với $u(0) = c$ và $u(1) = (R_0 f)(1) + c e^z$. Điều kiện $u(0) = \alpha u(1)$ đúng với đúng một $c$:
$$ R(z) f = R_0 f + \frac{\alpha (R_0 f)(1)}{1 - \alpha e^z} \, e^{z x} . $$
Vậy $z - A_\alpha$ là một song ánh và $z \in \rho(A_\alpha)$. Khi $\alpha \to 0$, phần thực $-\log |\alpha|$ của phổ dần tới $+\infty$, và điều kiện dần tới $u(0) = 0$, cho ta $A_0$ với phổ rỗng của nó. Khi $|\alpha| \to \infty$, phổ chạy về $-\infty$, và điều kiện dần tới $u(1) = 0$. Toán tử này cũng có phổ rỗng, theo lập luận của phần 1 của @prop:ubd-spectrum-examples với $\int_x^1$ thay cho $\int_0^x$.
:::

::: solution exr:ubd-square-domain
Các đa thức trù mật trong $C[0, 1]$ với chuẩn max theo định lý Weierstrass (@thm:sw-weierstrass), và $C[0, 1]$ trù mật trong $L^2(0, 1)$, nên $D$ trù mật. Nếu $e^x p = 0$, thì $p = 0$. Bây giờ $p \in D(A^2)$ có nghĩa là $e^x p = q$ với một đa thức $q$ nào đó. Cả hai vế được cho bởi các chuỗi lũy thừa hội tụ trên $\mathbb{R}$, và chúng trùng nhau trên $(0, 1)$, nên chúng trùng nhau trên $\mathbb{R}$. Nếu $p \ne 0$, thì $|q(x)/p(x)| = e^x$ với $x$ lớn, điều này sai, vì $e^x$ tăng nhanh hơn mọi hàm hữu tỉ. Vậy $D(A^2) = \{ 0 \}$. Toán tử $A$ là thu hẹp trên $D$ của phép nhân bị chặn $M_{e^x}$ trên $L^2(0, 1)$, nên nó đóng hóa được và $\overline{A} = M_{e^x}$, với $D(\overline{A}^2) = L^2(0, 1)$.
:::

::: hint exr:ubd-closable-graph
Nếu $(x, y)$ và $(x, y')$ nằm trong một không gian con $G$, thì $(0, y - y') \in G$. Vậy $G$ là một đồ thị đúng khi nó chỉ gặp $\{ 0 \} \oplus \mathcal{H}$ tại $0$. Nếu $B$ là một mở rộng đóng của $A$, thì $\overline{\Gamma(A)} \subseteq \Gamma(B)$, tập này chỉ gặp $\{ 0 \} \oplus \mathcal{H}$ tại $0$. Đảo lại, nếu $\overline{\Gamma(A)}$ là một đồ thị, thì toán tử của nó đóng và mở rộng $A$.
:::

::: hint exr:ubd-given-spectrum
Với $K = \varnothing$ lấy $A_0$. Nếu không, cho $z_1, z_2, \dots$ là một dãy có tập giá trị là một tập con trù mật của $K$, và cho $A$ là toán tử đường chéo $A e_n = z_n e_n$ trên $\ell^2$, với $D(A) = \{ x : \sum |z_n x_n|^2 < \infty \}$. Đây là $M_g$ trên $\mathbb{N}$ với độ đo đếm và $g(n) = z_n$. Mọi tập $\{ n \}$ có độ đo $1$, nên miền giá trị cốt yếu là bao đóng của $\{ z_n \}$, tức là $K$, và mỗi $z_n$ là một trị riêng.
:::

::: hint exr:ubd-resolvent-norm
1. Với $z = a + i b$, $R(z) = U R(a) U^{-1}$, trong đó $U$ là phép nhân với $e^{i b x}$.
2. $R(a)^* g(x) = -\int_x^1 e^{a (s - x)} g(s) \, ds$. Với $u = R(a) f$ và $v = R(a)^* u = \mu f$, ta tìm được $u' = a u - v/\mu$, $u(0) = 0$, $v' + a v = u$ và $v(1) = 0$. Lấy đạo hàm phương trình thứ ba và dùng phương trình thứ nhất.
3. $R(a)$ có một nhân bị chặn, nên $R(a)^* R(a)$ compact và tự liên hợp, và $\lVert R(a) \rVert^2$ là trị riêng lớn nhất của nó. Với $a^2 - 1/\mu = \kappa^2 > 0$, nghiệm là $v = \sinh(\kappa (1 - x))$, và điều kiện tại $0$ là $\tanh \kappa = \kappa / a$, phương trình này chỉ có một nghiệm dương với $a > 1$. Với $a^2 - 1/\mu = -k^2$, nghiệm là $v = \sin(k (1 - x))$ với $a \sin k = k \cos k$, cho $\mu = 1/(a^2 + k^2)$ nhỏ hơn. Tại $a = 1$, $v = 1 - x$ và $\mu = 1$. Bằng số, $\lVert R(z) \rVert = 1.73358$ với $\operatorname{Re} z = 2$ và $3.30520$ với $\operatorname{Re} z = 3$.
4. Viết $\kappa = a - \delta$. Khi đó $\tanh \kappa = 1 - 2 e^{-2\kappa} + \cdots = 1 - \delta / a$ cho $\delta \approx 2 a e^{-2a}$, và $a^2 - \kappa^2 \approx 2 a \delta \approx 4 a^2 e^{-2a}$.
:::

::: hint exr:ubd-wielandt-banach
1. Chứng minh của @thm:ubd-wielandt chỉ dùng bất đẳng thức chuẩn $\lVert x y \rVert \le \lVert x \rVert \lVert y \rVert$ và đơn vị, nên nó chạy trong $\mathcal{A}$ đúng từng chữ, với $Q = x$ và $P = y$, sai khác dấu của $c$.
2. Thay $x$ bởi $x / \lambda$.
3. $\operatorname{tr}(x y) = \operatorname{tr}(y x)$, trong khi $\operatorname{tr} 1 = n \ne 0$. Trên $\ell^2$ toán tử đồng nhất không có vết hữu hạn, và vết không được định nghĩa trên mọi toán tử bị chặn.
:::

::: hint exr:ubd-sum-not-closable
1. Lấy trung bình $u(0) = u(x) - \int_0^x u'$ theo $x \in (0, \delta)$ và dùng bất đẳng thức Cauchy-Schwarz trên $(0, \delta)$.
2. Chọn $\delta$ với $\lVert h \rVert \delta^{1/2} \le \frac12$. Khi đó $\lVert N u \rVert \le \frac12 \lVert u' \rVert + C \lVert u \rVert$, nên các chuẩn đồ thị của $A_{max}$ và $A_{max} + N$ tương đương trên $H^1(0, 1)$, và @prop:ubd-closed-graph-norm áp dụng được.
3. $A + B = N$ trên $H^1(0, 1)$. Các hàm lều $u_n(x) = \max(0, 1 - n x)$ nằm trong $H^1(0, 1)$, dần tới $0$ trong $L^2$ và có $N u_n = h$.
:::

::: hint exr:ubd-von-neumann
1. Nếu $g \mapsto \langle f, x g \rangle$ bị chặn, biểu diễn Riesz cho $k$ với $\langle f, x g \rangle = \langle k, g \rangle$ với $g \in D(M_x)$. Thử với $g = \mathbf{1}_{[-n, n]} \varphi$ để có $x f = k$ trên mỗi $[-n, n]$.
2. $U$ là một đẳng cự, nên $(x_n, U A x_n)$ hội tụ đúng khi $(x_n, A x_n)$ hội tụ. Và $\langle y, U A x \rangle = \langle U^* y, A x \rangle$.
3. Đây là Satz 18 của [@vonneumann1929b]. Với một $U$ như vậy, $D(T) \cap D(T^*) = D(A) \cap U D(A) = \{ 0 \}$.
:::

::: hint exr:ubd-wintner
1. Khai triển tích $(1 - Q P)(1 + Q (1 - P Q)^{-1} P)$, và nhóm $Q P Q (1 - PQ)^{-1} P$ với $Q (1 - PQ)^{-1} P$. Với $z \ne 0$, $z - P Q = z (1 - (P/z) Q)$.
2. $z - P Q = (z - c) - Q P$. Đặt $K = \sigma(Q P)$, nên $(K + c) \cup \{ 0 \} = K \cup \{ 0 \}$. Lấy $z \in K$ với $\operatorname{Re}(z \bar c)$ lớn nhất và $w \in K$ với giá trị này nhỏ nhất. Khi đó $z + c \in K \cup \{ 0 \}$ buộc $z = -c$, và $w - c \in K$ hoặc $w = 0$ buộc $w = 0$. Nhưng $\operatorname{Re}(-c \bar c) < 0$.
:::

::: solution exr:ubd-difference-compute
1. Các khoảng cách là $2.42541$, $0.30834$, $0.03855$, và $2\pi^2/N$ là $2.46740$, $0.30843$, $0.03855$. Tỉ số dần tới $1$, như @eq:ubd-periodic-error dự đoán.
2. Với $\alpha = 0$ căn $r$ là $0$ và mọi $\lambda_k$ là $N$. Với $\alpha = 10^{-16}$ và $N = 32$, tất cả $32$ trị riêng nằm ở khoảng cách $32 \cdot 10^{-1/2} = 10.119$ tới $32$.
3. Các chuẩn là $0.677372$, $0.641609$, $0.637242$. Khoảng cách của chúng tới $2/\pi = 0.636620$ là $4.08$, $0.499$, $0.0622$ nhân với $10^{-2}$, và $1/(N\pi)$ là $3.98$, $0.497$, $0.0622$ nhân với $10^{-2}$. Chuẩn tiến gần tới $2/\pi$ từ phía trên với tốc độ $1/(N \pi)$.
:::

::: solution exr:ubd-lean-closable
Bao đóng là mở rộng đóng. Chiều đảo dùng việc một toán tử nằm dưới một toán tử đóng hóa được thì đóng hóa được.

```lean
import Mathlib.Topology.Algebra.Module.LinearPMap
import Mathlib.Analysis.InnerProductSpace.Basic

variable {E F : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
  [NormedAddCommGroup F] [InnerProductSpace ℂ F]

/-- A closable operator has a closed extension: its closure. -/
theorem closable_has_closed_extension (f : E →ₗ.[ℂ] F) (hf : f.IsClosable) :
    ∃ g : E →ₗ.[ℂ] F, g.IsClosed ∧ f ≤ g :=
  ⟨f.closure, hf.closure_isClosed, f.le_closure⟩

/-- Conversely, an operator with a closed extension is closable. -/
theorem closable_of_closed_extension (f g : E →ₗ.[ℂ] F) (hg : g.IsClosed) (h : f ≤ g) :
    f.IsClosable :=
  hg.isClosable.leIsClosable h

example (f : E →ₗ.[ℂ] F) :
    f.IsClosable ↔ ∃ g : E →ₗ.[ℂ] F, g.IsClosed ∧ f ≤ g :=
  ⟨closable_has_closed_extension f, fun ⟨g, hg, h⟩ => closable_of_closed_extension f g hg h⟩

example (f : E →ₗ.[ℂ] F) :
    f.IsClosable ↔ ∃ g : E →ₗ.[ℂ] F, g.IsClosed ∧ f ≤ g :=
  LinearPMap.isClosable_iff_exists_closed_extension
```

Hai chứng minh của sự tương đương khớp nhau: bổ đề của Mathlib được chứng minh bằng cùng hai hạng thức đó.

Đoạn mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
