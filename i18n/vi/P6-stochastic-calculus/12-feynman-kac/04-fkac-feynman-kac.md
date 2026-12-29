---
title: Công thức Feynman-Kac
source: content/P6-stochastic-calculus/12-feynman-kac/04-fkac-feynman-kac.md
source_hash: "327039ec"
translator: agent
reviewed_by: ""
---

Cho $X$ là một khuếch tán Itô với toán tử sinh $\mathcal{L}$, và cho $V$ là một hàm trên $\mathbb{R}^d$, gọi là thế. Dọc theo một quỹ đạo, ta viết
$$ Z_s = \exp\Big( -\int_0^s V(X_r) \, dr \Big) . $$ {#eq:fkac-weight}
Quá trình này liên tục, thích nghi và có biến phân hữu hạn, với $dZ_s = -V(X_s) Z_s \, ds$. Một hàm $g$ có độ tăng đa thức nếu $\lvert g(x) \rvert \le C (1 + \lvert x \rvert^p)$ với các hằng số $C$ và $p$ nào đó.

::: theorem thm:fkac-feynman-kac (Công thức Feynman-Kac)
Giả sử $V$ liên tục với $V \ge -c$, trong đó $c \ge 0$ là một hằng số, và $f$ liên tục với độ tăng đa thức. Giả sử $u$ liên tục trên $[0, \infty) \times \mathbb{R}^d$, thuộc $C^{1,2}((0, \infty) \times \mathbb{R}^d)$, với
$$ \begin{gathered} \partial_t u = \mathcal{L} u - V u \quad \text{trên } (0, \infty) \times \mathbb{R}^d , \\ u(0, \cdot) = f , \end{gathered} $$ {#eq:fkac-fk-equation}
và giả sử với mỗi $T$, có $C_T$ và $p$ sao cho $\lvert u(t, x) \rvert \le C_T (1 + \lvert x \rvert^p)$ trên $[0, T] \times \mathbb{R}^d$. Khi đó
$$ u(t, x) = \mathbb{E}_x \Big[ \exp\Big( -\int_0^t V(X_s) \, ds \Big) f(X_t) \Big] . $$ {#eq:fkac-fk}
:::

Đây là **công thức Feynman-Kac** (Feynman-Kac formula). Với $V = 0$, nó mở rộng @thm:fkac-backward cho các nghiệm có độ tăng đa thức.

::: proof
Cố định $t > 0$ và $x$, và lấy $0 < \varepsilon < t$. Đặt $v(s, y) = u(t - s, y)$, và $g = \chi \psi_R v$ với các hàm cắt trong chứng minh của @thm:fkac-backward. Đặt $\tau_R = \inf\{s : \lvert X_s \rvert \ge R\}$ và $\tau = (t - \varepsilon) \wedge \tau_R$. Vì $Z$ có biến phân hữu hạn, công thức Itô có thời gian (@cor:itof-time) và quy tắc tích (@thm:itof-product) cho
$$ \begin{aligned} d\big( Z_s \, g(s, X_s) \big) &= Z_s (\partial_s + \mathcal{L} - V) g(s, X_s) \, ds \\ &\quad + Z_s \nabla_y g(s, X_s) \, \sigma(X_s) \, dB_s . \end{aligned} $$
Với $s \le \tau$, ta có $g = v$ ở gần $(s, X_s)$, và ở đó $(\partial_s + \mathcal{L} - V) v = 0$. Vì $0 < Z_s \le e^{ct}$ và $\nabla_y g \, \sigma$ bị chặn, tích phân theo $dB$ là một martingale, và định lý dừng tùy chọn tại $\tau$ cho
$$ \mathbb{E}_x \big[ Z_\tau \, v(\tau, X_\tau) \big] = v(0, x) = u(t, x) . $$
Còn phải cho $R \to \infty$ rồi $\varepsilon \to 0$, và để làm việc đó ta tìm một cận cho một mômen. Ta có thể lấy $p \ge 1$. Đặt $H(y) = 1 + \lvert y \rvert^2$ và $h = H^p$. Khi đó $\nabla h = 2p H^{p - 1} y$ và
$$ \nabla^2 h = 2p H^{p - 1} I + 4p (p - 1) H^{p - 2} \, y y^T . $$
Gọi $K$ là hằng số của @eq:ssde-lipschitz. Khi đó $\lvert b(y) \rvert \lvert y \rvert \le 2K H(y)$, $\operatorname{tr} a = \lvert \sigma \rvert^2 \le 2K^2 H$ và $y^T a y \le \lvert \sigma \rvert^2 \lvert y \rvert^2 \le 2K^2 H^2$. Vậy
$$ \begin{aligned} \mathcal{L} h &= 2p H^{p - 1} \, b \cdot y + p H^{p - 1} \operatorname{tr} a \\ &\quad + 2p (p - 1) H^{p - 2} \, y^T a y \le C h , \end{aligned} $$
với $C = 4pK + 2pK^2 + 4p(p - 1) K^2$. Theo @cor:itof-time, ta có $d(e^{-Cs} h(X_s)) = e^{-Cs} (\mathcal{L} h - C h)(X_s) \, ds + e^{-Cs} \nabla h(X_s) \, \sigma(X_s) \, dB_s$. Cho đến $\tau_R$, hàm dưới dấu tích phân theo $dB$ bị chặn, nên tích phân được dừng là một martingale (@thm:itoi-integral), và số hạng theo $ds$ không vượt quá $0$. Vì $e^{-C(s \wedge \tau_R)} \ge e^{-Cs}$, ta được $\mathbb{E}_x h(X_{s \wedge \tau_R}) \le e^{Cs} h(x)$ với $s \ge 0$, và theo bổ đề Fatou, $\mathbb{E}_x h(X_s) \le e^{Cs} h(x)$. Cùng lập luận đó, với phép dừng tùy chọn tại một thời điểm dừng $\rho \le t \wedge \tau_R$, cho $\mathbb{E}_x h(X_\rho) \le e^{Ct} h(x)$ với mọi $\rho$ như vậy.

Lấy $R = n$ và $\tau = (t - \varepsilon) \wedge \tau_n$. Vì $1 + \lvert y \rvert^p \le 2 h(y)^{1/2}$, các biến $Y_n = Z_\tau v(\tau, X_\tau)$ thỏa mãn $\lvert Y_n \rvert \le 2 e^{ct} C_t \, h(X_\tau)^{1/2}$, nên $\mathbb{E}_x Y_n^2 \le 4 e^{2ct} C_t^2 \, e^{Ct} h(x)$ với mọi $n$, nhờ cận của $\mathbb{E}_x h(X_\rho)$ với $\rho = \tau$. Một dãy bị chặn trong $L^2$ thì khả tích đều, vì $\mathbb{E}[\lvert Y \rvert ; \lvert Y \rvert > M] \le \mathbb{E} Y^2 / M$. Các quỹ đạo liên tục nên $\tau = t - \varepsilon$ với $n$ lớn, và định lý Vitali (@thm:mct-vitali) cho $u(t, x) = \mathbb{E}_x [Z_{t - \varepsilon} \, u(\varepsilon, X_{t - \varepsilon})]$. Bây giờ cho $\varepsilon = 1/n \to 0$. Biến dưới dấu kỳ vọng dần tới $Z_t f(X_t)$, vì $u$ liên tục, và nó bị chặn trong $L^2$ nhờ cùng ước lượng đó với $\mathbb{E}_x h(X_{t - \varepsilon}) \le e^{Ct} h(x)$. Áp dụng định lý Vitali một lần nữa, ta được @eq:fkac-fk.
:::

Với $V \ge 0$, có thể đọc công thức như một cơ chế giết quỹ đạo (killing). Cho quỹ đạo chết tại $\zeta = \inf\{s : \int_0^s V(X_r) \, dr > e\}$, trong đó $e$ là một thời gian có phân phối mũ với trung bình $1$, độc lập với $B$. Khi đó $\mathbb{P}(\zeta > t \mid X) = Z_t$, và @eq:fkac-fk là $\mathbb{E}_x[f(X_t) ; \zeta > t]$, trung bình trên các quỹ đạo còn sống tại $t$ (@fig:fkac-killing). Với một hằng số $V = r$, trọng số là hệ số chiết khấu $e^{-rt}$, dạng mà Chương 11 dùng cho phương trình Black-Scholes.

::: figure fig:fkac-killing {fig=p6-fkac-killing width=0.95 panels=2}
(a) $20$ quỹ đạo đầu tiên của @ex:fkac-quadratic, là các quỹ đạo Brown xuất phát từ $0$ trên $[0, 1]$, mỗi quỹ đạo có độ đậm bằng trọng số $\exp(-\int_0^1 B_s^2 \, ds)$ của nó. Các quỹ đạo ở gần $0$ thì đậm, và các quỹ đạo đi ra xa thì mờ. (b) Biểu đồ tần suất của $10000$ trọng số, với trung bình đúng $0.6776$ được vẽ bằng một đường nét đứt.
:::

@thm:fkac-feynman-kac giả thiết đã có một nghiệm. Với chuyển động Brown và các dữ liệu trơn bị chặn, trung bình chính là một nghiệm.

::: theorem thm:fkac-existence (Trung bình là nghiệm của phương trình)
Cho $X = x + B$ với $B$ là một chuyển động Brown trong $\mathbb{R}^d$, khi đó $\mathcal{L} = \frac12 \Delta$. Giả sử $V, f \in C^2_b(\mathbb{R}^d)$. Khi đó
$$ u(t, x) = \mathbb{E} \Big[ \exp\Big( -\int_0^t V(x + B_s) \, ds \Big) f(x + B_t) \Big] $$
bị chặn, thuộc $C^{1,2}([0, \infty) \times \mathbb{R}^d)$, và là nghiệm của $\partial_t u = \frac12 \Delta u - V u$ với $u(0, \cdot) = f$.
:::

::: proof
Cố định $T > 0$, và viết $I(t, x) = \int_0^t V(x + B_s) \, ds$ và $F(t, x) = e^{-I(t, x)} f(x + B_t)$, nên $u = \mathbb{E} F$.

*Bước 1: các đạo hàm theo $x$.* Lấy đạo hàm dưới dấu tích phân (@thm:mct-parameter-derivative), ta được $\partial_i I = \int_0^t \partial_i V(x + B_s) \, ds$ và $\partial_{ij} I = \int_0^t \partial_{ij} V(x + B_s) \, ds$. Theo quy tắc tích và quy tắc dây chuyền, $F$, $\partial_i F$ và $\partial_{ij} F$ là các tổng của những tích gồm $e^{-I}$, các tích phân này, cùng $f$ và các đạo hàm của nó tại $x + B_t$. Vậy chúng bị chặn bởi cùng một hằng số với $t \le T$, mọi $x$ và mọi quỹ đạo, và liên tục theo $(t, x)$. Dùng thêm hai lần @thm:mct-parameter-derivative và định lý hội tụ bị trội, ta được $u(t, \cdot) \in C^2$, với $\partial_{ij} u = \mathbb{E} \, \partial_{ij} F$ bị chặn và liên tục theo $(t, x)$.

*Bước 2: một bước của tính Markov.* Lấy $h > 0$ và đặt $Z_h = e^{-I(h, x)}$. Theo @thm:ctm-strong-markov tại thời điểm $h$, quá trình $W_s = B_{h + s} - B_h$ là một chuyển động Brown độc lập với $\mathcal{F}_h$, và $F(t + h, x) = Z_h \, G(x + B_h, W)$ với
$$ G(y, w) = \exp\Big( -\int_0^t V(y + w_s) \, ds \Big) f(y + w_t) . $$
Vì $(Z_h, B_h)$ đo được đối với $\mathcal{F}_h$, định lý Fubini cho phép ta giữ cố định $y$, và $\mathbb{E} \, G(y, W) = u(t, y)$. Vậy
$$ u(t + h, x) = \mathbb{E} \big[ Z_h \, u(t, x + B_h) \big] . $$ {#eq:fkac-markov-step}

*Bước 3: đạo hàm theo $t$.* Đặt $w = \frac12 \Delta u - V u$, một hàm bị chặn và liên tục theo Bước 1, và $q = u(t, \cdot)$. Theo công thức Itô và quy tắc tích, $Z_h \, q(x + B_h) - q(x)$ bằng
$$ \begin{aligned} &\int_0^h Z_s \big( \tfrac12 \Delta q - V q \big)(x + B_s) \, ds \\ &\quad + \int_0^h Z_s \nabla q(x + B_s) \, dB_s , \end{aligned} $$
và tích phân cuối có trung bình $0$. Từ @eq:fkac-markov-step và định lý Fubini,
$$ \begin{aligned} &\frac{u(t + h, x) - u(t, x)}{h} \\ &\qquad = \frac1h \int_0^h \mathbb{E} \big[ Z_s \, w(t, x + B_s) \big] \, ds . \end{aligned} $$
Hàm dưới dấu tích phân bị chặn và dần tới $w(t, x)$, nên đạo hàm phải tại $t$ là $w(t, x)$. Với đạo hàm trái, cũng đẳng thức đó tại $t - h$ có $w(t - h, \cdot)$ dưới dấu tích phân, và $\sup_{s \le h} \lvert Z_s \, w(t - h, x + B_s) - w(t, x) \rvert \to 0$ trên mỗi quỹ đạo, do $w$ liên tục theo cả hai biến. Vậy $\partial_t u = w$ liên tục, $u \in C^{1,2}$, và $u(0, \cdot) = f$.
:::

::: corollary cor:fkac-source (Số hạng nguồn)
Trong bối cảnh của @thm:fkac-feynman-kac, giả sử $g$ liên tục với độ tăng đa thức, và $v$ thỏa mãn cùng các giả thiết như $u$ nhưng với $\partial_t v = \mathcal{L} v - V v + g$ và $v(0, \cdot) = f$. Khi đó
$$ v(t, x) = \mathbb{E}_x \Big[ Z_t \, f(X_t) + \int_0^t Z_s \, g(X_s) \, ds \Big] . $$ {#eq:fkac-source}
:::

::: proof
Trong chứng minh của @thm:fkac-feynman-kac với $v$ thay cho $u$, số hạng theo $ds$ cho đến $\tau$ bây giờ là $-Z_s \, g(X_s)$. Vậy $\mathbb{E}_x[Z_\tau v(\tau, X_\tau)] = v(t, x) - \mathbb{E}_x \int_0^\tau Z_s g(X_s) \, ds$, và $\lvert \int_0^\tau Z_s g(X_s) \, ds \rvert \le e^{ct} C_g \int_0^t (1 + \lvert X_s \rvert^p) \, ds$, trong đó $\lvert g(x) \rvert \le C_g (1 + \lvert x \rvert^p)$, với $p$ là số lớn hơn trong hai số mũ của $g$ và $v$. Vế phải không phụ thuộc vào $R$ hay $\varepsilon$, và trung bình của nó không vượt quá $2 e^{ct} C_g \, t \, e^{Ct/2} h(x)^{1/2}$ theo cận cho mômen trong chứng minh đó. Vậy định lý hội tụ bị trội cho số hạng này, cùng với hai giới hạn như trước cho số hạng kia, cho @eq:fkac-source.
:::

::: example ex:fkac-quadratic (Một thế bậc hai)
Lấy $d = 1$, $X = x + B$, $V(x) = \lambda x^2$ với $\lambda > 0$, và $f = 1$. Ta dự đoán $u(t, x) = \exp(-\frac12 \alpha(t) x^2 - \gamma(t))$ với $\alpha(0) = \gamma(0) = 0$. Khi đó $\partial_t u = (-\frac12 \alpha' x^2 - \gamma') u$ và $\partial_{xx} u = (\alpha^2 x^2 - \alpha) u$, và phương trình $\partial_t u = \frac12 \partial_{xx} u - \lambda x^2 u$ trở thành
$$ \alpha' = 2 \lambda - \alpha^2 , \qquad \gamma' = \tfrac12 \alpha . $$
Với $\kappa = \sqrt{2\lambda}$, các nghiệm là $\alpha = \kappa \tanh(\kappa t)$ và $\gamma = \frac12 \log \cosh(\kappa t)$. Vậy
$$ u(t, x) = (\cosh \kappa t)^{-1/2} \, e^{-\kappa \tanh(\kappa t) \, x^2 / 2} . $$
Hàm $u$ này trơn và bị chặn, nên @thm:fkac-feynman-kac cho
$$ \begin{aligned} \mathbb{E} \exp\Big( -\lambda \int_0^1 B_s^2 \, ds \Big) &= u(1, 0) \\ &= \big( \cosh \sqrt{2 \lambda} \big)^{-1/2} . \end{aligned} $$ {#eq:fkac-quadratic}
Với $\lambda = 1$, giá trị này là $(\cosh \sqrt 2)^{-1/2} = 0.6776$. Với $\lambda = \frac12$, nó là $(\cosh 1)^{-1/2} = 0.8050$, giá trị mà @eq:girs-quadratic đã tìm ra bằng một phép đổi độ đo. Ở đây một phương trình Riccati làm thay việc của định lý Girsanov.

Hàm `FeynmanKacMC` với hạt giống $122$, $10000$ quỹ đạo và $1000$ bước cho $0.6826$ với sai số chuẩn $0.0024$. Hàm `Implicit` trên $[-6, 6]$ với $u = 0$ ở hai đầu, $1200$ khoảng theo $x$ và $2000$ bước theo $t$ cho $0.67760$, cách giá trị đúng không quá $3.5 \cdot 10^{-5}$.
:::

::: algorithm alg:fkac-monte-carlo (Công thức bằng mô phỏng)
Hàm `FeynmanKacMC` chạy lược đồ Euler-Maruyama, cộng $V$ theo công thức hình thang, và lấy trung bình của các trọng số.

```go file=examples/P6/feynmankac/feynmankac.go region=fkmc
x, integral := x0, 0.0
for k := 0; k < n; k++ {
    y := x + b(x)*h + sigma(x)*sq*src.Normal()
    integral += 0.5 * h * (V(x) + V(y))
    x = y
}
w := math.Exp(-integral) * f(x)
```
:::

::: algorithm alg:fkac-implicit (Lược đồ ẩn)
Hàm `Implicit` dùng sai phân trung tâm theo $x$ và quy tắc ẩn $(u^{\text{mới}} - u^{\text{cũ}})/\Delta t = \frac12 D^2 u^{\text{mới}} - V u^{\text{mới}}$ theo $t$. Với $r = \Delta t/(2 \Delta x^2)$, mỗi bước giải một hệ ba đường chéo bằng thuật toán Thomas.

```go file=examples/P6/feynmankac/feynmankac.go region=implicit
for j := 1; j <= m; j++ {
    diag := 1 + 2*r + dt*V(xs[j])
    if j == 1 {
        c[0], d[0] = -r/diag, u[1]/diag
        continue
    }
    den := diag + r*c[j-2]
    c[j-1] = -r / den
    d[j-1] = (u[j] + r*d[j-2]) / den
}
u[m] = d[m-1]
for j := m - 1; j >= 1; j-- {
    u[j] = d[j-1] - c[j-1]*u[j+1]
}
```
:::

Với $V \ge 0$, quy tắc ẩn ổn định với mọi $\Delta t$: tại một điểm $j$ mà ở đó $\lvert u^{\text{mới}}_j \rvert$ lớn nhất, hàng $j$ cho $(1 + 2r) \lvert u^{\text{mới}}_j \rvert \le \lvert u^{\text{cũ}}_j \rvert + 2r \lvert u^{\text{mới}}_j \rvert$, nên $\max_j \lvert u^{\text{mới}}_j \rvert \le \max_j \lvert u^{\text{cũ}}_j \rvert$. Phép mô phỏng dùng được với mọi số chiều, với sai số cỡ $n^{-1/2}$ theo số quỹ đạo $n$. Lưới thì lớn lên nhanh theo số chiều.

::: check chk:fkac-feynman-kac
1. Cho $V = r$ là một hằng số. Kiểm tra rằng $u(t, x) = e^{-rt} P_t f(x)$ là nghiệm của @eq:fkac-fk-equation khi $P_t f$ là nghiệm của @eq:fkac-backward, và rằng @eq:fkac-fk cho cùng hàm đó.
2. Trong @ex:fkac-quadratic, $u(t, x)$ dần tới đâu khi $t \to \infty$? Giải thích giới hạn này bằng cách đọc công thức theo cơ chế giết.
:::
