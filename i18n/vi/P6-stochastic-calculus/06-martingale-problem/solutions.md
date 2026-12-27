---
title: Lời giải
source: content/P6-stochastic-calculus/06-martingale-problem/solutions.md
source_hash: "a4ff8cd5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:wsol-opening
1. $X - 3 = \int \operatorname{sgn}(X) \, dB$ là một martingale địa phương liên tục xuất phát từ $0$ với móc $\int_0^t \operatorname{sgn}(X_s)^2 \, ds = t$. Theo @thm:bdg-levy, nó là một chuyển động Brown, nên $X$ là một chuyển động Brown xuất phát từ $3$.
2. Bước đầu tiên là $\operatorname{sgn}(0) \cdot (-X_h) = X_h$, trong khi $X$ cho $-X_h$. Sau đó $\operatorname{sgn}(-X_{t_k}) (-\Delta X) = \operatorname{sgn}(X_{t_k}) \, \Delta X$ mỗi khi $X_{t_k} \ne 0$, nên các bước trùng nhau.
:::

::: answer chk:wsol-weak
1. Không. Với chuyển động Brown $B$, vế phải là $\int \mathbf{1}_{\{-B \ne 0\}} \, dB = B$ theo lập luận của ví dụ, và $B \ne -B$. Nhưng $X = -B$ là một nghiệm với chuyển động Brown $-B$.
2. $X_t = B_t$, nên phân phối của $X$ là $\mathbb{W}$. Mọi nghiệm đều bằng chuyển động Brown của chính nó, nên hai nghiệm với cùng một $B$ trùng nhau, và có tính duy nhất theo quỹ đạo.
:::

::: answer chk:wsol-yamada-watanabe
1. Ở Bước 2. Tính độc lập của $\theta_t B^j$ với $\mathcal{F}_t$ làm cho $Q^j(\cdot, A)$ với $A \in \mathcal{C}_t$ chỉ phụ thuộc vào $w$ cho tới thời điểm $t$, và điều này làm cho $w$ là một chuyển động Brown đối với bộ lọc chung $(\mathcal{G}_t)$.
2. $X = B$ trên mọi không gian, nên $Q(w, \cdot) = \delta_w$, và $F$ là ánh xạ đồng nhất của $C^d$ với $d = m = 1$.
:::

::: answer chk:wsol-martingale-problem
1. Ở đây $a(y) = \nu^2 y^2$ và $b(y) = \mu y$, nên $\mathcal{L} f(y) = \mu y f'(y) + \frac12 \nu^2 y^2 f''(y)$.
2. Khi đó $M = X - x$ và $B = \int 1 \, dM = X - x$: chuyển động Brown là chính quỹ đạo, được dời để xuất phát từ $0$.
:::

::: answer chk:wsol-existence
1. Hai lần. Phiếm hàm $\Phi$ liên tục trên $C^d$ chỉ khi $\mathcal{L} f$ liên tục, và sai số $\mathcal{L}^h_r - \mathcal{L} f(X^h_r)$ nhỏ chỉ nhờ tính liên tục đều của $a$ và $b$ trên các tập compact.
2. @thm:bmc-kolmogorov-chentsov cần một lũy thừa của $t - s$ lớn hơn $1$. Quá trình Poisson bù $N_t - t$ cũng có $\mathbb{E} \lvert (N_t - t) - (N_s - s) \rvert^2 = t - s$, và các quỹ đạo của nó có bước nhảy.
:::

::: answer chk:wsol-uniqueness
1. $u_f(t, y) = \mathbb{E} f(y + \sqrt t Z)$, nghiệm của phương trình truyền nhiệt trong @prop:itof-heat. Đẳng thức nói rằng khi biết $\mathcal{C}_s$, số gia $X_t - X_s$ có phân phối $N(0, t - s)$ và độc lập với quá khứ: đó là tính Markov của chuyển động Brown.
2. Phép quy nạp cần $\mathbb{E}^{\mathbb{P}} h(V) = \mathbb{E}^{\mathbb{P}'} h(V)$ với $V = (X_{t_1}, \dots, X_{t_{n-1}})$ và một hàm bị chặn $h$. Nếu hai phân phối của $V$ trùng nhau, điều này đúng với mọi hàm Borel bị chặn $h$.
:::

::: answer chk:wsol-strong-markov
1. Các Bước 1 đến 3 chỉ dùng việc $\mathbb{P}_x$ là một nghiệm. Bước 4 dùng tính duy nhất từ mỗi điểm $X_\tau(\omega)$, và dùng sự tồn tại của $\mathbb{P}_y$ với mọi $y$ để vế phải có nghĩa.
2. Thời điểm $\tau$ có thể không bị chặn, thậm chí vô hạn, còn @thm:ctm-optional-stopping cần các thời điểm bị chặn. Trên $G \cap \{\tau \le n\}$, ta có thể thay $\tau$ bằng $\tau \wedge n$, và tập này thuộc $\mathcal{C}_{\tau \wedge n}$.
:::

::: answer chk:wsol-tanaka
1. Có: khi đó $\operatorname{sgn}(-y) = -\operatorname{sgn}(y)$ với mọi $y$, và $-X$ là nghiệm với cùng một $B$. Nhưng khi đó $X \equiv 0$ cũng là một nghiệm, vì hàm dưới dấu tích phân của nó là $0$. Vậy không có tính duy nhất theo phân phối, và Phần 2 hỏng vì $\operatorname{sgn}^2 \ne 1$ tại $0$.
2. Đặc trưng Lévy đúng trên mọi không gian có bộ lọc thỏa mãn các điều kiện thông thường, nên mọi nghiệm đều có phân phối $\mathbb{W}$, dù nghiệm sống ở đâu.
:::

## Bài tập

::: solution exr:wsol-sgn-start
Theo @thm:bdg-levy, $B$ là một chuyển động Brown, vì $\langle B \rangle_t = t$. Theo @eq:itoi-associativity, $\int_0^t \operatorname{sgn}(X) \, dB = \int_0^t \operatorname{sgn}(X)^2 \, dX = X_t - x$. Với một nghiệm bất kỳ, $X - x$ là một martingale địa phương liên tục xuất phát từ $0$ với móc $t$, nên nó là một chuyển động Brown $W$ theo @thm:bdg-levy.
:::

::: solution exr:wsol-reflect-later
Vì $X$ là một chuyển động Brown, $\tau < \infty$ hầu chắc chắn, và $X_\tau = 0$ do tính liên tục. Với $t \le \tau$ không có gì phải chứng minh. Với $t > \tau$, Phần 3 của @prop:wsol-tanaka cho $\int_\tau^t \operatorname{sgn}(-X_s) \, dB_s = -\int_\tau^t \operatorname{sgn}(X_s) \, dB_s = -(X_t - X_\tau) = Y_t$. Vì $\operatorname{sgn}(Y_s) = \operatorname{sgn}(-X_s)$ với $s > \tau$, ta có $Y_t = \int_0^t \operatorname{sgn}(Y_s) \, dB_s$. Lập luận tương tự dùng được cho $\inf\{t \ge q : X_t = 0\}$ với mỗi $q$ hữu tỉ, và các nghiệm này khác nhau.
:::

::: solution exr:wsol-drift-bm
Với $X = x + \mu t + B$, công thức Itô cho $f(X_t) = f(x) + \int f'(X) \, dB + \int (\mu f' + \frac12 f'')(X) \, ds$, và tích phân theo $B$ là một martingale với $f \in C_c^\infty$. Với một nghiệm bất kỳ, $M = X - x - \mu t$ là một martingale địa phương liên tục với $\langle M \rangle_t = t$ theo phần 2 của @thm:wsol-equivalence, nên $M$ là một chuyển động Brown theo @thm:bdg-levy. Do đó $\mathbb{E} X_t = x + \mu t$ và $\operatorname{Var} X_t = t$.
:::

::: solution exr:wsol-ou-generator
$\mathcal{L} f(y) = -\theta y f'(y) + \frac12 \sigma^2 f''(y)$. Với $f(y) = y^2$, đây là $-2 \theta y^2 + \sigma^2$, và với $f(y) = e^{iuy}$, đây là $(-i \theta u y - \frac12 \sigma^2 u^2) e^{iuy}$. Với $\tau_R$ là thời điểm thoát khỏi $[-R, R]$, ta có $\mathbb{E} X_{t \wedge \tau_R}^2 = x^2 + \mathbb{E} \int_0^{t \wedge \tau_R} (\sigma^2 - 2 \theta X_s^2) \, ds$. Cho $R \to \infty$, nhờ cận của $\mathbb{E} \sup_{s \le t} X_s^2$ trong @prop:ssde-moments cho phân phối của nghiệm mạnh, và đây là phân phối duy nhất, do tính duy nhất theo quỹ đạo (@thm:ssde-existence) và @thm:wsol-yamada-watanabe: $v(t) = x^2 + \int_0^t (\sigma^2 - 2\theta v) \, ds$. Vậy $v' = -2\theta v + \sigma^2$ và $v(t) = x^2 e^{-2\theta t} + \sigma^2 (1 - e^{-2 \theta t})/(2\theta)$, trung bình của bình phương ứng với phân phối trong @prop:ssde-ou.
:::

::: solution exr:wsol-lipschitz-law
Trên một không gian có một chuyển động Brown $B$, đặt $X^{(0)} = x$ và $X^{(n+1)} = x + \int b(X^{(n)}) \, ds + \int \sigma(X^{(n)}) \, dB$. Theo quy nạp, $X^{(n)} = F_n(B)$ hầu chắc chắn, với các ánh xạ Borel $F_n$ chỉ phụ thuộc vào $b$, $\sigma$ và $x$. Thật vậy, nếu $X^{(n)} = F_n(B)$, thì theo @lem:wsol-law, tích phân $\int \sigma(X^{(n)}) \, dB$ là giới hạn theo xác suất của $\Phi_k(F_n(B), B)$. Phân phối của $B$ luôn là $\mathbb{W}$, nên có thể chọn một dãy con hội tụ hầu chắc chắn, dùng chung cho mọi không gian, và giới hạn của nó là một hàm Borel của $B$. Chứng minh của @thm:ssde-existence cho thấy $X^{(n)}$ hội tụ đều trên các tập compact hầu chắc chắn, nên $F = \lim F_n$ tồn tại $\mathbb{W}$-hầu chắc chắn, và $F(B)$ là nghiệm mạnh. Một nghiệm yếu $(X, B)$ và $F(B)$ sống trên cùng một không gian với cùng một $B$, nên $X = F(B)$ theo tính duy nhất theo quỹ đạo (@thm:ssde-existence). Phân phối của nó là ảnh của $\mathbb{W}$ qua $F$, như nhau trên mọi không gian.
:::

::: solution exr:wsol-drift-bracket
Cho $f_R \in C_c^\infty$ trùng với $y$ trên $[-R, R]$, và cho $\tau_R$ là thời điểm thoát khỏi $(-R, R)$. Khi đó $M^{f_R}_{t \wedge \tau_R} = M_{t \wedge \tau_R}$, một martingale được dừng, nên $M$ là một martingale địa phương. Với $g_R$ bằng $y^2$ trên $[-R, R]$, $X^2_t - x^2 - \int (2 X b(X) + a(X)) \, ds$ là một martingale địa phương. Theo @thm:itof-product, $X^2 - x^2 - 2 \int X \, dX - \langle M \rangle$ triệt tiêu, và $2 \int X \, dX = 2 \int X \, dM + 2 \int X b(X) \, ds$. Vậy $\langle M \rangle - \int a(X) \, ds$ là một martingale địa phương liên tục có biến phân hữu hạn, do đó bằng $0$ theo @thm:qvs-fv-constant. Khi đó $M^2 - \int a(X) \, ds = M^2 - \langle M \rangle$ là một martingale địa phương.
:::

::: solution exr:wsol-time-change
$M = X - x$ là một martingale địa phương liên tục với $\langle M \rangle_t = \int_0^t \sigma(X_s)^2 \, ds \ge c^2 t$, nên $\langle M \rangle_\infty = \infty$, và @thm:bdg-dds cho $M_t = W_{\langle M \rangle_t}$. Móc $A = \langle M \rangle$ tăng ngặt, có $A'(t) = \sigma(x + W_{A_t})^2$ với hầu hết mọi $t$, nên hàm ngược $T$ của nó có $T'(u) = \sigma(x + W_u)^{-2}$ với hầu hết mọi $u$; hàm $T$ này là đồng hồ. Do đó $T = \int \sigma(x + W)^{-2} \, dr$, một phiếm hàm Borel của $W$, và $X_t = x + W_{T^{-1}(t)}$ là một phiếm hàm Borel $G(W)$. Vì $W$ có phân phối $\mathbb{W}$ với mọi nghiệm, phân phối của $X$ là ảnh của $\mathbb{W}$ qua $G$.
:::

::: solution exr:wsol-kolmogorov-tightness
Gọi $K$ là một cận của $\lvert b \rvert$ và $\lvert \sigma \rvert$. Với $s < t \le 1$, ta có $\lvert \int_s^t b(X^h_{\eta(r)}) \, dr \rvert \le K (t - s)$, và theo @thm:bdg-bdg với $p = 4$, phần ngẫu nhiên có $\mathbb{E} \lvert \cdot \rvert^4 \le C_4 \mathbb{E} (\int_s^t \lvert \sigma \rvert^2 dr)^2 \le C_4 K^4 (t - s)^2$. Vậy trong trường hợp một chiều, $\mathbb{E} \lvert X^h_t - X^h_s \rvert^4 \le 8 (K^4 + C_4 K^4) (t - s)^2$ với $t - s \le 1$, trong đó không có mặt $h$ và không cần tính liên tục; trong $\mathbb{R}^d$, hằng số có thêm một thừa số phụ thuộc vào $d$. Các Bước 1 và 2 trong chứng minh của @thm:bmc-kolmogorov-chentsov với các số mũ $4$ và $1 + 1$, như ở Bước 2 trong chứng minh của @thm:wsol-existence, cho $\mathbb{E} \sup_{s \ne t} \lvert X^h_t - X^h_s \rvert / \lvert t - s \rvert^\gamma \le C'$ với $\gamma < \frac14$, đều theo $h$. Theo bất đẳng thức Markov, môđun dần tới $0$ theo xác suất, đều theo $h$, và $X^h_0 = x$. Vậy các điều kiện của @thm:dnsk-tightness được thỏa mãn.
:::

::: solution exr:wsol-ou-laws
Chứng minh của @eq:wsol-conditional chỉ dùng việc $u_f$ là một nghiệm bị chặn của @eq:wsol-backward với các đạo hàm bị chặn. Công thức của @ex:wsol-ou-backward cho một nghiệm như vậy với phần thực và phần ảo của $f(y) = e^{iuy}$, nên $\mathbb{E}[e^{iuX_t} \mid \mathcal{C}_s] = \exp(i u X_s e^{-(t-s)} - \frac12 u^2 s_{t-s}^2)$. Nhân với $e^{i v X_s}$ và lấy trung bình: hàm đặc trưng của $(X_s, X_t)$ là của một phân phối Gauss, với $\operatorname{Cov}(X_s, X_t) = e^{-(t - s)} \operatorname{Var} X_s = e^{-(t-s)} s_s^2$. Theo quy nạp, mọi phân phối hữu hạn chiều là phân phối Gauss với các trung bình và hiệp phương sai này, và đó là các trung bình và hiệp phương sai trong @prop:ssde-ou với $\theta = \sigma = 1$.
:::

::: solution exr:wsol-indicator-family
Với $t \le s$, $X_t = 0$ và hàm dưới dấu tích phân $\mathbf{1}_{\{0 \ne 0\}}$ bằng $0$. Với $t > s$, $\int_s^t \mathbf{1}_{\{X_r \ne 0\}} \, dB_r = (B_t - B_s) - \int_s^t \mathbf{1}_{\{B_r - B_s = 0\}} \, dB_r$, và tích phân cuối cùng bằng $0$ theo lập luận của @ex:wsol-indicator. Vậy $X$ giải phương trình. $X_1 = B_1 - B_{1 \wedge s}$ có phân phối $N(0, (1 - s)^+)$. Các giá trị $s \in [0, 1]$ khác nhau cho các phân phối khác nhau, nên có vô hạn phân phối.
:::

::: solution exr:wsol-gbm-markov
Các hệ số $\nu y$ và $\mu y$ là Lipschitz, nên @thm:ssde-existence cho một nghiệm mạnh cùng với tính duy nhất theo quỹ đạo, và @thm:wsol-yamada-watanabe cho tính duy nhất theo phân phối. Theo công thức Itô, nghiệm là $x \exp((\mu - \frac12 \nu^2) t + \nu B_t)$, và theo phần 1 của @thm:wsol-equivalence, phân phối của nó giải bài toán martingale. Phần 3 không áp dụng được, vì $\sigma(y) = \nu y$ triệt tiêu tại $0$, nên ta chứng tỏ trực tiếp rằng mọi nghiệm $\mathbb{P}$ xuất phát từ $x$ là phân phối này. Đặt $c = 2 \lvert \mu \rvert + 3 \nu^2$.

Nếu $x = 0$, gọi $\tau_n$ là thời điểm thoát khỏi $(-n, n)$ và lấy $g \in C_c^\infty$ bằng $y^2$ trên $[-n, n]$, nơi $\mathcal{L} g = (2 \mu + \nu^2) y^2$. Định lý dừng tùy chọn (@thm:ctm-optional-stopping), áp dụng cho $M^g$ tại $t \wedge \tau_n$, cho ta $\mathbb{E} X_{t \wedge \tau_n}^2 = (2\mu + \nu^2) \, \mathbb{E} \int_0^{t \wedge \tau_n} X_s^2 \, ds \le c \int_0^t \mathbb{E} X_{s \wedge \tau_n}^2 \, ds$. Hàm này của $t$ bị chặn bởi $n^2$, nên @lem:ssde-gronwall với $a = 0$ cho $X_{t \wedge \tau_n} = 0$ hầu chắc chắn. Vì $\tau_n \to \infty$ và các quỹ đạo liên tục, $X = 0$, nghiệm xuất phát từ $0$.

Nếu $x \ne 0$, lấy $n > \max(\lvert x \rvert, 1/\lvert x \rvert)$, gọi $\rho_n$ là thời điểm thoát khỏi $\{1/n < \lvert y \rvert < n\}$, và lấy $g \in C_c^\infty$ bằng $y^{-2}$ trên $\{1/n \le \lvert y \rvert \le n\}$, nơi $\mathcal{L} g = (3 \nu^2 - 2 \mu) y^{-2}$. Theo cùng cách đó, $\mathbb{E} X_{t \wedge \rho_n}^{-2} \le x^{-2} + c \int_0^t \mathbb{E} X_{s \wedge \rho_n}^{-2} \, ds$, và @lem:ssde-gronwall cho $\mathbb{E} X_{t \wedge \rho_n}^{-2} \le x^{-2} e^{c t}$. Trên biến cố mà $\lvert X \rvert$ đạt tới $1/n$ trước thời điểm $t$ và trước khi nó đạt tới $n$, ta có $X_{t \wedge \rho_n}^{-2} = n^2$, nên biến cố này có xác suất không quá $n^{-2} x^{-2} e^{ct}$. Nếu $X$ triệt tiêu tại một thời điểm trong $[0, t]$ với $\sup_{s \le t} \lvert X_s \rvert < m$, thì biến cố này xảy ra với mọi $n \ge m$. Cho $n \to \infty$, rồi $m \to \infty$ và $t \to \infty$: hầu chắc chắn $X$ không bao giờ triệt tiêu. Vậy $\nu X$ liên tục và không bao giờ bằng $0$, $B = \int (\nu X)^{-1} \, dM$ được xác định với $M$ của phần 2 trong @thm:wsol-equivalence, và $\langle B \rangle_t = \int_0^t (\nu X_s)^{-2} \nu^2 X_s^2 \, ds = t$. Theo @thm:bdg-levy, $B$ là một chuyển động Brown, và $\int \nu X \, dB = M$ theo @eq:itoi-associativity. Vậy $(X, B)$ là một nghiệm yếu xuất phát từ $x$ dưới $\mathbb{P}$, và theo tính duy nhất theo phân phối, $\mathbb{P}$ là phân phối ở trên. Bài toán martingale là đặt chỉnh.

Với $F_x(w)(t) = x \exp((\mu - \frac12 \nu^2) t + \nu w(t))$, ta có $\mathbb{P}_x(A) = \int \mathbf{1}_A(F_x(w)) \, \mathbb{W}(dw)$. Ánh xạ $(x, w) \mapsto F_x(w)$ liên tục, nên $x \mapsto \mathbb{P}_x(A)$ là hàm Borel theo @thm:fub-fubini. Thời điểm đầu tiên $\tau$ đạt mức $2$ là một thời điểm dừng theo @prop:ctm-hitting-times, và $X_\tau = 2$ trên $\{\tau < \infty\}$. Theo @thm:wsol-strong-markov, trên $\{\tau < \infty\}$, $\mathbb{P}(\tau < \infty, X_{\tau + 1} > 4 \mid \mathcal{C}_\tau) = \mathbb{P}_2(X_1 > 4) = \mathbb{P}(\nu Z > \log 2 - \mu + \frac12 \nu^2) = 1 - \Phi((\log 2 - \mu + \frac12 \nu^2)/\nu)$.
:::

::: solution exr:wsol-bounded-drift
Ở đây $a = 1$, nên $a$ eliptic đều với $\lambda = 1$, và @thm:wsol-existence áp dụng được. Các Bước 1 đến 3 không thay đổi. Ở Bước 4, $\sigma^{-1} = 1$, nên chuyển động Brown trong phần 3 của @thm:wsol-equivalence là $B = M = X - x - \int b(X) \, ds$, một martingale địa phương liên tục với $\langle B \rangle_t = t$. Nếu $b$ chỉ là hàm Borel, Bước 3 hỏng: $\mathcal{L} f$ không liên tục, nên phiếm hàm $\Phi$ không liên tục trên $C^d$ với $d = 1$, và không thể qua giới hạn bằng sự hội tụ yếu. Khi $b$ là hàm Borel bị chặn, Chương 7 dùng một phép đổi độ đo để cho một nghiệm.
:::

::: solution exr:wsol-c2
Cho $\varphi_R(y) = \varphi(y / R)$ với $\varphi \in C_c^\infty$, $0 \le \varphi \le 1$ và $\varphi = 1$ trên hình cầu đơn vị. Khi đó $f \varphi_R$ thuộc lớp $C^2$ và có giá compact, và $M^{f \varphi_R}$ là một martingale; với các hàm $C^2$ có giá compact, điều này suy ra từ trường hợp $C_c^\infty$ bằng phép làm trơn, vì $M^g$ phụ thuộc liên tục vào $g$ theo chuẩn $C^2$. Vì $f$ có các đạo hàm bị chặn, $\lvert f(y) \rvert \le C (1 + \lvert y \rvert)$ và $\lvert \nabla f(y) \rvert \le C$. Các đạo hàm cấp $k$ của $\varphi_R$ không vượt quá $C R^{-k}$ và triệt tiêu ở ngoài một hình cầu bán kính $c R$, và trong hình cầu này $\lvert y \rvert / R \le c$. Vậy $\lvert \mathcal{L}(f \varphi_R) \rvert \le C'$ với mọi $R \ge 1$, nhờ các cận của $a$ và $b$. Theo phần 2 của @thm:wsol-equivalence và @prop:ctm-doob, $\mathbb{E} \sup_{s \le t} \lvert X_s \rvert^2 \le C (1 + \lvert x \rvert^2 + t^2)$. Vậy $\lvert M^{f \varphi_R}_t \rvert \le C (1 + \sup_{s \le t} \lvert X_s \rvert) + C' t$, một cận khả tích. Vậy $M^{f \varphi_R}_t \to M^f_t$ trong $L^1$ theo định lý hội tụ bị trội, và tính chất martingale được giữ khi qua giới hạn.
:::

::: solution exr:wsol-power
Hàm dưới dấu tích phân tại $0$ là $\lvert 0 \rvert^\alpha = 0$, nên $X = 0$ là một nghiệm. $\mathbb{E} \lvert W_r \rvert^{-2\alpha} = r^{-\alpha} \mathbb{E} \lvert Z \rvert^{-2\alpha}$, hữu hạn vì $2\alpha < 1$, và khả tích theo $r$ gần $0$ vì $\alpha < 1$. Vậy $\mathbb{E} T_u < \infty$. Hàm dưới dấu tích phân dương ở ngoài tập không điểm của $W$, một tập có độ đo Lebesgue bằng không, nên $T$ tăng ngặt và liên tục tuyệt đối, và $T_u \to \infty$ vì tổng thời gian $W$ ở trong $[-1, 1]$ là vô hạn. Với $A = T^{-1}$, ta được $A_t = \int_0^t \lvert W_{A_s} \rvert^{2\alpha} \, ds$. Mỗi $A_t$ là một thời điểm dừng của $(\mathcal{F}^W_u)$, vì $\{A_t \le u\} = \{T_u \ge t\}$. Đặt $\mathcal{G}_t = \mathcal{F}^W_{A_t}$; vì $A$ liên tục và tăng, $(\mathcal{G}_t)$ thỏa mãn các điều kiện thông thường, vì $(\mathcal{F}^W_u)$ thỏa mãn chúng. Cho $s < t$, $n \in \mathbb{N}$ và $G \in \mathcal{G}_s$. Tập $G \cap \{A_s \le n\}$ thuộc $\mathcal{F}^W_{A_s \wedge n}$, và trên $\{A_s > n\}$ cả $A_s \wedge n$ và $A_t \wedge n$ đều bằng $n$. Vậy @thm:ctm-optional-stopping, áp dụng cho các thời điểm bị chặn $A_s \wedge n \le A_t \wedge n$, cho thấy $W_{A_t \wedge n}$ và $W_{A_t \wedge n}^2 - A_t \wedge n$ là các martingale đối với $(\mathcal{G}_t)$. Với các thời điểm dừng $\rho_n = \inf\{t : A_t \ge n\}$ của $(\mathcal{G}_t)$, ta có $A_{t \wedge \rho_n} = A_t \wedge n$ và $\rho_n \to \infty$. Vậy $X = W_A$ là một martingale địa phương liên tục đối với $(\mathcal{G}_t)$ với $\langle X \rangle_t = A_t = \int_0^t \lvert X_s \rvert^{2\alpha} \, ds$. Tập $\{t : X_t = 0\}$ có độ đo $\int \mathbf{1}_{\{W_u = 0\}} \, dT_u = 0$. Vậy $B = \int \lvert X \rvert^{-\alpha} \, dX$ có móc $t$, là một chuyển động Brown, và $X = \int \lvert X \rvert^\alpha \, dB$. Nghiệm $X$ này khác $0$, nên có hai phân phối.
:::

::: solution exr:wsol-cir-law
Các hệ số $\kappa (\theta - y)$ và $\sigma \sqrt{\lvert y \rvert}$ thỏa mãn các điều kiện của @thm:ssde-yamada, với $h(u) = \sigma \sqrt u$, nên có tính duy nhất theo quỹ đạo. Theo @thm:wsol-yamada-watanabe, có tính duy nhất theo phân phối. Với $\tau_R$ là thời điểm thoát khỏi $(-R, R)$ và $f$ bằng $y$ ở đó, ta có $\mathbb{E} X_{t \wedge \tau_R} = x + \kappa \, \mathbb{E} \int_0^{t \wedge \tau_R} (\theta - X_s) \, ds$. Các hệ số tăng không nhanh hơn tuyến tính, nên bất đẳng thức Doob và bổ đề Grönwall, sau cùng phép dừng đó, cho $\mathbb{E} \sup_{s \le t} X_s^2 < \infty$, và $R \to \infty$ cho $m(t) = x + \kappa \int_0^t (\theta - m) \, ds$. Vậy $m(t) = \theta + (x - \theta) e^{-\kappa t}$.
:::

::: solution exr:wsol-engelbert-schmidt
Đặt $g = \sigma^{-2}$. Với $R > 0$, cận của hạch nhiệt $\int_0^u (2\pi r)^{-1/2} e^{-y^2/(2r)} \, dr \le \sqrt{2u/\pi}$ cho
$$ \mathbb{E} \int_0^u g(x + W_r) \mathbf{1}_{\{\lvert W_r \rvert \le R\}} \, dr \le \sqrt{2u/\pi} \int_{-R}^{R} g(x + y) \, dy < \infty . $$
Trên mỗi quỹ đạo, $\lvert W \rvert \le R$ trên $[0, u]$ với một $R$ nào đó, nên $T_u < \infty$ hầu chắc chắn. Vì $g > 0$, $T$ tăng ngặt. Để chứng minh $T_u \to \infty$, ta cắt quỹ đạo tại các lần liên tiếp trở về $0$ sau khi thăm $1$. Theo tính Markov mạnh của $W$, các chu kỳ độc lập và có cùng phân phối, và mỗi chu kỳ cộng thêm vào $T$ một lượng có trung bình dương, vì $g > 0$. Theo luật mạnh số lớn, tổng trên các chu kỳ là vô hạn. Khi đó $A = T^{-1}$ liên tục với $A_t = \int_0^t \sigma(x + W_{A_s})^2 \, ds$, và, theo lập luận trong lời giải của @exr:wsol-power, $X - x = W_A$ là một martingale địa phương liên tục đối với bộ lọc $(\mathcal{F}^W_{A_t})$ với $\langle X \rangle_t = A_t = \int_0^t \sigma(X_s)^2 \, ds$. Do đó $B = \int \sigma(X)^{-1} \, dX$ có $\langle B \rangle_t = t$, là một chuyển động Brown theo @thm:bdg-levy, và $\int \sigma(X) \, dB = X - x$ theo @eq:itoi-associativity.
:::

::: solution exr:wsol-compute
`TestComputeExercise` trong `examples/P6/weaksolutions` (hạt giống $63$, các quỹ đạo độc lập nhau cho từng $h$) cho:

| $h$ | $\mathbb{E} X_1$ | $\mathbb{E} X_1^2$ | $\mathbb{P}(X_1 \le 1)$ |
| --- | --- | --- | --- |
| $2^{-2}$ | $1.4078$ | $7.2316$ | $0.3338$ |
| $2^{-3}$ | $1.3615$ | $6.9579$ | $0.3245$ |
| $2^{-4}$ | $1.3666$ | $6.8465$ | $0.3149$ |
| $2^{-5}$ | $1.3638$ | $6.8084$ | $0.3115$ |
| $2^{-6}$ | $1.3542$ | $6.7658$ | $0.3098$ |
| $2^{-7}$ | $1.3527$ | $6.7550$ | $0.3100$ |
| $2^{-8}$ | $1.3695$ | $6.7447$ | $0.3050$ |

Sai số chuẩn của $\mathbb{E} X_1$ khoảng $0.0071$, nên thay đổi giữa hai hàng có sai số chuẩn $0.010$. Trung bình thay đổi $0.046$ từ $2^{-2}$ đến $2^{-3}$ và thay đổi ít hơn $0.02$ sau đó. Xác suất có sai số chuẩn $0.0015$, nên các thay đổi cỡ $0.004$ nằm trong phạm vi hai sai số chuẩn; nó ổn định từ $2^{-5}$ trở đi, với một thay đổi $0.005$ ở cuối. Mômen bậc hai có sai số chuẩn khoảng $0.014$, nên thay đổi giữa hai hàng có sai số chuẩn khoảng $0.019$. Thay đổi $0.043$ từ $2^{-5}$ đến $2^{-6}$ lớn hơn hai lần sai số chuẩn này, và từ $2^{-6}$ trở đi các thay đổi nhỏ hơn một lần. Các hệ số là Lipschitz, nên một nghiệm mạnh tồn tại và duy nhất theo @thm:ssde-existence. Ngoài ra, $a = (2 + \cos)^2 \ge 1$ liên tục, nên @thm:wsol-existence và @thm:wsol-stroock-varadhan cho đúng một phân phối, và @thm:ssde-euler nói rằng lược đồ hội tụ tới phân phối này.
:::

::: solution exr:wsol-peano-lean
Với $t \ge 0$, $\sqrt{\lvert t^2/4 \rvert} = t/2$, đạo hàm của $t^2/4$. Hàm đồng nhất bằng không có đạo hàm là $0 = \sqrt{\lvert 0 \rvert}$. Hai hàm khác nhau tại $t = 2$. `ODE_solution_unique` cần một vế phải Lipschitz, và $\sqrt{\lvert x \rvert}$ không Lipschitz gần $0$: độ dốc $1/(2\sqrt x)$ của nó không bị chặn. Đây là trường hợp tất định của @ex:wsol-indicator và của @exr:wsol-power: một hệ số triệt tiêu tại $0$ nhưng không Lipschitz ở đó cho phép nghiệm ở lại $0$ hoặc rời khỏi đó.

```lean
import Mathlib

theorem wsol_two_solutions :
    (∀ t : ℝ, 0 ≤ t → HasDerivAt (fun _ : ℝ => (0 : ℝ)) (Real.sqrt |(0 : ℝ)|) t) ∧
    (∀ t : ℝ, 0 ≤ t → HasDerivAt (fun s : ℝ => s ^ 2 / 4) (Real.sqrt |t ^ 2 / 4|) t) ∧
    ((fun s : ℝ => s ^ 2 / 4) 0 = 0 ∧ (fun s : ℝ => s ^ 2 / 4) 2 ≠ 0) := by
  refine ⟨fun t _ => ?_, fun t ht => ?_, by norm_num, by norm_num⟩
  · simpa using hasDerivAt_const t (0 : ℝ)
  · have h : Real.sqrt |t ^ 2 / 4| = t / 2 := by
      rw [abs_of_nonneg (by positivity), show t ^ 2 / 4 = (t / 2) ^ 2 by ring]
      exact Real.sqrt_sq (by linarith)
    rw [h]
    convert (hasDerivAt_pow 2 t).div_const 4 using 1
    norm_num
    ring
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
