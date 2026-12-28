---
title: Lời giải
source: content/P6-stochastic-calculus/11-black-scholes/solutions.md
source_hash: "78564da2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bsm-opening
1. $d_1 = (\log 1.1 + 0.05 + 0.02)/0.2 = (0.09531 + 0.07)/0.2 = 0.8266$ và $d_2 = d_1 - 0.2 = 0.6266$.
2. Khi $T \to 0$, $d_1$ và $d_2$ dần tới $+\infty$ nếu $S_0 > K$ và tới $-\infty$ nếu $S_0 < K$. Vậy giá dần tới $S_0 - K$ trong trường hợp thứ nhất và tới $0$ trong trường hợp thứ hai, tức là tới khoản chi trả $(S_0 - K)^+$.
:::

::: answer chk:bsm-market
1. Khi $\xi$ và $\psi$ là hằng số, ta có $V_t = \xi S_t + \psi e^{rt}$, $\int_0^t \xi \, dS = \xi (S_t - S_0)$ và $\int_0^t \psi r e^{ru} \, du = \psi (e^{rt} - 1)$. Vậy @eq:bsm-self-financing đúng.
2. Với $t \ge 1/2$, vế phải của @eq:bsm-self-financing là $S_0 + (S_{1/2} - S_0) = S_{1/2}$, còn $V_t = 0$. Cổ phiếu bị bỏ đi và giá trị $S_{1/2} > 0$ của nó biến mất, nên chiến lược không tự tài trợ.
:::

::: answer chk:bsm-emm
1. Dưới $\mathbb{Q}$, $e^{-rt} S_t$ là một martingale xuất phát từ $s_0$, nên $\mathbb{E}_{\mathbb{Q}} S_t = s_0 e^{rt}$. Dưới $\mathbb{P}$, $S_t = s_0 e^{\mu t} \mathcal{E}(\sigma B)_t$ và $\mathcal{E}(\sigma B)$ là một martingale (@prop:itof-exp-bm), nên $\mathbb{E} S_t = s_0 e^{\mu t}$.
2. Giá trị chiết khấu là một $\mathbb{Q}$-martingale địa phương. Nó bị chặn dưới bởi $-c \max(1, e^{-rT})$, và chỉ vì lý do này mà nó là một $\mathbb{Q}$-martingale trên (@prop:qvs-supermartingale), nên $\mathbb{E}_{\mathbb{Q}} \widetilde V_T \le V_0 = 0$.
:::

::: answer chk:bsm-completeness
1. $M_t = \mathbb{E}_{\mathbb{Q}}[e^{-rT} S_T \mid \mathcal{F}_t] = \widetilde S_t = s_0 + \int_0^t \sigma \widetilde S \, dW$, nên $K = \sigma \widetilde S$, $\xi = 1$ và $\psi = M - \xi \widetilde S = 0$: giữ một cổ phiếu. Giá là $s_0$.
2. Giá trị chiết khấu của một chiến lược tự tài trợ là $V_0 + \int \xi \, d\widetilde S$, một tích phân theo $W$, và $M$ là một martingale dưới $\mathbb{Q}$ chứ không phải dưới $\mathbb{P}$. Phép biểu diễn phải viết $M$ thành một tích phân theo $W$, và $W$ chỉ là một chuyển động Brown dưới $\mathbb{Q}$.
:::

::: answer chk:bsm-pde
1. Với $v = x$, ta có $\partial_t v = 0$, $\partial_{xx} v = 0$ và $r x \cdot 1 - r x = 0$; đó là giá của $h(S_T) = S_T$. Với $v = e^{-r(T - t)}$, ta có $\partial_t v = r v$ và các đạo hàm khác bằng $0$, nên $r v - r v = 0$; đó là giá của quyền lợi tài chính $1$, một trái phiếu chi trả $1$ tại $T$.
2. Khi $x \to 0$, $d_1$ và $d_2$ dần tới $-\infty$, nên $\Phi(-d_2) \to 1$, còn $0 \le x \Phi(-d_1) \le x \to 0$. Vậy $P \to K e^{-r \tau}$.
:::

::: answer chk:bsm-greeks
1. Theo @eq:bsm-greeks, ta có $\sigma \tau x^2 \Gamma = \sigma \tau x^2 \varphi(d_1)/(x \sigma \sqrt \tau) = x \varphi(d_1) \sqrt \tau = \nu$. Với các số đã cho, $0.2 \cdot 1 \cdot 10^4 \cdot 0.01876 = 37.52$.
2. Với $s = \sigma$, vế phải bằng $0$, nên $V_T = h(S_T)$: phép phòng hộ với độ biến động thật sao chép quyền lợi tài chính, như trong @thm:bsm-pde.
:::

::: answer chk:bsm-implied
1. Giá phải lớn hơn $x - K e^{-r \tau} = 100 - 95.123 = 4.877$, còn $4$ thì không. Mua quyền chọn mua với giá $4$, bán một cổ phiếu và cho vay $96$. Tại $T$, danh mục này có giá trị $(S_T - 100)^+ - S_T + 96 e^{0.05} \ge -100 + 100.92 = 0.92 > 0$ trên mọi quỹ đạo.
2. Một bước Newton từ $0.2$ cho $0.2 + 0.1/37.524 = 0.20266$. Độ biến động ngụ ý chính xác là $0.20266$ khi lấy năm chữ số thập phân, vì giá gần như tuyến tính theo $\sigma$ ở gần $0.2$.
:::

## Bài tập

::: solution exr:bsm-parity-check
$P = 95.1229 \cdot (1 - 0.559618) - 100 \cdot (1 - 0.636831) = 41.8904 - 36.3169 = 5.5735$. Khi đó $C - P = 10.4506 - 5.5735 = 4.8771$, và $100 - 100 e^{-0.05} = 100 - 95.1229 = 4.8771$.
:::

::: solution exr:bsm-zero-rate
Với $r = 0$ và $x = K$, ta có $d_1 = u$ và $d_2 = -u$ với $u = \frac12 \sigma \sqrt \tau$, nên $C = x(\Phi(u) - \Phi(-u)) = x (2 \Phi(u) - 1)$. Vì $2 \Phi(u) - 1 = 2 \int_0^u \varphi \le 2 u \varphi(0) = u \sqrt{2/\pi}$, ta được $C \le x \sigma \sqrt \tau / \sqrt{2 \pi}$. Với các số đã cho, $u = 0.1$, $C = 100 (2 \cdot 0.539828 - 1) = 7.9656$, và cận là $20/\sqrt{2 \pi} = 7.9788$.
:::

::: solution exr:bsm-digital
Cả $d_1$ và $d_2$ có đạo hàm theo $K$ là $-1/(K \sigma \sqrt \tau)$. Vậy
$$ \partial_K C = x \varphi(d_1) \, \partial_K d_1 - e^{-r \tau} \Phi(d_2) - K e^{-r \tau} \varphi(d_2) \, \partial_K d_2 = -e^{-r \tau} \Phi(d_2) , $$
theo đẳng thức $x \varphi(d_1) = K e^{-r \tau} \varphi(d_2)$ trong chứng minh của @prop:bsm-greeks. Quyền chọn mua nhị phân có giá $e^{-r \tau} \mathbb{Q}(S_T > K) = e^{-r \tau} \Phi(d_2)$ theo @cor:bsm-price, vì $S_T > K$ khi và chỉ khi $Z > -d_2$. Với các số đã cho, giá này là $0.95123 \cdot 0.55962 = 0.5323$.
:::

::: solution exr:bsm-binomial
Quyền chọn bán chi trả $0$ hoặc $10$, nên giá của nó là $\frac23 \cdot 10 = 20/3 = 6.6667$. Một danh mục với $120 \xi + b = 0$ và $90 \xi + b = 10$ có $\xi = -1/3$ và $b = 40$, và có chi phí $-100/3 + 40 = 20/3$. Khi đó $C - P = 0 = S_0 - K$.
:::

::: solution exr:bsm-hedged-portfolio
Công thức Itô (@cor:itof-time) với $d\langle S \rangle = \sigma^2 S^2 \, dt$ cho $dX = \partial_t v \, dt + \partial_x v \, dS + \frac12 \sigma^2 S^2 \partial_{xx} v \, dt$, tức là khẳng định thứ nhất. Giả thiết nói rằng, hầu chắc chắn, $\int_0^t f(u, S_u) \, du = 0$ với mọi $t < T$, với hàm liên tục $f = \partial_t v + \frac12 \sigma^2 x^2 \partial_{xx} v + r x \partial_x v - r v$. Vậy, hầu chắc chắn, $f(t, S_t) = 0$ với mọi $t < T$. Nếu $f(t, x_0) \neq 0$ với $t > 0$ và $x_0 > 0$ nào đó, thì $f(t, \cdot) \neq 0$ trên một khoảng quanh $x_0$, và $S_t$ nằm trong khoảng đó với xác suất dương, vì $S_t$ có mật độ dương trên $(0, \infty)$. Đây là chỗ dùng đến mật độ. Vậy $f = 0$ với $0 < t < T$, và tại $t = 0$ nhờ tính liên tục.
:::

::: solution exr:bsm-heat
Với $y = \log x$, ta có $\partial_t v = e^{-r \tau}(r w - \partial_\tau w)$, $\partial_x v = e^{-r \tau} \partial_y w / x$ và $\partial_{xx} v = e^{-r \tau} (\partial_{yy} w - \partial_y w)/x^2$. Thay chúng vào @eq:bsm-pde và chia cho $e^{-r \tau}$, ta được $r w - \partial_\tau w + \frac12 \sigma^2 (\partial_{yy} w - \partial_y w) + r \partial_y w - r w = 0$, tức là phương trình của $w$. Với $b = r - \frac12 \sigma^2$ và $w(\tau, y) = u(\tau, y + b \tau)$, ta có $\partial_\tau w = \partial_\tau u + b \partial_z u$, $\partial_y w = \partial_z u$ và $\partial_{yy} w = \partial_{zz} u$, nên các số hạng chứa $b$ triệt tiêu và $\partial_\tau u = \frac12 \sigma^2 \partial_{zz} u$.
:::

::: solution exr:bsm-put-greeks
Theo @eq:bsm-put, ta có $P = C - x + K e^{-r \tau}$. Vậy $\Delta_P = \Phi(d_1) - 1 = -\Phi(-d_1)$, $\Gamma_P = \Gamma$, $\nu_P = \nu$, và $\Theta_P = \Theta + r K e^{-r \tau} = -x \varphi(d_1) \sigma/(2 \sqrt \tau) + r K e^{-r \tau} \Phi(-d_2)$. Với các số đã cho, $\Delta_P = -0.3632$, $\Gamma_P = 0.01876$, $\nu_P = 37.524$ và $\Theta_P = -6.4140 + 4.7561 = -1.658$. Gamma và vega giống như của quyền chọn mua.
:::

::: solution exr:bsm-forward
Quyền lợi tài chính $S_T - F$ bị chặn dưới bởi $-F$ và thuộc $L^2(\mathbb{Q})$, nên theo @cor:bsm-price nó có giá $e^{-rT} \mathbb{E}_{\mathbb{Q}}(S_T - F) = s_0 - F e^{-rT}$, và giá này bằng $0$ khi và chỉ khi $F = s_0 e^{rT} = 100 e^{0.05} = 105.13$. Với quyền chọn mua, $(S_T - K)^+ \ge S_T - K$ và $(S_T - K)^+ \ge 0$, với bất đẳng thức ngặt lần lượt trên các biến cố $\{S_T < K\}$ và $\{S_T > K\}$, và cả hai biến cố này có xác suất dương dưới $\mathbb{Q}$. Lấy trung bình, ta được $C > s_0 - K e^{-rT}$ và $C > 0$. Ngoài ra $(S_T - K)^+ < S_T$, nên $C < s_0$. Nếu một quyền chọn mua được bán với giá $p \ge s_0$, hãy bán nó tại thời điểm $0$, mua một cổ phiếu, đặt $p - s_0$ vào trái phiếu, và giữ ba vị thế này cho đến $T$. Chiến lược tĩnh này trong thị trường gồm cổ phiếu, trái phiếu và quyền chọn mua có chi phí $0$. Tại $T$, nó có giá trị $S_T - (S_T - K)^+ + (p - s_0) e^{rT} \ge \min(S_T, K) > 0$. Trước $T$, vị thế bán quyền chọn mua có giá trị $-v(t, S_t) > -S_t$, theo cận $C < s_0$ khi thời gian còn lại đến ngày đáo hạn là $T - t$, nên giá trị của chiến lược là dương và chiến lược là chấp nhận được. Vậy nó là một cơ hội kinh doanh chênh lệch giá.
:::

::: solution exr:bsm-two-stocks
Theo quy tắc tích, $d\widetilde S^i = \widetilde S^i ((\mu_i - r) \, dt + \sigma_i \, dB)$. Với $\xi^1 = 1/(\sigma_1 S^1)$ và $\xi^2 = -1/(\sigma_2 S^2)$, ta có
$$ \xi^1 \, d\widetilde S^1 + \xi^2 \, d\widetilde S^2 = e^{-rt} (\theta_1 \, dt + dB_t) - e^{-rt} (\theta_2 \, dt + dB_t) = e^{-rt} (\theta_1 - \theta_2) \, dt . $$
Chứng minh của @prop:bsm-discounted, với tổng của hai tích phân thay cho một tích phân, cho thấy chiến lược với $\widetilde V_t = \int_0^t \xi^1 \, d\widetilde S^1 + \int_0^t \xi^2 \, d\widetilde S^2$ là tự tài trợ. Vậy $\widetilde V_t = (\theta_1 - \theta_2) \int_0^t e^{-ru} \, du \ge 0$. Nó chấp nhận được, bắt đầu từ $0$ và kết thúc với giá trị dương trên mọi quỹ đạo: một cơ hội kinh doanh chênh lệch giá. Không có độ đo nào có thể làm cho cả hai giá chiết khấu của hai cổ phiếu trở thành martingale, vì khi đó $B + \theta_1 t$ và $B + \theta_2 t$ đều phải là chuyển động Brown.
:::

::: solution exr:bsm-vega-limits
Theo hệ thức ngang giá $P = C - x + K e^{-r \tau}$, ta có $\partial_\sigma P = \partial_\sigma C = \nu > 0$. Vậy $P$ tăng ngặt theo $\sigma$. Theo @prop:bsm-implied-unique, khi $\sigma \to 0$, $P \to (x - K e^{-r \tau})^+ - x + K e^{-r \tau} = (K e^{-r \tau} - x)^+$, và khi $\sigma \to \infty$, $P \to x - x + K e^{-r \tau} = K e^{-r \tau}$.
:::

::: solution exr:bsm-implied-put
Theo @exr:bsm-vega-limits, giá quyền chọn bán liên tục và tăng ngặt theo $\sigma$, với các giới hạn $(K e^{-r \tau} - x)^+$ và $K e^{-r \tau}$, nên có đúng một $\sigma$ cho giá $p$. Theo hệ thức ngang giá, $P(\sigma) = p$ khi và chỉ khi $C(\sigma) = p + x - K e^{-r \tau}$. Với $p = 5.5735$, giá quyền chọn mua là $5.5735 + 4.8771 = 10.4506$, với độ biến động ngụ ý $0.2$.
:::

::: solution exr:bsm-log-law
Theo @eq:ssde-gbm-solution, ta có $\log S_T = \log s_0 + (\mu - \frac12 \sigma^2) T + \sigma B_T$, một biến có phân phối chuẩn dưới $\mathbb{P}$ với trung bình đã nêu và phương sai $\sigma^2 T$. Dưới $\mathbb{Q}$, $B_T = W_T - \theta T$ với $W_T$ có phân phối chuẩn $N(0, T)$, và $\mu - \sigma \theta = r$. Vậy $\mathbb{P}(S_1 > 100) = \mathbb{P}(0.08 + 0.2 Z > 0) = \Phi(0.4) = 0.6554$ và $\mathbb{Q}(S_1 > 100) = \Phi(0.15) = 0.5596$.
:::

::: solution exr:bsm-wrong-vol-gain
(a) Theo phần 3 của @thm:bsm-pde, chiến lược sao chép bắt đầu từ $C^\sigma$ kết thúc tại $(S_T - K)^+$. Số tiền $C^s - C^\sigma$ trong trái phiếu tăng thành $e^{rT}(C^s - C^\sigma)$, và tổng của hai chiến lược tự tài trợ là tự tài trợ. Sau khi chi trả quyền chọn mua, người đó giữ lại $e^{rT}(C^s - C^\sigma)$, một số dương vì $C$ tăng ngặt theo độ biến động (@prop:bsm-implied-unique).

(b) Theo @eq:bsm-wrong-volatility, khoản lãi $V_T - (S_T - K)^+$ là tích phân của $\frac12 e^{r(T - t)} \Gamma^s_t S_t^2 (s^2 - \sigma^2) \ge 0$. Để tính trung bình của nó, ta viết $\widetilde V_T = C^s + \int_0^T \xi \, d\widetilde S = C^s + \int_0^T \xi \sigma \widetilde S \, dW$, với $0 \le \xi \le 1$, vì khoản chi trả của quyền chọn mua là một hàm tăng và Lipschitz với hằng số $1$. Ở đây $\mathbb{E}_{\mathbb{Q}} \int_0^T \widetilde S_t^2 \, dt < \infty$, nên tích phân có trung bình $0$ dưới $\mathbb{Q}$, và $\mathbb{E}_{\mathbb{Q}} \widetilde V_T = C^s$. Cùng với $e^{-rT} \mathbb{E}_{\mathbb{Q}} (S_T - K)^+ = C^\sigma$ (@cor:bsm-price), trung bình chiết khấu của khoản lãi là $C^s - C^\sigma$.
:::

::: solution exr:bsm-incomplete
Đặt $L = -\theta B^1 - \lambda B^2$. Khi đó $\mathcal{E}(L)_t = \exp(L_t - \frac12 (\theta^2 + \lambda^2) t)$ là một martingale, như trong @prop:itof-exp-bm, nên $\mathbb{E} \, \mathcal{E}(L)_T = 1$. Theo @cor:girs-brownian, $W = (B^1 + \theta t, B^2 + \lambda t)$ trên $[0, T]$ là một chuyển động Brown trong $\mathbb{R}^2$ dưới $\mathbb{Q}_\lambda$. Như trong @prop:bsm-emm, $\widetilde S = s_0 \mathcal{E}(\sigma W^1)$ là một $\mathbb{Q}_\lambda$-martingale, và $\mathbb{Q}_\lambda \sim \mathbb{P}$ vì mật độ dương. Tiếp theo, $B^2_T > 0$ khi và chỉ khi $W^2_T > \lambda T$, và biến cố này có xác suất dưới $\mathbb{Q}_\lambda$ là $\mathbb{P}(Z > \lambda \sqrt T) = \Phi(-\lambda \sqrt T)$. Giả sử một chiến lược tự tài trợ với giá trị bị chặn kết thúc tại $\mathbf{1}\{B^2_T > 0\}$. Giá trị chiết khấu $V_0 + \int \xi \, d\widetilde S$ của nó là một $\mathbb{Q}_\lambda$-martingale địa phương bị chặn, do đó là một $\mathbb{Q}_\lambda$-martingale (@prop:qvs-supermartingale), và $V_0 = e^{-rT} \Phi(-\lambda \sqrt T)$ với mọi $\lambda$. Các số này khác nhau khi $\lambda$ khác nhau, nên không có chiến lược nào như vậy.
:::

::: solution exr:bsm-bachelier
Với $c \in \mathbb{R}$ và $d > 0$, ta có $\mathbb{E}(c + d Z)^+ = \int_{-c/d}^\infty (c + d z) \varphi(z) \, dz = c \Phi(c/d) + d \varphi(c/d)$, vì $\int_a^\infty z \varphi(z) \, dz = \varphi(a)$. Với $c = S_0 - K$ và $d = a \sqrt T$, đây là công thức cần chứng minh, và tại $K = S_0$ nó cho $a \sqrt T \varphi(0) = a \sqrt T/\sqrt{2 \pi}$. Với các số đã cho, giá này là $7.9788$, cận của @exr:bsm-zero-rate, nên khi giá thực hiện bằng giá cổ phiếu, giá của Bachelier cao hơn giá $7.9656$ của mô hình có độ biến động $0.2$. Trong mô hình Bachelier, cổ phiếu có thể trở thành âm: $\mathbb{Q}(S_1 < 0) = \Phi(-5) = 2.87 \cdot 10^{-7}$.
:::

::: solution exr:bsm-american-call
Vì $r \ge 0$ và $\varrho \le T$, ta có $e^{-r \varrho}(S_\varrho - K)^+ = (\widetilde S_\varrho - e^{-r \varrho} K)^+ \le (\widetilde S_\varrho - e^{-rT} K)^+$. Giá chiết khấu của cổ phiếu là một $\mathbb{Q}$-martingale liên tục (@prop:bsm-emm), nên $\widetilde S_\varrho = \mathbb{E}_{\mathbb{Q}}[\widetilde S_T \mid \mathcal{F}_\varrho]$ theo @thm:ctm-optional-stopping với các thời điểm dừng $\varrho \le T$. Đặt $c = e^{-rT} K$. Vì $(y - c)^+ \ge y - c$ và $(y - c)^+ \ge 0$, tính đơn điệu của kỳ vọng có điều kiện (@thm:cexp-properties) cho $\mathbb{E}_{\mathbb{Q}}[(\widetilde S_T - c)^+ \mid \mathcal{F}_\varrho] \ge (\widetilde S_\varrho - c)^+$. Lấy trung bình, ta được $\mathbb{E}_{\mathbb{Q}} e^{-r \varrho}(S_\varrho - K)^+ \le \mathbb{E}_{\mathbb{Q}} (\widetilde S_T - c)^+ = C$. Lựa chọn $\varrho = T$ đạt được cận này, nên chờ đến $T$ là tối ưu.
:::

::: solution exr:bsm-compute
Hàm `Simulate` của `examples/P6/blackscholes` với hạt giống $1101$ cho ước lượng trực tiếp $10.5027$ với sai số chuẩn $0.1480$. Ước lượng dùng biến kiểm soát là $10.5642$ với sai số chuẩn $0.0567$, và tỉ số của các phương sai là $6.82$. Ước lượng trực tiếp cao hơn $10.4506$ một lượng bằng $0.35$ sai số chuẩn. Ước lượng thứ hai cao hơn giá đó $2.0$ sai số chuẩn, một độ lệch xảy ra trong khoảng một trên hai mươi lần chạy. Biến kiểm soát loại bỏ phần của khoản chi trả biến thiên theo $S_T$, và khoản chi trả của một quyền chọn mua gần như tuyến tính theo $S_T$ ở nơi nó khác $0$. Với phép phòng hộ, `HedgeErrors` cho các độ lệch chuẩn $1.8652$, $0.9270$ và $0.4392$ với $n = 12$, $52$ và $252$, và các tích với $\sqrt n$ là $6.461$, $6.685$ và $6.973$, gần với một hằng số.
:::

::: solution exr:bsm-lean
Trong mỗi trường hợp, cả hai giá trị lớn nhất đều đã biết, và `ring` kết thúc chứng minh.

```lean
import Mathlib

example (s k : ℝ) : max (s - k) 0 - max (k - s) 0 = s - k := by
  rcases le_total k s with h | h
  · rw [max_eq_left (sub_nonneg.mpr h), max_eq_right (sub_nonpos.mpr h)]
    ring
  · rw [max_eq_right (sub_nonpos.mpr h), max_eq_left (sub_nonneg.mpr h)]
    ring
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
