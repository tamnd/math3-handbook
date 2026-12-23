---
title: "Lời giải"
source: content/N13-harmonic-analysis/08-hardy-spaces/solutions.md
source_hash: "5f6e2761"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hhs-opening
1. Tích phân là $1 - 4c$, nên chỉ với $c = \frac14$.
2. Với $s = \frac{\sqrt2}{2}$ ta có $(1 + s)(1 - s) = s^2$. Điều này cho $\pi F(1 + s) = \log \frac{1 + s}{1 - s} = 2 \log (1 + \sqrt2)$, nên $\lVert Hf_1 \rVert_1 = \frac8\pi \log (1 + \sqrt2) = 2.2444$.
3. Thương trong @eq:hhs-antiderivative là $1 - \frac{N}{(x - 1)(x - N)}$. Vậy số hạng chính là $- \frac{N}{\pi x^2}$.
:::

::: answer chk:hhs-atoms
1. Hàm $ca$ là một nguyên tử, vì ba điều kiện vẫn đúng. Tổng nói chung không là nguyên tử. Cho $a_1 = \frac12 \operatorname{sgn}(x) 1_{\{|x| < 1\}}$ và $a_2(x) = a_1(x - 4)$. Khi đó $a_1 + a_2$ có môđun $\frac12$, nhưng một khoảng chứa giá của nó có độ dài ít nhất bằng $6$.
2. Một tổng hữu hạn của các bội của nguyên tử thì bị chặn và có giá compact. Giới hạn của các tổng như vậy có thể không bị chặn, ví dụ $\sum_j 2^{-j} a_j$ với các nguyên tử $a_j$ trên các khoảng $[0, 8^{-j}]$ và $|a_j| = 8^j$. Vậy các tổng hữu hạn không làm thành một không gian đầy đủ.
3. Trung bình trên $Q$ là $0$, và trên mỗi khoảng nhị phân nhỏ hơn thì trung bình là $1$ hoặc $-1$. Vậy $M_Q f = 1$ trên $Q$.
:::

::: answer chk:hhs-singular
1. Chỉ ở xa hình lập phương, nơi ta trừ $K(x, z)$ trong tích phân của $K(x, y) a(y)$. Ở gần hình lập phương, cận trong $L^2$ là đủ.
2. Nó nói rằng $\lVert f \rVert_1 \le C \lVert f \rVert_{H^1}$ với $A = 1$. Nhân là $0$. Đây là phần 1 của @prop:hhs-complete với một hằng số lớn hơn.
3. Vì $Hf \in L^1$, tích phân dần tới $0$ theo định lý hội tụ bị trội. Với một nguyên tử trên $[-r, r]$ nó có cỡ $\frac rR$ khi $R \ge 2r$. Một phân tích của $f$ có thể có các nguyên tử trên những khoảng dài tùy ý, nên không có $r$ chung.
:::

::: answer chk:hhs-maximal
1. Hàm $f$ là $2$ nhân với một nguyên tử trên $[0, 2]$, nên $\mathcal{G} f(x) \le \frac{C}{x^2}$ với $|x|$ lớn theo @eq:hhs-atom-grand. Hàm này không giảm nhanh hơn thế. Cho $\varphi \in C_c^\infty$ là $c y$ với $|y| \le 2$, trong đó $c > 0$ sao cho $\lVert \varphi \rVert_{(L)} \le 1$. Với $|x|$ lớn và $t = |x|$ ta được $f * \varphi_t(x) = \frac{c}{t^2} \int f(y) (x - y) \, dy = \frac{c}{x^2}$.
2. Để có $\Lambda < \infty$ trong bước 2. Nếu không có điều này, ta không thể chia cho $\Lambda^{1/2}$. Trong bước 1, chuỗi của $\varphi$ hội tụ đều, và $f \in L^1$ cho phép ta đổi thứ tự của chuỗi và tích chập.
3. Các tích $b_{k+1,i} \, \eta_{k,j}$ không có tích phân $0$. Các số $c_{k,j,i}$ làm cho $\int A_{k,j} = 0$, và vì $\sum_j c_{k,j,i} = 0$ chúng không làm thay đổi tổng theo $j$.
:::

::: answer chk:hhs-riesz
1. Toán tử cực đại bị chặn trên $L^2$, và $|h|^{1/2} \in L^2$. Với $|G|$, bước cuối cần $\lVert M|h| \rVert_1 \le C \lVert h \rVert_1$, và điều này sai. Ngoài ra $W^{1/2}$ khả tích địa phương, nhưng $W$ không nhất thiết như vậy.
2. Hàm $f$ thì không, vì $\int f = \pi$. Hàm $g$ là $- \frac12 f'$, và $Hf = \frac{x}{1 + x^2}$. Vì $H$ giao hoán với đạo hàm, $Hg = - \frac12 \cdot \frac{1 - x^2}{(1 + x^2)^2}$. Hàm này khả tích, nên $g \in H^1(\mathbb{R})$.
3. Ta có $\frac52 - 2 + \frac12 = 1$. Với $|x| > t$ ta có $\pi P_t(x) = \frac{t}{x^2} - \frac{t^3}{x^4} + \dots$. Hai tổng là $\frac52 - 4 + \frac32 = 0$ và $\frac52 - 16 + \frac{27}{2} = 0$.
:::

::: answer chk:hhs-duality
1. Vì $b$ bị chặn, $\ell_b(f) = \int fb = 1 + 1 = 2$.
2. Đoạn cuối của phần 1 cho thấy $\ell_{b_N}(f) \to \ell_b(f)$ với mỗi $f \in H^1$, và $\ell_{b_N}(f) = \int fb_N$. Trong ví dụ, $b_N$ chẵn và mọi $a_j$ đều lẻ. Vậy $\int f b_N = \sum_j 2^{-j} \int a_j b_N = 0$, và $\ell_b(f) = \sum_j 2^{-j} \int a_j b = 0$.
3. Trong cận $|\ell(f)| \le C |Q|^{1/2} \lVert f \rVert_2$ trên $X_Q$. Các nguyên tử $H^1$ chỉ cho $|\ell(f)| \le \lVert \ell \rVert \, |Q| \, \lVert f \rVert_\infty$, và một phiếm hàm bị chặn trên một không gian con của $L^\infty$ không nhất thiết đến từ một hàm.
:::

::: answer chk:hhs-div-curl
1. Trong việc chọn $s$. Với $n = 1$, điều kiện $\frac1n < \frac1s < 1$ không có nghiệm, và không có $r$ nào với $1 < r < n$.
2. Điều kiện là $\frac12 < \frac1s < 1$, nên $1 < s < 2$. Với $s = \frac43$ ta được $\frac1r = \frac32 - \frac34 = \frac34$ và $r = \frac43$.
3. Cho $u \in C_c^\infty(\mathbb{R}^2)$ thực và khác $0$, và $E = B = (\partial_2 u, - \partial_1 u)$. Khi đó $\operatorname{div} E = 0$ và $E \cdot B = |\nabla u|^2$. Tích phân của hàm này dương, nên nó không thuộc $H^1$.
:::

::: answer chk:hhs-interpolation
1. Với $q = 1$, các mảnh $b_k$ chỉ thỏa mãn $\frac{1}{|Q_k|} \int |b_k| \le C \beta \alpha$. Theo @ex:hhs-not-hardy, một hàm như vậy không nhất thiết thuộc $H^1$.
2. Trên đường thẳng điều kiện là $\gamma \le 1$, cho $2$ mômen. Trên mặt phẳng nó là $|\gamma| \le 2$, cho $1 + 2 + 3 = 6$ mômen.
3. Ta có $A_2 = 1$ và $A_1 \le 1$, vì $\lVert f \rVert_1 \le \lVert f \rVert_{H^1}$. Cận là $\lVert f \rVert_p \le C \lVert f \rVert_p$.
:::

::: answer chk:hhs-computing
1. Ta có $K = 2$ và $g_2 = f$. Với $k = 1$ chỉ có $[0, \frac12)$ được chọn, do giá trị $3$ trên nửa đầu của nó. Trung bình của nó là $1$, nên $g_1 = 1, 1, -1, -1$ và mảnh là $2, -2$ với $c = \frac12 \cdot 2 = 1$. Với $k = 0$, cũng khoảng đó được chọn, và mảnh là $0$. Với $k = -1$, cả $Q$ được chọn, và mảnh là $1, 1, -1, -1$ với $c = 1$.
2. Khi $2^k$ nhỏ, khoảng $Q$ được chọn và $g_k = f_Q \ne 0$. Vậy điều kiện của bước 4 không bao giờ đúng. Các mảnh có tổng là $f - f_Q$.
3. Ta có $\sum_j s_j = 0$ và $\sum_j s_j x_j = - \int f$. Vậy $\pi F(x) = (\log |x| + 1) \int f + o(1)$, và $|F|$ dần tới $\infty$ như $\log |x|$.
:::

## Bài tập

::: solution exr:hhs-which
Các hàm $f_2$ và $f_4$ là nguyên tử, trên $[-1, 1]$ và trên $[0, 4)$. Với $f_1$, một khoảng chứa giá có độ dài ít nhất bằng $2$, và $|f_1| = 1 > \frac12$ ở đó. Với $f_3$, tích phân là $\frac12 \ne 0$.
:::

::: solution exr:hhs-scaling
Nếu $a$ là một nguyên tử trên $Q$, thì $r^n a(rx - h)$ là một nguyên tử trên hình lập phương $\frac1r (Q + h)$. Thật vậy, nó có tích phân $0$, và $r^n / |Q|$ là nghịch đảo của độ đo của hình lập phương này. Vậy một phân tích $f = \sum_j c_j a_j$ cho $g = \sum_j r^{-n} c_j \cdot r^n a_j(rx - h)$, và $\lVert g \rVert_{H^1} \le r^{-n} \lVert f \rVert_{H^1}$. Ánh xạ ngược $f(x) = g(\frac{x + h}{r})$ cho bất đẳng thức còn lại.
:::

::: solution exr:hhs-integral
Tích phân là một phiếm hàm liên tục trên $L^1$, và chuỗi @eq:hhs-decomposition hội tụ trong $L^1$. Vậy $\int f = \sum_j c_j \int a_j = 0$. Nếu $f \ge 0$ và $\int f = 0$, thì $f = 0$ hầu khắp nơi. Với câu hỏi cuối, $\int f = 2 - c$, nên chỉ có thể là $c = 2$. Với $c = 2$, hàm này là $-1$ trên $[0, 1]$ và $1$ trên $(1, 2]$. Đây là $2$ nhân với một nguyên tử.
:::

::: solution exr:hhs-constant
Nếu $cf$ là một nguyên tử trên $Q$, thì $|Q| \ge 2$ và $|c| \le \frac12$. Nếu $|c| \le \frac12$, thì $cf$ là một nguyên tử trên $[0, 2)$. Do đó $f = 2 \cdot \frac12 f$ cho $\lVert f \rVert_{H^1} \le 2$. Cận dưới là $\lVert f \rVert_{H^1} \ge \lVert f \rVert_1 = 2$.
:::

::: solution exr:hhs-bounded
Cho $f \ne 0$ và $c = |Q| \, \lVert f \rVert_\infty$. Khi đó $\frac fc$ là một nguyên tử trên $Q$, nên $\lVert f \rVert_{H^1} \le c$. Với hai khối, $Q = [0, N + 1)$ cho $N + 1$. Cận của @ex:hhs-telescoping với $N = 2^m - 1$ là $2 \log_2(N + 1)$, nhỏ hơn nhiều khi $N$ lớn. Một nguyên tử phải nhỏ ở mọi nơi trên một hình lập phương lớn, nhưng $f$ chỉ lớn trên hai khoảng nhỏ.
:::

::: solution exr:hhs-tail
Vì $\int_e^\infty \frac{dx}{x \log^2 x} = 1$, $f$ khả tích với $\int f = 0$. Cho $x = -X$ với $X > e$. Như trong @eq:hhs-tail,
$$ \pi Hf(-X) = - \int \frac{f(y)}{X + y} \, dy = \int_0^1 \frac{dy}{X + y} - \int_e^\infty \frac{1}{X + y} \cdot \frac{dy}{y \log^2 y} . $$
Tích phân thứ nhất ít nhất bằng $\frac{1}{X + 1} \ge \frac1X - \frac{1}{X^2}$. Trong tích phân thứ hai ta viết $\frac{1}{X + y} = \frac1X - \frac{y}{X(X + y)}$. Tích phân này bằng $\frac1X - \frac1X \int_e^\infty \frac{dy}{(X + y) \log^2 y}$. Với $y > X$ ta có $X + y \le 2y$, nên tích phân cuối ít nhất bằng $\int_X^\infty \frac{dy}{2y \log^2 y} = \frac{1}{2 \log X}$. Gộp lại
$$ \pi Hf(-X) \ge \frac{1}{2 X \log X} - \frac{1}{X^2} . $$
Tích phân của vế phải trên $X > e$ là vô hạn. Vậy $Hf \notin L^1(\mathbb{R})$, và $f \notin H^1(\mathbb{R})$ theo @thm:hhs-singular.
:::

::: solution exr:hhs-fourier
Biến đổi của một hàm trong $L^1$ là liên tục, và $\hat f(0) = \int f = 0$. Cho $a \ne 0$ là một nguyên tử. Khi đó $\hat a \ne 0$ theo công thức nghịch đảo Fourier, nên $\hat a(\xi_1) \ne 0$ với một $\xi_1$ nào đó, và $\xi_1 \ne 0$. Chọn một ma trận khả nghịch $S$ với $S \xi_0 = \xi_1$, và cho $f(x) = a(S^{-T} x)$, trong đó $S^{-T}$ là nghịch đảo của ma trận chuyển vị. Phép thế $x = S^T y$ cho $\hat f(\xi) = |\det S| \, \hat a(S \xi)$, nên $\hat f(\xi_0) \ne 0$. Hàm $f$ bị chặn và có giá compact, và $\int f = 0$. Theo @exr:hhs-bounded, $f \in H^1$.
:::

::: solution exr:hhs-two-blocks
Cho $m \ge 1$ là số nguyên với $2^{m-1} < N + 1 \le 2^m$. Mỗi khoảng trong $[0, 2^m)$ có độ dài $\ell \le 2^{m-1}$ nằm trong một khoảng có độ dài $2 \ell$ trong $[0, 2^m)$. Vậy có các khoảng $I_0 = [N, N + 1) \subset I_1 \subset \dots \subset I_m = [0, 2^m)$ với $|I_j| = 2^j$. Hàm $2^{-j} 1_{I_j} - 2^{-j-1} 1_{I_{j+1}}$ là $2^{-j-1}$ trên $I_j$ và $-2^{-j-1}$ trên phần còn lại của $I_{j+1}$. Đây là một nguyên tử trên $I_{j+1}$. Tổng theo $j < m$ là $1_{I_0} - 2^{-m} 1_{[0, 2^m)}$, nên chuẩn của nó không quá $m$. Theo @ex:hhs-telescoping, chuẩn của $1_{[0, 1)} - 2^{-m} 1_{[0, 2^m)}$ cũng không quá $m$. Hiệu có chuẩn không quá $2m \le 2 + 2 \log_2 (N + 1)$.
:::

::: solution exr:hhs-l2-atoms
Một phép đổi tỉ lệ biến $Q$ thành $[0, 1)^n$, và khi đó $M_Q a \le M_d a$ với hàm cực đại nhị phân. Vậy $\lVert M_Q a \rVert_{L^q(Q)} \le q' \lVert a \rVert_q$, với $q < \infty$ theo @eq:hmx-dyadic-lp, và với $q = \infty$ vì không có trung bình nào lớn hơn $\lVert a \rVert_\infty$. Bất đẳng thức Hölder cho
$$ \int_Q M_Q a \, dx \le |Q|^{1/q'} \, q' \, \lVert a \rVert_q \le q' \, |Q|^{1/q'} \, |Q|^{1/q - 1} = q' . $$
Bây giờ @lem:hhs-dyadic cho $\lVert a \rVert_{H^1} \le 6 \cdot 2^n q'$. Mỗi nguyên tử $H^1$ thỏa mãn các điều kiện của một nguyên tử $L^q$, vì $\lVert a \rVert_q \le |Q|^{1/q} \cdot \frac{1}{|Q|}$. Vậy chuẩn với các nguyên tử $L^q$ không quá $\lVert f \rVert_{H^1}$. Ngược lại, cho $f = \sum_j c_j a_j$ với các nguyên tử $L^q$. Chuỗi hội tụ tuyệt đối trong không gian Banach $H^1$, và $\lVert f \rVert_{H^1} \le 6 \cdot 2^n q' \sum_j |c_j|$.
:::

::: solution exr:hhs-hardy-inequality
Cho $a$ là một nguyên tử trên một khoảng $I$ có độ dài $\ell$ và có tâm $z$. Vì $\int a = 0$,
$$ |\hat a(\xi)| = \Big| \int a(x) \big( e^{-2\pi i x \xi} - e^{-2 \pi i z \xi} \big) \, dx \Big| \le 2 \pi |\xi| \int_I \frac{|x - z|}{\ell} \, dx = \frac{\pi \ell}{2} \, |\xi| . $$
Vậy $\int_{|\xi| \le 1/\ell} \frac{|\hat a|}{|\xi|} \, d\xi \le \frac{\pi \ell}{2} \cdot \frac2\ell = \pi$. Theo bất đẳng thức Cauchy-Schwarz và định lý Plancherel
$$ \int_{|\xi| > 1/\ell} \frac{|\hat a|}{|\xi|} \, d\xi \le \lVert a \rVert_2 \Big( \int_{|\xi| > 1/\ell} \frac{d\xi}{\xi^2} \Big)^{1/2} \le \ell^{-1/2} (2 \ell)^{1/2} = \sqrt2 . $$
Nếu $f = \sum_j c_j a_j$, thì $|\hat f(\xi)| \le \sum_j |c_j| \, |\hat a_j(\xi)|$ với mỗi $\xi$, vì chuỗi hội tụ trong $L^1$. Do đó tích phân cho $f$ không quá $(\pi + \sqrt2) \sum_j |c_j|$. Lấy cận dưới đúng.
:::

::: solution exr:hhs-llogl
Cho $Q$ là một hình lập phương chứa hình cầu, và cho $B$ là một hình cầu chứa $Q$. Áp dụng @thm:hmx-llogl cho $B$, ta được $Mf$ khả tích trên $B$. Nếu $x \in R \in \mathcal{D}(Q)$, thì $R$ nằm trong hình cầu $B_r(x)$ với $r = \sqrt n \, \ell(R)$, sai khác một tập có độ đo không, và $|B_r(x)| = C |R|$. Vậy $M_Q f \le C Mf$ trên $Q$, và $\int_Q M_Q f < \infty$. Theo @lem:hhs-dyadic, $f \in H^1$.
:::

::: solution exr:hhs-positive
Cho $\delta = R - R'$, và cho $h = f$ trên $B' = B_{R'}(z)$ và $h = 0$ ở những nơi khác. Chọn $\Phi \in C_c^\infty(\mathbb{R}^n)$ với $\Phi \ge 0$, $\int \Phi = 1$, $\Phi = 0$ ở ngoài $B_1(0)$ và $\Phi \ge c > 0$ trên $B_{1/2}(0)$. Cho $x \in B'$.

Nếu $0 < r < \frac\delta2$, hình cầu $B_{2r}(x)$ nằm trong $B_R(z)$, nơi $f \ge 0$. Trên $B_r(x)$ ta có $\Phi_{2r}(x - y) \ge c \, (2r)^{-n}$. Vậy
$$ \frac{1}{|B_r(x)|} \int_{B_r(x)} h \, dy \le C \int \Phi_{2r}(x - y) f(y) \, dy \le C \, M_\Phi f(x) . $$
Nếu $r \ge \frac\delta2$, trung bình của $h$ không quá $C \delta^{-n} \lVert f \rVert_1$. Do đó $Mh \le C M_\Phi f + C_\delta \lVert f \rVert_1$ trên $B'$. Vế phải khả tích trên $B'$ theo @thm:hhs-maximal. Theo phần đảo của @thm:hmx-llogl, $h \log^+ h$ khả tích.
:::

::: solution exr:hhs-not-reflexive
Các $a_j$ là nguyên tử, nên $\lVert a_j \rVert_{H^1} \le 1$. Giả sử một dãy con hội tụ yếu tới $f \in H^1(\mathbb{R})$. Ta thử với các phiếm hàm $\ell_b$.

Cho $b \in C_c(\mathbb{R})$. Khi đó $\int a_j b$ là một nửa hiệu của các trung bình của $b$ trên $(0, \frac1j)$ và $(-\frac1j, 0)$, và nó dần tới $0$. Vậy $\int fb = \ell_b(f) = 0$ với mọi $b \in C_c(\mathbb{R})$, và $f = 0$ hầu khắp nơi. Bây giờ cho $b = \operatorname{sgn} \in \mathrm{BMO}$. Khi đó $\ell_b(a_j) = \int |a_j| = 1$ với mọi $j$, nhưng $\ell_b(f) = 0$. Đây là một mâu thuẫn.

Theo phần 2 của @thm:wtop-reflexive-ball, một dãy bị chặn trong một không gian phản xạ có một dãy con hội tụ yếu. Vậy $H^1(\mathbb{R})$ không phản xạ. Theo @thm:hhs-duality, BMO là không gian đối ngẫu của $H^1$, nên không gian đối ngẫu của BMO là không gian song đối ngẫu của $H^1$. Phép nhúng chính tắc không toàn ánh.
:::

::: solution exr:hhs-poincare-cubes
Cho $F = |\nabla v|$ trên $Q$ và $F = 0$ ở những nơi khác. Hình lập phương là lồi, nên đoạn thẳng từ $x$ tới $y$ nằm trong $Q$ với $x, y \in Q$, và $|x - y| \le \sqrt n \, \ell(Q)$. Như trong chứng minh của @lem:hhs-poincare
$$ |v(x) - v_Q| \le \frac{1}{|Q|} \int_0^{\sqrt n \, \ell(Q)} \rho^{n-1} \, d\rho \int_{|\theta| = 1} \int_0^\infty F(x + s\theta) \, ds \, d\sigma(\theta) = \frac{n^{n/2}}{n} \int \frac{F(w)}{|x - w|^{n-1}} \, dw . $$
Theo @thm:hip-hls, $\lVert (v - v_Q) 1_Q \rVert_q \le C \lVert F \rVert_r$. Ta chia cho $|Q|^{1/q}$, và $|Q|^{-1/q} = |Q|^{1/n} |Q|^{-1/r} = \ell(Q) \, |Q|^{-1/r}$.
:::

::: solution exr:hhs-riesz-higher
*Phần 1.* Cho $\lambda_0, \dots, \lambda_n$ là các trị riêng, trong đó $|\lambda_0|$ là môđun lớn nhất. Khi đó $|Ae|^2 \le \lambda_0^2$. Vì $\lambda_0 = - \sum_{i \ge 1} \lambda_i$, bất đẳng thức Cauchy-Schwarz cho $\lambda_0^2 \le n \sum_{i \ge 1} \lambda_i^2 = n (\lVert A \rVert^2 - \lambda_0^2)$. Vậy $\lambda_0^2 \le \frac{n}{n+1} \lVert A \rVert^2$.

*Phần 2.* Ma trận $A$ của các đạo hàm cấp hai của $h$ là đối xứng với vết $\Delta h = 0$. Vì các thành phần của $F$ điều hòa, $\Delta |F|^2 = 2 \lVert A \rVert^2$. Gradient của $|F|^2$ là $2AF$. Ở nơi $F \ne 0$ ta áp dụng quy tắc đạo hàm của hàm hợp cho $|F|^q = (|F|^2)^{q/2}$ và được
$$ \Delta |F|^q = q \, |F|^{q-2} \, \lVert A \rVert^2 + q (q - 2) \, |F|^{q-4} \, |AF|^2 . $$
Với $q \ge 2$, biểu thức này không âm. Với $q < 2$, phần 1 với $e = F / |F|$ cho thấy nó ít nhất bằng $q |F|^{q-2} \lVert A \rVert^2 \big( 1 - (2 - q) \frac{n}{n+1} \big)$. Thừa số cuối là $\ge 0$ khi và chỉ khi $q \ge \frac{n-1}{n}$.

*Phần 3.* Với $t > 0$ cho
$$ h(x, t) = - \int \frac{\hat f(\xi)}{2\pi |\xi|} \, e^{2\pi i x \cdot \xi - 2\pi t |\xi|} \, d\xi , \qquad F = (\partial_t h, \partial_1 h, \dots, \partial_n h) . $$
Tích phân hội tụ, vì $\hat f$ bị chặn và $\frac{1}{|\xi|}$ khả tích ở gần $0$ với $n \ge 2$. Ta lấy đạo hàm dưới dấu tích phân. Vậy $h$ là thực và điều hòa, $\partial_t h = P_t * f$, và $\partial_j h = P_t * R_j f$ theo @prop:hcz-riesz-symbol. Các đạo hàm xuất hiện trong $F$ theo một thứ tự khác với phần 2, và điều này không làm thay đổi $|F|$. Cho $F_0 = (f, R_1 f, \dots, R_n f) \in L^1$ và $q = \frac{n-1}{n} \ge \frac12$.

Hàm $|F|^q$ liên tục, và nó không quá trung bình của nó trên các mặt cầu nhỏ. Tại một không điểm của $F$ điều này là rõ ràng, và ở những nơi khác nó suy ra từ $\Delta |F|^q \ge 0$. Với $t \ge \varepsilon$, hàm này dần tới $0$ ở vô cực, vì $F = P_t * F_0$ và $F_0 \in L^1$. Các giá trị biên của nó với $t = \varepsilon$ có một mở rộng Poisson. Mở rộng này điều hòa với $t > 0$, liên tục với $t \ge 0$ và bằng $0$ ở vô cực, vì $P_t(x) \le C (|x|^2 + t^2)^{-n/2}$. Vậy lập luận cho @eq:hhs-majorant, với các mặt cầu thay cho các đường tròn, cho
$$ |F(x, t + \varepsilon)|^q \le \int P_t(x - y) \, |F(y, \varepsilon)|^q \, dy . $$
Khi $\varepsilon \to 0$ ta có $F(\cdot, \varepsilon) = P_\varepsilon * F_0 \to F_0$ trong $L^1$. Vì $\big| |v|^q - |w|^q \big| \le |v - w|^q$, $|F(\cdot, \varepsilon)|^q \to |F_0|^q$ trong $L^{1/q}$. Do đó
$$ |P_t * f(x)| \le |F(x, t)| \le \big( M(|F_0|^q)(x) \big)^{1/q} . $$
Vì $\frac1q > 1$, $M$ bị chặn trên $L^{1/q}$, và $\lVert \sup_t |P_t * f| \rVert_1 \le C \int |F_0| \, dx$.

Còn phải thay $P_1$ bằng một nhân $\Phi$ với $\lVert \Phi \rVert_{(L)} < \infty$. Cho $n + 1 + 2I \ge L$. Với $1 \le s \le 2$ và $|x| \ge 4$, chuỗi nhị thức cho
$$ P_s(x) = c_n \frac{s}{(s^2 + |x|^2)^{(n+1)/2}} = \sum_{i=0}^\infty \beta_i \, s^{2i+1} \, |x|^{-n-1-2i} . $$
Các đa thức $1, s, s^3, \dots, s^{2I-1}$ độc lập tuyến tính trên $[1, 2]$. Với $I + 1$ hàm độc lập tuyến tính, có $I + 1$ điểm mà tại đó ma trận của các giá trị khả nghịch. Vậy có hữu hạn $s_i \in [1, 2]$ và các số $\kappa_i$ với $\sum_i \kappa_i = 1$ và $\sum_i \kappa_i s_i^{2k+1} = 0$ khi $0 \le k < I$. Khi đó $\Phi = \sum_i \kappa_i P_{s_i}$ có tích phân $1$. Trong chuỗi của nó các số hạng với $i < I$ khử nhau. Ta có thể lấy đạo hàm của chuỗi theo từng số hạng, nên $\Phi$ và các đạo hàm của nó không quá $C |x|^{-L}$ với $|x| \ge 4$. Vậy $\lVert \Phi \rVert_{(L)} < \infty$ và $M_\Phi f \le \sum_i |\kappa_i| \sup_t |P_t * f|$. Bây giờ @thm:hhs-maximal cho khẳng định.

Với $f \notin L^2$, bài báo [@feffermanstein1972] có chứng minh.
:::

::: solution exr:hhs-latter
Ta dùng chứng minh của $3 \Rightarrow 1$ trong Mục 8.4 với cùng các tập, các hàm và các số. Bây giờ $|O_k| \le 2^{-kp} \lVert \mathcal{G} f \rVert_p^p < \infty$, nên $O_k \ne \mathbb{R}^n$ và các hình lập phương Whitney tồn tại. Các cận $|g_k| \le C 2^k$ và $|A_{k,j}| \le C 2^k$ đúng với cùng chứng minh đó.

*Sự hội tụ.* Ta có $\int |f - g_k| \le \int_{O_k} |f| + C 2^k |O_k|$. Vì $\mathcal{G} f \le C Mf$, @eq:hmx-cut-bound cho $2^k |O_k| \le C \int_{\{|f| > c 2^k\}} |f|$, và tích phân này dần tới $0$ khi $k \to \infty$. Ngoài ra $|O_k| \to 0$. Vậy $g_k \to f$ trong $L^1$ khi $k \to \infty$, và $g_k \to 0$ đều khi $k \to -\infty$. Với $k$ cố định, chuỗi $\sum_j A_{k,j}$ hội tụ trong $L^1$ tới $g_{k+1} - g_k$. Do đó $f = \sum_k \sum_j A_{k,j}$ theo nghĩa phân bố.

*Một chuỗi.* Với $\psi \in C_c^\infty$, chuỗi kép của các số $\int A_{k,j} \psi$ hội tụ tuyệt đối, nên thứ tự của các mảnh không quan trọng. Thật vậy, $\int A_{k,j} = 0$ cho
$$ \Big| \int A_{k,j} \, \psi \, dx \Big| \le C \, 2^k |Q_{k,j}| \, \min \big( \lVert \psi \rVert_\infty , \; \ell(Q_{k,j}) \, \lVert \nabla \psi \rVert_\infty \big) . $$
Với $k \ge 0$ ta dùng $2^k |O_k| \le C \lVert f \rVert_1$ và $\ell(Q_{k,j}) \le |O_k|^{1/n} \le 2^{-kp/n} \lVert \mathcal{G} f \rVert_p^{p/n}$. Với $k < 0$ và $p < 1$ ta dùng $2^k |O_k| \le 2^{k(1 - p)} \lVert \mathcal{G} f \rVert_p^p$. Với $p = 1$, tổng của tất cả các $2^k |O_k|$ không quá $2 \lVert \mathcal{G} f \rVert_1$.

*Các hệ số.* Cho $Q = 12 Q_{k,j}$ và $c = C 2^k |Q|^{1/p}$. Khi đó $A_{k,j} = c \, a$ với $|a| \le |Q|^{-1/p}$, $\int a = 0$ và $a = 0$ ở ngoài $Q$. Tổng là
$$ \sum |c|^p = C \sum_{k \in \mathbb{Z}} 2^{kp} \sum_j |Q_{k,j}| = C \sum_{k \in \mathbb{Z}} 2^{kp} |O_k| \le C \, \lVert \mathcal{G} f \rVert_p^p . $$
Trong bước cuối, tổng của $2^{kp}$ theo mọi $k$ với $2^k < \mathcal{G} f(x)$ không quá $C \, \mathcal{G} f(x)^p$.

*Chiều ngược lại.* Cho $a$ là một hàm như vậy trên $Q$ có tâm $z$. Như trong @eq:hhs-atom-grand, $\mathcal{G} a \le C |Q|^{-1/p}$, và $\mathcal{G} a(x) \le C |Q|^{1 - 1/p} \, \ell(Q) \, |x - z|^{-n-1}$ ở ngoài $Q^*$. Tích phân của lũy thừa bậc $p$ trên $\mathbb{R}^n \setminus Q^*$ hữu hạn và có một cận không phụ thuộc vào $Q$ khi và chỉ khi $p(n + 1) > n$. Vậy $p > \frac{n}{n+1}$ là đủ. Điều kiện này cũng là cần. Giả sử $\int y_1 a(y) \, dy = m \ne 0$, và cho $\varphi \in C_c^\infty$ là $c y_1$ với $|y| \le 2$, trong đó $\lVert \varphi \rVert_{(L)} \le 1$. Với $|x|$ lớn và $t = |x|$ ta được $a * \varphi_t(x) = - c m \, t^{-n-1}$. Vậy $\mathcal{G} a \ge c |m| \, |x|^{-n-1}$, và hàm này không thuộc $L^p$ ở vô cực với $p \le \frac{n}{n+1}$. Với các $p$ này, các nguyên tử của Mục 8.8 cần thêm mômen, và [@latter1978] chứng minh phân tích cho chúng.
:::

::: solution exr:hhs-compute
Với $|x| > 2N$, biến đổi Hilbert không đổi dấu, nên phần này là $|F(-2N)| + |F(2N)|$. Chương trình (xem `TestTails`) tìm được

| $N$ | $1$ | $10$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ |
|---|---|---|---|---|---|---|---|
| $\lVert Hf_N \rVert_1$ | $2.2444$ | $5.0886$ | $8.0193$ | $10.9510$ | $13.8828$ | $16.8145$ | $19.7462$ |
| phần đến từ $\lvert x \rvert > 2N$ | $0.5494$ | $0.3555$ | $0.3502$ | $0.3498$ | $0.3497$ | $0.3497$ | $0.3497$ |

Với $L(t) - L(t - 1) = \log |t| + 1 + o(1)$ khi $|t| \to \infty$, ta được $\pi F(2N) \to \log 2$ và $\pi |F(-2N)| \to \log \frac32$. Vậy giới hạn là $\frac1\pi \log 3 = 0.3497$. Sự tăng nằm trong $|x| \le 2N$, nơi các đuôi của hai khối chưa khử nhau.
:::

::: solution exr:hhs-lean
Tích phân của một tổng hữu hạn là tổng của các tích phân. Với chuẩn ta dùng bất đẳng thức tam giác tại mỗi điểm.

```lean
import Mathlib.MeasureTheory.Integral.Bochner.Basic

open MeasureTheory

theorem sum_atoms {α ι : Type*} [MeasurableSpace α] {μ : Measure α}
    (s : Finset ι) (c : ι → ℂ) (a : ι → α → ℂ)
    (ha : ∀ j ∈ s, Integrable (a j) μ)
    (h0 : ∀ j ∈ s, ∫ x, a j x ∂μ = 0)
    (h1 : ∀ j ∈ s, ∫ x, ‖a j x‖ ∂μ ≤ 1) :
    ∫ x, ∑ j ∈ s, c j * a j x ∂μ = 0 ∧
      ∫ x, ‖∑ j ∈ s, c j * a j x‖ ∂μ ≤ ∑ j ∈ s, ‖c j‖ := by
  have hc : ∀ j ∈ s, Integrable (fun x => c j * a j x) μ :=
    fun j hj => (ha j hj).const_mul _
  constructor
  · rw [integral_finsetSum s hc]
    refine Finset.sum_eq_zero fun j hj => ?_
    rw [integral_const_mul, h0 j hj, mul_zero]
  · calc ∫ x, ‖∑ j ∈ s, c j * a j x‖ ∂μ
        ≤ ∫ x, ∑ j ∈ s, ‖c j * a j x‖ ∂μ :=
          integral_mono (integrable_finsetSum s hc).norm
            (integrable_finsetSum s fun j hj => (hc j hj).norm)
            fun x => norm_sum_le _ _
      _ = ∑ j ∈ s, ‖c j‖ * ∫ x, ‖a j x‖ ∂μ := by
          rw [integral_finsetSum s fun j hj => (hc j hj).norm]
          refine Finset.sum_congr rfl fun j _ => ?_
          simp_rw [norm_mul]
          exact integral_const_mul _ _
      _ ≤ ∑ j ∈ s, ‖c j‖ := Finset.sum_le_sum fun j hj =>
          mul_le_of_le_one_right (norm_nonneg _) (h1 j hj)
```

Không thể bỏ từ “khả tích”. Cho $a_1 = 1$ trên $\mathbb{R}$ và $a_2 = 1_{[0, 1]} - 1$. Cả hai hàm đều không khả tích. Trong Mathlib các tích phân của $a_1$, $a_2$, $|a_1|$ và $|a_2|$ là $0$, nhưng $a_1 + a_2 = 1_{[0, 1]}$ có tích phân $1$.

Đoạn mã đã được kiểm tra bằng Lean 4.36.0 và Mathlib.
:::
