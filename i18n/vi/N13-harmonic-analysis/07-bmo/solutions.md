---
title: "Lời giải"
source: content/N13-harmonic-analysis/07-bmo/solutions.md
source_hash: "cf36cd7c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hbm-opening
1. Trung bình là $\frac r2$, và khoảng cách trung bình là $\frac2r \int_0^{r/2} (\frac r2 - x) \, dx = \frac r4$. Nó không bị chặn theo $r$.
2. Với $0 < t < 1$ bất đẳng thức $\log x + 1 > t$ cũng có nghiệm, đó là $x > e^{t-1}$. Vậy độ đo là $e^{-1-t} + 1 - e^{t-1}$.
3. Nó là $\frac6e$. Thừa số $3$ nhân khoảng cách lên, còn hằng số $5$ không ảnh hưởng gì.
:::

::: answer chk:hbm-space
1. Ta có $8 = 2^3$, nên nhiều nhất là $3 \cdot 2^n$.
2. Vế phải của @eq:hbm-any-constant khi bỏ thừa số $2$ là kết quả của hằng số $c$. Điều này cũng đúng với $c$ tốt nhất.
3. Có. Một khoảng nhị phân nằm trong $[0, \infty)$ hoặc trong $(-\infty, 0)$. Vậy trên đó hàm là $\log |x|$ hoặc $0$.
:::

::: answer chk:hbm-john-nirenberg
1. Vế phải nhỏ hơn $1$ nếu $\frac{\alpha}{2e} > 1$, tức là với $\alpha > 2e = 5.44$.
2. Trong @eq:hbm-jn-measure với $R = R_j$. Chứng minh lặp lại bước thứ nhất trong các hình lập phương $R_j$, và vì thế hàm $F$ là một cận trên đúng trên mọi hình lập phương trong $\mathcal{D}(Q)$.
3. Với $x = e^{-1-s}$ hoặc theo $\int_0^1 \log^2 x \, dx = 2$ trung bình là $2 - 2 + 1 = 1$. Số này lớn hơn $(\frac2e)^2 = 0.541$, đúng như bất đẳng thức Hölder nói.
:::

::: answer chk:hbm-singular
1. Toán tử $T$ bị chặn trên $L^2$, và $f 1_{Q^*} \in L^2$, vì $f$ bị chặn và $Q^*$ có độ đo hữu hạn.
2. Điều kiện 3 cho @eq:hbm-far-part: sự hội tụ của @eq:hbm-local, và cận của phần xa trong phần 3. Điều kiện 1 cho hằng số hữu hạn trong @eq:hbm-constant và sự hội tụ của tích phân cuối trong phần 2.
3. Cho $Q = [-r, r]$, nên $Q^* = [-2r, 2r]$. Số hạng thứ nhất của $F_Q$ là $\frac1\pi \log \frac{2r + x}{2r - x}$. Số hạng thứ hai là $\frac1\pi \int_{2r}^\infty \big( \frac{1}{x - y} + \frac{1}{x + y} \big) \, dy = - \frac1\pi \log \frac{2r + x}{2r - x}$. Vậy $F_Q = 0$, và $H1$ là lớp của các hằng số.
:::

::: answer chk:hbm-sharp
1. Với $r \ne 0$ đặt $Q_r = \{ry : y \in Q\}$. Các hình lập phương chứa $rx$ là các hình $Q_r$ với $x \in Q$, và dao động trung bình của $f$ trên $Q_r$ bằng dao động trung bình trên $Q$. Vậy $f^\#$ chỉ có một giá trị trên $\{x \ne 0\}$. Vì $\lVert f^\# \rVert_\infty = \lVert f \rVert_{\mathrm{BMO}}$, giá trị này là $\lVert f \rVert_{\mathrm{BMO}}$. Hàm $f$ không thuộc $L^{p_0}(\mathbb{R})$ nào, và vế phải của @eq:hbm-fefferman-stein bằng vô hạn.
2. Trong $|f_{Q_j'}| \le \alpha$. Trung bình của $|f|$ trên chính $Q_j$ lớn hơn $\alpha$, và nó có thể gần bằng $2^n \alpha$. Khi đó một trung bình lớn hơn $2 \alpha$ trên $R$ không cho cận dưới nào của trung bình của $|f - f_{Q_j}|$.
3. Theo @eq:hbm-bounded các giả thiết đúng với $A_2 = A_\infty = 1$. Cận là $\lVert f \rVert_p \le C \lVert f \rVert_p$, và nó không nói gì mới.
:::

::: answer chk:hbm-carleson
1. Không có $a$ nào. Nếu $a \le -1$, độ đo của mỗi lều bằng vô hạn. Nếu $a > -1$, phép thế $(y, t) \mapsto (ry, rt)$ cho thấy rằng lều trên $B_r$ có độ đo $c \, r^{n + a + 1}$. Số này không phải là không quá $C r^n$ với $r$ lớn.
2. Ở cận của $t$ trên $E$, để $R_1 < \infty$, và ở $t_k \to 0$, để mỗi điểm của $E$ bị bỏ ở một bước nào đó.
3. Không. Cho $f(x) = |x|^{-n/4}$ với $|x| < 1$ và $f = 0$ ở nơi khác. Khi đó $f \in L^2$. Nếu độ đo này là một độ đo Carleson, thì $f$ thuộc BMO theo chiều đảo, và do đó thuộc $L^4$ của mỗi hình lập phương. Nhưng $\int_{|x| < 1} |x|^{-n} \, dx = \infty$.
:::

::: answer chk:hbm-paraproduct
1. Giả thiết $\int \psi \, dx = 0$, tức là $\hat\psi(0) = 0$.
2. Các tần số của $\Delta_j b \cdot \Delta_{j+i} f$ lấp đầy một hình cầu quanh $0$, như ở bên phải của @fig:hbm-paraproduct. Một điểm $\xi$ nằm trong vô hạn hình cầu như vậy, nên không có thừa số nào như $5$.
3. Cả hai đều có. Vì $\operatorname{sgn} \in \mathrm{BMO}$, @thm:hbm-paraproduct cho điều thứ nhất. Vì $\operatorname{sgn}$ bị chặn, $\Pi_f b$ được định nghĩa, và cận sau @prop:hbm-product cho điều thứ hai.
:::

::: answer chk:hbm-commutator
1. Nó là $b f - b f = 0$. Toán tử đồng nhất là một toán tử Calderón-Zygmund với nhân $0$, và @eq:hbm-commutator-sharp nói rằng $0 \le \dots$, điều này đúng.
2. Để dùng @thm:hbm-fefferman-stein ta cần $[b, T] f$ thuộc một $L^{p_0}$ nào đó với $p_0 \le p$. Với $b$ bị chặn ta biết điều này từ các cận của $T$.
3. Với $b \in \mathrm{VMO}$ dao động trung bình trên $(0, r)$ dần tới $0$ khi $r \to 0$. Với $\log |x|$ nó là $\frac2e$ với mọi $r$ theo @eq:hbm-log-scaling.
:::

::: answer chk:hbm-computing
1. Với $s = 2$ các khối có các dao động trung bình $0$ và $\frac12$. Với $s = 4$ trung bình là $\frac14$, và dao động trung bình là $\frac14 (3 \cdot \frac14 + \frac34) = \frac38$. Kết quả là $\frac12$.
2. Ta có $A_m \to \infty$. Hai ô đầu có các trung bình $2 \cdot 2^{m/2}$ và $2 (\sqrt2 - 1) 2^{m/2}$. Nửa hiệu của chúng là $(2 - \sqrt2) \, 2^{m/2}$. Vậy $A_m$ ít nhất bằng số này, và $f$ không thuộc $\mathrm{BMO}_d$.
3. Trong $\Pi_f b$, vì $\Delta_{<j-2} b$ chứa nó, và trong $R(b, f)$, ở tích của hai trung bình. Nó không có trong $\Pi_b f$.
:::

## Bài tập

::: solution exr:hbm-half-space
Ta có $f_Q = \theta$. Trên tỉ phần $\theta$ của $Q$ khoảng cách tới trung bình là $1 - \theta$, và trên tỉ phần $1 - \theta$ nó là $\theta$. Tổng là $2 \theta (1 - \theta) \le \frac12$, với đẳng thức khi $\theta = \frac12$. Các hình lập phương có tâm $0$ có $\theta = \frac12$. Vậy $\lVert f \rVert_{\mathrm{BMO}} = \frac12$.
:::

::: solution exr:hbm-dilation
Đặt $Q_r = \{ry : y \in Q\}$. Phép thế $y = rx$ cho $g_Q = f_{Q_r}$, và trung bình của $|g - g_Q|$ trên $Q$ là trung bình của $|f - f_{Q_r}|$ trên $Q_r$. Nếu $Q$ chạy qua mọi hình lập phương, thì $Q_r$ cũng vậy. Trong $L^p$ ta có $\lVert g \rVert_p = r^{-n/p} \lVert f \rVert_p$. Vậy BMO có dáng điệu như $L^\infty$ khi đổi tỉ lệ.
:::

::: solution exr:hbm-linear
Trên một khoảng có độ dài $r$ trung bình là giá trị tại tâm, và dao động trung bình là $\frac2r \int_0^{r/2} s \, ds = \frac r4$. Số này không có cận nào, nên $f \notin \mathrm{BMO}(\mathbb{R})$.
:::

::: solution exr:hbm-bounded
Đặt $c = \frac{a + b}{2}$. Trung bình $m = f_Q$ là hằng số mà với nó trung bình của $(f - m)^2$ trên $Q$ nhỏ nhất. Theo bất đẳng thức Cauchy-Schwarz
$$ \Big( \frac{1}{|Q|} \int_Q |f - f_Q| \, dx \Big)^2 \le \frac{1}{|Q|} \int_Q (f - f_Q)^2 \, dx \le \frac{1}{|Q|} \int_Q (f - c)^2 \, dx \le \Big( \frac{b - a}{2} \Big)^2 . $$
Với $b = -a = \lVert f \rVert_\infty$ ta được khẳng định thứ hai. Với $\operatorname{sgn}$ và $Q = [-1, 1]$ trung bình là $0$ và dao động trung bình là $1 = \lVert \operatorname{sgn} \rVert_\infty$.
:::

::: solution exr:hbm-absolute
Vì $\big| |f| - |f_Q| \big| \le |f - f_Q|$, @eq:hbm-any-constant với $|f|$ và $c = |f_Q|$ cho cận. Cho $f(x) = \operatorname{sgn}(x) \log |x|$. Khi đó $|f| = \big| \log |x| \big|$ thuộc BMO theo phần đầu. Trên $[-r, r]$ với $r < 1$ trung bình của $f$ là $0$, vì $f$ lẻ. Trung bình của $|f|$ là $\frac1r \int_0^r \log \frac1x \, dx = 1 + \log \frac1r$, và số này không có cận nào.
:::

::: solution exr:hbm-max
Ta có $\max(f, g) = \frac12 (f + g + |f - g|)$. Theo @exr:hbm-absolute $\lVert \, |f - g| \, \rVert_{\mathrm{BMO}} \le 2 \lVert f - g \rVert_{\mathrm{BMO}} \le 2 \lVert f \rVert_{\mathrm{BMO}} + 2 \lVert g \rVert_{\mathrm{BMO}}$. Bất đẳng thức tam giác cho thừa số $\frac12 (1 + 2) = \frac32$.
:::

::: solution exr:hbm-drift
Gọi $k \ge 0$ là phần nguyên của $\log_2 \frac{\ell(R)}{\ell(Q)}$. Trong mỗi tọa độ, một khoảng nằm trong một khoảng dài hơn có thể nở ra bên trong nó tới mọi độ dài không quá độ dài của khoảng dài hơn. Vậy có các hình lập phương $Q = Q_0 \subset Q_1 \subset \dots \subset Q_k \subseteq R$ với $\ell(Q_i) = 2^i \ell(Q)$. Với mỗi bước $|f_{Q_{i-1}} - f_{Q_i}| \le 2^n \lVert f \rVert_{\mathrm{BMO}}$ theo phần 3 của @prop:hbm-equivalent. Vì $\ell(R) < 2 \ell(Q_k)$, bước cuối từ $Q_k$ đến $R$ có cùng cận đó. Tổng là $2^n (k + 1) \lVert f \rVert_{\mathrm{BMO}}$.

Cho $f = \log |x|$, $R = [-1, 1]^n$ và $Q = rR$ với $r < 1$. Khi đó $f_R - f_Q = \log \frac1r = \log 2 \cdot \log_2 \frac{\ell(R)}{\ell(Q)}$.
:::

::: solution exr:hbm-complete
Cho $Q_0$ là hình lập phương có tâm $0$ và cạnh $1$, và đặt $Q_N = 2^N Q_0$. Cho các lớp của $f_1, f_2, \dots$ là một dãy Cauchy. Trừ đi các hằng số, sao cho $(f_k)_{Q_0} = 0$ với mọi $k$. Theo @eq:hbm-drift trung bình của $f_k - f_l$ trên $Q_N$ không quá $2^n N \lVert f_k - f_l \rVert_{\mathrm{BMO}}$, nên
$$ \frac{1}{|Q_N|} \int_{Q_N} |f_k - f_l| \, dx \le (1 + 2^n N) \, \lVert f_k - f_l \rVert_{\mathrm{BMO}} . $$
Do đó $(f_k)$ hội tụ trong $L^1(Q_N)$ với mỗi $N$, theo @thm:lsp-riesz-fischer. Các giới hạn với các $N$ khác nhau bằng nhau hầu khắp nơi trên hình lập phương nhỏ hơn. Vậy có một hàm $f \in L^1_{\mathrm{loc}}$ với $f_k \to f$ trong $L^1(Q)$ với mỗi hình lập phương $Q$.

Cho $\varepsilon > 0$, và cho $\lVert f_k - f_l \rVert_{\mathrm{BMO}} \le \varepsilon$ với $k, l \ge K$. Với một hình lập phương cố định, khi $l \to \infty$ dao động trung bình của $f_k - f_l$ dần tới dao động trung bình của $f_k - f$. Vậy $\lVert f_k - f \rVert_{\mathrm{BMO}} \le \varepsilon$ với $k \ge K$. Vì vậy $f = f_K - (f_K - f) \in \mathrm{BMO}$ và $f_k \to f$.
:::

::: solution exr:hbm-growth
Cho $Q_0$ như trong lời giải trước. Theo @eq:hbm-drift trung bình của $|f|$ trên $2^{j+1} Q_0$ không quá $|f_{Q_0}| + (1 + 2^n (j + 1)) \lVert f \rVert_{\mathrm{BMO}} \le C (j + 1)$ với $j \ge 0$. Trên $2^{j+1} Q_0 \setminus 2^j Q_0$ ta có $|x| \ge 2^{j-1}$. Vậy ở đó $(1 + |x|)^n \ge 2^{(j-1)n}$, và $\log(2 + |x|) \ge c \, (j + 1)$ với một $c > 0$ nào đó. Tích phân trên tập này không quá
$$ C (j + 1) \, 2^{(j+1)n} \cdot 2^{-(j-1)n} (c (j + 1))^{-s} = C' (j + 1)^{1-s} , $$
và tổng theo $j$ hội tụ với $s > 2$. Trên $Q_0$ tích phân hữu hạn, vì $f$ khả tích địa phương.

Cho $s = 2$ và $f = \log |x|$. Với $|x| \ge 2$ ta có $1 + |x| \le 2|x|$ và $\log(2 + |x|) \le \log |x|^2 = 2 \log |x|$. Vậy tích phân trên $|x| \ge 2$ ít nhất là $c \int_2^\infty \frac{dr}{r \log r} = \infty$.

Với $f = |x|^a$ mà $a > 0$ và với $s = 3$ tích phân bằng vô hạn. Vậy $f \notin \mathrm{BMO}$.
:::

::: solution exr:hbm-polynomial
Viết $P(x) = c \prod_{i=1}^d (x - z_i)$ với các nghiệm phức. Khi đó $\log |P| = \log |c| + \sum_i \log |x - z_i|$, nên chỉ cần chặn nửa chuẩn của $\log |x - z|$ với $z = \alpha + i \beta$. Một phép tịnh tiến đưa về $\alpha = 0$. Với $\beta = 0$ hàm là $\log |x|$. Với $\beta \ne 0$ phép co giãn $x \mapsto \beta x$ cho $\log |\beta| + \log |x - i|$. Vậy ta có thể lấy $z = i$ và
$$ \log |x - i| = \tfrac12 \log (1 + x^2) = \max(\log |x|, 0) + g(x) , \qquad 0 \le g(x) \le \tfrac12 \log 2 . $$
Với $|x| \le 1$ ta có $g = \frac12 \log (1 + x^2)$, và với $|x| > 1$ ta có $g = \frac12 \log (1 + x^{-2})$. Theo @eq:hbm-lipschitz với $\varphi(s) = \max(\operatorname{Re} s, 0)$ số hạng thứ nhất có nửa chuẩn không quá $2 \lVert \log |x| \, \rVert_{\mathrm{BMO}}$. Theo @exr:hbm-bounded nửa chuẩn của $g$ không quá $\frac14 \log 2$. Cộng $d$ cận.
:::

::: solution exr:hbm-distance
*Phần 1.* Giả sử $\lVert f - g \rVert_{\mathrm{BMO}} < \frac{1}{2^n e \, c}$ với một hàm bị chặn $g$ nào đó. Theo phần 2 của @cor:hbm-lp-norms $e^{c|f - g|}$ khả tích trên mỗi hình lập phương. Nếu nửa chuẩn bằng $0$, thì $f - g$ là hằng số và điều này cũng đúng. Vì $e^{c|f|} \le e^{c \lVert g \rVert_\infty} e^{c|f - g|}$, hàm $e^{c|f|}$ khả tích trên mỗi hình lập phương. Đây là một mâu thuẫn.

*Phần 2.* Gần $0$ ta có $e^{c|f|} = |x|^{-c}$, và ở xa $0$ hàm này bị chặn trên các tập bị chặn. Vậy nó khả tích trên mỗi hình lập phương khi và chỉ khi $c < n$ (@prop:cvar-power-integrable). Phần 1 với $c = n$ nói rằng mỗi hàm bị chặn cách $\log |x|$ trong BMO ít nhất $\frac{1}{2^n e n}$. Vậy $\log |x|$ không thuộc bao đóng của $L^\infty$.

Garnett và Jones chứng minh một chiều đảo cho mỗi $f \in \mathrm{BMO}$. Gọi $c_0$ là cận trên đúng của các $c$ mà với chúng các trung bình của $e^{c|f - f_Q|}$ trên mọi hình lập phương có một cận chung. Khi đó khoảng cách từ $f$ tới $L^\infty$ không quá một hằng số nhân với $\frac{1}{c_0}$ [@garnettjones1978].
:::

::: solution exr:hbm-dyadic
*Phần 1.* Một khoảng nhị phân nằm trong $[0, \infty)$ hoặc trong $(-\infty, 0)$. Trong trường hợp thứ nhất $f = \log |x|$ trên đó, trong trường hợp thứ hai $f = 0$. Vậy dao động trung bình của nó không quá $\lVert \log |x| \, \rVert_{\mathrm{BMO}}$. Theo @eq:hbm-cut $f \notin \mathrm{BMO}$.

*Phần 2.* Cho $Q$ là một hình lập phương. Theo @lem:hmx-shifted-grids có $\tau$ và $Q' \in \mathcal{D}^\tau$ với $Q \subseteq Q'$ và $\ell(Q') \le 6 \ell(Q)$. Vậy
$$ \frac{1}{|Q|} \int_Q |f - f_{Q'}| \, dx \le \frac{|Q'|}{|Q|} \cdot \frac{1}{|Q'|} \int_{Q'} |f - f_{Q'}| \, dx \le 6^n \lVert f \rVert_\tau . $$
Bây giờ dùng @eq:hbm-any-constant. Vậy $f$ thuộc BMO nếu các nửa chuẩn với $2^n$ lưới đều hữu hạn.
:::

::: solution exr:hbm-commutator-converse
Cho $h \in L^1(\mathbb{R})$ bằng $0$ ở ngoài một tập bị chặn. Áp dụng phần 2 của @cor:hht-pointwise cho $h$ và cho $yh$, ta được, như trong @eq:hbm-commutator-x, $x \, Hh(x) - H(yh)(x) = \frac1\pi \int h \, dy$ với hầu hết mọi $x$. Ta dùng điều này với $h = 1_I$ và với $h = b 1_I$. Với hầu hết mọi $x \in I$
$$ x \, S(1_I) - S(y 1_I) = b(x) \big( x \, H1_I - H(y 1_I) \big) - \big( x \, H(b 1_I) - H(y b 1_I) \big) = \frac1\pi \Big( b(x) \, \ell - \int_I b \, dy \Big) . $$
Đây là @eq:hbm-converse.

Trên $I$ ta lấy tích phân các giá trị tuyệt đối. Theo bất đẳng thức Cauchy-Schwarz và cận của $S$
$$ \frac\ell\pi \int_I |b - b_I| \, dx \le \lVert x 1_I \rVert_2 \, \lVert S(1_I) \rVert_2 + \ell^{1/2} \lVert S(y 1_I) \rVert_2 \le 2 B_0 \ell^{1/2} \Big( \frac{\ell^3}{12} \Big)^{1/2} = \frac{B_0 \ell^2}{\sqrt3} . $$
Vậy dao động trung bình trên $I$ không quá $\frac{\pi}{\sqrt3} B_0$. Với một khoảng có tâm khác ta tịnh tiến $b$. Toán tử $H$ giao hoán với các phép tịnh tiến, nên hàm đã tịnh tiến thỏa mãn giả thiết với cùng $B_0$.
:::

::: solution exr:hbm-maximal
Vì $Mf = M|f|$ và $\lVert \, |f| \, \rVert_{\mathrm{BMO}} \le 2 \lVert f \rVert_{\mathrm{BMO}}$, ta có thể giả sử $f \ge 0$. Nếu $B \subseteq B'$ là các hình cầu hay hình lập phương, thì $|f_B - f_{B'}| \le C \frac{|B'|}{|B|} \lVert f \rVert_{\mathrm{BMO}}$ theo phần 2 của @prop:hbm-equivalent.

*Các giá trị hữu hạn.* Cho $r \ge 1$ và $x \in \mathbb{R}^n$. Vì $B_r(x) \subseteq B_{r + |x - x_0|}(x_0)$, trung bình của $f$ trên $B_r(x)$ không quá $(1 + |x - x_0|)^n Mf(x_0)$. Bây giờ cho $R > 0$ và $|x| < R$. Với $r < 1$ trung bình không quá $M(f 1_{B_{R+1}(0)})(x)$, và số này hữu hạn với hầu hết mọi $x$ như vậy theo cận yếu @thm:ldiff-maximal-inequality. Vậy $Mf < \infty$ hầu khắp nơi.

Bây giờ cho $Q$ là một hình lập phương, $\ell = \ell(Q)$ và $c = \inf_Q Mf < \infty$. Gọi $M_1 f$ là cận trên đúng theo các bán kính $r \le \ell$, và $M_2 f$ là cận trên đúng theo $r > \ell$. Vậy $Mf = \max(M_1 f, M_2 f)$.

*Các hình cầu lớn.* Cho $x, x' \in Q$ và $r > \ell$. Khi đó $B_r(x) \subseteq B_{r + \sqrt n \ell}(x')$, và thương của các độ đo không quá $(1 + \sqrt n)^n$. Vậy trung bình trên $B_r(x)$ không quá $Mf(x') + C \lVert f \rVert_{\mathrm{BMO}}$. Do đó $M_2 f(x) \le c + C \lVert f \rVert_{\mathrm{BMO}}$.

*Các hình cầu nhỏ.* Đặt $g = (f - f_{3Q}) 1_{3Q}$. Với $r \le \ell$ và $x \in Q$ ta có $B_r(x) \subseteq 3Q$, nên $M_1 f(x) \le f_{3Q} + Mg(x)$. Hình lập phương $3Q$ nằm trong $B_{2 \sqrt n \ell}(x')$ với mỗi $x' \in Q$. Vậy $f_{3Q} \le Mf(x') + C \lVert f \rVert_{\mathrm{BMO}}$, và $f_{3Q} \le c + C \lVert f \rVert_{\mathrm{BMO}}$.

Gộp lại, $c \le Mf \le c + C \lVert f \rVert_{\mathrm{BMO}} + Mg$ trên $Q$. Theo @prop:ldiff-maximal-lp và @cor:hbm-lp-norms với $p = 2$
$$ \frac{1}{|Q|} \int_Q |Mf - c| \, dx \le C \lVert f \rVert_{\mathrm{BMO}} + C' |Q|^{-1/2} \lVert g \rVert_2 \le C'' \lVert f \rVert_{\mathrm{BMO}} . $$
Vậy $Mf$ khả tích địa phương, và @eq:hbm-any-constant cho khẳng định.
:::

::: solution exr:hbm-compact-converse
Gọi $S$ là thác triển của $[b, H]$ lên $L^2(\mathbb{R})$, gọi $z_k$ là tâm của $I_k$ và đặt
$$ f_k = |I_k|^{-1/2} 1_{I_k} , \qquad g_k(y) = \frac{y - z_k}{|I_k|} \, f_k(y) . $$
Khi đó $\lVert f_k \rVert_2 = 1$ và $\lVert g_k \rVert_2 = \frac{1}{\sqrt{12}}$. Sau một phép tịnh tiến @eq:hbm-converse đúng với $I_k$, với $x - z_k$ và $y - z_k$ thay cho $x$ và $y$. Ta chia nó cho $|I_k|$. Vậy trên $I_k$
$$ |b - b_{I_k}| \le \pi |I_k|^{1/2} \big( \tfrac12 |S f_k| + |S g_k| \big) . $$
Bất đẳng thức Cauchy-Schwarz cho dao động trung bình cận
$$ \frac{1}{|I_k|} \int_{I_k} |b - b_{I_k}| \, dx \le \pi \big( \tfrac12 \lVert S f_k \rVert_2 + \lVert S g_k \rVert_2 \big) . $$

Ta chứng minh rằng $f_k$ và $g_k$ hội tụ yếu tới $0$. Cho $\varphi \in L^2(\mathbb{R})$. Nếu $|I_k| \to 0$, hoặc nếu các khoảng có độ dài bị chặn chạy ra vô cực, thì $|\langle f_k, \varphi \rangle| \le \lVert \varphi 1_{I_k} \rVert_2 \to 0$. Trong trường hợp thứ nhất đây là tính liên tục tuyệt đối của tích phân của $|\varphi|^2$. Trong trường hợp thứ hai điều này đúng vì phần của tích phân đó ở ngoài $(-R, R)$ dần tới $0$ khi $R \to \infty$. Nếu $|I_k| \to \infty$, thì $|\langle f_k, \varphi \rangle| \le |I_k|^{-1/2} \lVert \varphi \rVert_1 \to 0$ với $\varphi \in L^1 \cap L^2$. Các hàm như vậy trù mật trong $L^2$ và $\lVert f_k \rVert_2 = 1$, nên giới hạn là $0$ với mọi $\varphi$. Vì $|g_k| \le f_k$, cùng chứng minh đó dùng được cho $g_k$.

Một toán tử compact ánh xạ các dãy hội tụ yếu thành các dãy hội tụ (@prop:fred-weak-to-norm). Vậy $\lVert S f_k \rVert_2 \to 0$ và $\lVert S g_k \rVert_2 \to 0$, và cận cuối cùng của dao động trung bình cho khẳng định.
:::

::: solution exr:hbm-small-cubes
*Từ phép xấp xỉ đến các hình lập phương nhỏ.* Cho $g$ liên tục đều. Trên một hình lập phương có $\ell(Q) \le a$ dao động trung bình của nó không quá $\sup \{ |g(x) - g(y)| : |x - y| \le \sqrt n \, a \}$, và số này dần tới $0$ khi $a \to 0$. Vậy $\eta(a) \le \lVert f - g \rVert_{\mathrm{BMO}} + o(1)$. Chọn $g$ gần $f$.

*Từ các hình lập phương nhỏ đến phép xấp xỉ.* Cho $\varphi \ge 0$ thuộc $C_c^\infty$, bằng $0$ ở ngoài $[-\frac12, \frac12]^n$, với tích phân $1$. Đặt $\varphi_\varepsilon(x) = \varepsilon^{-n} \varphi(\frac x\varepsilon)$ và $f_\varepsilon = f * \varphi_\varepsilon$. Hàm này thuộc BMO, vì nó là một trung bình của các tịnh tiến của $f$, và nửa chuẩn của nó không quá $\lVert f \rVert_{\mathrm{BMO}}$. Cho $P$ là hình lập phương có tâm $x$ và cạnh $\varepsilon$. Vì $\int \nabla \varphi_\varepsilon = 0$,
$$ |\nabla f_\varepsilon(x)| = \Big| \int_P \nabla \varphi_\varepsilon(x - y) \, (f(y) - f_P) \, dy \Big| \le \frac C\varepsilon \lVert f \rVert_{\mathrm{BMO}} . $$
Vậy $f_\varepsilon$ liên tục đều. Ta chứng minh rằng $\lVert f - f_\varepsilon \rVert_{\mathrm{BMO}} \le C \eta(3 \varepsilon)$.

Cho $\ell(Q) \le \varepsilon$. Dao động trung bình của $f_\varepsilon$ trên $Q$ không quá cận trên đúng của các dao động trung bình của $f$ trên các tịnh tiến của $Q$. Vậy dao động trung bình của $f - f_\varepsilon$ trên $Q$ không quá $2 \eta(\varepsilon)$.

Cho $\ell(Q) > \varepsilon$. Phủ $Q$ bằng các hình lập phương $P_i$ cạnh $\varepsilon$, rời nhau sai khác các tập có độ đo không và có tổng độ đo không quá $2^n |Q|$. Với $x \in P_i$ các giá trị của $f$ trong $f_\varepsilon(x)$ lấy từ $3 P_i$, nên
$$ |f_\varepsilon(x) - f_{3P_i}| \le \int \varphi_\varepsilon(x - y) \, |f(y) - f_{3P_i}| \, dy \le \frac{C}{|3P_i|} \int_{3 P_i} |f - f_{3P_i}| \, dy \le C \eta(3 \varepsilon) . $$
Trung bình của $|f - f_{3P_i}|$ trên $P_i$ không quá $3^n \eta(3 \varepsilon)$. Vậy tích phân của $|f - f_\varepsilon|$ trên $P_i$ không quá $C \eta(3 \varepsilon) |P_i|$. Tổng theo $i$ cho thấy rằng trung bình của $|f - f_\varepsilon|$ trên $Q$ không quá $2^n C \eta(3 \varepsilon)$. Bây giờ dùng @eq:hbm-any-constant với $c = 0$.
:::

::: solution exr:hbm-compute-levels
Với một cách chọn các giá trị ngẫu nhiên (xem `TestHilbertLevels`) chương trình tìm được nửa chuẩn nhị phân $0.8377$ và

| $\alpha$ | $1$ | $2$ | $3$ | $4$ |
|---|---|---|---|---|
| tỉ phần có $\lvert Hf \rvert > \alpha$ | $0.2605$ | $0.0549$ | $0.0113$ | $0.0023$ |

Cận @eq:hbm-john-nirenberg với $A = 0.8377$ chỉ nhỏ hơn $1$ khi $\alpha > 2eA = 4.554$, nên nó không nói gì về các $\alpha$ này. Mỗi bước có độ dài $1$ chia tỉ phần cho gần $5$. Lý do nằm trong @eq:hbm-sgn. Tại một bước nhảy của $f$ có độ lớn $2$ ở điểm $a$, hàm $Hf$ có dáng điệu như $\frac2\pi \log |x - a|$ cộng một hàm bị chặn, sai khác dấu. Vậy $|Hf| > \alpha$ với $|x - a| < c e^{-\pi \alpha / 2}$. Đây là một thừa số $e^{-\pi/2} = 0.208$ cho mỗi bước.
:::

::: solution exr:hbm-lean
Chứng minh là chứng minh của phần 1 trong @prop:hbm-equivalent.

```lean
import Mathlib.MeasureTheory.Integral.Average

open MeasureTheory

theorem osc_le {α : Type*} [MeasurableSpace α] {μ : Measure α} [IsFiniteMeasure μ]
    {f : α → ℝ} (hf : Integrable f μ) (c : ℝ) :
    ∫ x, |f x - ⨍ y, f y ∂μ| ∂μ ≤ 2 * ∫ x, |f x - c| ∂μ := by
  set m := ⨍ y, f y ∂μ with hm
  have e : μ.real Set.univ * (c - m) = ∫ x, (c - f x) ∂μ := by
    have h := measure_smul_average μ f
    rw [integral_sub (integrable_const c) hf, integral_const, ← h]
    simp only [smul_eq_mul, mul_sub, hm]
  have h1 : μ.real Set.univ * |c - m| ≤ ∫ x, |f x - c| ∂μ := by
    calc μ.real Set.univ * |c - m| = |∫ x, (c - f x) ∂μ| := by
          rw [← e, abs_mul, abs_of_nonneg measureReal_nonneg]
      _ ≤ ∫ x, |c - f x| ∂μ := abs_integral_le_integral_abs
      _ = ∫ x, |f x - c| ∂μ := by simp_rw [abs_sub_comm c]
  have hc : Integrable (fun x => |f x - c|) μ := (hf.sub (integrable_const c)).abs
  calc ∫ x, |f x - m| ∂μ ≤ ∫ x, (|f x - c| + |c - m|) ∂μ :=
        integral_mono (hf.sub (integrable_const m)).abs (hc.add (integrable_const _))
          fun x => abs_sub_le (f x) c m
    _ = ∫ x, |f x - c| ∂μ + μ.real Set.univ * |c - m| := by
        rw [integral_add hc (integrable_const _), integral_const, smul_eq_mul]
    _ ≤ 2 * ∫ x, |f x - c| ∂μ := by linarith
```

Điều kiện $\mu \ne 0$ là không cần thiết. Với $\mu = 0$ cả hai vế đều là $0$.

Đoạn mã đã được kiểm tra bằng Lean 4.36.0 và Mathlib.
:::
