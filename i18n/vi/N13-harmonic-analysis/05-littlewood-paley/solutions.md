---
title: "Lời giải"
source: content/N13-harmonic-analysis/05-littlewood-paley/solutions.md
source_hash: "99f8909b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hlp-opening
1. Ta có $r(2) = r(4) = r(8) = 1$ và $r(3) = r(5) = r(6) = 2$. Vậy $\lVert f \rVert_4^4 = 3 + 3 \cdot 4 = 15$.
2. Vì $1 + 3 = 2 + 2$, nên $r(4) = 3$. Tổng không còn xác định cặp nữa.
3. Tại $x = 0$ mọi số hạng trong $N$ số hạng bằng $1$, và $|f_N| \le N$ khắp nơi. Không có cận nào, vì $\lVert f_N \rVert_\infty / \lVert f_N \rVert_2 = \sqrt N$.
:::

::: answer chk:hlp-khinchin
1. Hàm $|3r_1 + 4r_2|$ có các giá trị $7$ và $1$, mỗi giá trị với độ đo $\frac12$. Tích phân là $4$, và $\frac{5}{\sqrt2} = 3.536$ nhỏ hơn, đúng như phải có với $A_1 = \frac{1}{\sqrt2}$.
2. Theo @eq:hlp-fourth-moment điều kiện là $\sigma^4 = \sum a_j^4$, tức là $\sum_{i \ne j} a_i^2 a_j^2 = 0$. Vậy có nhiều nhất một $a_j$ khác $0$.
3. Không. Với $a_1 = \dots = a_N = 1$ cận trên đúng là $N$, và $\sigma = \sqrt N$.
:::

::: answer chk:hlp-decomposition
1. Với $|\xi| = 2^j$ chỉ trong $\Delta_j$, với thừa số $\hat\psi(1) = 1$. Với $|\xi| = 3$ trong $\Delta_1$ và $\Delta_2$. Các thừa số là $\hat\psi(\frac32) = \hat\Phi(\frac32) = \frac12$ và $\hat\psi(\frac34) = 1 - \hat\Phi(\frac32) = \frac12$.
2. Tích của các ký hiệu bằng $0$ tại mọi $\xi$, vì các tập mở $2^{i-1} < |\xi| < 2^{i+1}$ và $2^{j-1} < |\xi| < 2^{j+1}$ rời nhau.
3. Ta có $\Delta_j f(x) = 2^{-ijb} \Delta_0 f(2^j x)$, vì $|2^{-j} y|^{ib} = 2^{-ijb} |y|^{ib}$. Với $x = 0$ môđun là môđun của $c(b) = \int |y|^{ib} \psi(y) \, dy$. Với $y = e^s$ đây là, sai khác một phép đổi tỉ lệ, biến đổi Fourier của hàm khả tích $2 \psi(e^s) e^s$ của $s$, và hàm này không đồng nhất bằng $0$. Vậy $c(b) \ne 0$ với một $b$ nào đó. Với $b$ này ta có $|f| \le 1$, nhưng $Sf(x) = \infty$ với mọi $x$, do các số hạng với $j \to -\infty$. Vậy phần 1 sai với $p = \infty$.
:::

::: answer chk:hlp-sharp
1. Ta có $S_I = \frac12 (1 + i M_a H M_{-a})$. Ký hiệu là $\frac12 \big( 1 + i \cdot (-i) \operatorname{sgn}(\xi - a) \big)$, và nó bằng $1$ với $\xi > a$ và bằng $0$ với $\xi < a$.
2. Nếu các khoảng bỏ trống một tập có độ đo dương, một hàm có các tần số trong tập đó có vế trái bằng $0$. Nếu chúng phủ hầu hết $\mathbb{R}$, hai vế bằng nhau với $C_2 = 1$.
3. Đó là bước từ $D_j$ sang $\Delta_j f + \Delta_{j+1} f$. Một quãng tám chứa nhiều khoảng $[j, j+1)$, nên cùng một mảnh của $f$ sẽ đứng trong danh sách nhiều lần.
:::

::: answer chk:hlp-vector-maximal
1. Ta có $|f_i| \le \sup_j |f_j|$ với mỗi $i$, nên $Mf_i \le M(\sup_j |f_j|)$. Lấy cận trên đúng theo $i$.
2. @eq:hmx-weighted-strong cần một số mũ lớn hơn $1$. Với $r = 1$ chỉ có cận yếu.
3. Ta có $\sum_j \int (M 1_{E_j})^p \, dx \le C \, \big| \bigcup_j E_j \big|$.
:::

::: answer chk:hlp-g-function
1. Với $v = 4\pi s t$ tích phân là $\frac{4\pi^2 s^2}{16 \pi^2 s^2} \int_0^\infty v e^{-v} \, dv = \frac14$.
2. Mở rộng của $f_\lambda$ là $u(\lambda x, \lambda t)$. Phép thế $t \mapsto \frac t\lambda$ cho $g(f_\lambda)(x) = g(f)(\lambda x)$.
3. Ở đây $u(x, t) = \frac2\pi \arctan \frac xt$ và $\partial_t u = - \frac2\pi \frac{x}{x^2 + t^2}$. Vậy $g(\operatorname{sgn})(x)^2 = \frac{4}{\pi^2} \int_0^\infty \frac{x^2 \, t}{(x^2 + t^2)^2} \, dt = \frac{2}{\pi^2}$ với $x \ne 0$. Do đó $g(\operatorname{sgn}) = \frac{\sqrt2}{\pi}$ với $x \ne 0$ và $g(\operatorname{sgn})(0) = 0$.
:::

::: answer chk:hlp-norms
1. Nó nói rằng $2\pi R \le C_1 R$. Vậy lũy thừa $R^{|\beta|}$ là đúng, và $C_1 \ge 2\pi$.
2. Theo @eq:hlp-sign các mảnh có cận trên đúng không đổi trên một khoảng có độ dài khoảng $2^{-j}$. Vậy $\lVert \Delta_j f \rVert_2$ có độ lớn $2^{-j/2}$, và tổng trong @eq:hlp-sobolev-pieces hội tụ khi và chỉ khi $s < \frac12$.
3. Với $s = \gamma$ ta chỉ biết rằng mỗi số hạng $2^{2j\gamma} \lVert \Delta_j f \rVert_2^2$ bị chặn, và tổng của vô hạn số hạng bị chặn có thể là $\infty$.
:::

::: answer chk:hlp-lacunary
1. Trong @eq:hlp-difference: $V_j - S_{2^j}$ chỉ thấy một quãng tám, và mỗi quãng tám chỉ thuộc về một $j$. Với $S_{3^j}$ chứng minh vẫn đúng với $V_l$, ở đó $2^l \le 3^j < 2^{l+1}$: hiệu chỉ thấy $2^l \le |k| < 2^{l+1}$, và không quãng tám nào chứa hai lũy thừa của $3$.
2. Ta có $\frac{(j+1)^2}{j^2} \to 1$, nên không có $q > 1$ nào là một cận dưới của mọi thương này.
3. Hàm liên hợp và hàm bình phương không bị chặn trên $L^1(\mathbb{T})$. Cận @eq:hlp-lacunary sai với $p = 1$, vì chuẩn của $S_N$ trên $L^1(\mathbb{T})$ là chuẩn của nhân Dirichlet, và chuẩn này tiến tới $\infty$.
:::

::: answer chk:hlp-computing
1. Với một hàm hằng chỉ có trung bình khác $0$. Với $(-1)^i$ chỉ có $c_{n/2}$ khác $0$, và $\frac n2 = 2^{m-1}$. Vậy chỉ có mảnh cuối cùng, $j = m - 1$, khác $0$.
2. Nó là $(2^{-6})^{3/2} = 2^{-9}$, khoảng $0.002$.
3. Không. Một hàm có $|f(x) - f(y)| \le C |x - y|^{3/2}$ thì có đạo hàm $0$ và là hằng. Ở đây số mũ $\frac32$ nói rằng $f'$ thuộc $C^{0,1/2}$.
:::

## Lời giải

::: solution exr:hlp-three-frequencies
Các tần số $1$ và $8$ là lũy thừa của $2$, và $3$ nằm trong hai quãng tám với các thừa số $\frac12$ (@chk:hlp-decomposition). Vậy
$$ \Delta_0 f = \cos 2\pi x , \quad \Delta_1 f = \Delta_2 f = \tfrac12 \cos 6\pi x , \quad \Delta_3 f = \cos 16\pi x , $$
và $\Delta_j f = 0$ với $j \ge 4$. Tổng các bình phương là $\cos^2 2\pi x + \frac12 \cos^2 6\pi x + \cos^2 16\pi x$.
:::

::: solution exr:hlp-low-symbol
Theo @eq:hlp-telescope với $j = 3$ và $i \to -\infty$ nó là $\hat\Phi(\frac\xi4)$, ký hiệu của $\Delta_{<3}$. Nó bằng $1$ với $0 < |\xi| \le 4$ và bằng $0$ với $|\xi| \ge 8$.
:::

::: solution exr:hlp-khinchin-two
Ta có $\int_0^1 r_i r_j \, dt = 0$ với $i \ne j$ và $r_j^2 = 1$. Trong $\int_0^1 |\sum a_j r_j|^2 \, dt = \sum_{i,j} a_i \overline{a_j} \int_0^1 r_i r_j \, dt$ chỉ còn lại các số hạng $|a_j|^2$ với $i = j$.
:::

::: solution exr:hlp-dilation
Với $z = 2y$ ta được $\Delta_j f_2(x) = \int f(2x - 2y) \, 2^{jn} \psi(2^j y) \, dy = \int f(2x - z) \, 2^{(j-1)n} \psi(2^{j-1} z) \, dz$. Vậy $\Delta_j f_2(x) = (\Delta_{j-1} f)(2x)$. Phép dịch chỉ số $j$ không thay đổi tổng các bình phương, nên $S f_2(x) = (Sf)(2x)$.
:::

::: solution exr:hlp-fourth-moment
Ta có $\int F^4 = \sum a_i a_j a_k a_l \int r_i r_j r_k r_l$. Tích phân là $1$ nếu mỗi chỉ số xuất hiện một số chẵn lần, và là $0$ trong trường hợp ngược lại. Nếu cả bốn chỉ số bằng nhau, các số hạng cho $\sum_j a_j^4$. Nếu có hai cặp khác nhau, thì $i$ bằng một trong ba chỉ số còn lại. Ba trường hợp này cùng nhau cho $3 \sum_{i \ne k} a_i^2 a_k^2 = 3 \big( \sigma^4 - \sum_j a_j^4 \big)$. Cộng hai phần, ta được @eq:hlp-fourth-moment.

Bất đẳng thức Hölder cho $F^2 = |F|^{2/3} |F|^{4/3}$ với các số mũ $\frac32$ và $3$ cho
$$ \sigma^2 \le \Big( \int |F| \Big)^{2/3} \Big( \int F^4 \Big)^{1/3} \le \lVert F \rVert_1^{2/3} (3 \sigma^4)^{1/3} . $$
Vậy $\lVert F \rVert_1^{2/3} \ge 3^{-1/3} \sigma^{2/3}$, và $\lVert F \rVert_1 \ge \frac{\sigma}{\sqrt3}$.
:::

::: solution exr:hlp-marcinkiewicz-zygmund
Trước hết lấy một danh sách hữu hạn $f_1, \dots, f_N$. Với mỗi $t$ hàm $\sum_j r_j(t) \, Tf_j$ là $T \big( \sum_j r_j(t) f_j \big)$, vì $T$ tuyến tính. Ta lần lượt dùng @eq:hlp-khinchin tại điểm $y$ với $a_j = Tf_j(y)$, định lý Tonelli, cận của $T$ với mỗi $t$, lại định lý Tonelli, và @eq:hlp-khinchin tại điểm $x$:
$$ \begin{aligned} A_p^p \int \Big( \sum_j |Tf_j|^2 \Big)^{p/2} d\nu &\le \int_0^1 \Big\lVert T \Big( \sum_j r_j(t) f_j \Big) \Big\rVert_p^p \, dt \\ &\le M^p \int \! \int_0^1 \Big| \sum_j r_j(t) f_j \Big|^p dt \, d\mu \le M^p B_p^p \int \Big( \sum_j |f_j|^2 \Big)^{p/2} d\mu . \end{aligned} $$
Lấy căn bậc $p$, ta được @eq:hlp-marcinkiewicz-zygmund cho các danh sách hữu hạn. Với một dãy, cho $N \to \infty$ và dùng sự hội tụ đơn điệu.
:::

::: solution exr:hlp-dual-square
Cho $h$ là một hàm đơn giản bằng $0$ ở ngoài một tập có độ đo hữu hạn, và đặt $\tilde\Delta_j = \Delta_{j-1} + \Delta_j + \Delta_{j+1}$. Ký hiệu của $\tilde\Delta_j$ bằng $1$ ở nơi $\hat\psi(2^{-j}\xi) \ne 0$. Vì $f, h \in L^2$, định lý Plancherel cho
$$ \int f \, \overline h \, dx = \sum_j \int \Delta_j f \, \overline{\tilde\Delta_j h} \, dx , \qquad \Big| \int f \, \overline h \, dx \Big| \le \int Sf \, \Big( \sum_j |\tilde\Delta_j h|^2 \Big)^{1/2} dx . $$
Theo bất đẳng thức Minkowski trong $\ell^2$ căn cuối cùng không quá $3 Sh$. Theo bất đẳng thức Hölder và giả thiết vế phải không quá $3 \lVert Sf \rVert_{p'} \lVert Sh \rVert_p \le 3K \lVert Sf \rVert_{p'} \lVert h \rVert_p$. Bây giờ dùng @lem:hip-converse.
:::

::: solution exr:hlp-gradient
Ta có $|\nabla f| \le \sum_l |\partial_l f|$, và theo @eq:hlp-bernstein với $|\beta| = 1$ mỗi $\lVert \partial_l f \rVert_p$ không quá $C R \lVert f \rVert_p$.

Với chiều ngược lại đặt $\hat\theta(\xi) = \hat\psi(\frac\xi2) + \hat\psi(\xi) + \hat\psi(2\xi)$ và $\hat\theta_l(\xi) = \frac{\xi_l}{2\pi i |\xi|^2} \hat\theta(\xi)$. Các hàm này trơn, vì $\hat\theta = 0$ ở gần $0$, và chúng có giá compact. Vậy các $\theta_l$ là hàm Schwartz. Vì $\sum_l 2\pi i \xi_l \, \hat\theta_l(\xi) = \hat\theta(\xi)$ bằng $1$ trên giá của $\hat\psi$, với $j = 0$ ta được $\Delta_0 f = \sum_l \theta_l * \partial_l \Delta_0 f$. Với mọi $j$ một phép co giãn cho
$$ \Delta_j f = 2^{-j} \sum_{l=1}^n (\theta_l)_{2^{-j}} * \partial_l \Delta_j f , \qquad \lVert \Delta_j f \rVert_p \le 2^{-j} \sum_{l=1}^n \lVert \theta_l \rVert_1 \lVert \partial_l \Delta_j f \rVert_p . $$
:::

::: solution exr:hlp-sobolev-sup
Đặt $\gamma = s - \frac n2 > 0$. Chứng minh của phần 1 của @cor:hlp-embeddings cho $\lVert \Delta_{<0} f \rVert_\infty \le C \lVert f \rVert_2$ và $\lVert \Delta_j f \rVert_\infty \le C 2^{-j\gamma} \lVert f \rVert_{H^s}$ với $j \ge 0$, và các cận này không cần giới hạn trên nào cho $s$. Tổng của chúng không quá $C' \lVert f \rVert_{H^s}$, và theo @prop:hlp-decomposition $f$ là tổng của các mảnh hầu khắp nơi.
:::

::: solution exr:hlp-fs-small-p
*Các phần.* Cho $F \in L^1(\mathbb{R}^n)$, và cho $Q_1, Q_2, \dots$ là các hình lập phương dừng của $F$ ở độ cao $\alpha$, với hợp $\Omega$. Theo @eq:hmx-stopping các trung bình của $F$ trên các $Q_k$ nằm trong $(\alpha, 2^n \alpha]$. Vậy $|\Omega| \le \frac1\alpha \lVert F \rVert_1$, và theo @eq:hmx-stopping-outside $F \le \alpha$ hầu khắp nơi ở ngoài $\Omega$. Đặt $g_j = f_j 1_{\Omega^c}$ và $b_j = f_j 1_\Omega$. Vì $Mf_j \le Mg_j + Mb_j$, bất đẳng thức Minkowski trong $\ell^r$ cho thấy chỉ cần chứng minh @eq:hlp-fs-weak cho các danh sách $(g_j)$ và $(b_j)$.

*Ở ngoài.* Theo trường hợp $p = r$ của định lý
$$ \int \sum_j (Mg_j)^r \, dx \le C \int_{\Omega^c} F^r \, dx \le C \alpha^{r-1} \lVert F \rVert_1 , $$
và bất đẳng thức Markov cho lũy thừa bậc $r$ cho @eq:hlp-fs-weak với $(g_j)$.

*Ở trong.* Gọi $\bar f_j$ là hàm bằng trung bình của $|f_j|$ trên $Q_k$ tại các điểm của $Q_k$, và bằng $0$ ở ngoài $\Omega$. Gọi $3Q_k$ là hình lập phương có cùng tâm và có cạnh gấp ba lần. Ta khẳng định rằng
$$ Mb_j(x) \le (1 + \sqrt n)^n \, M\bar f_j(x) \qquad \text{với } x \notin \bigcup_k 3Q_k . $$
Cho hình cầu $B_\rho(x)$ gặp $Q_k$, và gọi $s$ là cạnh của $Q_k$. Vì $x \notin 3Q_k$, ta có $\rho > s$. Vậy đường kính $\sqrt n \, s$ của $Q_k$ nhỏ hơn $\sqrt n \, \rho$, và $Q_k$ nằm trong hình cầu $B'$ có tâm $x$ và bán kính $(1 + \sqrt n) \rho$. Các hàm $|f_j|$ và $\bar f_j$ có cùng tích phân trên $Q_k$. Do đó
$$ \int_{B_\rho(x)} |b_j| \, dy \le \sum_{Q_k \subseteq B'} \int_{Q_k} |f_j| \, dy \le \int_{B'} \bar f_j \, dy \le |B'| \, M\bar f_j(x) , $$
và ta chia cho $|B_\rho(x)|$.

Trên $Q_k$ bất đẳng thức tích phân Minkowski chặn $\bar F = \big( \sum_j \bar f_j^{\,r} \big)^{1/r}$ bởi trung bình của $F$ trên $Q_k$, và trung bình này không quá $2^n \alpha$. Vậy $\int \bar F^r \, dx \le (2^n \alpha)^r |\Omega| \le 2^{nr} \alpha^{r-1} \lVert F \rVert_1$. Cũng như với các $g_j$, trường hợp $p = r$ cho cận yếu của $(M\bar f_j)$, và theo khẳng định trên cận này đúng cho $(Mb_j)$ ở ngoài $\bigcup 3Q_k$. Hợp này có độ đo không quá $3^n |\Omega| \le \frac{3^n}{\alpha} \lVert F \rVert_1$. Điều này chứng minh @eq:hlp-fs-weak.

*Nội suy.* Cho $1 < p < r$, và cho $f_1, \dots, f_N$ sao cho $F \in L^p$. Đặt $e_j = \frac{f_j}{F}$ ở nơi $F > 0$ và $e_j = 0$ ở những chỗ khác. Với $\varphi \in L^1 + L^r$ đặt
$$ T\varphi = \Big( \sum_{j=1}^N M(\varphi e_j)^r \Big)^{1/r} . $$
Theo bất đẳng thức Minkowski $T$ là dưới tuyến tính. Vì $\big( \sum_j |\varphi e_j|^r \big)^{1/r} \le |\varphi|$, @eq:hlp-fs-weak cho thấy $T$ có kiểu yếu $(1, 1)$, và trường hợp $p = r$ cho thấy $T$ bị chặn trên $L^r$. Các hằng số chỉ phụ thuộc vào $n$ và $r$. Theo @thm:hip-marcinkiewicz $\lVert T\varphi \rVert_p \le C \lVert \varphi \rVert_p$, và $\varphi = F$ cho @eq:hlp-fefferman-stein.
:::

::: solution exr:hlp-fs-one
Cho $x \in [\frac{i-1}{N}, \frac iN)$. Khoảng có tâm $x$ và bán kính $\rho = \frac{|i - j| + 1}{N}$ chứa $[\frac{j-1}{N}, \frac jN)$, không kể các đầu mút. Vậy $Mf_j(x) \ge \frac{1/N}{2\rho} = \frac{1}{2(|i - j| + 1)}$. Đặt $H_k = 1 + \frac12 + \dots + \frac1k$. Khi đó
$$ \sum_{j=1}^N Mf_j(x) \ge \frac12 \Big( H_{N+1-i} + \sum_{m=2}^{i} \frac1m \Big) \ge \frac12 H_N > \frac12 \log N . $$
Trong bước thứ hai ta đã thay $i - 1$ số $\frac12, \dots, \frac1i$ bởi $i - 1$ số $\frac{1}{N+2-i}, \dots, \frac1N$, là các số không lớn hơn.

Vậy $\lVert \sum_j Mf_j \rVert_p \ge \frac12 \log N$, nhưng $\lVert \sum_j |f_j| \rVert_p = 1$ với mọi $p$. Không hằng số nào đủ lớn cho mọi $N$.
:::

::: solution exr:hlp-sharp-endpoint
Hàm $D_0 f$ thuộc $L^2$ và có biến đổi $\hat f(\xi) 1_{\{1 \le |\xi| < 2\}}$. Tại $\xi = 1$ biến đổi này có giới hạn $0$ từ bên trái và $\hat f(1) \ne 0$ từ bên phải. Vậy không có hàm liên tục nào bằng nó hầu khắp nơi. Nếu $D_0 f$ thuộc $L^1$, biến đổi của nó sẽ liên tục.

Với cận yếu, $D_0$ là tổng của $S_{[1, 2)}$ và $S_{(-2, -1]}$. Theo @eq:hlp-interval $|D_0 f|$ không quá tổng của bốn số hạng $\frac12 |H M_{-c} f|$ với $c = \pm1, \pm2$. Nếu $|D_0 f| > \alpha$, thì $|H M_{-c} f| > \frac\alpha2$ với một $c$ nào đó. Vậy theo @thm:hht-kolmogorov $|\{ |D_0 f| > \alpha \}| \le 4 \cdot \frac{18}{\alpha} \lVert f \rVert_1$ với $f \in L^1 \cap L^2$.
:::

::: solution exr:hlp-weierstrass
Chuỗi hội tụ đều, nên $W$ bị chặn và liên tục, và ta có thể áp dụng $\Delta_l$ cho từng số hạng. Tần số $2^j$ chỉ xuất hiện trong $\Delta_j$ và có thừa số $1$. Vậy $\Delta_l W = 2^{-l\gamma} \cos(2\pi 2^l x)$ với $l \ge 1$ và $\Delta_l W = 0$ với $l \le 0$. Do đó $2^{l\gamma} \lVert \Delta_l W \rVert_\infty \le 1$ với mọi $l$, và theo @thm:hlp-holder $W \in C^{0,\gamma}$.

Giả sử $W \in C^{0,\beta}$ với $\gamma < \beta < 1$. Theo cùng định lý đó $2^{-l\gamma} = \lVert \Delta_l W \rVert_\infty \le C 2^{-l\beta}$ với mọi $l \ge 1$, và điều này sai khi $l$ lớn. Với $\beta \ge 1$ một hàm bị chặn trong $C^{0,\beta}$ thuộc $C^{0,\beta'}$ với mỗi $\beta' < 1$, nên trường hợp này cũng bị loại.

@thm:fwrk-nowhere với $a = 2^{-\gamma}$ và $b = 2$ áp dụng được, vì $ab = 2^{1 - \gamma} > 1$. Nó được phát biểu cho $W_0(x) = \sum_{k \ge 0} a^k \cos(b^k \pi x)$, và $W(x) = W_0(2x) - \cos 2\pi x$. Vậy $W$ không có đạo hàm hữu hạn tại điểm nào. Kết quả của ta không nói gì về từng điểm riêng lẻ.
:::

::: solution exr:hlp-riesz-products
Cho $k_{j+1} \ge q k_j$. Lấy $m$ sao cho $Q = q^m$ thỏa mãn $\frac{1}{Q - 1} < 1 - \frac1q$. Chia các chỉ số thành $m$ lớp theo modulo $m$. Trong một lớp mỗi tần số gấp ít nhất $Q$ lần tần số đứng trước. Ta chứng minh $\sum_{j \in A} |a_j| \le 2 \lVert f \rVert_\infty$ với mỗi lớp $A$. Khi đó cả tổng không quá $2m \lVert f \rVert_\infty$.

Cho $J$ là một phần hữu hạn của $A$. Với $j \in J$ đặt $\varepsilon_j = \frac{a_j}{|a_j|}$, hoặc $\varepsilon_j = 1$ nếu $a_j = 0$. Đặt
$$ P = \prod_{j \in J} \big( 1 + \operatorname{Re}(\varepsilon_j e_{k_j}) \big) = \prod_{j \in J} \Big( 1 + \tfrac12 \varepsilon_j e_{k_j} + \tfrac12 \overline{\varepsilon_j} e_{-k_j} \Big) \ge 0 . $$
Tích này là một tổng các hàm mũ với các tần số $\sum_j \delta_j k_j$, ở đó $\delta_j \in \{-1, 0, 1\}$. Gọi $k_i$ là tần số lớn nhất có $\delta_i \ne 0$. Các số hạng còn lại có tổng không quá $k_i \big( \frac1Q + \frac{1}{Q^2} + \cdots \big) = \frac{k_i}{Q - 1} < k_i$. Vậy tần số của tích có dấu của $\delta_i$, và có môđun nằm giữa $k_i \big( 1 - \frac{1}{Q-1} \big)$ và $k_i \big( 1 + \frac{1}{Q-1} \big)$. Theo cách chọn $m$ các cận này nằm hẳn giữa $\frac{k_i}{q}$ và $q k_i$. Ta rút ra hai kết luận.

- Chỉ $\delta = 0$ cho tần số $0$. Vậy $\int_{\mathbb{T}} P \, dx = 1$.
- Trong mọi số $k_1, k_2, \dots$ chỉ có $k_i$ nằm trong miền đó. Nếu tích có tần số $k_i$, thì các số hạng còn lại có tổng $0$, và theo cùng lập luận chúng đều bằng $0$. Vậy hệ số của $P$ tại $k_j$ là $\frac12 \varepsilon_j$ với $j \in J$, và nó bằng $0$ tại mọi $k_j$ với $j \notin J$.

Công thức Parseval cho
$$ \frac12 \sum_{j \in J} |a_j| = \frac12 \sum_{j \in J} a_j \overline{\varepsilon_j} = \int_{\mathbb{T}} f P \, dx \le \lVert f \rVert_\infty \int_{\mathbb{T}} P \, dx = \lVert f \rVert_\infty , $$
vì $P$ thực. Cho $J$ lớn dần tới $A$.
:::

::: solution exr:hlp-best-constant
Ta có thể thêm các số hạng với $a_j = 0$, nên giả sử $N \ge 2$. Viết $E$ cho trung bình trên $2^N$ vectơ dấu $\varepsilon$. Vectơ $(r_1, \dots, r_N)$ nhận mỗi vectơ dấu trên một tập có độ đo $2^{-N}$, nên $E \varphi = \int_0^1 |\sum a_j r_j| \, dt$ và $E \varphi^2 = \sigma^2$.

*Một bất đẳng thức.* Tọa độ thứ $j$ của $\sum_i \varepsilon^i$ là $(N - 2) \varepsilon_j$. Theo bất đẳng thức tam giác
$$ \sum_{i=1}^N \varphi(\varepsilon^i) \ge \Big| \sum_{j=1}^N a_j (N - 2) \varepsilon_j \Big| = (N - 2) \, \varphi(\varepsilon) . $$
Đặt $L\varphi(\varepsilon) = \frac12 \sum_i \big( \varphi(\varepsilon) - \varphi(\varepsilon^i) \big)$. Ta đã chứng minh rằng $L\varphi \le \varphi$. Vì $\varphi \ge 0$, ta cũng có $E(\varphi \, L\varphi) \le E \varphi^2$.

*Khai triển.* Với $A \subseteq \{1, \dots, N\}$ đặt $w_A(\varepsilon) = \prod_{i \in A} \varepsilon_i$. Cả $2^N$ hàm này là trực chuẩn đối với $E$, nên $\varphi = \sum_A c_A w_A$ với $c_A = E(\varphi w_A)$. Việc đổi dấu thứ $i$ biến $w_A$ thành $-w_A$ nếu $i \in A$, và không thay đổi nó trong trường hợp ngược lại. Vậy $L w_A = |A| \, w_A$. Ta có $\varphi(-\varepsilon) = \varphi(\varepsilon)$, nên $c_A = 0$ nếu $|A|$ lẻ. Do đó $|A|$ nhỏ nhất khác $0$ là $2$, và
$$ E \varphi^2 \ge E(\varphi \, L\varphi) = \sum_A |A| \, c_A^2 \ge 2 \sum_{A \ne \varnothing} c_A^2 = 2 \big( E\varphi^2 - (E\varphi)^2 \big) . $$
Do đó $(E\varphi)^2 \ge \frac12 E\varphi^2$, tức là $\lVert F \rVert_1 \ge \frac{1}{\sqrt2} \sigma$. Với $a = (1, 1)$ hàm $|r_1 + r_2|$ có trung bình $1$ và $\sigma = \sqrt2$. Vậy không thể có hằng số nào lớn hơn.
:::

::: solution exr:hlp-arbitrary-intervals
*Phần 1.* Cho $\theta$ là một hàm Schwartz trên $\mathbb{R}$ với $\hat\theta = 1$ trên $[0, 1]$. Đặt $T_j f(x) = \int f(x - y) \, \theta(y) \, e^{2\pi i j y} \, dy$. Ký hiệu $\hat\theta(\xi - j)$ bằng $1$ trên $I_j$, nên $S_{I_j} f = S_{I_j} T_j f$. Cố định $x$, và viết $y = z + m$ với $z \in [0, 1)$ và $m \in \mathbb{Z}$. Vì $e^{2\pi i j m} = 1$,
$$ T_j f(x) = \int_0^1 h(z) \, e^{2\pi i j z} \, dz , \qquad h(z) = \sum_{m \in \mathbb{Z}} f(x - z - m) \, \theta(z + m) . $$
Vậy các số $T_j f(x)$, $j \in \mathbb{Z}$, là các hệ số Fourier của một hàm trên $\mathbb{T}$. Bất đẳng thức Bessel, bất đẳng thức Cauchy-Schwarz cho tổng theo $m$ và $\sum_m |\theta(z + m)| \le C$ cho
$$ \sum_{j \in \mathbb{Z}} |T_j f(x)|^2 \le \int_0^1 |h(z)|^2 \, dz \le C \int_{\mathbb{R}} |f(x - y)|^2 \, |\theta(y)| \, dy \le C' M(|f|^2)(x) , $$
ở đó bước cuối cùng là @thm:hmx-majorant. Với $p > 2$ định lý cực đại trong $L^{p/2}$ chặn chuẩn của $\big( \sum_j |T_j f|^2 \big)^{1/2}$ trong $L^p$ bởi $C_p \lVert f \rVert_p$. Bây giờ @lem:hlp-intervals cho các hàm $T_j f$ với $|j| \le J$, rồi $J \to \infty$, cho @eq:hlp-rubio. Với $p = 2$ dùng định lý Plancherel.

*Phần 2.* Cho $\hat f = 1_{[0, N)}$. Khi đó $|f(x)| = \big| \frac{\sin \pi N x}{\pi x} \big|$ và $\lVert f \rVert_p = N^{1 - 1/p} \lVert \kappa \rVert_p$ với $\kappa(x) = \frac{\sin \pi x}{\pi x}$, thuộc $L^p$ với $p > 1$. Với $0 \le j < N$ ta có $|S_{I_j} f| = |\kappa|$, và các $S_{I_j} f$ khác bằng $0$. Vậy vế trái của @eq:hlp-rubio là $N^{1/2} \lVert \kappa \rVert_p$. Bất đẳng thức với mọi $N$ cần $\frac12 \le 1 - \frac1p$, tức là $p \ge 2$.
:::

::: solution exr:hlp-compute
Với $n = 2^{16}$ điểm và miền $3 \le j \le 10$ của @ex:hlp-exponents chương trình tìm được

| Hàm | Số mũ | Sai số chuẩn |
|---|---|---|
| $\lvert \sin \pi x \rvert^{3/4}$ | $0.7499$ | $0.0003$ |
| $\lvert \sin \pi x \rvert^{3/2}$ | $1.5014$ | $0.0006$ |
| $\sum_{j=1}^{15} 2^{-j/4} \cos(2\pi 2^j x)$ | $0.2500$ | $0.0000$ |

Với hàm thứ hai số mũ nói được nhiều hơn. Hàm này thuộc $C^{0,\gamma}$ với mọi $\gamma < 1$, và các lớp Hölder với $\gamma < 1$ không thể phân biệt nó với một hàm trơn. Hệ số góc $-\frac32$ thì phân biệt được: theo @exr:hlp-gradient các mảnh của $f'$ có độ lớn $2^j \cdot 2^{-3j/2}$, nên $f'$ thuộc $C^{0,1/2}$.
:::

::: solution exr:hlp-lean
Trong đoạn mã `pw k l` là tổng của các lũy thừa $a^k$ trên danh sách.

```lean
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.Ring.Rat

def S : List ℚ → ℚ → ℚ
  | [], u => u ^ 4
  | a :: l, u => S l (u + a) + S l (u - a)

def pw (k : ℕ) : List ℚ → ℚ
  | [] => 0
  | a :: l => a ^ k + pw k l

theorem fourth (l : List ℚ) (u : ℚ) :
    S l u = 2 ^ l.length * (u ^ 4 + 6 * u ^ 2 * pw 2 l + 3 * pw 2 l ^ 2 - 2 * pw 4 l) := by
  induction l generalizing u with
  | nil => simp [S, pw]
  | cons a l ih =>
    simp only [S, pw, ih, List.length_cons]
    ring
```

Bước quy nạp thay $S(u)$ bởi $S(u + a) + S(u - a)$ cho danh sách ngắn hơn. Vậy ta cần công thức tại $u + a$ và tại $u - a$, chứ không chỉ tại $0$.

Đoạn mã đã được kiểm tra bằng Lean 4.36.0 và Mathlib.
:::
