---
title: Phương trình và công thức
source: content/P6-stochastic-calculus/11-black-scholes/05-bsm-pde.md
source_hash: "4147b876"
translator: agent
reviewed_by: ""
---

Với một quyền chọn kiểu châu Âu, giá $e^{-r(T - t)} \, \mathbb{E}_{\mathbb{Q}}[h(S_T) \mid \mathcal{F}_t]$ là một hàm của $t$ và $S_t$. Mục này tìm hàm đó, chứng minh rằng nó là nghiệm của một phương trình parabolic, và tính nó cho quyền chọn mua. Một hàm $f$ trên $(0, \infty)$ có tăng trưởng đa thức nếu $\lvert f(x) \rvert \le C(x^m + x^{-m})$ với mọi $x > 0$, trong đó $C$ và $m \ge 1$ là các hằng số nào đó. Ta viết $\tau = T - t$ cho thời gian còn lại đến ngày đáo hạn, $\partial_x$ cho đạo hàm theo giá, và $Z$ cho một biến chuẩn tắc.

::: theorem thm:bsm-pde (Phương trình Black-Scholes)
Cho $h \colon (0, \infty) \to \mathbb{R}$ liên tục và có tăng trưởng đa thức. Đặt $v(T, x) = h(x)$ và, với $t < T$ và $x > 0$,
$$ v(t, x) = e^{-r \tau} \, \mathbb{E}\, h\Big( x \exp\big( (r - \tfrac12 \sigma^2) \tau + \sigma \sqrt \tau \, Z \big) \Big) . $$ {#eq:bsm-price-function}

1. $v$ liên tục trên $(-\infty, T] \times (0, \infty)$ và thuộc $C^{1,2}((-\infty, T) \times (0, \infty))$, cận $\lvert v(t, x) \rvert \le C'(x^m + x^{-m})$ đúng với $t \in [0, T]$, và
$$ \partial_t v + \frac12 \sigma^2 x^2 \, \partial_{xx} v + r x \, \partial_x v - r v = 0 \qquad (t < T, \ x > 0) . $$ {#eq:bsm-pde}
2. Cho $u$ liên tục trên $[0, T] \times (0, \infty)$, thuộc $C^{1,2}((0, T) \times (0, \infty))$, là một nghiệm của @eq:bsm-pde với $u(T, \cdot) = h$, và $\lvert u(t, x) \rvert \le C''(x^{m'} + x^{-m'})$ với mọi $t \le T$. Khi đó $u = v$ trên $[0, T] \times (0, \infty)$.
3. Chiến lược sao chép của @thm:bsm-complete cho quyền lợi tài chính $h(S_T)$ có giá trị $V_t = v(t, S_t)$, và hầu chắc chắn $\xi_t = \partial_x v(t, S_t)$ với hầu mọi $t < T$. Chiến lược có $\xi_t = \partial_x v(t, S_t)$ với mọi $t < T$ cũng sao chép quyền lợi tài chính đó.
:::

Phương trình @eq:bsm-pde là **phương trình Black-Scholes** (Black-Scholes equation). Các hệ số của nó chứa $r$ và $\sigma$ chứ không chứa $\mu$. Phép thế $x = e^y$ biến nó thành một phương trình có hệ số hằng, và một phép đổi biến nữa biến nó thành phương trình truyền nhiệt (@exr:bsm-heat). N9 Chương 5 giải bài toán Cauchy cho phương trình truyền nhiệt (@thm:pht-cauchy); chứng minh dưới đây không dùng đến nó.

::: proof
1. Đặt $g(z) = h(e^z)$, nên $\lvert g(z) \rvert \le 2C e^{m \lvert z \rvert}$, và đặt $p(s, y) = (2 \pi \sigma^2 s)^{-1/2} e^{-y^2/(2 \sigma^2 s)}$ với $s > 0$, mật độ của $N(0, \sigma^2 s)$. Tính trực tiếp, ta được $\partial_s p = \frac12 \sigma^2 \partial_{yy} p$. Đặt
$$ w(s, a) = \int_{\mathbb{R}} g(z) \, p(s, a - z) \, dz \qquad (s > 0, \ a \in \mathbb{R}) . $$
Với $x$ cho trước, biến $\log x + (r - \frac12 \sigma^2) \tau + \sigma \sqrt \tau Z$ có phân phối chuẩn với trung bình $a = \log x + (r - \frac12 \sigma^2) \tau$ và phương sai $\sigma^2 \tau$, nên
$$ v(t, x) = e^{-r \tau} w\big( \tau, \log x + (r - \tfrac12 \sigma^2) \tau \big) \qquad (t < T) . $$
Cố định $0 < s_1 < s_2$ và $A > 0$. Với $s \in (s_1, s_2)$ và $\lvert a \rvert < A$, các hàm $p$, $\partial_s p$, $\partial_a p$ và $\partial_{aa} p$ tại $(s, a - z)$ bị chặn bởi $c (1 + z^4) e^{-(\lvert z \rvert - A)^2/(2 \sigma^2 s_2)}$ khi $\lvert z \rvert > A$, với một hằng số $c$, và bởi $c$ khi $\lvert z \rvert \le A$. Nhân với $e^{m \lvert z \rvert}$, cận này khả tích. Vì vậy @thm:mct-parameter-derivative, dùng một lần theo $s$ và hai lần theo $a$, cho thấy $w$ có các đạo hàm $\partial_s w$, $\partial_a w$ và $\partial_{aa} w$ lấy dưới dấu tích phân, và chúng liên tục theo @thm:mct-dominated với cùng cận đó. Khi đó $\partial_s w = \frac12 \sigma^2 \partial_{aa} w$. Theo quy tắc dây chuyền, với $\partial_t \tau = -1$, $\partial_t a = -(r - \frac12 \sigma^2)$ và $\partial_x a = 1/x$, và với $w$ cùng các đạo hàm của nó lấy tại $(\tau, a)$, ta có
$$ \partial_t v = e^{-r \tau}\big( r w - \partial_s w - (r - \tfrac12 \sigma^2) \partial_a w \big) , \quad \partial_x v = \frac{e^{-r \tau} \partial_a w}{x} , \quad \partial_{xx} v = \frac{e^{-r \tau} (\partial_{aa} w - \partial_a w)}{x^2} . $$
Thay các biểu thức này vào @eq:bsm-pde. Các số hạng chứa $w$ và chứa $\partial_a w$ triệt tiêu, và phần còn lại là $e^{-r \tau}(\frac12 \sigma^2 \partial_{aa} w - \partial_s w) = 0$. Điều này cho @eq:bsm-pde, và $v \in C^{1,2}((-\infty, T) \times (0, \infty))$.

Để chứng minh cận, đặt $Y = (r - \frac12 \sigma^2) \tau + \sigma \sqrt \tau Z$. Khi đó $\lvert h(x e^Y) \rvert \le C(x^m e^{mY} + x^{-m} e^{-mY})$, và $\mathbb{E} e^{\pm mY}$ bị chặn với $\tau \in [0, T]$. Để chứng minh tính liên tục tại một điểm $(T, x_0)$, cho $(t_n, x_n) \to (T, x_0)$ với $t_n < T$. Khi đó $x_n e^{Y_n} \to x_0$ với các biến $Y_n$ ứng với $\tau_n = T - t_n$, và $h(x_n e^{Y_n}) \to h(x_0)$ nhờ tính liên tục của $h$. Cận $C(x_n^m e^{m \lvert Y_n \rvert} + x_n^{-m} e^{m \lvert Y_n \rvert})$ với $\lvert Y_n \rvert \le \lvert r \rvert T + \sigma^2 T + \sigma \sqrt T \lvert Z \rvert$ bị trội bởi một biến khả tích, và @thm:mct-dominated cho $v(t_n, x_n) \to h(x_0)$.

2. Trước hết là một cận cho các mômen dưới $\mathbb{Q}$. Với $k$ thực, theo @eq:bsm-stock-q, ta có $S_t^k = s_0^k e^{c_k t} \mathcal{E}(k \sigma W)_t$ với $c_k = k(r - \frac12 \sigma^2) + \frac12 k^2 \sigma^2$. Quá trình $\mathcal{E}(k \sigma W)$ là một $\mathbb{Q}$-martingale (@prop:itof-exp-bm), và bất đẳng thức Doob @eq:ctm-doob-lp với $p = 2$ cho $\mathbb{E}_{\mathbb{Q}} \sup_{t \le T} \mathcal{E}(k \sigma W)_t^2 \le 4 \, \mathbb{E}_{\mathbb{Q}} \mathcal{E}(k \sigma W)_T^2 = 4 e^{k^2 \sigma^2 T}$. Vậy
$$ D_k = \sup_{t \le T} \big( S_t^k + S_t^{-k} \big) \ \text{ thuộc } L^2(\mathbb{Q}) \text{ với mọi } k . $$ {#eq:bsm-moments}

Bây giờ cố định $0 < s < T' < T$, và lấy một hàm trơn $\chi$ trên $\mathbb{R}$ bằng $1$ trên $[s, T']$ và bằng $0$ ngoài $(s/2, (T' + T)/2)$. Khi đó $f(t, x) = e^{-rt} \chi(t) u(t, x)$, kéo dài bằng $0$, thuộc $C^{1,2}(\mathbb{R} \times (0, \infty))$. Công thức Itô @eq:itof-time áp dụng cho $f(t, S_t)$ dưới $\mathbb{P}$, với $d\langle S \rangle_t = \sigma^2 S_t^2 \, dt$, dẫn đến, khi $s \le t \le T'$,
$$ e^{-rt} u(t, S_t) = e^{-rs} u(s, S_s) + \int_s^t e^{-rq} \big( \partial_t u - r u + \tfrac12 \sigma^2 S_q^2 \partial_{xx} u \big) dq + \int_s^t e^{-rq} \partial_x u \, dS_q , $$
với $u$ và các đạo hàm của nó lấy tại $(q, S_q)$. Theo @eq:bsm-pde, hàm dưới dấu tích phân thứ nhất là $-e^{-rq} r S_q \partial_x u$, và theo @eq:bsm-gains, tổng của hai tích phân là $\int_s^t \partial_x u(q, S_q) \, d\widetilde S_q$. Đặt $Y_t = e^{-rt} u(t, S_t)$ và
$$ N_t = \int_0^{t \wedge T} \mathbf{1}_{(s, T']}(q) \, \partial_x u(q, S_q) \, d\widetilde S_q , \qquad \text{nên } N_t = Y_{s \vee (t \wedge T')} - Y_s \text{ với } t \ge s . $$
Hàm dưới dấu tích phân đo được lũy tiến và bị chặn trên mỗi quỹ đạo, vì $\partial_x u$ liên tục trên tập compact $[s, T'] \times [\min S, \max S]$. Theo phần 2 của @prop:bsm-emm, $N$ là một $\mathbb{Q}$-martingale địa phương liên tục. Nó bị trội: $\lvert N_t \rvert \le 2 C'' \max(1, e^{-rT}) D_{m'}$, và vế phải khả tích theo @eq:bsm-moments. Theo phần 1 của @prop:qvs-supermartingale, nó là một $\mathbb{Q}$-martingale, và $\mathbb{E}_{\mathbb{Q}}[N_{T'} \mid \mathcal{F}_s] = N_s = 0$, nên
$$ e^{-rs} u(s, S_s) = \mathbb{E}_{\mathbb{Q}}\big[ e^{-rT'} u(T', S_{T'}) \bigm| \mathcal{F}_s \big] . $$
Cho $T' \uparrow T$. Nhờ tính liên tục của $u$ và $S$, ta có $e^{-rT'} u(T', S_{T'}) \to e^{-rT} h(S_T)$, với cùng cận khả tích đó, và @prop:cexp-convergence (phần 3) cho
$$ e^{-rs} u(s, S_s) = \mathbb{E}_{\mathbb{Q}}\big[ e^{-rT} h(S_T) \bigm| \mathcal{F}_s \big] \qquad (0 < s < T) . $$ {#eq:bsm-conditional-price}
Theo phần 1, $v$ thỏa mãn các giả thiết về $u$, nên @eq:bsm-conditional-price cũng đúng với $v$, và $u(s, S_s) = v(s, S_s)$ hầu chắc chắn. Phân phối của $S_s$ có mật độ dương trên $(0, \infty)$, nên $u(s, \cdot) = v(s, \cdot)$ hầu khắp nơi, và khắp nơi nhờ tính liên tục. Cũng nhờ tính liên tục theo $t$, $u(0, \cdot) = v(0, \cdot)$, và $u(T, \cdot) = h = v(T, \cdot)$.

3. Quyền lợi tài chính $h(S_T)$ thuộc $L^2(\mathbb{Q})$ theo @eq:bsm-moments. Theo @eq:bsm-replicate và @eq:bsm-conditional-price áp dụng cho $v$, ta có $V_t = v(t, S_t)$ với $0 < t < T$. Với $v$, lập luận của phần 2 dùng được cho $s = 0$, vì $v \in C^{1,2}((-\infty, T) \times (0, \infty))$, nên @eq:bsm-conditional-price cũng đúng tại $s = 0$, và với $t < T$ ta có
$$ e^{-rt} v(t, S_t) = v(0, s_0) + \int_0^t \partial_x v(q, S_q) \, d\widetilde S_q = v(0, s_0) + \int_0^t \partial_x v(q, S_q) \, \sigma \widetilde S_q \, dW_q , $$
theo phần 2 của @prop:bsm-emm. Vậy $V_0 = v(0, s_0)$. Trong chứng minh của @thm:bsm-complete, $\widetilde V = M = M_0 + \int K \, dW$. Trên mỗi $[0, T']$ với $T' < T$, hàm dưới dấu tích phân của $M$ là duy nhất sai khác một tập có độ đo không (@thm:mrep-martingale), nên hầu chắc chắn $K_q = \partial_x v(q, S_q) \sigma \widetilde S_q$ với hầu mọi $q < T$, và khi đó $\xi_q = K_q/(\sigma \widetilde S_q) = \partial_x v(q, S_q)$. Bây giờ đặt $\xi'_q = \partial_x v(q, S_q)$ với mọi $q < T$, $\xi'_T = \xi_T$ và $\psi' = M - \xi' \widetilde S$. Khi đó, hầu chắc chắn, $\xi' = \xi$ với hầu mọi $q$, nên các điều kiện khả tích và tích phân $\int \xi' \, d\widetilde S = \int \xi \, d\widetilde S$ không thay đổi. Giá trị của $(\xi', \psi')$ vẫn là $e^{rt} M_t$, nên chứng minh của @thm:bsm-complete cho thấy nó sao chép $h(S_T)$.
:::

Chứng minh này không dùng tính chất Markov của Mục 5.5. Công thức Itô dọc theo nghiệm $u$ và cận cho các mômen đã thay cho nó. Mục 12.4 áp dụng cùng lập luận này cho các quá trình khuếch tán tổng quát, trong công thức Feynman-Kac. @fig:bsm-surface vẽ các đường mức của giá quyền chọn mua trong mặt phẳng của $t$ và $S$.

::: figure fig:bsm-surface {fig=p6-bsm-surface width=0.95}
Các đường mức của giá $v(t, S)$ của quyền chọn mua với giá thực hiện $100$, $r = 0.05$ và $\sigma = 0.2$, ứng với các mức $1$, $5$, $10$, $20$, $30$ và $40$. Mặt phẳng là mặt phẳng của thời gian $t \in [0, 1]$ và giá $S \in [60, 150]$. Mỗi đường là tập các điểm $(t, S)$ mà tại đó giá quyền chọn có mức ấy. Khi $t \to 1$, đường của mức $c$ tiến tới $S = 100 + c$, nơi khoản chi trả bằng $c$. Đường của mức $1$ đi lên từ khoảng $75$ tại $t = 0$ đến $101$ tại $t = 1$, và nó đi lên rất dốc khi gần ngày đáo hạn.
:::

::: theorem thm:bsm-formula (Công thức Black-Scholes)
Với quyền chọn mua có giá thực hiện $K$, giá tại thời điểm $t < T$ khi $S_t = x$ là
$$ C(t, x) = x \Phi(d_1) - K e^{-r \tau} \Phi(d_2) , \qquad d_1 = \frac{\log(x/K) + (r + \frac12 \sigma^2) \tau}{\sigma \sqrt \tau} , \quad d_2 = d_1 - \sigma \sqrt \tau . $$ {#eq:bsm-formula}
:::

::: proof
Áp dụng @eq:bsm-price-function cho $h(x) = (x - K)^+$, một hàm liên tục và có tăng trưởng đa thức. Đặt $Y = (r - \frac12 \sigma^2) \tau + \sigma \sqrt \tau Z$. Khi đó $x e^Y > K$ khi và chỉ khi $Z > -d_2$. Vậy
$$ \mathbb{E}(x e^Y - K)^+ = x e^{(r - \sigma^2/2) \tau} \int_{-d_2}^\infty e^{\sigma \sqrt \tau z} \varphi(z) \, dz - K \, \mathbb{P}(Z > -d_2) . $$
Vì $e^{\sigma \sqrt \tau z} \varphi(z) = e^{\sigma^2 \tau/2} \varphi(z - \sigma \sqrt \tau)$, tích phân này là $e^{\sigma^2 \tau/2} \, \mathbb{P}(Z > -d_2 - \sigma \sqrt \tau) = e^{\sigma^2 \tau/2} \Phi(d_1)$. Cùng với $\mathbb{P}(Z > -d_2) = \Phi(d_2)$ và thừa số $e^{-r \tau}$, ta được @eq:bsm-formula.
:::

Công thức @eq:bsm-formula là **công thức Black-Scholes** (Black-Scholes formula), và tại $t = 0$ nó chính là @eq:bsm-opening.

::: proposition prop:bsm-parity (Hệ thức ngang giá mua-bán)
Các giá của quyền chọn mua và quyền chọn bán có cùng giá thực hiện $K$ thỏa mãn hệ thức ngang giá mua-bán (put-call parity) $C(t, x) - P(t, x) = x - K e^{-r \tau}$, và
$$ P(t, x) = K e^{-r \tau} \Phi(-d_2) - x \Phi(-d_1) . $$ {#eq:bsm-put}
:::

::: proof
Ta có $(x - K)^+ - (K - x)^+ = x - K$ với mọi $x$, và @eq:bsm-price-function tuyến tính theo $h$. Với $h(x) = x$, nó cho $e^{-r \tau} x \, \mathbb{E} e^Y = x$, vì $\mathbb{E} e^{\sigma \sqrt \tau Z} = e^{\sigma^2 \tau/2}$, và với $h = K$, nó cho $K e^{-r \tau}$. Vậy $C - P = x - K e^{-r \tau}$, và nhờ $1 - \Phi(d) = \Phi(-d)$ đây là @eq:bsm-put.
:::

::: example ex:bsm-numbers (Bốn giá)
Với $S_0 = K = 100$, $T = 1$, $r = 0.05$ và $\sigma = 0.2$, gói `examples/P6/blackscholes` cho các kết quả sau.

1. Quyền chọn mua có giá $C = 10.4506$ và quyền chọn bán có giá $P = 5.5735$. Hiệu của chúng là $4.8771 = 100 - 100 e^{-0.05}$, như @prop:bsm-parity khẳng định.
2. Quyền chọn mua nhị phân (digital call) chi trả $\mathbf{1}\{S_T > K\}$. Khoản chi trả này bị chặn, nên @cor:bsm-price cho giá của nó là $e^{-rT} \mathbb{Q}(S_T > K) = e^{-rT} \Phi(d_2) = 0.95123 \cdot 0.55962 = 0.5323$, mà không dùng @thm:bsm-pde, định lý đòi hỏi $h$ liên tục.
3. Với $r = 0$, ta có $d_1 = 0.1$ và $d_2 = -0.1$, nên $C = 100 (\Phi(0.1) - \Phi(-0.1)) = 100 (2 \Phi(0.1) - 1) = 7.9656$.
4. Trong mô hình năm 1900 của Bachelier, với $r = 0$, cổ phiếu là một chuyển động Brown không có độ trôi dưới $\mathbb{Q}$: $S_t = S_0 + 20 W_t$. Lúc bắt đầu, nó có cùng phương sai trên một đơn vị thời gian như mô hình trên, $\sigma^2 S_0^2 = 400$, và giá của quyền chọn mua có giá thực hiện bằng giá cổ phiếu (at the money) là $\mathbb{E}(20 Z)^+ = 20/\sqrt{2 \pi} = 7.9788$ (@exr:bsm-bachelier). Hai giá chênh nhau $0.0132$.
:::

::: check chk:bsm-pde
1. Kiểm tra rằng $v(t, x) = x$ và $v(t, x) = e^{-r \tau}$ là nghiệm của @eq:bsm-pde. Chúng là giá của các quyền lợi tài chính nào?
2. Dùng @eq:bsm-put để chứng tỏ rằng giá của quyền chọn bán dần tới $K e^{-r \tau}$ khi $x \to 0$.
:::
