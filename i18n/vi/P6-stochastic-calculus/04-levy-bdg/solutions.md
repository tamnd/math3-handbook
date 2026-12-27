---
title: Lời giải
source: content/P6-stochastic-calculus/04-levy-bdg/solutions.md
source_hash: "73bb358a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bdg-opening
1. Móc là $\int_0^t H_s^2 \, ds$. Nó bằng $t$ khi $t \le 1$ và bằng $1 + 4 (t - 1)$ khi $t > 1$.
2. Ở đây $\langle B \rangle_1 = 1$, nên vế trái của @eq:bdg-two là $1$ và vế phải là $4$. Giá trị $1.8319$ nằm giữa hai số đó.
:::

::: answer chk:bdg-levy
1. Với $\theta$ cố định, $M$ là một martingale liên tục với $\langle M \rangle_t = (\cos^2 \theta + \sin^2 \theta) \, t = t$, nên nó là một chuyển động Brown theo @thm:bdg-levy. Với $\theta = B^1_1$, quá trình không thích nghi, vì $M_t$ phụ thuộc vào $B^1_1$ khi $t < 1$, và không áp dụng được định lý. Nó không phải là một chuyển động Brown: với $X = B^1_1$, $\mathbb{E} M_1^2 = \mathbb{E} X^2 \cos^2 X + \mathbb{E} \sin^2 X = 1 - 2 e^{-2} = 0.7293$, chứ không phải $1$.
2. Không. $M_t$ phụ thuộc vào $B_{2t}$, mà biến này không $\mathcal{F}_t$-đo được, nên $M$ không thích nghi. Nó là một chuyển động Brown đối với bộ lọc riêng $(\mathcal{F}_{2t})$ của nó.
:::

::: answer chk:bdg-dds
1. $\langle M \rangle_t = 2t$, nên $\tau_s = s/2$ và $W_s = M_{s/2} = \sqrt2 \, B_{s/2}$.
2. $\langle M \rangle_\infty = 1 < \infty$, nên $M_t$ hội tụ. Thật vậy $M_t = B_{t \wedge 1}$, và giới hạn là $B_1$.
:::

::: answer chk:bdg-conformal
1. $f'(z) = 2z$, nên $A_t = 4 \int_0^t \lvert Z_s \rvert^2 \, ds$. Nó tăng ngặt: $Z$ xuất phát từ $1$ không bao giờ chạm $0$, vì các điểm là tập cực (@prop:itof-polar), nên $\lvert Z_s \rvert^2 > 0$ với mọi $s$.
2. Điểm thoát là $2 + 3C$ với $C$ có phân phối Cauchy chuẩn tắc. Vậy xác suất là $\mathbb{P}(-1 \le C \le 1) = \frac{2}{\pi} \arctan 1 = \frac12$.
:::

::: answer chk:bdg-inequalities
1. Trước $\tau$ quỹ đạo ở trong $(-1, 1)$, và $\lvert B_\tau \rvert = 1$, nên $M^*_\tau = 1$. Vì $\langle B \rangle_\tau = \tau$, @eq:bdg-bdg cho $c_p \, \mathbb{E} \tau^{p/2} \le 1 \le C_p \, \mathbb{E} \tau^{p/2}$. Vậy $1/C_p \le \mathbb{E} \tau^{p/2} \le 1/c_p$, và nói riêng mọi mômen của $\tau$ đều hữu hạn.
2. Nếu $\mathbb{E} X^p = \infty$, bất đẳng thức $2^{-p} \mathbb{E} X^p \le \delta^2 \mathbb{E} X^p + \delta^{-p} \mathbb{E} Y^p$ trở thành $\infty \le \infty$, và không được phép trừ. Bước đầu tiên làm cho $X$ bị chặn, nên $\mathbb{E} X^p < \infty$.
:::

::: answer chk:bdg-consequences
1. Có. $\langle M \rangle_\infty = \int_0^\infty e^{-2s} \, ds = \frac12$, nên $\mathbb{E} \langle M \rangle_\infty^{1/2} = 1/\sqrt2 < \infty$, và @cor:bdg-martingale-criterion áp dụng được. Ở đây ta còn có $\mathbb{E} \langle M \rangle_\infty < \infty$, nên $M \in \mathbb{H}^2$.
2. Theo phép co giãn, $\sup_{s \le 9} \lvert B_s \rvert$ có phân phối của $3 B^*_1$, nên trung bình là $3 \sqrt{\pi/2} = 3.7599$.
:::

## Bài tập

::: solution exr:bdg-sgn-pair
$Y$ là một martingale địa phương liên tục với $Y_0 = 0$ và $\langle Y \rangle_t = \int_0^t \operatorname{sgn}(B_s)^2 \, ds = t$, nên nó là một chuyển động Brown theo @thm:bdg-levy. Theo @prop:itoi-stopping, $\langle B, Y \rangle_t = \int_0^t \operatorname{sgn}(B_s) \, ds$. Với $s > 0$, $\mathbb{P}(B_s > 0) = \frac12$, nên $\mathbb{E} \operatorname{sgn}(B_s) = 0$, và định lý Fubini (@thm:fub-fubini) cho $\mathbb{E} \langle B, Y \rangle_t = 0$. Nhưng $t \mapsto \langle B, Y \rangle_t$ có đạo hàm $\pm 1$ tại hầu hết mọi $t$, nên nó không bằng $0$ trên bất kỳ khoảng nào. Với một chuyển động Brown $(X^1, X^2)$ trong $\mathbb{R}^2$, tích $X^1 X^2$ là một martingale, vì các thành phần độc lập, nên $\langle X^1, X^2 \rangle = 0$. Do đó $(B, Y)$ không phải là một chuyển động Brown trong $\mathbb{R}^2$, dù mỗi thành phần là một chuyển động Brown.
:::

::: solution exr:bdg-sum
$X$ và $Y$ là các martingale liên tục xuất phát từ $0$. Theo tính song tuyến tính của móc và $\langle B^1, B^2 \rangle = 0$,
$$ \langle X \rangle_t = \tfrac12 (t + t) = t , \qquad \langle Y \rangle_t = t , \qquad \langle X, Y \rangle_t = \tfrac12 (\langle B^1 \rangle_t - \langle B^2 \rangle_t) = 0 . $$
Theo @thm:bdg-levy với $d = 2$, $(X, Y)$ là một chuyển động Brown trong $\mathbb{R}^2$. Nói riêng, $X$ và $Y$ là các chuyển động Brown độc lập.
:::

::: solution exr:bdg-exp-clock
$\langle M \rangle_t = \int_0^t e^{2s} \, ds = (e^{2t} - 1)/2$, và móc này dần tới $\infty$. Nghịch đảo của nó là $\tau_s = \frac12 \log(1 + 2s)$. Theo @thm:bdg-dds, $W_s = M_{\tau_s}$ là một chuyển động Brown và $M_t = W_{(e^{2t} - 1)/2}$. Vì đồng hồ không ngẫu nhiên, $M_t$ có phân phối chuẩn với trung bình $0$ và phương sai $(e^{2t} - 1)/2$.
:::

::: solution exr:bdg-sup-four
Theo @cor:ctm-maximum, $\sup_{s \le 1} B_s$ có phân phối của $\lvert B_1 \rvert$, với trung bình $\sqrt{2/\pi}$. Theo @thm:brown-invariance, $(B_{4s})_s$ có phân phối của $(2 B_s)_s$, nên $\sup_{s \le 4} B_s$ có phân phối của $2 \sup_{s \le 1} B_s$, với trung bình $2 \sqrt{2/\pi} = 1.5958$. Trung bình mẫu $1.6029$ lệch khỏi nó $0.0071$, tức $1.9$ sai số chuẩn. Trung bình mẫu này phù hợp với giá trị đó, dù độ lệch hơi lớn.
:::

::: solution exr:bdg-bracket-square
$\langle M \rangle_\infty = \infty$, nên @thm:bdg-dds cho một chuyển động Brown $W$ với $M_t = W_{\langle M \rangle_t} = W_{t^2}$. Thời điểm $t^2$ không ngẫu nhiên, nên $M_t$ có phân phối chuẩn với trung bình $0$ và phương sai $t^2$. Hơn nữa, $M$ có phân phối của $(W_{t^2})_t$, một quá trình Gauss có các số gia độc lập. Tích phân $\int_0^t \sqrt{2s} \, dB_s$ có móc $\int_0^t 2s \, ds = t^2$.
:::

::: solution exr:bdg-rotation
1. Các thành phần $X^i = \sum_k Q_{ik} B^k$ là các martingale liên tục xuất phát từ $0$, với $\langle X^i, X^j \rangle_t = \sum_{k, l} Q_{ik} Q_{jl} \langle B^k, B^l \rangle_t = \sum_k Q_{ik} Q_{jk} \, t = (Q Q^\top)_{ij} \, t = \delta_{ij} t$. @thm:bdg-levy cho điều cần chứng minh.
2. Các phần tử của một ma trận trực giao nằm trong $[-1, 1]$, nên các hàm dưới dấu tích phân bị chặn và mỗi $X^i$ là một martingale liên tục xuất phát từ $0$. Theo @prop:itoi-stopping và $\langle B^k, B^l \rangle_t = \delta_{kl} t$,
$$ \langle X^i, X^j \rangle_t = \sum_k \int_0^t O^{ik}_s O^{jk}_s \, ds = \int_0^t (O_s O_s^\top)_{ij} \, ds = \delta_{ij} t . $$
Vậy $X$ là một chuyển động Brown trong $\mathbb{R}^d$ theo @thm:bdg-levy.
3. Theo phần 2, $X$ là một chuyển động Brown. Nó không bằng $B$: $X^1 - B^1 = \int (\cos B^1_s - 1) \, dB^1_s - \int \sin B^1_s \, dB^2_s$ có móc $\int_0^t 2 (1 - \cos B^1_s) \, ds$, và móc này dương khi $t > 0$, vì $B^1_s \ne 0$ với hầu hết mọi $s$.
:::

::: solution exr:bdg-cauchy-map
1. $f$ là một thương của hai đa thức mà mẫu số chỉ bằng không tại $-i$, nên nó giải tích trên $H$. Với $z \in H$, $\lvert z - i \rvert < \lvert z + i \rvert$, vì khoảng cách từ $z$ tới $i$ nhỏ hơn khoảng cách tới $-i$; vậy $f(z) \in D$. Ánh xạ ngược là $g(w) = i (1 + w)/(1 - w)$, và $\operatorname{Im} g(w) = (1 - \lvert w \rvert^2)/\lvert 1 - w \rvert^2 > 0$ với $w \in D$. Vậy $f$ ánh xạ $H$ một-một lên $D$, và $f(i) = 0$. Với $x$ thực, $\lvert x - i \rvert = \lvert x + i \rvert$, nên $\lvert f(x) \rvert = 1$, và $f(x) \ne 1$. Mỗi $w \ne 1$ trên đường tròn là $f(g(w))$ với $g(w)$ thực.
2. Đặt $u + iv = f$. Hàm $f$ giải tích trên $\mathbb{C} \setminus \{-i\}$, tập này chứa nửa mặt phẳng đóng, nên @thm:itof-ito áp dụng được trực tiếp cho $Z_{t \wedge T}$. Khi đó chứng minh của @thm:bdg-conformal cho thấy $u(Z_{t \wedge T})$ và $v(Z_{t \wedge T})$ là các martingale địa phương liên tục có móc đều là $A_{t \wedge T}$ và có biến phân bậc hai chéo bằng $0$. Ở đây $f'(z) = 2i/(z + i)^2$ và $\lvert z + i \rvert \ge 1$ trên $H$, nên $\lvert f' \rvert \le 2$ và $A_T \le 4T < \infty$. Đồng hồ vẫn hữu hạn. Các quá trình $u(Z_{t \wedge T})$ và $v(Z_{t \wedge T})$ bằng $0$ tại $t = 0$. Lấy một chuyển động Brown $\beta$ trong $\mathbb{R}^2$ độc lập với $\mathcal{F}_\infty$. Khi đó phần 2 của @exr:bdg-finite-clock, áp dụng cho hai quá trình này, cho một chuyển động Brown phức $W$ xuất phát từ $0$ với $f(Z_{t \wedge T}) = W_{A_{t \wedge T}}$. Đồng hồ $A$ liên tục và tăng ngặt trên $[0, T]$, vì $f' \ne 0$, nên mỗi $s \le A_T$ bằng $A_t$ với đúng một $t \le T$. Với $s < A_T$, $W_s = f(Z_t) \in D$, còn $W_{A_T} = f(Z_T)$ nằm trên đường tròn. Vậy $A_T$ là thời điểm $W$ thoát khỏi $D$, và $f(Z_T)$ là điểm thoát. Với một ma trận trực giao $Q$, $QW$ là một chuyển động Brown xuất phát từ $0$ có cùng thời điểm thoát (@prop:bmc-rotation), nên phân phối của điểm thoát bất biến qua các phép quay. Phân phối duy nhất như vậy trên đường tròn là phân phối đều.
3. Viết điểm thoát khỏi $D$ dưới dạng $e^{i \Theta}$ với $\Theta$ phân phối đều trên $(0, 2 \pi)$. Khi đó
$$ Z_T = g(e^{i \Theta}) = i \, \frac{e^{-i \Theta/2} + e^{i \Theta/2}}{e^{-i \Theta/2} - e^{i \Theta/2}} = - \cot(\Theta/2) , $$
với $\varphi = \Theta/2$ phân phối đều trên $(0, \pi)$. Ánh xạ $\varphi \mapsto -\cot \varphi$ tăng từ $-\infty$ tới $\infty$, với đạo hàm $1/\sin^2 \varphi = 1 + \cot^2 \varphi$. Vậy $Z_T$ có mật độ $\frac{1}{\pi} \cdot \frac{1}{1 + x^2}$.
:::

::: solution exr:bdg-p-two
Trước hết cho $N = M^\tau$ bị chặn và có móc bị chặn. Khi đó $N$ là một martingale bị chặn trong $L^2$, và @prop:qvs-h2-bracket cho $\mathbb{E} N_\infty^2 = \mathbb{E} \langle N \rangle_\infty = \mathbb{E} \langle M \rangle_\tau$. Bất đẳng thức Doob @eq:qvs-doob-infinity cho $\mathbb{E} (M^*_\tau)^2 = \mathbb{E} \sup_t N_t^2 \le 4 \sup_t \mathbb{E} N_t^2$, và $\sup_t \mathbb{E} N_t^2 = \sup_t \mathbb{E} \langle N \rangle_t = \mathbb{E} N_\infty^2 = \mathbb{E} \langle M \rangle_\tau$. Vì $\lvert N_\infty \rvert \le M^*_\tau$, ta cũng có $\mathbb{E} \langle M \rangle_\tau = \mathbb{E} N_\infty^2 \le \mathbb{E} (M^*_\tau)^2$. Với $M$ tổng quát, đặt $T_n = \inf\{t : \lvert M_t \rvert \ge n \text{ hoặc } \langle M \rangle_t \ge n\}$, áp dụng trường hợp bị chặn cho $\tau \wedge T_n$, rồi cho $n \to \infty$ và dùng hội tụ đơn điệu (@thm:mct-monotone).
:::

::: solution exr:bdg-lil
Theo @thm:bdg-dds, $M_t = W_{\langle M \rangle_t}$ với một chuyển động Brown $W$. Đặt $h(u) = W_u / \sqrt{2 u \log \log u}$ với $u > e$. Ánh xạ $t \mapsto \langle M \rangle_t$ liên tục và tăng, và nó dần tới $\infty$, nên nó nhận mọi giá trị $u$ đủ lớn. Do đó $\limsup_{t \to \infty} h(\langle M \rangle_t) = \limsup_{u \to \infty} h(u) = 1$ theo @thm:bpth-lil. Với $M_t = \int_0^t e^s \, dB_s$, ta có $\langle M \rangle_t = (e^{2t} - 1)/2$, và $2 \langle M \rangle_t \log \log \langle M \rangle_t$ có dáng điệu như $e^{2t} \log t$. Vậy $\limsup_{t \to \infty} M_t / (e^t \sqrt{\log t}) = 1$.
:::

::: solution exr:bdg-sup-abs-t
Theo @thm:brown-invariance, $(B_{ts})_{s \ge 0}$ có phân phối của $(\sqrt t B_s)_{s \ge 0}$. Vậy $\sup_{s \le t} \lvert B_s \rvert$ có phân phối của $\sqrt t \, B^*_1$, và trung bình của nó là $\sqrt t \sqrt{\pi/2} = \sqrt{\pi t/2}$ theo @prop:bdg-sup-abs.
:::

::: solution exr:bdg-poisson
Các quỹ đạo của $N$ là các hàm bậc thang với các bước nhảy cỡ $1$, và $N$ nhảy trong $[0, 1]$ với xác suất $1 - e^{-1}$. Vậy các quỹ đạo của $M$ không liên tục. Ngoài ra, $M_1 = N_1 - 1$ nhận giá trị trong $\{-1, 0, 1, 2, \dots\}$, với $\mathbb{P}(M_1 = -1) = e^{-1}$, nên nó không có phân phối chuẩn. Giả thiết của @thm:bdg-levy không được thỏa mãn là tính liên tục. Khi có bước nhảy, móc, tức quá trình làm cho $M^2 - \langle M \rangle$ trở thành một martingale, không còn là giới hạn của các tổng bình phương; giới hạn này là $N_t$ (@prop:qvs-poisson-brackets).
:::

::: solution exr:bdg-integral-ui
1. Vì $\int_0^\infty H_s^2 \, ds < \infty$ hầu chắc chắn, $M$ là một martingale địa phương liên tục với $M_0 = 0$ và $\langle M \rangle_\infty = \int_0^\infty H_s^2 \, ds$. @cor:bdg-martingale-criterion áp dụng được.
2. $H$ liên tục trái và thích nghi, nên đo được lũy tiến, và $M_t = B_{t \wedge \xi}$ với $\langle M \rangle_\infty = \xi$. Khi đó
$$ \mathbb{E} \xi^{1/2} = \int_0^\infty \mathbb{P}(\xi^{1/2} > y) \, dy = 1 + \int_1^\infty y^{-3/2} \, dy = 3 , \qquad \mathbb{E} \xi = 1 + \int_1^\infty x^{-3/4} \, dx = \infty . $$
Theo phần 1, $M$ khả tích đều, và theo @prop:qvs-h2-bracket nó không bị chặn trong $L^2$.
:::

::: solution exr:bdg-upper-constant
1. Với $p \ge 2$, hàm $\lvert x \rvert^p$ có các đạo hàm $p \lvert x \rvert^{p-1} \operatorname{sgn}(x)$ và $p (p - 1) \lvert x \rvert^{p-2}$, cả hai đều liên tục; tại $0$ đạo hàm thứ nhất bằng $0$ với mọi giá trị của $\operatorname{sgn}(0)$. Nếu $\lvert M \rvert \le c$ và $\langle M \rangle_\infty \le c$, hàm dưới dấu tích phân của tích phân ngẫu nhiên không vượt quá $p c^{p-1}$, nên tích phân này thuộc $\mathbb{H}^2$ theo @prop:qvs-h2-bracket và có trung bình $0$ tại mọi thời điểm. Cho $t \to \infty$ và dùng hội tụ bị chặn, ta được $\mathbb{E} \lvert M_\infty \rvert^p = \frac{p (p - 1)}{2} \mathbb{E} \int_0^\infty \lvert M_s \rvert^{p-2} \, d\langle M \rangle_s \le \frac{p (p - 1)}{2} \mathbb{E} [X^{p-2} Y^2]$. Bất đẳng thức Hölder cho $\mathbb{E} [X^{p-2} Y^2] \le (\mathbb{E} X^p)^{1 - 2/p} (\mathbb{E} Y^p)^{2/p}$; khi $p = 2$ ta không cần đến nó. Phép chia cho $(\mathbb{E} X^p)^{1 - 2/p}$ dùng $\mathbb{E} X^p < \infty$, điều này đúng vì $X \le c$; nếu $\mathbb{E} X^p = 0$ thì không có gì phải chứng minh. Với $M$ và $\tau$ tổng quát, áp dụng trường hợp bị chặn cho $M^{\tau \wedge T_n}$ với $T_n$ như trong chứng minh của @thm:bdg-bdg, rồi cho $n \to \infty$ và dùng hội tụ đơn điệu.
2. $K_4 = (4/3)^4 \cdot 6 = 1536/81 = 18.963$, và $K_4^2 = 359.6$. Chứng minh của @thm:bdg-bdg cho $C_4 = 32768$, lớn hơn khoảng $91$ lần. Với $M = B$ và $\tau = 1$, tỉ số của hai vế là $5.9337$, nên hằng số tốt nhất ứng với $p = 4$ nằm giữa $5.9337$ và $359.6$.
:::

::: solution exr:bdg-finite-clock
Đặt $\rho = \langle M \rangle_\infty$ và $\tau_s = \inf\{t : \langle M \rangle_t > s\}$, với $\inf \emptyset = \infty$. Khi đó $\tau_s = \infty$ khi và chỉ khi $\rho \le s$. Theo @cor:bdg-dds-convergence, $M_\infty$ tồn tại trên $\{\rho < \infty\}$; đặt $M_{\tau_s} = M_\infty$ khi $\tau_s = \infty$.

Biến cố $\{\rho \le s\} = \{\tau_s = \infty\}$ thuộc $\mathcal{F}_{\tau_s}$, nên $\rho$ là một thời điểm dừng đối với $(\mathcal{G}_s)$. Số gia $\beta_s - \beta_r$ độc lập với $\mathcal{F}_\infty \vee \sigma(\beta_u : u \le r)$, vốn chứa $\mathcal{G}_r$, nên $\beta$ là một chuyển động Brown đối với $(\mathcal{G}_s)$.

Phần 1. Viết $W = U + V$ với $U_s = M_{\tau_s}$ và $V_s = \beta_s - \beta_{s \wedge \rho}$. Quá trình $U$ thích nghi, như trong chứng minh của @thm:bdg-dds. Nó liên tục với $U_0 = 0$: trên $[0, \rho)$ theo chứng minh đó, và tại $\rho$ vì $M_{\tau_s} \to M_\infty$ khi $s \uparrow \rho$, theo @lem:bdg-constancy nếu $\langle M \rangle$ đạt tới $\rho$ tại một thời điểm hữu hạn.

Cố định $n$. Quá trình $M^{\tau_n}$ có móc $\langle M \rangle^{\tau_n} \le n$, nên nó là một martingale bị chặn trong $L^2$ với giới hạn $M_{\tau_n}$ (@prop:qvs-h2-bracket), và $\sup_t \lvert M^{\tau_n}_t \rvert^2$ khả tích theo @eq:qvs-doob-infinity. Cho $X$ là $M^{\tau_n}$ hoặc $(M^{\tau_n})^2 - \langle M \rangle^{\tau_n}$, với $X_\infty = \lim_t X_t$. Với $r \le s \le n$, các thời điểm $\tau_r \le \tau_s$ có thể vô hạn, nhưng lập luận trong chứng minh của @thm:bdg-dds vẫn cho $\mathbb{E}[X_{\tau_s} \mid \mathcal{F}_{\tau_r}] = X_{\tau_r}$. Thật vậy, với $A \in \mathcal{F}_{\tau_r}$, các biến cố $A \cap \{\tau_r \le k\}$ tăng tới $A \cap \{\tau_r < \infty\}$, còn trên $\{\tau_r = \infty\}$ ta cũng có $\tau_s = \infty$ và $X_{\tau_s} = X_{\tau_r} = X_\infty$. Vì $\langle M \rangle_{\tau_s} = s \wedge \rho$,
$$ \mathbb{E}[U_s \mid \mathcal{F}_{\tau_r}] = U_r , \qquad \mathbb{E}[U_s^2 - s \wedge \rho \mid \mathcal{F}_{\tau_r}] = U_r^2 - r \wedge \rho . $$
$\sigma$-đại số $\mathcal{G}_r$ lớn hơn $\mathcal{F}_{\tau_r}$, nên cần thêm một bước. Cho $(Y, Y')$ là $(U_s, U_r)$ hoặc $(U_s^2 - s \wedge \rho, U_r^2 - r \wedge \rho)$. Cả hai khả tích và $\mathcal{F}_\infty$-đo được, và $\mathbb{E}[Y \mathbf{1}_A] = \mathbb{E}[Y' \mathbf{1}_A]$ với $A \in \mathcal{F}_{\tau_r}$. Với $C \in \sigma(\beta_u : u \le r)$, tính độc lập của $\beta$ và $\mathcal{F}_\infty$ cho $\mathbb{E}[Y \mathbf{1}_A \mathbf{1}_C] = \mathbb{E}[Y \mathbf{1}_A] \, \mathbb{P}(C) = \mathbb{E}[Y' \mathbf{1}_A \mathbf{1}_C]$. Các tập $A \cap C$ tạo thành một $\pi$-hệ sinh ra $\mathcal{G}_r$, và các tập $G$ với $\mathbb{E}[Y \mathbf{1}_G] = \mathbb{E}[Y' \mathbf{1}_G]$ tạo thành một $\lambda$-hệ, nên @thm:salg-pi-lambda cho $\mathbb{E}[Y \mid \mathcal{G}_r] = Y'$. Vậy $U$ và $U_s^2 - s \wedge \rho$ là các martingale đối với $(\mathcal{G}_s)$, và $\langle U \rangle_s = s \wedge \rho$.

Các martingale của chứng minh này bị trội trên mỗi đoạn $[0, n]$ bởi các biến khả tích. Vì thế chúng vẫn là các martingale đối với bộ lọc đã làm đầy $(\mathcal{G}_{s+})$, bộ lọc này thỏa mãn các điều kiện thông thường: với $A \in \mathcal{G}_{r+}$ và $r_k \downarrow r$, $\mathbb{E}[X_s \mathbf{1}_A] = \mathbb{E}[X_{r_k} \mathbf{1}_A] \to \mathbb{E}[X_r \mathbf{1}_A]$ nhờ tính liên tục và hội tụ bị trội.

Quá trình $V$ là một martingale liên tục đối với $(\mathcal{G}_s)$ có móc $s - s \wedge \rho$, vì $\beta$ là một chuyển động Brown đối với $(\mathcal{G}_s)$ và $\rho$ là một thời điểm dừng đối với $(\mathcal{G}_s)$. Vì $U = U^\rho$ và $V^\rho = 0$, ta có $\langle U, V \rangle = \langle U, V \rangle^\rho = \langle U, V^\rho \rangle = 0$. Vậy $W$ là một martingale địa phương liên tục với $W_0 = 0$ và $\langle W \rangle_s = s \wedge \rho + (s - s \wedge \rho) = s$, và @thm:bdg-levy cho thấy $W$ là một chuyển động Brown. Cuối cùng, $\langle M \rangle$ không đổi trên $[t, \tau_{\langle M \rangle_t}]$, nên $M_t = U_{\langle M \rangle_t} = W_{\langle M \rangle_t}$ theo @lem:bdg-constancy, như ở cuối chứng minh của @thm:bdg-dds. Khi $\tau_{\langle M \rangle_t} = \infty$, đẳng thức này trở thành $M_t = M_\infty$.

Phần 2. Vì $\langle N \rangle = \langle M \rangle$, quá trình $N$ có cùng đồng hồ $\tau$ và cùng $\rho$. Dựng $(\mathcal{G}_s)$ với cặp $\beta$, và viết $W^1 = U + V$ như trong phần 1 với $\beta^1$, và $W^2 = U' + V'$ với $U'_s = N_{\tau_s}$ và $V'_s = \beta^2_s - \beta^2_{s \wedge \rho}$. Chứng minh của phần 1 áp dụng được cho $W^1$ và cho $W^2$ với bộ lọc này, vì nó chỉ dùng rằng $\beta^1$ và $\beta^2$ là các chuyển động Brown đối với $(\mathcal{G}_s)$ và rằng $\beta$ độc lập với $\mathcal{F}_\infty$. Còn phải chứng minh $\langle W^1, W^2 \rangle = 0$. Martingale địa phương $MN = MN - \langle M, N \rangle$, dừng tại $\tau_n$, bị trội bởi $\frac12 \sup_t (\lvert M^{\tau_n}_t \rvert^2 + \lvert N^{\tau_n}_t \rvert^2)$, một biến khả tích. Vậy hai bước của phần 1 cho thấy $U U'$ là một martingale đối với $(\mathcal{G}_s)$, và $\langle U, U' \rangle = 0$. Tiếp theo, $\langle \beta^1, \beta^2 \rangle = 0$, nên $\langle V, V' \rangle = 0$ nhờ tính song tuyến tính và phép dừng. Cũng như với $\langle U, V \rangle$, ta có $\langle U, V' \rangle = \langle U', V \rangle = 0$. Vậy $\langle W^1, W^2 \rangle = 0$, và @thm:bdg-levy với $d = 2$ cho thấy $(W^1, W^2)$ là một chuyển động Brown trong $\mathbb{R}^2$.
:::

::: solution exr:bdg-cosh
1. $\cosh(\theta B_t) e^{-\theta^2 t/2} = \frac12 \mathcal{E}(\theta B)_t + \frac12 \mathcal{E}(-\theta B)_t$, một tổng của hai martingale (@prop:itof-exp-bm).
2. Cho $N_t$ là giá trị của martingale này tại $t \wedge \tau$. Khi đó $0 < N_t \le \cosh \theta$, và $\tau < \infty$ hầu chắc chắn, với $N_t \to \cosh(\theta) \, e^{-\theta^2 \tau/2}$ vì $\lvert B_\tau \rvert = 1$. Hội tụ bị chặn cho $1 = \mathbb{E} N_0 = \cosh(\theta) \, \mathbb{E} \, e^{-\theta^2 \tau/2}$. Với $\theta = \sqrt{2 \lambda}$, đây là điều cần chứng minh.
3. $\cosh \sqrt{2 \lambda} = 1 + \lambda + \frac16 \lambda^2 + O(\lambda^3)$, nên $1/\cosh \sqrt{2 \lambda} = 1 - \lambda + \frac56 \lambda^2 + O(\lambda^3)$. Trung bình $\mathbb{E} e^{-\lambda \tau}$ có các đạo hàm $-\mathbb{E} \tau e^{-\lambda \tau}$ và $\mathbb{E} \tau^2 e^{-\lambda \tau}$ khi $\lambda > 0$, và chúng dần tới $-\mathbb{E} \tau$ và $\mathbb{E} \tau^2$ khi $\lambda \downarrow 0$ nhờ hội tụ đơn điệu. So sánh các hệ số, ta được $\mathbb{E} \tau = 1$ và $\mathbb{E} \tau^2 = 2 \cdot \frac56 = \frac53$.
:::

::: solution exr:bdg-knight
Đặt $c = \sum_k \int_0^\infty f_k(s)^2 \, ds$ và $L_t = \sum_k \int_0^t f_k(\langle M^k \rangle_u) \, dM^k_u$. Vì các biến phân bậc hai chéo bằng không, phép thế $s = \langle M^k \rangle_u$ cho
$$ \langle L \rangle_t = \sum_k \int_0^t f_k(\langle M^k \rangle_u)^2 \, d\langle M^k \rangle_u = \sum_k \int_0^{\langle M^k \rangle_t} f_k(s)^2 \, ds \le c . $$
Vậy $Z = \exp(i L + \frac12 \langle L \rangle)$ là một martingale địa phương liên tục với $\lvert Z \rvert \le e^{c/2}$, tức một martingale bị chặn với $\mathbb{E} Z_\infty = 1$. Khi $t \to \infty$, $\langle L \rangle_t \to c$, vì mỗi $\langle M^k \rangle_t \to \infty$. Với $f_k = \mathbf{1}_{(a, b]}$, $\langle M^k \rangle_u \le b$ khi và chỉ khi $u \le \tau^k_b$, nên
$$ \int_0^\infty \mathbf{1}_{\{a < \langle M^k \rangle_u \le b\}} \, dM^k_u = M^k_{\tau^k_b} - M^k_{\tau^k_a} = W^k_b - W^k_a . $$
Theo tính tuyến tính, $L_\infty = \sum_k \int f_k \, dW^k$, và $\mathbb{E} Z_\infty = 1$ cho $\mathbb{E} \exp(i \sum_k \int f_k \, dW^k) = e^{-c/2}$. Đây là hàm đặc trưng đồng thời của các số gia của $d$ chuyển động Brown độc lập trên một tập hữu hạn bất kỳ các khoảng. Theo @prop:chf-vector-uniqueness, các số gia của $(W^1, \dots, W^d)$ có cùng phân phối đồng thời đó, nên $W^1, \dots, W^d$ là các chuyển động Brown độc lập.
:::

::: solution exr:bdg-grid-bias
Phép thử `TestGridBias` của `examples/P6/maxima` làm việc này với `SupSample` và các hạt giống $48$, $49$ và $50$.

| $n$ | trung bình trên lưới | sai số chuẩn | độ chệch | sai số chuẩn | $0.5826/\sqrt{n}$ |
| --- | --- | --- | --- | --- | --- |
| $100$ | $1.1969$ | $0.0081$ | $0.0562$ | $0.0005$ | $0.0583$ |
| $1000$ | $1.2456$ | $0.0083$ | $0.0183$ | $0.0001$ | $0.0184$ |
| $10000$ | $1.2492$ | $0.0081$ | $0.0058$ | $< 0.00005$ | $0.0058$ |

Các trung bình trên lưới thấp hơn $\sqrt{\pi/2} = 1.2533$ một lượng $0.0564$, $0.0077$ và $0.0041$. Chỉ khoảng cách thứ nhất lớn hơn sai số chuẩn. Các hiệu trên cùng những quỹ đạo đo độ chệch tốt hơn nhiều, và độ chệch này khớp với $0.5826/\sqrt{n}$ trong phạm vi $4$ phần trăm. Cực đại trên lưới và cực đại thật của một quỹ đạo chỉ khác nhau một lượng nhỏ, ít phân tán, trong khi mỗi cực đại thay đổi khoảng $0.5$ từ quỹ đạo này sang quỹ đạo khác. Vì thế hiệu có phương sai nhỏ hơn rất nhiều so với mỗi cực đại. Với $n = 100$, cực đại trên lưới hụt mất $4.5$ phần trăm của trung bình.
:::

::: solution exr:bdg-gaussian-lean
Với $b = 1/(2t)$, `integral_gaussian` cho $\int e^{-b x^2} \, dx = \sqrt{\pi/b} = \sqrt{2 \pi t}$. Chứng minh viết lại hàm dưới dấu tích phân ở dạng này rồi rút gọn $\pi / (1/(2t))$. Chia cho $\sqrt{2 \pi t}$, đẳng thức này nói rằng mật độ chuẩn với phương sai $t$, tức phân phối của $B_t$, có tổng khối lượng $1$.

```lean
import Mathlib

example (t : ℝ) (ht : 0 < t) :
    ∫ x : ℝ, Real.exp (-x ^ 2 / (2 * t)) = Real.sqrt (2 * Real.pi * t) := by
  have h := integral_gaussian (1 / (2 * t))
  have e : (fun x : ℝ => Real.exp (-x ^ 2 / (2 * t))) =
      fun x => Real.exp (-(1 / (2 * t)) * x ^ 2) := by
    funext x; congr 1; field_simp
  rw [e, h]; congr 1; field_simp
```

Đoạn mã đã được kiểm tra bằng Lean 4.36.0 và Mathlib.
:::
