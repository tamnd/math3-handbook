---
title: "Lời giải"
source: content/N7-functional-analysis/12-schwartz-distributions/solutions.md
source_hash: "46866ac7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lcvx-examples
1. $g(x) = 2 f(x - 1)$ với $f(x) = \frac12 |x|$. Phép thế $x = y + 1$ và @eq:lcvx-corner cho $\varphi(\cdot + 1)$ cho $\int g \, \varphi'' \, dx = 2 \int f(y) \, \varphi''(y + 1) \, dy = 2 \varphi(1)$.
2. Không. Nó là một nửa chuẩn, nhưng nó bằng $0$ với mỗi hàm hằng, và với mỗi hàm $C^1$ triệt tiêu trên $[-1, 1]$.
3. $g' = 2 x$ và $g'' = 2$. Vậy $q_0(g) = 1$, $q_1(g) = \max(1, 2) = 2$ và $q_2(g) = \max(1, 2, 2) = 2$.
:::

::: answer chk:lcvx-seminorms
1. Có: $|(x_1 + y_1) - (x_2 + y_2)| \le |x_1 - x_2| + |y_1 - y_2|$, và $p(c x) = |c| \, p(x)$. Nó không phải là một chuẩn, vì $p(1, 1) = 0$. Tập $p < 1$ là dải mở giữa hai đường thẳng $x_2 = x_1 - 1$ và $x_2 = x_1 + 1$, bao quanh đường chéo. Nó lồi nhưng không bị chặn.
2. $T$ tuyến tính, và $p_k(T g) = \sup_{|x| \le k} |g(2 x)| = \sup_{|y| \le 2 k} |g(y)| = p_{2 k}(g)$. Vậy @eq:lcvx-bound đúng với $C = 1$ và chỉ một nửa chuẩn $p_{2 k}$, và $T$ liên tục theo @prop:lcvx-continuity.
3. Có. $\big| \int_0^5 g \, dx \big| \le 5 \sup_{0 \le x \le 5} |g(x)| \le 5 \, p_5(g)$, nên $C = 5$ với nửa chuẩn $p_5$.
:::

::: answer chk:lcvx-frechet
1. Với $x = (1, 1, \ldots)$, $d(0, x) = \sum_{k \ge 1} 2^{-k} = 1$. Với $x = (0, 5, 0, \ldots)$ chỉ $k = 2$ đóng góp, và $d(0, x) = 2^{-2} \min(1, 5) = \frac14$.
2. Không. Nửa chuẩn $p_1$ liên tục, nên một dãy con hội tụ sẽ có các tọa độ thứ nhất hội tụ, nhưng các tọa độ này là $j \to \infty$. Tuy vậy $d(0, x_j) = \frac12$ với mọi $j$, nên dãy bị chặn theo mêtric. Mỗi $d$ loại này không vượt quá $1$, nên một cận theo $d$ nói lên rất ít.
3. Có. $p_k(g_j) = \sup_{|x| \le k} |x|/j = k/j \to 0$ với mỗi $k$, nên $g_j \to 0$, mặc dù sự hội tụ không đều trên $\mathbb{R}$.
:::

::: answer chk:lcvx-test-functions
1. $P_1(s) = s^2 (1 - 0) = s^2$, nên $h'(t) = t^{-2} e^{-1/t}$. Khi đó $P_2(s) = s^2 (s^2 - 2 s) = s^4 - 2 s^3$.
2. Cả hai đều không hội tụ. Mọi $\varphi_j$ có giá nằm trong $[-1, 1]$ và tiến đều tới $0$, nên giới hạn duy nhất có thể là $0$, và khi đó mỗi đạo hàm phải tiến đều tới $0$. Trong dãy thứ nhất, $\varphi_j' = \psi' \sin(j x)/j + \psi \cos(j x)$, và $\varphi_j'(0) = \psi(0) = 1/e$ với mọi $j$. Trong dãy thứ hai, quy tắc Leibniz cho $\varphi_j^{(5)}(0) = \sum_i \binom{5}{i} \psi^{(5 - i)}(0) \, j^{i - 5} \sin^{(i)}(0)$. Số hạng $i = 5$ là $\psi(0) = 1/e$, và các số hạng $i = 1$ và $i = 3$ tiến tới $0$. Vậy các đạo hàm cấp $5$ không tiến tới $0$.
3. $\varphi(x) = \psi(2 x - 1) + \psi(2 x - 5)$. Số hạng thứ nhất dương khi và chỉ khi $|2 x - 1| < 1$, tức là $0 < x < 1$, và số hạng thứ hai dương khi và chỉ khi $2 < x < 3$.
:::

::: answer chk:lcvx-distributions
1. Ánh xạ thứ nhất không tuyến tính: $2 \varphi$ cho $4 \varphi'(0)^2$. Ánh xạ thứ hai là $\varphi(1) - \varphi(0) = \langle \delta_1 - \delta_0, \varphi \rangle$. Nó tuyến tính với $|\cdot| \le 2 \, p_0(\varphi)$, nên nó là một phân bố.
2. $[0, 1] \cup \{3\}$. Phân bố này triệt tiêu trên tập mở $\mathbb{R} \setminus ([0, 1] \cup \{3\})$. Gần một điểm của $[0, 1]$ hoặc gần $3$, một hàm thử $\varphi \ge 0$ với $\varphi > 0$ tại điểm đó và có giá nhỏ cho một giá trị dương.
3. $0$. Với $\varphi$ chẵn, hàm $\varphi(x)/x$ là lẻ, nên mỗi tích phân trên $|x| \ge \varepsilon$ trong @eq:lcvx-pv bằng $0$.
:::

::: answer chk:lcvx-derivatives
1. $\langle \delta'', \varphi \rangle = \varphi''(0)$. Khi đó $\langle x \delta'', \varphi \rangle = (x \varphi)''(0) = \big( 2 \varphi'(x) + x \varphi''(x) \big) \big|_{x = 0} = 2 \varphi'(0) = - 2 \langle \delta', \varphi \rangle$. Vậy $x \delta'' = - 2 \delta'$.
2. $|x| = 2 \cdot \frac12 |x|$, nên $|x|'' = 2 \delta$ theo @prop:lcvx-heaviside.
3. Cả hai hội tụ tới $0$. $\langle \cos(n x), \varphi \rangle = - \frac1n \int \sin(n x) \, \varphi'(x) \, dx$, có môđun không vượt quá $\lVert \varphi' \rVert_1 / n$. Tiếp theo $n \cos(n x) = (\sin(n x))'$, và $\langle n \cos(n x), \varphi \rangle = - \int \sin(n x) \, \varphi'(x) \, dx \to 0$ theo @prop:lcvx-limits áp dụng cho $\varphi'$.
:::

::: answer chk:lcvx-fundamental
1. $\frac12 \operatorname{sign} x = H - \frac12$ hầu khắp nơi, nên đạo hàm của nó là $H' = \delta$ theo @prop:lcvx-heaviside. Tiếp theo $(c H + d)' = c \, \delta$. Vậy $c H + d$ là một nghiệm cơ bản khi và chỉ khi $c = 1$, với mỗi $d$.
2. Với $r^2 = x^2 + y^2$, $\partial_x \log r = x/r^2$ và $\partial_x^2 \log r = (r^2 - 2 x^2)/r^4 = (y^2 - x^2)/r^4$. Theo cùng cách đó $\partial_y^2 \log r = (x^2 - y^2)/r^4$. Tổng bằng $0$.
3. $(H * f)(x) = \langle H, f(x - \cdot) \rangle = \int_0^\infty f(x - y) \, dy = \int_{-\infty}^x f(t) \, dt$. Đạo hàm của nó là $f(x)$ theo định lý cơ bản của giải tích, như @prop:lcvx-solve dự đoán với $H' = \delta$.
:::

::: answer chk:lcvx-link-n5
1. $|e^z| = e^{\operatorname{Re} z}$, nên $p_n(e^z) = e^n$, tại $z = n$. Tiếp theo $p_n(z^k) = n^k$.
2. Không bị chặn trong $H(\mathbb{C})$: $p_2(z^k) = 2^k$ không bị chặn. Trong $H(D)$ thì nó bị chặn: mỗi $K_n$ là một tập con compact của $D$, nên $K_n \subseteq \{ |z| \le r_n \}$ với một $r_n < 1$ nào đó, và $p_n(z^k) \le r_n^k \le 1$.
3. Có, $z^k \to 0$ trong $H(D)$, vì $p_n(z^k) \le r_n^k \to 0$ với mỗi $n$.
:::

## Bài tập

::: solution exr:lcvx-seminorm-examples
1. Là một nửa chuẩn: nó là tổng các môđun của hai phiếm hàm tuyến tính. Không phải là chuẩn: $f(x) = x^2$ cho $0$.
2. Là một nửa chuẩn, không phải là chuẩn: nó bằng $0$ với các hàm hằng.
3. Không phải là nửa chuẩn: $|2 f(0)|^2 = 4 |f(0)|^2$, nên $p(2 f) \ne 2 p(f)$ khi $f(0) \ne 0$.
4. Là một nửa chuẩn, vì nó là môđun của một phiếm hàm tuyến tính. Không phải là chuẩn: $f(x) = x - \frac12$ cho $0$.

Vậy ba hàm là nửa chuẩn, và không hàm nào trong số đó là chuẩn.
:::

::: solution exr:lcvx-jump
Hàm $\{ g' \}$ bị chặn trên mỗi khoảng bị chặn, nên nó khả tích địa phương. Cho $\varphi$ là một hàm thử. Trên mỗi khoảng $[a_i, a_{i+1}]$, tích phân từng phần cho mở rộng $C^1$ của $g$ cho
$$ - \int_{a_i}^{a_{i+1}} g \, \varphi' \, dx = g(a_i +) \, \varphi(a_i) - g(a_{i+1} -) \, \varphi(a_{i+1}) + \int_{a_i}^{a_{i+1}} \{ g' \} \, \varphi \, dx , $$
trong đó các số hạng biên tại $\pm \infty$ bằng $0$ vì $\varphi$ có giá compact. Tổng theo $i = 0, \dots, k$ là
$$ \langle g', \varphi \rangle = - \int g \, \varphi' \, dx = \int \{ g' \} \, \varphi \, dx + \sum_{i = 1}^k \big( g(a_i +) - g(a_i -) \big) \, \varphi(a_i) . $$
Với $g(x) = (x + 1) \mathbf{1}_{[0, 1]}(x)$, các điểm là $0$ và $1$, với các bước nhảy $1 - 0 = 1$ và $0 - 2 = -2$, và $\{ g' \} = \mathbf{1}_{(0, 1)}$. Vậy $g' = \mathbf{1}_{(0, 1)} + \delta_0 - 2 \delta_1$.
:::

::: solution exr:lcvx-max
$\max(x, 0)$ liên tục, với đạo hàm theo từng điểm $H$ với $x \ne 0$. Theo @exr:lcvx-jump không có bước nhảy, đạo hàm của nó là $H$. Khi đó đạo hàm cấp hai là $H' = \delta$ theo @prop:lcvx-heaviside, và đạo hàm cấp ba là $\delta'$.
:::

::: solution exr:lcvx-delta-support
1. $\operatorname{supp} \delta_a = \{a\}$. Nếu $\operatorname{supp} \varphi$ không chứa $a$ thì $\langle \delta_a, \varphi \rangle = 0$. Trên mỗi lân cận của $a$, hàm bướu tâm $a$ với bán kính nhỏ cho $\varphi(a) > 0$. Tiếp theo $\operatorname{supp} \delta' = \{0\}$. Nó triệt tiêu bên ngoài $0$ vì cùng lý do, và $\varphi(x) = x \chi(x)$, với một hàm cắt $\chi = 1$ gần $0$ và có giá nhỏ, cho $\langle \delta', \varphi \rangle = - \varphi'(0) = -1$. Cuối cùng, $\operatorname{supp} H = [0, \infty)$. $H$ triệt tiêu trên $(-\infty, 0)$, và trên mỗi tập mở gặp $(0, \infty)$, một hàm thử $\varphi \ge 0$, khác $0$, có giá nằm trong tập đó và trong $(0, \infty)$ cho $\int H \varphi > 0$.
2. $\langle x \delta', \varphi \rangle = \langle \delta', x \varphi \rangle = - (x \varphi)'(0) = - \varphi(0)$, nên $x \delta' = - \delta$. Hàm $a(x) = x$ triệt tiêu trên $\operatorname{supp} \delta' = \{0\}$, nhưng $a \delta' \ne 0$.
:::

::: solution exr:lcvx-pv-derivative
Theo @eq:lcvx-derivative và @eq:lcvx-pv, $\langle (\operatorname{pv} \frac1x)', \varphi \rangle = - \lim_{\varepsilon \to 0} \int_{|x| \ge \varepsilon} \varphi'(x)/x \, dx$. Tích phân từng phần trên $[\varepsilon, \infty)$ và trên $(-\infty, -\varepsilon]$ cho
$$ \int_{|x| \ge \varepsilon} \frac{\varphi'(x)}{x} \, dx = \int_{|x| \ge \varepsilon} \frac{\varphi(x)}{x^2} \, dx - \frac{\varphi(\varepsilon) + \varphi(-\varepsilon)}{\varepsilon} . $$
Theo công thức Taylor, $|\varphi(\varepsilon) + \varphi(-\varepsilon) - 2 \varphi(0)| \le \varepsilon^2 \sup |\varphi''|$. Vậy trong giới hạn có thể thay $\varphi(\varepsilon) + \varphi(-\varepsilon)$ bằng $2 \varphi(0)$, và điều này cho công thức thứ nhất.

Với công thức thứ hai, $\int_{|x| \ge \varepsilon} \varphi/x^2 \, dx = \int_\varepsilon^\infty (\varphi(x) + \varphi(-x))/x^2 \, dx$ và $2 \varphi(0)/\varepsilon = \int_\varepsilon^\infty 2 \varphi(0)/x^2 \, dx$. Vậy biểu thức trong giới hạn là $\int_\varepsilon^\infty (\varphi(x) + \varphi(-x) - 2 \varphi(0))/x^2 \, dx$. Hàm dưới dấu tích phân bị chặn bởi $\sup |\varphi''|$ gần $0$ và bởi $4 \sup |\varphi| / x^2$ với $x$ lớn. Vậy nó khả tích trên $(0, \infty)$, và giới hạn là tích phân trên $(0, \infty)$.
:::

::: solution exr:lcvx-x-pv
$\langle x \operatorname{pv} \frac1x, \varphi \rangle = \langle \operatorname{pv} \frac1x, x \varphi \rangle = \lim_{\varepsilon \to 0} \int_{|x| \ge \varepsilon} \varphi(x) \, dx = \int \varphi \, dx$. Vậy $x \operatorname{pv} \frac1x$ là hàm hằng $1$. Tiếp theo $\langle x \delta, \varphi \rangle = (x \varphi)(0) = 0$, nên $x \delta = 0$, và $x (\operatorname{pv} \frac1x + c \, \delta) = 1$.
:::

::: solution exr:lcvx-delta-prime-order
Cấp không vượt quá $1$, vì $|\langle \delta', \varphi \rangle| = |\varphi'(0)| \le p_1(\varphi)$. Giả sử nó bằng $0$. Khi đó với $K = [-1, 1]$ có một $C$ với $|\varphi'(0)| \le C \, p_0(\varphi)$ với $\varphi \in \mathcal{D}_K$. Lấy một hàm cắt $\chi$ có giá nằm trong $K$ và $\chi = 1$ gần $0$, và đặt $\varphi_\lambda(x) = \chi(x) \sin(\lambda x)/\lambda$ với $\lambda \ge 1$. Khi đó $p_0(\varphi_\lambda) \le \sup |\chi| / \lambda$, trong khi $\varphi_\lambda'(0) = \chi(0) = 1$. Vậy $1 \le C \sup |\chi| / \lambda$ với mọi $\lambda$, điều này sai.
:::

::: solution exr:lcvx-approx-identity
1. Phép thế $x = \varepsilon y$ cho $\langle g_\varepsilon, \varphi \rangle = \int g(y) \, \varphi(\varepsilon y) \, dy$. Khi $\varepsilon \to 0$, $\varphi(\varepsilon y) \to \varphi(0)$ với mỗi $y$, và $|g(y) \varphi(\varepsilon y)| \le \sup |\varphi| \, |g(y)|$. Theo hội tụ bị trội, giá trị ghép cặp tiến tới $\varphi(0) \int g = \varphi(0)$. Các hàm Gauss của @fig:lcvx-delta là $g_s$ với $g(x) = e^{-x^2/2} / \sqrt{2 \pi}$, $\int g = 1$, và $\varepsilon = s$. Vậy chúng tiến tới $\delta$ khi $s \to 0$.
2. Đặt $M = \sup |\varphi''|$. Công thức Taylor cho $\varphi(x) = \varphi(0) + x \varphi'(0) + r(x)$ với $|r(x)| \le M x^2 / 2$. Vậy
$$ \int_{-1/n}^0 \varphi \, dx - \int_0^{1/n} \varphi \, dx = - \frac{\varphi'(0)}{n^2} + R_n , \qquad |R_n| \le \frac{M}{3 n^3} . $$
Sau khi nhân với $n^2$, giá trị ghép cặp tiến tới $- \varphi'(0) = \langle \delta', \varphi \rangle$.
:::

::: solution exr:lcvx-smooth-no-norm
Giả sử một chuẩn $\lVert \cdot \rVert$ cho tôpô đó. Ánh xạ đồng nhất liên tục theo cả hai chiều, và $q_0 \le q_1 \le \cdots$. Theo @prop:lcvx-continuity có $k$ và $C$ với $\lVert g \rVert \le C q_k(g)$, rồi có $C'$ với $q_{k+1}(g) \le C' \lVert g \rVert$. Vậy $q_{k+1} \le C C' q_k$. Với $g_j(x) = \sin(j x)$ với $j \ge 2$, $q_k(g_j) \le j^k$, và $q_{k+1}(g_j) \ge \sup_{0 \le x \le 1} |g_j^{(k+1)}(x)| = j^{k+1}$, vì $|\sin|$ và $|\cos|$ nhận giá trị $1$ trên $[0, j]$. Vậy $j^{k+1} \le C C' j^k$ với mọi $j$, điều này sai.
:::

::: solution exr:lcvx-constant
Cố định $\theta \in C_c^\infty(\mathbb{R})$ với $\int \theta = 1$. Với một hàm thử $\varphi$, đặt $\eta = \varphi - (\int \varphi) \theta$, nên $\int \eta = 0$. Đặt $\chi(x) = \int_{-\infty}^x \eta(t) \, dt$. Khi đó $\chi$ trơn với $\chi' = \eta$. Nếu $\varphi$ và $\theta$ triệt tiêu ngoài $[-R, R]$ thì $\chi(x) = 0$ với $x < -R$, và $\chi(x) = \int \eta = 0$ với $x > R$. Vậy $\chi$ là một hàm thử, và
$$ \langle u, \eta \rangle = \langle u, \chi' \rangle = - \langle u', \chi \rangle = 0 . $$
Do đó $\langle u, \varphi \rangle = \langle u, \theta \rangle \int \varphi \, dx$, và $u$ là hàm hằng $c = \langle u, \theta \rangle$.
:::

::: solution exr:lcvx-smooth-complete
Các $q_k$ là chuẩn, nên họ này tách điểm, và @thm:lcvx-frechet-metric cho một mêtric. Cho $(g_j)$ là một dãy Cauchy. Theo phần 3 của @thm:lcvx-frechet-metric, $q_k(g_i - g_j) \to 0$ với mỗi $k$. Vậy với mỗi $m$, các đạo hàm $g_j^{(m)}$ lập thành một dãy Cauchy đều trên $[0, 1]$, và chúng hội tụ đều tới một hàm liên tục $G_m$. Trong
$$ g_j^{(m)}(x) = g_j^{(m)}(0) + \int_0^x g_j^{(m+1)}(t) \, dt $$
giới hạn $j \to \infty$ cho $G_m(x) = G_m(0) + \int_0^x G_{m+1}(t) \, dt$. Vậy $G_m$ là $C^1$ với $G_m' = G_{m+1}$. Theo quy nạp, $G_0 \in C^\infty[0, 1]$ và $G_0^{(m)} = G_m$. Khi đó $q_k(g_j - G_0) \to 0$ với mỗi $k$, nên $g_j \to G_0$ theo mêtric.
:::

::: solution exr:lcvx-density-c1
Cho $g \in C^1_0(\mathbb{R})$. Bước 1, dùng một hàm cắt. Lấy một hàm thử $\chi$ với $0 \le \chi \le 1$, $\chi = 1$ trên $[-1, 1]$ và giá nằm trong $[-2, 2]$, và đặt $g_R(x) = \chi(x/R) g(x)$. Hiệu $g - g_R$ triệt tiêu trên $[-R, R]$, và
$$ (g - g_R)' = (1 - \chi(x/R)) \, g' - \frac1R \chi'(x/R) \, g . $$
Vậy $\sup |g - g_R| + \sup |(g - g_R)'| \le (2 + \sup |\chi'|) \big( \sup_{|x| \ge R} |g| + \sup_{|x| \ge R} |g'| \big)$, với $R \ge 1$, và đại lượng này tiến tới $0$ khi $R \to \infty$.

Bước 2, dùng một hàm làm trơn. Đặt $f = g_R$, một hàm $C^1$ có giá compact. Theo @thm:lcvx-mollifier-density phần 1, $f * \rho_\varepsilon$ trơn và có giá compact. Tích phân từng phần cho $(f * \rho_\varepsilon)' = f * \rho_\varepsilon' = f' * \rho_\varepsilon$. Theo phần 2 cho các hàm liên tục $f$ và $f'$ có giá compact, $f * \rho_\varepsilon \to f$ và $f' * \rho_\varepsilon \to f'$ đều. Vậy $f * \rho_\varepsilon \to g_R$ theo chuẩn, và hai bước này cho tính trù mật.
:::

::: solution exr:lcvx-heat
Đặt $K_t(x) = (4 \pi t)^{-1/2} e^{-x^2/(4 t)}$ với $t > 0$. Khi đó $E \ge 0$ và $\int K_t \, dx = 1$, nên tích phân của $E$ trên $[0, T] \times \mathbb{R}$ là $T$, và $E$ khả tích địa phương. Tính trực tiếp cho
$$ \partial_t K_t = \partial_x^2 K_t = \Big( \frac{x^2}{4 t^2} - \frac{1}{2 t} \Big) K_t . $$
Cho $\varphi$ là một hàm thử trên $\mathbb{R}^2$. Theo hội tụ bị trội,
$$ \langle (\partial_t - \partial_x^2) E, \varphi \rangle = - \int_0^\infty \!\! \int K_t \, (\partial_t \varphi + \partial_x^2 \varphi) \, dx \, dt = - \lim_{\varepsilon \to 0} \int_\varepsilon^\infty \!\! \int K_t \, (\partial_t \varphi + \partial_x^2 \varphi) \, dx \, dt . $$
Với $t \ge \varepsilon$, hai lần tích phân từng phần theo $x$ chuyển $\partial_x^2$ sang $K_t$, và một lần theo $t$ cho một số hạng biên tại $t = \varepsilon$. Theo phương trình nhiệt cho $K_t$, các tích phân kép triệt tiêu nhau, và
$$ \langle (\partial_t - \partial_x^2) E, \varphi \rangle = \lim_{\varepsilon \to 0} \int K_\varepsilon(x) \, \varphi(\varepsilon, x) \, dx . $$
Ở đây $|\varphi(\varepsilon, x) - \varphi(0, x)| \le \varepsilon \sup |\partial_t \varphi|$, và $K_\varepsilon = g_s$ với $s = \sqrt{\varepsilon}$ và $g = K_1$, nên @exr:lcvx-approx-identity cho $\int K_\varepsilon(x) \, \varphi(0, x) \, dx \to \varphi(0, 0)$. Do đó $(\partial_t - \partial_x^2) E = \delta$.
:::

::: solution exr:lcvx-x-power
Nếu $j < k$, mỗi số hạng của $(x^k \varphi)^{(j)}$ theo quy tắc Leibniz có một nhân tử $x^{k - i}$ với $i \le j < k$, nên $\langle x^k \delta^{(j)}, \varphi \rangle = (-1)^j (x^k \varphi)^{(j)}(0) = 0$. Vậy $u = \sum_{j < k} c_j \delta^{(j)}$ có $x^k u = 0$.

Ngược lại, cho $x^k u = 0$. Nếu $\operatorname{supp} \varphi$ không chứa $0$ thì $\varphi / x^k$ là một hàm thử, và $\langle u, \varphi \rangle = \langle x^k u, \varphi / x^k \rangle = 0$. Vậy $\operatorname{supp} u \subseteq \{0\}$, và theo @prop:lcvx-point-support $u = \sum_{j \le m} c_j \delta^{(j)}$. Với $j \ge k$, chỉ số hạng có $k$ đạo hàm đặt lên $x^k$ còn lại tại $0$, và
$$ \langle x^k \delta^{(j)}, \varphi \rangle = (-1)^j \frac{j!}{(j - k)!} \varphi^{(j - k)}(0) , \qquad x^k \delta^{(j)} = (-1)^k \frac{j!}{(j - k)!} \delta^{(j - k)} . $$
Vậy $0 = x^k u = \sum_{j = k}^m (-1)^k \frac{j!}{(j - k)!} c_j \delta^{(j - k)}$. Các $\delta^{(i)}$ độc lập tuyến tính: với một hàm cắt $\chi = 1$ gần $0$, $\langle \delta^{(l)}, x^i \chi \rangle$ là $(-1)^i i!$ với $l = i$ và $0$ trong trường hợp khác. Vậy $c_j = 0$ với $j \ge k$.
:::

::: solution exr:lcvx-schwartz1950
Đặt $I = (a, b)$ và $K = [a, b]$, với độ dài $|I| = b - a$. Cho $C$ và $m$ là các hằng số của @eq:lcvx-distribution-bound với $K$. Với $\varphi$ có giá nằm trong $I$, $\varphi^{(j)}(x) = \int_a^x \varphi^{(j+1)}$, nên $\sup |\varphi^{(j)}| \le \lVert \varphi^{(j+1)} \rVert_1 \le |I| \sup |\varphi^{(j+1)}|$. Theo quy nạp $\sup |\varphi^{(j)}| \le |I|^{m - j} \lVert \varphi^{(m+1)} \rVert_1$ với $j \le m$, nên
$$ |\langle u, \varphi \rangle| \le C' \lVert \varphi^{(m+1)} \rVert_1 , \qquad C' = C \max(1, |I|)^m . $$
Nếu $\varphi^{(m+1)} = 0$ thì $\varphi$ là một đa thức có giá compact, nên $\varphi = 0$. Vậy $\ell(\varphi^{(m+1)}) = \langle u, \varphi \rangle$ là một phiếm hàm tuyến tính được định nghĩa tốt trên một không gian con của $L^1(I)$, với $|\ell| \le C' \lVert \cdot \rVert_1$. Theo @thm:hahn-complex nó mở rộng được lên $L^1(I)$ với cùng cận đó. Trên không gian thực $L^1(I)$, phần thực và phần ảo của mở rộng này là các phiếm hàm tuyến tính thực bị chặn. Theo @thm:refl-l1-dual chúng được cho bởi các hàm thực $g_1, g_2 \in L^\infty(I)$, và $g = g_1 + i g_2$ cho mở rộng đó trên cả các hàm phức, vì nó tuyến tính phức. Vậy
$$ \langle u, \varphi \rangle = \int_I g \, \varphi^{(m+1)} \, dx . $$
Cho $g = 0$ ngoài $I$ và $G_1(x) = \int_a^x g$, một hàm liên tục. Tích phân từng phần cho $\int g \, \varphi^{(m+1)} = - \int G_1 \varphi^{(m+2)}$. Với $N = m + 2$ và $G = (-1)^{m+1} G_1$, đại lượng này là $(-1)^N \int G \varphi^{(N)} \, dx$. Vậy $u = G^{(N)}$ trên $I$.
:::

::: solution exr:lcvx-malgrange1956
1. $\langle (D - \lambda)(H e^{\lambda x}), \varphi \rangle = - \int_0^\infty e^{\lambda x} \varphi' \, dx - \lambda \int_0^\infty e^{\lambda x} \varphi \, dx$. Tích phân từng phần biến số hạng thứ nhất thành $\varphi(0) + \lambda \int_0^\infty e^{\lambda x} \varphi \, dx$, nên kết quả là $\varphi(0)$.
2. Theo @exr:lcvx-jump, $D(H y^{(j)}) = H y^{(j+1)} + y^{(j)}(0) \, \delta$. Vì $y^{(j)}(0) = 0$ với $j \le k - 2$, quy nạp cho $D^j (H y) = H y^{(j)}$ với $j \le k - 1$, và $D^k (H y) = H y^{(k)} + \delta$. Với $a_k = 1$, $P(D)(H y) = \sum_j a_j D^j (H y) = H \, P(D) y + \delta = \delta$.
3. Hàm $y = \sum_j e^{\lambda_j x} / P'(\lambda_j)$ giải $P(D) y = 0$, và $y^{(i)}(0) = \sum_j \lambda_j^i / P'(\lambda_j)$. Với một đa thức $Q$ bậc không quá $k - 1$, công thức Lagrange là $Q(z) = \sum_j Q(\lambda_j) \prod_{l \ne j} (z - \lambda_l)/(\lambda_j - \lambda_l)$, và $\prod_{l \ne j} (\lambda_j - \lambda_l) = P'(\lambda_j)$. Vậy hệ số của $z^{k-1}$ trong $Q$ là $\sum_j Q(\lambda_j) / P'(\lambda_j)$. Với $Q = z^i$, nó bằng $0$ với $i \le k - 2$ và bằng $1$ với $i = k - 1$. Vậy $y$ có các giá trị ban đầu của phần 2, và nó là $y$ của phần 2 theo tính duy nhất của nghiệm.
4. $P(z) = z^2 + 1$ có các nghiệm $\pm i$ và $P'(z) = 2 z$. Vậy $y = e^{i x}/(2 i) - e^{-i x}/(2 i) = \sin x$, và $H(x) \sin x$ là một nghiệm cơ bản của $D^2 + 1$.
:::

::: solution exr:lcvx-rates
1. Các giá trị, tính bằng công thức Simpson với độ chính xác kép, là:

| $n$ | $a_n$ | $a_n - 1/e$ | $n^2 (a_n - 1/e)$ |
| --- | --- | --- | --- |
| $10$ | $0.366649488831658$ | $-1.229952 \times 10^{-3}$ | $-0.122995$ |
| $100$ | $0.367867178155515$ | $-1.226302 \times 10^{-5}$ | $-0.122630$ |
| $1000$ | $0.367879318544925$ | $-1.226265 \times 10^{-7}$ | $-0.122627$ |

Vì $\psi$ chẵn, $\psi(x) = \psi(0) + \frac12 \psi''(0) x^2 + O(x^4)$, và $a_n = \psi(0) + \psi''(0)/(6 n^2) + O(n^{-4})$. Với $\psi''(0) = -2/e$, hằng số là $-1/(3 e) = -0.122626$. Hệ số góc của $\log |a_n - 1/e|$ theo $\log n$ giữa $n = 10$ và $n = 1000$ là $-2.0007$.

2. $\psi$ chẵn và $\sin(n x)$ lẻ, nên $\int \psi(x) \sin(n x) \, dx = 0$ với mọi $n$. Tích $x \psi(x) \sin(n x)$ chẵn, nên nó cho một phép thử khác không. Các giá trị, tính bằng công thức hình thang, là:

| $n$ | $b_n$ | $k_n$ |
| --- | --- | --- |
| $20$ | $2.4305 \times 10^{-3}$ | $3.41$ |
| $40$ | $2.2788 \times 10^{-4}$ | $4.84$ |
| $80$ | $7.9508 \times 10^{-6}$ | $5.64$ |
| $160$ | $1.5960 \times 10^{-7}$ | $9.04$ |
| $320$ | $-3.0335 \times 10^{-10}$ | $11.00$ |
| $640$ | $-1.4851 \times 10^{-13}$ | |

Ở đây $k_n$ so sánh $b_n$ với $b_{2n}$. Vì $x \psi$ là một hàm thử, $j$ lần tích phân từng phần cho $|b_n| \le n^{-j} \lVert (x \psi)^{(j)} \rVert_1$ với mọi $j$. Giả sử $k_n \le k$ với mọi $n = 20 \cdot 2^i$. Khi đó $|b_{2n}| \ge 2^{-k} |b_n|$, nên $|b_n| \ge |b_{20}| \, (n/20)^{-k} = c \, n^{-k}$ dọc theo các $n$ này, với $c > 0$. Với $n$ lớn, điều này mâu thuẫn với cận có $j = k + 1$. Vậy các $k_n$ không bị chặn, và $b_n$ giảm nhanh hơn mỗi lũy thừa của $n$. Đây là tốc độ của @prop:lcvx-limits phần 1 với một hàm thử trơn.
:::

::: solution exr:lcvx-lean
```lean
example {E : Type*} [AddCommGroup E] [Module ℝ E] (p : Seminorm ℝ E) (x y : E) :
    p (x + y) ≤ p x + p y :=
  map_add_le_add p x y

example {E : Type*} [AddCommGroup E] [Module ℝ E] (p : Seminorm ℝ E) : p 0 = 0 :=
  map_zero p
```
Cả hai đều biên dịch được với Mathlib. Các bổ đề `map_add_le_add` và `map_zero` đúng cho mỗi lớp ánh xạ dưới cộng tính biến $0$ thành $0$, và `Seminorm` là một lớp như vậy.
:::
