---
title: "Lời giải"
source: content/P8-high-dimensional-probability/10-chaining/solutions.md
source_hash: "0dc638cf"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:chn-opening
1. Phân số $\frac58 = 5 \cdot 2^{-3}$ có tử số lẻ, nên $t_2 = \frac48 = \frac12$. Điểm này thuộc $D_1$, nên $t_1 = \frac12$. Điểm cha của điểm này là $t_0 = 0$.
2. Ta cần $2 m \log 2 > 4.90^2$, tức là $m \ge 18$. Lưới $D_{18}$ có $262145$ điểm.
3. Không. Cận cho bước $k$ trở thành $\frac1k \sqrt{2 \log(2^{k-1} + 1)}$, có cỡ $1/\sqrt k$. Tổng theo $k$ là vô hạn.
:::

::: answer chk:chn-increments
1. Biến $X_s - X_t = (s - t) g$ có phương sai $(s - t)^2$. Vậy khoảng cách là $\lvert s - t \rvert$.
2. Ta có $X_{f+1} - X_f = 0$, vì $P_N$ và $P$ cho cùng giá trị với các hằng số. Khoảng cách $\lVert f - h \rVert_\infty$ cho một cận đúng, nhưng khoảng cách này có thể lớn hơn nhiều so với mức cần thiết. Số $\inf_c \lVert f - h - c \rVert_\infty$ cũng dùng được.
3. Cận trên đúng $\sup_{t \in D} Y_t$ bằng $1$ nếu $U \in D$ và bằng $0$ trong trường hợp còn lại. Vì $D$ đếm được, $\mathbb{P}(U \in D) = 0$ và kỳ vọng bằng $0$.
:::

::: answer chk:chn-dudley
1. Với $\varepsilon \le 1$, một hình cầu mở bán kính $\varepsilon$ chỉ chứa tâm của nó, nên $N = M$. Với $\varepsilon > 1$, một hình cầu là đủ. Tích phân bằng $\sqrt{\log M}$.
2. Bước từ $X_t - X_{t_0}$ sang $X_t$ dùng $\mathbb{E} X_{t_0} = 0$. Ngoài ra, @eq:chn-links cần các gia số có kỳ vọng $0$.
3. Mọi khoảng cách giữa hai điểm khác nhau bằng $1$. Vậy $N(\varepsilon) = \infty$ với $\varepsilon \le 1$, và tích phân bằng $\infty$. Cận trên đúng cũng bằng $\infty$ hầu chắc chắn, vì các $g_t$ độc lập và không bị chặn.
:::

::: answer chk:chn-tails
1. Ta có $2 e^{-u^2} \le 0.001$ với $u \ge \sqrt{\log 2000} = 2.757$.
2. Khi đó mỗi mức có một biến cố ngoại trừ với xác suất $2 e^{-u^2}$, và tổng trên mọi mức là vô hạn.
3. Ở đây $I = \Delta \sqrt{\log 2}$, nên cận là $19 K \Delta ( u + 0.833 )$. Phát biểu (1) với $t = K \Delta u$ cho $K \Delta u$ với cùng xác suất ngoại trừ. Định lý mất một nhân tử hằng số và một số hạng hằng số.
:::

::: answer chk:chn-continuity
1. Một bản sửa đổi liên tục bằng $Y$ tại mọi điểm hữu tỉ hầu chắc chắn, và tại các điểm này $Y_t = 0$ hầu chắc chắn. Vậy đó là quá trình $X_t = 0$, sai khác một biến cố có xác suất $0$.
2. Có. Một hình cầu bán kính $\varepsilon$ là một khoảng có độ dài $2 \varepsilon^{10}$. Vậy $\log N$ có cỡ $10 \log(1/\varepsilon)$, và căn bậc hai của số này có tích phân hữu hạn. Một quỹ đạo liên tục đối với $d$ thì liên tục đối với $\lvert s - t \rvert$.
3. Số $\omega(\delta)$ không tăng khi $\delta$ giảm. Vậy với mỗi quỹ đạo, giới hạn tồn tại và không vượt quá $\omega(\delta)$ với mọi $\delta$. Kỳ vọng của giới hạn không vượt quá $\mathbb{E} \omega(\delta) \to 0$, và một biến không âm có kỳ vọng $0$ thì bằng $0$ hầu chắc chắn.
:::

::: answer chk:chn-smooth
1. Với $0 \le t < 1$, ta có $F(t) = \frac12$ và $F_N(t) = N_0/N$, trong đó $N_0$ là số các điểm tại $0$. Vậy giá trị là $\lvert \frac{N_0}{N} - \frac12 \rvert$.
2. Với $a < 2$, vì khi đó tích phân của $\varepsilon^{-a/2}$ tại $0$ hữu hạn.
3. Để $N^{-1/10} = 0.1$, ta cần $N = 10^{10}$ điểm.
:::

::: answer chk:chn-vc
1. Cần tăng $N$ lên $4$ lần.
2. Theo chuẩn sup, hai tập khác nhau có khoảng cách $1$. Vậy với $\varepsilon \le 1$, số phủ là số mọi tập trong $\mathcal{A}$, và số này có thể vô hạn.
3. Chỉ cần kỳ vọng không vượt quá $\frac\eta2$ và $e^{-N(\eta/2)^2/2} \le \rho$. Điều này đúng với $N \ge 9216 \, d/\eta^2$ và $N \ge 8 \log(1/\rho)/\eta^2$.
:::

::: answer chk:chn-gap
1. Khoảng cách là $\sqrt{1 + 1/(1 + \log 2)} = 1.261$. Theo câu trả lời thứ nhất cho @sec:chn-dudley, tích phân là $1.261 \sqrt{\log 2} = 1.050$.
2. Không. Với $x_k = \sqrt{2 \log k}$, tổng của các xác suất $\mathbb{P}(\lvert g_k \rvert \ge x_k)$ có các số hạng cỡ $1/(k \sqrt{\log k})$ và là vô hạn. Các biến độc lập, nên $\lvert g_k \rvert \ge x_k$ với vô hạn $k$. Với các $k$ này, số $\lvert X_k \rvert$ gần $\sqrt2$ hoặc lớn hơn.
3. Với các tập trong các phần từ 1 đến 4. Với hình cầu và hình lập phương, một bán kính bằng một hằng số nhỏ nhân với $\Delta(T)$ cho $\log N \ge cn$, theo thể tích. Các đỉnh của hình cầu $\ell^1$ có khoảng cách đôi một ít nhất là $\sqrt2$, nên một hình cầu mở bán kính $\frac{1}{\sqrt2}$ chứa nhiều nhất một đỉnh, và $S \ge \sqrt{\frac12 \log(2n)}$. Trong phần 4, có nhiều tập gồm $s$ tọa độ có ít phần tử chung, và các tập này cho cỡ đúng. Chúng tôi không chứng minh điều này. Phần 5 chỉ có một cận trên.
:::

::: answer chk:chn-computing
1. Các tâm là $0$, $3$ và $1$ với $\rho_1 = 3$, $\rho_2 = 1$ và $\rho_3 = 0$. Vậy $Q = 2 \sqrt{\log 2} + \sqrt{\log 3} = 2.713$.
2. Mọi $\rho_j$ tăng gấp đôi, nên $Q$ tăng gấp đôi. Độ rộng cũng tăng gấp đôi.
:::

## Bài tập

::: solution exr:chn-two-points
Ta có $X_s - X_t \sim N(0, a^2)$, nên $\mathbb{E} \max(X_s, X_t) = \frac12 \mathbb{E} \lvert X_s - X_t \rvert = a/\sqrt{2 \pi} = 0.399 a$. Hơn nữa, $N(\varepsilon) = 2$ với $\varepsilon \le a$ và $N(\varepsilon) = 1$ với $\varepsilon > a$. Cận với tích phân đến $\Delta/2$ là $4 \sqrt2 \cdot \frac a2 \sqrt{\log 2} = 2.355 a$, và cận kia là $4.71 a$. Cận thứ nhất lớn hơn giá trị thật $5.9$ lần.
:::

::: solution exr:chn-line
1. Ta có $N = \lfloor 2 \rfloor + 1 = 3$. Một hình cầu bán kính $\frac12$ là một khoảng mở có độ dài $\frac12$, và hai khoảng như vậy bỏ sót một điểm. Có thể lấy các tâm $\frac16, \frac12, \frac56$, vì mỗi điểm có khoảng cách không vượt quá $\frac16 < \frac14$ đến một trong các tâm này.
2. Một hình cầu bán kính $\varepsilon$ là một khoảng mở có độ dài $2r$ với $r = \varepsilon^{1/b}$. Như trước, $N$ hình cầu là đủ khi và chỉ khi $2 N r > A$. Vậy $N([0, A], d, \varepsilon) = \lfloor \frac{A}{2 \varepsilon^{1/b}} \rfloor + 1$. Với $\varepsilon \le 1$, số này không vượt quá $(1 + \frac A2) \varepsilon^{-1/b}$, và
$$ \sqrt{\log N} \le \sqrt{\log(1 + \tfrac A2)} + \sqrt{\tfrac1b \log \tfrac1\varepsilon} . $$
Vế phải có tích phân hữu hạn trên $(0, 1)$. Với $\varepsilon \ge 1$, hàm dưới dấu tích phân bị chặn, và hàm này bằng $0$ với $\varepsilon > A^b$.
:::

::: solution exr:chn-zero
1. Ta có $\lVert X_s - X_t \rVert_{\psi_2} \le K \cdot 0 = 0$, nên $\mathbb{P}(\lvert X_s - X_t \rvert \ge u) \le 2 e^{-u^2/\kappa^2}$ với mọi $\kappa > 0$ và $u > 0$. Cho $\kappa \to 0$. Khi đó $X_s = X_t$ hầu chắc chắn.
2. Nói chung, điều này chỉ đúng khi $T$ đếm được. Trong @ex:chn-bad-version, quá trình $(Y_t)$ có gia số dưới Gauss đối với $d = 0$. Nhưng với mỗi $\omega$, ta có $Y_U = 1$, và $Y_t = 0$ với mọi $t$ khác.
:::

::: solution exr:chn-diameter
Đặt $\Delta = \Delta(T)$. Với $\varepsilon > \Delta$, một hình cầu là đủ, nên hàm dưới dấu tích phân bằng $0$. Hàm $N(T, d, \varepsilon)$ không tăng theo $\varepsilon$, nên tích phân trên $(\Delta/2, \Delta)$ không vượt quá tích phân trên $(0, \Delta/2)$. Với hai điểm có khoảng cách $\Delta$, hàm dưới dấu tích phân bằng $\sqrt{\log 2}$ trên toàn bộ $(0, \Delta]$, và hai tích phân bằng nhau.
:::

::: solution exr:chn-sum-integral
Đặt $N_k = N(T, d, \varepsilon_k)$.

1. Cận $S \le 2J$ có trong chứng minh của @thm:chn-dudley. Với $\varepsilon > \varepsilon_{k+1}$, ta có $N(T, d, \varepsilon) \le N_{k+1}$. Vậy
$$ J \le \sum_{k=1}^\infty ( \varepsilon_k - \varepsilon_{k+1} ) \sqrt{\log N_{k+1}} = \sum_{k=1}^\infty \varepsilon_{k+1} \sqrt{\log N_{k+1}} \le S . $$
2. Bây giờ $\varepsilon_{k-1} = \varepsilon_k/q$ và $\varepsilon_k = (\varepsilon_k - \varepsilon_{k+1})/(1 - q)$. Hai bước của chứng minh cho nhân tử $\frac{\sqrt2}{q (1 - q)}$ trước tích phân trên $(0, q \Delta)$. Tích $q(1 - q)$ lớn nhất tại $q = \frac12$, và khi đó nhân tử là $4 \sqrt2$.
:::

::: solution exr:chn-separable
1. Cho $V_m$ là bao đóng trong $[-\infty, \infty]$ của tập các giá trị $X_s(\omega)$ với $s \in D$ và $d(s, t) < \frac1m$. Tập này khác rỗng, vì $D$ trù mật, và là một tập compact. Các tập $V_m$ giảm, và $C_t(\omega) = \bigcap_m V_m$: từ một điểm của giao, ta được một dãy có một $s_m$ với mỗi $m$. Vậy $C_t(\omega)$ đóng và khác rỗng. Cho $s_k \in D$ với $s_k \to t$. Khi đó $X_{s_k} \to X_t$ theo xác suất, và một dãy con hội tụ hầu chắc chắn (@prop:lsp-riesz-subsequence). Vậy $X_t \in C_t$ hầu chắc chắn.
2. Biến cố $X_t \in C_t$ có nghĩa là với mọi $m$ và $j$ có một $s \in D$ với $d(s, t) < \frac1m$ và $\lvert X_s - X_t \rvert < \frac1j$. Biến cố này được tạo thành từ đếm được biến cố. Phần tử lớn nhất của $C_t$ là $\inf_m \sup \{ X_s : s \in D, \, d(s, t) < \frac1m \}$. Vậy $\tilde X_t$ là một biến ngẫu nhiên, và $\tilde X_t = X_t$ hầu chắc chắn theo phần 1. Với $t \in D$, dãy hằng cho thấy $X_t \in C_t$, nên $\tilde X_t = X_t$ với mọi $\omega$. Do đó $\tilde X_t \in C_t(\omega)$ luôn là giới hạn của các giá trị $\tilde X_{s_k}(\omega)$ với $s_k \in D$ và $s_k \to t$.
3. Cho $F_1 \subseteq F_2 \subseteq \cdots$ là các tập hữu hạn khác rỗng có hợp là $D$. Các giá trị lớn nhất trên $F_n$ tăng đến $\sup_D X_t = \sup_T \tilde X_t$, và không nhỏ hơn biến khả tích $\max_{F_1} X_t$. Theo sự hội tụ đơn điệu, $\mathbb{E} \sup_T \tilde X_t = \lim_n \mathbb{E} \max_{F_n} X_t$, và giới hạn này không vượt quá số trong @eq:chn-sup-finite. Ngược lại, với một tập hữu hạn $F \subseteq T$, ta có $\mathbb{E} \max_F X_t = \mathbb{E} \max_F \tilde X_t \le \mathbb{E} \sup_T \tilde X_t$.
:::

::: solution exr:chn-lipschitz-lower
Chiều cao là $\frac{1}{2m} \le \frac12$ và các hệ số góc là $\pm 1$. Vậy mỗi tổng trong số $2^m$ tổng các hàm hình lều thuộc $\mathcal{F}$. Hai tổng khác nhau có hiệu $\frac{1}{2m} \ge 2 \varepsilon$ tại đỉnh của một hàm hình lều nào đó. Một hình cầu mở bán kính $\varepsilon$ chứa nhiều nhất một trong các tổng này, nên $N(\mathcal{F}, \lVert \cdot \rVert_\infty, \varepsilon) \ge 2^m$. Với $x \ge 1$, ta có $\lfloor x \rfloor \ge x/2$, và do đó $m \ge \frac{1}{8 \varepsilon}$.
:::

::: solution exr:chn-cross
Tập $K$ là bao lồi của $2n$ điểm $\pm e_i$ và có đường kính $2$. Ta áp dụng @lem:gcp-maurey cho $\frac12 K$ với bán kính $\frac\varepsilon2$. Với $\varepsilon \le 1$
$$ \log N(K, \varepsilon) \le \Big\lceil \frac{4}{\varepsilon^2} \Big\rceil \log(2n) \le \frac{5 \log(2n)}{\varepsilon^2} . $$
Với $\varepsilon > 1$, một hình cầu là đủ. Vậy tích phân trên $\varepsilon \ge \frac1n$ không vượt quá $\sqrt{5 \log(2n)} \int_{1/n}^1 \frac{d\varepsilon}{\varepsilon} = \sqrt{5 \log(2n)} \, \log n$. Với $\varepsilon \le \frac1n$, ta dùng $N(K, \varepsilon) \le (1 + \frac2\varepsilon)^n \le (\frac3\varepsilon)^n$ và đặt $\varepsilon = \frac vn$. Căn bậc hai là một hàm lõm và $\int_0^1 \log \frac1v \, dv = 1$, nên
$$ \int_0^{1/n} \sqrt{n \log(3/\varepsilon)} \, d\varepsilon = \frac{1}{\sqrt n} \int_0^1 \sqrt{\log(3n) + \log(1/v)} \, dv \le \sqrt{\frac{\log(3n) + 1}{n}} \le 1.2 . $$
Vì $\log(2n) \le 2 \log n$, tổng của hai phần không vượt quá $C (\log n)^{3/2}$. Độ rộng không vượt quá $\sqrt{2 \log(2n)}$ (@prop:gcp-width-table). Vậy cận này lớn hơn độ rộng theo một nhân tử có cỡ $\log n$.
:::

::: solution exr:chn-monotone
1. Với $a \in (0, 1]$, hàm $\mathbf{1}\{x \ge a\}$ thuộc $\mathcal{M}$, và hai hàm khác nhau như vậy có khoảng cách $1$. Một hình cầu mở bán kính $\varepsilon \le \frac12$ chứa nhiều nhất một trong vô hạn hàm này.
2. Với $u$ cố định, tập $\{ f > u \}$ là tập rỗng, hoặc là $[c, 1]$ hay $(c, 1]$ với một $c$ nào đó. Cho $F$ và $F_N$ là các hàm phân phối của $P$ và $P_N$. Sai số của các tập này là $F(c^-) - F_N(c^-)$ và $F(c) - F_N(c)$. Vậy mỗi giá trị tuyệt đối không vượt quá $Z = \sup_x \lvert F_N(x) - F(x) \rvert$. Theo định lý Fubini cho tích của $P_N - P$ và $du$
$$ \lvert P_N f - Pf \rvert = \Big\lvert \int_0^1 ( P_N(f > u) - P(f > u) ) \, du \Big\rvert \le Z . $$
Các hàm $\mathbf{1}_{(c, 1]}$ thuộc $\mathcal{M}$, nên cận trên đúng trên $\mathcal{M}$ bằng $Z$. Theo @eq:vcu-dkw-mean, dựa trên bất đẳng thức Dvoretzky, Kiefer và Wolfowitz với hằng số tốt nhất, $\mathbb{E} Z \le \sqrt{\pi/(2N)} \le 1.26/\sqrt N$.
:::

::: solution exr:chn-two-sided
Nếu $\Delta = 0$ thì cả hai vế bằng $0$.

1. Với $\varepsilon < \Delta/2$, các điểm của một hình cầu mở bán kính $\varepsilon$ có khoảng cách đôi một nhỏ hơn $2 \varepsilon < \Delta$, nên một hình cầu là không đủ. Khi đó $S \ge \varepsilon \sqrt{\log 2}$ với mọi $\varepsilon < \Delta/2$.
2. Tập $T$ nằm trong một hình cầu đóng bán kính $\Delta$ quanh một điểm của $T$. Theo @prop:rmn-volume, sau một phép tịnh tiến và một phép đổi tỉ lệ, $N(T, \varepsilon) \le (1 + 2\Delta/\varepsilon)^n \le (3 \Delta/\varepsilon)^n$ với $\varepsilon \le \Delta$. Như trong @exr:chn-cross,
$$ \int_0^{\Delta/n} \sqrt{\log N(T, \varepsilon)} \, d\varepsilon \le \Delta \sqrt{\frac{\log(3n) + 1}{n}} \le 1.2 \, \Delta \le 3 S , $$
vì căn bậc hai lớn nhất khi $n = 2$ và phần 1 cho $\Delta \le 2.41 \, S$. Với các tỉ lệ khác, $\sqrt{\log N(T, \varepsilon)} \le S/\varepsilon$, và $\int_{\Delta/n}^{\Delta/2} \frac{d\varepsilon}{\varepsilon} = \log \frac n2 \le \log n$.

Theo @thm:chn-dudley, $w(T) \le 4 \sqrt2 \, S (3 + \log n)$, và $3 \le 5 \log n$ với $n \ge 2$.
:::

::: solution exr:chn-cube
1. Đặt $m = \lceil 3/\varepsilon \rceil$ và $h = \frac1m$. Hình lập phương có $m^3$ ô với cạnh $h$ và các tâm $x_c$. Với $f \in \mathcal{F}_3$, đặt $v_c = h \lfloor f(x_c)/h \rfloor$. Đi qua mọi ô theo một thứ tự mà hai ô liền nhau có một mặt chung. Khi đó $f(x_c)$ thay đổi không quá $h$ trong một bước, và $v_c$ thay đổi một lượng $-h$, $0$ hoặc $h$. Ở ô đầu tiên, tại đỉnh $0$, ta có $\lvert f(x_c) \rvert \le \frac{\sqrt3}{2} h < h$, nên $v_c$ là $-h$ hoặc $0$. Vậy có nhiều nhất $3^{m^3}$ họ $(v_c)$. Nếu $f$ và $\tilde f$ có cùng họ thì với $x$ trong ô $c$
$$ \lvert f(x) - \tilde f(x) \rvert \le 2 \cdot \tfrac{\sqrt3}{2} h + \lvert f(x_c) - \tilde f(x_c) \rvert < (\sqrt3 + 1) h < 3h \le \varepsilon . $$
Lấy một hàm cho mỗi họ, ta được một lưới. Vì $m \le (3 + \sqrt3)/\varepsilon < 5/\varepsilon$, ta được $\log N \le 125 \log 3 \cdot \varepsilon^{-3}$.
2. Cho $\Delta$ là đường kính của $\mathcal{F}_n$. Số này không vượt quá $2 \sqrt n$, vì $\lvert f(x) \rvert \le \lvert x \rvert$. Đặt $\varepsilon_k = 2^{-k} \Delta$, và chọn $m \ge 1$ có $\varepsilon_m \le a < \varepsilon_{m-1}$. Nếu $a \ge \Delta$, hãy so sánh mỗi $f$ với một hàm cố định. Trong trường hợp còn lại, chuỗi của $f$ kết thúc tại $f_m$ với $\lVert f - f_m \rVert_\infty < \varepsilon_m$, và các sai số của $f$ và $f_m$ khác nhau ít hơn $2a$. Như trong chứng minh của @thm:chn-dudley, các mắt xích với $k \le m$ đóng góp không quá $\frac{4 \sqrt2}{\sqrt N}$ nhân với tích phân trên $(\varepsilon_{m+1}, \Delta/2)$. Ở đây $\varepsilon_{m+1} = \frac14 \varepsilon_{m-1} > \frac a4$. Đây là @eq:chn-truncated. Với $n = 3$, tích phân không vượt quá $\sqrt C \int_{a/4}^\infty \varepsilon^{-3/2} \, d\varepsilon = 4 \sqrt{C/a}$. Với $a = N^{-1/3}$, cả hai số hạng có cỡ $N^{-1/3}$. Với $E_N$, ta trừ $f(0)$, và dùng tính chất $-f \in \mathcal{F}_3$ với $f \in \mathcal{F}_3$.
3. Hàm $f(x) = \min_i \lvert x - \xi_i \rvert$ là $1$-Lipschitz, và $P_N f = 0$. Tập $\{ f < r \}$ nằm trong $N$ hình cầu, nên xác suất của tập này không vượt quá $\frac{4 \pi}{3} N r^3$. Số này bằng $\frac12$ với $r = ( \frac{3}{8 \pi N} )^{1/3} = 0.492 \, N^{-1/3}$. Vậy $Pf \ge \frac r2 \ge 0.24 \, N^{-1/3}$ với mọi mẫu.
:::

::: solution exr:chn-psi1
1. Chuẩn $\lVert \cdot \rVert_{\psi_1}$ là chuẩn Orlicz của $\psi(x) = e^x - 1$, với $\psi^{-1}(N) = \log(1 + N)$. Vậy @prop:sgv-orlicz-maximum thay @eq:chn-links bằng cận $K r \log(1 + M)$. Trong chứng minh của @thm:chn-dudley, số hạng thứ nhất vẫn tiến tới $0$ khi $m \to \infty$. Vậy
$$ \mathbb{E} \sup_t X_t \le \sum_{k=1}^\infty K \varepsilon_{k-1} \log(1 + N_k) = 2K \sum_{k=1}^\infty \varepsilon_k \log(1 + N_k) \le 4 K \int_0^{\Delta(T)/2} \log ( 1 + N(T, d, \varepsilon) ) \, d\varepsilon . $$
2. Với $a < 1$, vì hàm dưới dấu tích phân có cỡ không vượt quá $\varepsilon^{-a}$. Tích phân Dudley hữu hạn với $a < 2$. Các đuôi nặng hơn của các gia số đòi hỏi một tập nhỏ hơn.
3. Cho $\xi_1, \ldots, \xi_M$ độc lập với $\mathbb{P}(\xi_i > x) = e^{-x}$, và đặt $X_i = \xi_i - 1$. Mọi chuẩn $\lVert X_i - X_j \rVert_{\psi_1}$ với $i \ne j$ bằng cùng một số, nên với $K = 1$, mọi khoảng cách bằng nhau. Kỳ vọng của $\max_i \xi_i$ là $1 + \frac12 + \cdots + \frac1M \ge \log M$. Vậy kỳ vọng của giá trị lớn nhất tăng như $\log M$, còn $\sqrt{\log M}$ có cỡ nhỏ hơn.
:::

::: solution exr:chn-moments
1. Theo bất đẳng thức Jensen, $( \mathbb{E} \max_i \lvert Z_i \rvert )^p \le \mathbb{E} \max_i \lvert Z_i \rvert^p \le \sum_i \mathbb{E} \lvert Z_i \rvert^p \le M r^p$.
2. Lấy các lưới $U_k$ với các bán kính $r_k = 2^{-k} \delta$ và các chuỗi từ $t \in F$ đến $t_0 \in U_0$ trong chứng minh của @thm:chn-continuity. Cho $R$ là tổng của các giá trị tuyệt đối lớn nhất của các mắt xích ở các bước $1, \ldots, m$ và ở bước cuối từ $t_m$ đến $t$. Khi đó $\lvert X_t - X_{t_0} \rvert \le R$ với mọi $t \in F$. Theo phần 1
$$ \mathbb{E} R \le \lvert F \rvert^{1/p} r_m + \sum_{k=1}^m ( A r_k^{-a} )^{1/p} r_{k-1} , \qquad \sum_{k=1}^\infty 2 A^{1/p} r_k^{1 - a/p} = C_1 \delta^{1 - a/p} . $$
Số hạng thứ nhất tiến tới $0$ khi $m \to \infty$. Với mỗi cặp $(u, v) \in U_0^2$ có dạng $(s_0, t_0)$ với $s, t \in F$ và $d(s, t) < \eta$, chọn một cặp $(s^{uv}, t^{uv})$ như vậy. Khi đó $\lvert X_u - X_v \rvert \le 2R + \lvert X_{s^{uv}} - X_{t^{uv}} \rvert$. Vậy với mọi $s, t \in F$ có $d(s, t) < \eta$
$$ \lvert X_s - X_t \rvert \le 4R + \max_{u, v} \lvert X_{s^{uv}} - X_{t^{uv}} \rvert . $$
Có nhiều nhất $( A \delta^{-a} )^2$ cặp. Theo phần 1, kỳ vọng của giá trị lớn nhất cuối cùng không vượt quá $A^{2/p} \delta^{-2a/p} \eta$.
3. Cận này không phụ thuộc vào $F$, nên cũng đúng với một tập đếm được và trù mật $D$ thay cho $F$. Trước hết chọn $\delta$ sao cho số hạng thứ nhất nhỏ, rồi chọn $\eta$ sao cho số hạng thứ hai nhỏ. Vậy $\mathbb{E} \omega(\eta) \to 0$ khi $\eta \to 0$, với $\omega$ trong chứng minh của @thm:chn-continuity. Phần còn lại của chứng minh đó chỉ dùng điều này và sự hội tụ theo xác suất.
:::

::: solution exr:chn-cosines
1. Nếu $k \ge h^{-1/2}$ thì $\log(k + 1) \ge \frac12 \log(1/h)$, và khẳng định đúng với $C_\delta = 4 \cdot 2^{1 + \delta}$. Nếu $k < h^{-1/2}$ thì $k^2 h^2 \le h$ và $\log(k + 1) \ge \log 2$. Trong trường hợp này, khẳng định đúng vì $h (\log(1/h))^{1 + \delta}$ bị chặn với $0 < h \le \frac12$.
2. Ta có $\lvert \cos ks - \cos kt \rvert \le \min(2, k \lvert s - t \rvert)$, và $\log(k + 1) \le 2 \log k$ với $k \ge 2$. Đưa số hạng $k = 1$ vào hằng số, từ phần 1 ta được với $h = \lvert s - t \rvert \le \frac12$
$$ d(s, t)^2 \le \sum_{k=1}^\infty a_k^2 \min(4, k^2 h^2) \le B^2 (\log(1/h))^{-(1 + \delta)} $$
với một $B > 0$ hữu hạn. Vậy $d(s, t) < \varepsilon$ nếu $h \le \frac12$ và $\log(1/h) > (B/\varepsilon)^{2/(1 + \delta)}$. Các khoảng có độ dài này cho $\log N([0, 2\pi], d, \varepsilon) \le C + (B/\varepsilon)^{2/(1 + \delta)}$ với một hằng số $C$. Căn bậc hai không vượt quá $\sqrt C + (B/\varepsilon)^{1/(1 + \delta)}$. Tích phân của căn này tại $0$ hữu hạn, vì $\frac{1}{1 + \delta} < 1$. Theo @thm:chn-continuity, có một bản sửa đổi với các quỹ đạo liên tục đều đối với $d$. Vì $d(s, t) \to 0$ khi $\lvert s - t \rvert \to 0$, các quỹ đạo này liên tục trên $[0, 2\pi]$.
3. Tổng của các số $\frac1k (\log k)^{1 + \delta - 2b}$ hữu hạn khi và chỉ khi $2b - 1 - \delta > 1$. Có một $\delta > 0$ như vậy khi và chỉ khi $b > 1$.
:::

::: solution exr:chn-ellipsoid
1. Phép chiếu $\pi$ lên $m$ tọa độ đầu tiên không làm tăng khoảng cách. Vậy một lưới của $\mathcal{E}$ cho một lưới của $\pi(\mathcal{E})$ có cùng bán kính và không có nhiều điểm hơn. Tập $\pi(\mathcal{E})$ là ellipsoid trong $\mathbb{R}^m$ có các bán trục $1/\sqrt k$, $k \le m$. Thể tích của tập này bằng $(m!)^{-1/2}$ nhân với thể tích của hình cầu đơn vị. Một hình cầu bán kính $\varepsilon$ có thể tích bằng $\varepsilon^m$ nhân với thể tích đó.
2. Vì $m! \le m^m$, phần 1 với $\varepsilon = \frac{1}{2 \sqrt m}$ cho $N \ge ( 2 \sqrt m )^m m^{-m/2} = 2^m$. Với $\frac{1}{2 \sqrt n} \le \varepsilon \le \frac12$, đặt $m = \lfloor \frac{1}{4 \varepsilon^2} \rfloor$. Khi đó $1 \le m \le n$, $\varepsilon \le \frac{1}{2 \sqrt m}$ và $m \ge \frac{1}{8 \varepsilon^2}$. Vậy
$$ \int_0^\infty \sqrt{\log N(\mathcal{E}, \varepsilon)} \, d\varepsilon \ge \sqrt{\frac{\log 2}{8}} \int_{1/(2 \sqrt n)}^{1/2} \frac{d\varepsilon}{\varepsilon} = \sqrt{\frac{\log 2}{8}} \cdot \frac{\log n}{2} \ge 0.147 \log n . $$
:::

::: solution exr:chn-stationary
Mọi tập hữu hạn, nên mọi số đều hữu hạn. Hàm $F$ không giảm, và $F \ge 0$.

1. Với $M = 1$, khẳng định là $F(r) \ge F(\sigma a)$. Cho $M \ge 2$, và cho $Y_i$ là giá trị lớn nhất của $X_t - X_{t_i}$ trên $t \in t_i + B(\sigma a)$. Các quá trình trên $t_i + B(\sigma a)$ và trên $B(\sigma a)$ có cùng khoảng cách. Vậy $\mathbb{E} Y_i = F(\sigma a)$ theo @thm:gcp-sudakov-fernique, dùng theo cả hai chiều. Xem như một hàm của một vectơ Gauss chuẩn tắc, $Y_i$ là Lipschitz với hằng số $\sigma a$. Theo @thm:lsi-herbst và @prop:sgv-maximum
$$ \mathbb{E} \max_i \lvert Y_i - F(\sigma a) \rvert \le \sigma a \sqrt{2 \log(2M)} \le 2 \sigma a \sqrt{\log M} . $$
Mọi tập $t_i + B(\sigma a)$ nằm trong $B(r)$, vì $\frac r2 + \sigma a \le r$. Vậy $F(r)$ không nhỏ hơn kỳ vọng của $\max_i (X_{t_i} + Y_i) \ge \max_i X_{t_i} + F(\sigma a) - \max_i \lvert Y_i - F(\sigma a) \rvert$. Theo @thm:gcp-sudakov cho các điểm $t_i$ và bán kính $a$, $\mathbb{E} \max_i X_{t_i} \ge c \, a \sqrt{\log M}$.
2. Phủ $T$ bằng $e^{L(r/2)}$ hình cầu bán kính $\frac r2$, và phủ mỗi hình cầu này bằng các hình cầu bán kính $a$, có tâm là các điểm của một lưới của $B(r/2)$ sau khi tịnh tiến. Vậy $e^{L(a)} \le e^{L(r/2)} N(B(r/2), d, a)$. Theo @prop:rmn-packing, $B(r/2)$ có ít nhất $N(B(r/2), d, a)$ điểm với khoảng cách đôi một ít nhất là $a$. Lấy $\sigma = \min(\frac14, \frac c4)$ trong phần 1, ta được $c' = \frac c2$.
3. Đặt $q = \frac\sigma4$. Khi đó $\sigma a = 4 q^2 r$. Cho $r_0 > 2 \Delta(T)$ và $r_j = (4q^2)^j r_0$, và với lượt thứ hai, đặt $r_j' = 2 q r_j$. Phần 2 với mọi $j$ và bất đẳng thức $F \ge 0$ cho
$$ c' q \sum_j r_j \sqrt{A_j} \le F(r_0) , \quad c' q \sum_j r_j' \sqrt{A_j'} \le F(r_0') , \quad A_j = L(q r_j) - L(\tfrac{r_j}{2}) , \; A_j' = L(q r_j') - L(\tfrac{r_j'}{2}) . $$
Bây giờ $q r_j = \frac12 r_j'$ và $q r_j' = 2 q^2 r_j = \frac12 r_{j+1}$, nên không có khoảng trống nào: $L(\frac12 r_{j+1}) = \sum_{i \le j} ( A_i + A_i' )$, vì $L(\frac12 r_0) = 0$. Do đó
$$ \int_0^\infty \sqrt{L(\varepsilon)} \, d\varepsilon \le \sum_{j=0}^\infty \frac{r_j}{2} \sqrt{L(\tfrac12 r_{j+1})} \le \sum_{j=0}^\infty \frac{r_j}{2} \sum_{i \le j} \big( \sqrt{A_i} + \sqrt{A_i'} \big) \le \sum_{i=0}^\infty r_i \big( \sqrt{A_i} + \sqrt{A_i'} \big) , $$
vì $\sum_{j \ge i} r_j \le 2 r_i$. Tổng cuối không vượt quá $\frac{1}{c' q} ( 1 + \frac{1}{2q} ) \, \mathbb{E} \sup_t X_t$.
4. Ở đây $d(s, t)^2 = \sum_k 2 a_k^2 (1 - \cos k(s - t))$ chỉ phụ thuộc vào $s - t$ và liên tục. Cho $G_n$ là nhóm gồm $n$ bội của $\frac{2 \pi}{n}$ modulo $2 \pi$. Với $n$ lớn, mỗi $t$ có một điểm của $G_n$ ở khoảng cách nhỏ hơn $\varepsilon$, và khi đó $N(T, d, 2 \varepsilon) \le N(G_n, d, \varepsilon)$. Theo bổ đề Fatou (@thm:mct-fatou) và phần 3
$$ \frac12 \int_0^\infty \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon = \int_0^\infty \sqrt{\log N(T, d, 2 \varepsilon)} \, d\varepsilon \le C \, \mathbb{E} \sup_{t \in T} X_t . $$
:::

::: solution exr:chn-compute
1. Với $j \ne k$, ta có $d(j, k)^2 = a_j^2 + a_k^2 \ge a_k^2 + a_n^2$ nếu $j, k < n$. Vậy nếu $a_k^2 + a_n^2 \ge \varepsilon^2$ thì $k$ không thuộc hình cầu nào quanh một điểm khác và phải là một tâm. Điểm $n$ không thuộc hình cầu nào quanh các tâm này, nên cần thêm một hình cầu nữa. Hình cầu quanh $n$ cũng chứa mọi điểm $k < n$ còn lại. Với $b_k = \sqrt{a_k^2 + a_n^2}$ khi $k < n$ và $b_n = 0$, tích phân là $\sum_{k=1}^{n-1} ( b_k - b_{k+1} ) \sqrt{\log(k + 1)}$.
2. Ta có $\mathbb{E} \max_{k \le n} X_k = \int_0^\infty ( 1 - \prod_k \Phi(u/a_k) ) \, du - \int_0^\infty \prod_k ( 1 - \Phi(u/a_k) ) \, du$.
3. Hãy cộng lôgarit của các nhân tử, và dùng một giá trị cho cả một khối các $k$ liền nhau, vì $a_k$ thay đổi chậm. Các hàm `GapMean` và `GapIntegral` trong `examples/P8/chaining/` làm điều này:

| $n$ | $10$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ |
|---|---|---|---|---|---|---|
| Kỳ vọng | $1.043$ | $1.287$ | $1.376$ | $1.419$ | $1.444$ | $1.460$ |
| Tích phân | $1.547$ | $1.852$ | $2.037$ | $2.169$ | $2.274$ | $2.360$ |
:::

::: solution exr:chn-lean-link
Với mỗi $s \in B$, chọn một điểm $p(s) \in A$ có $d(s, p(s)) < \varepsilon$. Khi đó $x(s) = x(p(s)) + ( x(s) - x(p(s)) )$, và mỗi số hạng không vượt quá giá trị lớn nhất tương ứng.

```lean
example {α : Type*} [MetricSpace α] (x : α → ℝ) (A B : Finset α)
    (hA : A.Nonempty) (hB : B.Nonempty) (ε : ℝ)
    (h : ∀ s ∈ B, ∃ t ∈ A, dist s t < ε) :
    ∃ p : α → α, (∀ s ∈ B, p s ∈ A ∧ dist s (p s) < ε) ∧
      B.sup' hB x ≤ A.sup' hA x + B.sup' hB (fun s => x s - x (p s)) := by
  classical
  have h' : ∀ s, ∃ t, s ∈ B → t ∈ A ∧ dist s t < ε := fun s => by
    by_cases hs : s ∈ B
    · obtain ⟨t, ht⟩ := h s hs
      exact ⟨t, fun _ => ht⟩
    · exact ⟨s, fun hs' => absurd hs' hs⟩
  choose p hp using h'
  refine ⟨p, hp, Finset.sup'_le hB x fun s hs => ?_⟩
  have h1 := Finset.le_sup' x (hp s hs).1
  have h2 := Finset.le_sup' (fun s => x s - x (p s)) hs
  linarith
```
:::
