---
title: Lời giải
source: content/P6-stochastic-calculus/12-feynman-kac/solutions.md
source_hash: "d661015b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fkac-opening
1. $-B$ là một chuyển động Brown, và thời gian nó ở phía trên $0$ là $1 - A_1$, vì $\mathbb{E} \int_0^1 \mathbf{1}\{B_s = 0\} \, ds = 0$ (@thm:fub-fubini). Vậy $A_1$ và $1 - A_1$ có cùng phân phối, và $\mathbb{E} A_1 = \frac12$.
2. Theo phần 1, $\mathbb{P}(A_1 \ge 0.9) = \mathbb{P}(A_1 \le 0.1) = \frac2\pi \arcsin \sqrt{0.1} = 0.2048$. Và $\mathbb{P}(A_1 \le 0.5) = \frac2\pi \cdot \frac\pi4 = \frac12$.
:::

::: answer chk:fkac-generator
1. Ở đây $b = 0$ và $a = \operatorname{diag}(1, x^2)$, nên $\mathcal{L} f = \frac12 f_{xx} + \frac12 x^2 f_{yy}$. Với $f = x^2 y^2$, đó là $y^2 + x^4$.
2. $\mathcal{L} f = 0$, nên @eq:fkac-dynkin sẽ cho $\mathbb{E} B_\tau = 0$, nhưng $B_\tau = 1$. Hàm $f$ không có giá compact, và $\mathbb{E} \tau = \infty$. Cả hai giả thiết đều không được thỏa mãn.
:::

::: answer chk:fkac-backward
1. $P_t f(x) = x^2 + t$, nên $\partial_t P_t f = 1 = P_t \mathcal{L} f$. Hàm $f$ không có giá compact, nhưng công thức vẫn đúng, vì $(x + B_t)^2 - x^2 - t = 2 \int_0^t (x + B_s) \, dB_s$ có trung bình $0$ (@cor:itoi-isometry).
2. Tại $s = t$, $v(s, \cdot) = f$ chỉ liên tục, còn công thức Itô cần $C^{1,2}$. Giới hạn $\varepsilon \to 0$ chỉ dùng tính liên tục của $u$.
:::

::: answer chk:fkac-feynman-kac
1. Nếu $\partial_t w = \mathcal{L} w$ thì $\partial_t (e^{-rt} w) = \mathcal{L}(e^{-rt} w) - r e^{-rt} w$, và $e^{-rt} w(0) = f$. Trung bình @eq:fkac-fk là $\mathbb{E}_x[e^{-rt} f(X_t)] = e^{-rt} P_t f(x)$.
2. $u(t, x)$ xấp xỉ $\sqrt 2 \, e^{-\kappa t/2} e^{-\kappa x^2/2}$ khi $t$ lớn và dần tới $0$. Một quỹ đạo bị giết với tốc độ $\lambda (x + B_s)^2$, và một quỹ đạo Brown không thể ở gần $0$ lâu, nên xác suất sống sót giảm với tốc độ $\kappa/2$.
:::

::: answer chk:fkac-arcsine
1. $A e^{-\beta x} \to 0$ khi $x \to \infty$ và $C e^{\gamma x} \to 0$ khi $x \to -\infty$. Khi xuất phát từ xa về bên phải, $A_t \approx t$ trong một thời gian dài, và phép biến đổi gần với $1/(\alpha + \lambda)$. Khi xuất phát từ xa về bên trái, $A_t \approx 0$ và phép biến đổi gần với $1/\alpha$.
2. $(1 + \lambda)^{-1/2} = 1 - \frac\lambda2 + O(\lambda^2)$. Ở vế trái, $(1 - e^{-\lambda A_t})/\lambda \to A_t$ và không vượt quá $t$, nên số hạng bậc nhất là $-\lambda \int_0^\infty e^{-t} \, \mathbb{E} A_t \, dt = -\lambda \, \mathbb{E} A_1$, nhờ tính co giãn $\mathbb{E} A_t = t \, \mathbb{E} A_1$. Vậy $\mathbb{E} A_1 = \frac12$.
:::

::: answer chk:fkac-dirichlet
1. $\varepsilon = 1$, $\beta = 0$, $R = 1$ và $k = 2$ cho cận $e^4 = 54.6$, lớn hơn $1$ rất nhiều nhưng hữu hạn.
2. $\mathbb{E}_x \tau = (1 - \frac14)/3 = \frac14$ theo @prop:fkac-ball-exit, và $\mathbb{E}_x \lvert X_\tau \rvert^2 = 1 = \frac14 + 3 \cdot \frac14$. Đây là @eq:fkac-dynkin cho $\lvert y \rvert^2$, với $\mathcal{L} \lvert y \rvert^2 = 3$.
:::

::: answer chk:fkac-semigroups
1. Với $Z$ có phân phối chuẩn với trung bình $0$ và phương sai $t$, phép đưa về bình phương đủ cho $\lvert \mathbb{E} e^{i(x + Z)^2} \rvert = (1 + 4t^2)^{-1/4} \exp(-2t x^2/(1 + 4t^2))$, và biểu thức này dần tới $0$ khi $\lvert x \rvert \to \infty$, trong khi $f = 1$ tại các điểm $\sqrt{2\pi k}$. Vậy $\lVert P_t f - f \rVert \ge 1$ với mọi $t > 0$.
2. $b = \mu y$ và $a = \sigma^2 y^2$, nên $\mathcal{L}^* q = -(\mu y q)' + \frac12 (\sigma^2 y^2 q)''$.
:::

::: answer chk:fkac-invariant
1. Phân phối Gibbs là $N(0, I)$. Ở đây $\nabla U(x) = x$, các đạo hàm cấp hai tạo thành $I$ và các đạo hàm cấp ba bằng không, nên cả hai phần của @prop:fkac-gibbs đều áp dụng được.
2. Với $m$ nhỏ, $m \tanh(my/v) \approx m^2 y/v$ là nhỏ, nên độ trôi $y + 2 \, \partial_y \log p$ gần với $-y$. Lúc đầu, phương trình đảo ngược là phương trình Ornstein-Uhlenbeck, vốn giữ $N(0, 1)$ gần như không đổi.
:::

## Bài tập

::: solution exr:fkac-interval-exit
Ở đây $a = 1$. Hàm $u(x) = 1 - x^2$ có $\frac12 u'' = -1$ và $u(\pm 1) = 0$. @thm:fkac-dirichlet với $f = 0$ và $g = 1$ cho $\mathbb{E}_x \tau = 1 - x^2$.
:::

::: solution exr:fkac-hit-first
Ta có $B_\tau \in \{-1, 1\}$. Hàm $u(x) = (1 + x)/2$ có $u'' = 0$, $u(1) = 1$ và $u(-1) = 0$. @thm:fkac-dirichlet với $g = 0$ và $f = \mathbf{1}_{\{1\}}$ trên $\{-1, 1\}$ cho $\mathbb{P}_x(B_\tau = 1) = u(x)$.
:::

::: solution exr:fkac-gbm-generator
$\mathcal{L} f = \mu x f' + \frac12 \sigma^2 x^2 f''$, nên $\mathcal{L} x^p = (\mu p + \frac12 \sigma^2 p (p - 1)) x^p$. Biểu thức này bằng không khi $p = 0$ và khi $p = 1 - 2\mu/\sigma^2$.
:::

::: solution exr:fkac-ou-moments
$X_t = 1 - \int_0^t X_s \, ds + B_t$. Các mômen hữu hạn theo @prop:ssde-moments, nên định lý Fubini cho $m(t) = 1 - \int_0^t m$, và $m = e^{-t}$. Công thức Itô cho $d(X^2) = (1 - 2X^2) \, dt + 2X \, dB$. Tích phân theo $dB$ là một martingale theo @cor:itoi-isometry, nên $s' = 1 - 2s$, $s(0) = 1$, và $s = \frac12 + \frac12 e^{-2t}$. Phương sai là $s - m^2 = (1 - e^{-2t})/2$. Tại $t = 1$: $e^{-1} = 0.3679$ và $(1 - e^{-2})/2 = 0.4323$.
:::

::: solution exr:fkac-exit-laplace
Đặt $\kappa = \sqrt{2\lambda}$ và $v(y) = \cosh(\kappa y)/\cosh \kappa$, khi đó $\frac12 v'' = \lambda v$ và $v(\pm 1) = 1$. Như trong @ex:fkac-exit-laplace, áp dụng phần 2 của @thm:fkac-dynkin cho hàm $e^{-\lambda s} \psi(y) v(y)$ tại $\tau \wedge n$, ta được $\mathbb{E}_x e^{-\lambda (\tau \wedge n)} v(B_{\tau \wedge n}) = v(x)$. Định lý hội tụ bị chặn và $v(B_\tau) = 1$ cho $\mathbb{E}_x e^{-\lambda \tau} = v(x)$.
:::

::: solution exr:fkac-constant-potential
$u = a(t) \cos(kx)$ cho $a' = -(c + \frac12 k^2) a$, $a(0) = 1$, nên $u = e^{-(c + k^2/2) t} \cos(kx)$. Hàm này trơn và bị chặn, nên @thm:fkac-feynman-kac áp dụng được. Tính trực tiếp, $e^{-ct} \, \mathbb{E} \cos(k(x + B_t)) = e^{-ct} \operatorname{Re}(e^{ikx} \, \mathbb{E} e^{ikB_t}) = e^{-ct} e^{-k^2 t/2} \cos(kx)$.
:::

::: solution exr:fkac-quadratic-lambda
Với $u = \exp(-\frac12 \alpha x^2 - \gamma)$, các phương trình của @ex:fkac-quadratic đúng, bây giờ với $\alpha(0) = 2\beta$ và $\gamma(0) = 0$. Đặt $D(t) = \cosh \kappa t + (2\beta/\kappa) \sinh \kappa t$ và $\alpha = D'/D$. Khi đó $D'' = \kappa^2 D$ cho $\alpha' = \kappa^2 - \alpha^2 = 2\lambda - \alpha^2$, và $\alpha(0) = 2\beta$. Từ đó $\gamma = \frac12 \log D$. Vì $D > 0$ và $D' \ge 0$, $u$ trơn với $0 < u \le 1$, và @thm:fkac-feynman-kac cho trung bình $u(1, 0) = D(1)^{-1/2}$.
:::

::: solution exr:fkac-gibbs-1d
Ở đây $b = -U'$ và $a = 2$, nên $\mathcal{L}^* q = (U' q)' + q''$. Nếu biểu thức này bằng $0$ thì $q' + U' q = c$ với một hằng số $c$, và $(e^U q)' = c e^U$. Theo bất đẳng thức Cauchy-Schwarz, $n^2 \le \int_{-n}^0 e^U \int_{-n}^0 e^{-U} \le Z \int_{-n}^0 e^U$, nên $\int_{-\infty}^0 e^U = \infty$, và tương tự $\int_0^\infty e^U = \infty$. Nếu $c > 0$ thì $e^{U(x)} q(x) = e^{U(0)} q(0) - c \int_x^0 e^U$ âm với $x$ gần $-\infty$. Nếu $c < 0$, điều tương tự xảy ra với $x$ lớn. Vậy $c = 0$ và $q$ là một bội của $e^{-U}$. Mật độ xác suất duy nhất trong số đó là $e^{-U}/Z$.
:::

::: solution exr:fkac-ou-fokker-planck
Đặt $z = y - m$, nên $\log p = -\frac12 \log(2\pi v) - z^2/(2v)$. Với $m' = -m$ và $v' = 1 - 2v$, ta có
$$ \begin{aligned} \frac{\partial_t p}{p} &= -\frac{v'}{2v} + \frac{z m'}{v} + \frac{z^2 v'}{2 v^2} \\ &= 1 - \frac{1}{2v} - \frac{m z}{v} + \frac{z^2}{2v^2} - \frac{z^2}{v} . \end{aligned} $$
Ngoài ra $\partial_y p = -(z/v) p$ và $\partial_{yy} p = (z^2/v^2 - 1/v) p$. Vậy $\partial_y (y p) = (1 - yz/v) p$ với $yz = z^2 + mz$. Tổng $\partial_y(yp) + \frac12 \partial_{yy} p$ là $p$ nhân với cùng biểu thức đó.
:::

::: solution exr:fkac-ou-feller
Ở đây $P_t f(x) = \mathbb{E} f(e^{-t} x + \sqrt{v} N)$ với $v = (1 - e^{-2t})/2$ và $N$ chuẩn tắc. Lấy $f \in C_0$. Theo định lý hội tụ bị trội, $P_t f$ liên tục, và $P_t f(x) \to 0$ khi $\lvert x \rvert \to \infty$. Để chứng minh tính liên tục mạnh, lấy $\varepsilon > 0$, $t \le 1$, và $R$ sao cho $\lvert f \rvert \le \varepsilon$ ở ngoài $[-R, R]$. Với $\lvert x \rvert \ge R'$ và $R'$ lớn, ta có $\mathbb{P}(\lvert e^{-t} x + \sqrt v N \rvert < R) \le \varepsilon$, nên $\lvert P_t f(x) - f(x) \rvert \le (2 + \lVert f \rVert) \varepsilon$. Với $\lvert x \rvert < R'$, ta có $\lvert P_t f(x) - f(x) \rvert \le \mathbb{E} \, \omega(t R' + \sqrt{v} \lvert N \rvert)$, trong đó $\omega \le 2 \lVert f \rVert$ là môđun liên tục của $f$, và vế phải dần tới $0$ theo định lý hội tụ bị trội.
:::

::: solution exr:fkac-arcsine-transform
Theo @thm:fub-fubini, vế trái là $\mathbb{E} \int_0^\infty e^{-(\alpha + \lambda A) t} \, dt = \mathbb{E} (\alpha + \lambda A)^{-1}$. Với $a = \sin^2 \theta$ rồi $w = \tan \theta$, ta có
$$ \begin{aligned} &\int_0^1 \frac{da}{\pi \sqrt{a(1 - a)} \, (\alpha + \lambda a)} \\ &\qquad = \frac2\pi \int_0^{\pi/2} \frac{d\theta}{\alpha + \lambda \sin^2 \theta} \\ &\qquad = \frac2\pi \int_0^\infty \frac{dw}{\alpha + (\alpha + \lambda) w^2} , \end{aligned} $$
và tích phân cuối là $\frac{\pi}{2} (\alpha (\alpha + \lambda))^{-1/2}$.
:::

::: solution exr:fkac-ou-reversal
Theo @prop:ssde-ou với $\theta = 1$ và $\sigma = \sqrt 2$, phân phối $N(0, 1)$ được giữ nguyên, nên $p_t$ là mật độ chuẩn tắc $\varphi$ với mọi $t$. Các giả thiết của @thm:fkac-time-reversal được thỏa mãn, vì $\varphi$ và $\varphi'$ bị chặn và khả tích. Với $a = 2$, @eq:fkac-reversed-drift là $x + 2 \varphi'(x)/\varphi(x) = -x$. Vậy $dY = -Y \, ds + \sqrt 2 \, dW$. Với $s \le t$, @eq:ssde-ou cho $\mathbb{E} X_s X_t = e^{-(t - s)} \mathbb{E} X_s^2 = e^{-\lvert t - s \rvert}$. Hiệp phương sai này không đổi qua $s \mapsto T - s$, và một quá trình Gauss được xác định bởi trung bình và hiệp phương sai của nó.
:::

::: solution exr:fkac-source
Công thức @eq:fkac-source với $Z_s = e^{-rs}$ cho
$$ \begin{aligned} v(t, x) &= \int_0^t e^{-rs} (x^2 + s) \, ds \\ &= \frac{x^2 (1 - e^{-rt})}{r} + \frac{1 - (1 + rt) e^{-rt}}{r^2} . \end{aligned} $$
Khi đó $\partial_t v = (x^2 + t) e^{-rt}$, $\frac12 \partial_{xx} v = (1 - e^{-rt})/r$, và $\frac12 \partial_{xx} v - r v + x^2$ cũng bằng $\partial_t v$. Vậy $v$ là nghiệm của phương trình với độ tăng bậc hai, và @cor:fkac-source cho thấy nó là nghiệm duy nhất như vậy. Khi $t \to \infty$, ta có $v \to x^2/r + 1/r^2$.
:::

::: solution exr:fkac-drift-exit
Ở đây $\mathcal{L} u = \frac12 u'' + \mu u'$. Nghiệm của $\mathcal{L} u = -1$ với $u(0) = u(a) = 0$ là
$$ u(x) = \frac{a}{\mu} \cdot \frac{1 - e^{-2\mu x}}{1 - e^{-2\mu a}} - \frac{x}{\mu} , $$
vì $-x/\mu$ là nghiệm của phương trình này, còn $1$ và $e^{-2\mu x}$ là nghiệm của $\mathcal{L} u = 0$. @thm:fkac-dirichlet cho $\mathbb{E}_x \tau = u(x)$. Khi $\mu \to 0$, ta có $(1 - e^{-2\mu x})/(1 - e^{-2\mu a}) = (x/a)(1 + \mu (a - x) + O(\mu^2))$, nên $u(x) \to x(a - x)$.
:::

::: solution exr:fkac-poisson-kernel
Theo @prop:ctm-hitting-times, $B_\tau = e^{i\Theta}$ nằm trên đường tròn. Với $z = x_1 + i x_2$ và $n \ge 1$, các đa thức $\operatorname{Re} z^n$ và $\operatorname{Im} z^n$ điều hòa và bằng $\cos nt$ và $\sin nt$ tại $e^{it}$. @thm:fkac-dirichlet cho $\mathbb{E}_x \cos n\Theta = r^n \cos n\theta$ và $\mathbb{E}_x \sin n\Theta = r^n \sin n\theta$. Các chuỗi hình học cho
$$ \begin{aligned} &\sum_{n \in \mathbb{Z}} r^{\lvert n \rvert} e^{ins} \\ &\qquad = \frac{1}{1 - r e^{is}} + \frac{r e^{-is}}{1 - r e^{-is}} \\ &\qquad = \frac{1 - r^2}{1 - 2r \cos s + r^2} , \end{aligned} $$
với sự hội tụ đều theo $s$. Vậy mật độ đã nêu cho cùng các trung bình của $1$, $\cos nt$ và $\sin nt$, do đó của mọi đa thức lượng giác, và theo @cor:sw-trigonometric, của mọi hàm liên tục trên đường tròn. Có các hàm liên tục giảm dần tới hàm chỉ thị của các góc trong $[a, b]$, $0 \le a \le b < 2\pi$, nên hai phân phối trùng nhau trên các khoảng này, vốn là một hệ $\pi$, và @thm:salg-pi-lambda cho sự bằng nhau.
:::

::: solution exr:fkac-reversal-score
Viết $p_t = (2\pi v)^{-1/2} e^{-(y^2 + m^2)/(2v)} \cosh(m y/v)$. Khi đó $\partial_y \log p_t = -y/v + (m/v) \tanh(my/v)$. Trên $[t_0, T]$, $p_t$ và $\partial_y p_t$ bị chặn, nên @thm:fkac-time-reversal áp dụng được. Phân phối của $Y_s$ là phân phối của $X_{T - s}$, và nó dần tới phân phối của $X_0$ khi $s \uparrow T$. Với $y > 0$, khi $t \downarrow 0$, ta có $m \to 1$ và $my/v \to \infty$, nên $v \, \partial_y \log p_t(y) \to 1 - y$. Vì $v \sim 2t$, độ trôi đảo ngược tại $t = T - s$ gần với $(1 - y)/(T - s)$ khi $y > 0$ và gần với $(-1 - y)/(T - s)$ khi $y < 0$. Đây là độ trôi của một cầu Brown tới $\pm 1$: nó ghim mỗi hạt vào điểm ở cùng phía với hạt.
:::

::: solution exr:fkac-compute
Hàm `FeynmanKacMC` cho $0.6728$, $0.6826$ và $0.6799$ với $250$, $1000$ và $4000$ bước, mỗi giá trị có sai số chuẩn $0.0024$. Các sai số $-0.0048$, $0.0051$ và $0.0023$ không vượt quá khoảng hai sai số chuẩn, nên chúng chủ yếu là nhiễu: quỹ đạo là đúng tại các điểm lưới, và chỉ công thức hình thang thêm vào một độ chệch. Hàm `Implicit` cho $0.677696$, $0.677603$ và $0.677580$ với $500$, $2000$ và $8000$ bước. Các sai số $1.3 \cdot 10^{-4}$, $3.5 \cdot 10^{-5}$ và $1.2 \cdot 10^{-5}$ là độ chệch. Chúng giảm $3$ hoặc $4$ lần khi số bước tăng $4$ lần, như một sai số cỡ $\Delta t$ phải giảm, cho đến khi sai số của lưới theo $x$ chiếm phần chính.
:::

::: solution exr:fkac-lean
Các bổ đề cho các đạo hàm $-(x/t) \, p$ và $(x^2/t^2 - 1/t) \, p$ theo $x$ và $(x^2/(2t^2) - 1/(2t)) \, p$ theo $t$. Trong `heat_dt`, $t$ được viết qua $S = \sqrt{2\pi t}$ để `field_simp` có thể khử căn bậc hai.

```lean
import Mathlib

open Real

/-- The heat kernel `p(t, x) = exp(-x^2/(2t)) / sqrt(2 π t)`. -/
noncomputable def heat (t x : ℝ) : ℝ := exp (-x ^ 2 / (2 * t)) / sqrt (2 * π * t)

lemma heat_dx (t y : ℝ) (ht : 0 < t) :
    HasDerivAt (fun z => heat t z) (-(y / t) * heat t y) y := by
  have h1 : HasDerivAt (fun z : ℝ => -z ^ 2 / (2 * t)) (-(2 * y) / (2 * t)) y := by
    have h := ((hasDerivAt_pow 2 y).neg).div_const (2 * t)
    convert h using 1
    simp
  have h2 := h1.exp.div_const (sqrt (2 * π * t))
  unfold heat
  convert h2 using 1
  field_simp

lemma heat_deriv_x (t : ℝ) (ht : 0 < t) :
    deriv (fun z => heat t z) = fun y => -(y / t) * heat t y := by
  funext y
  exact (heat_dx t y ht).deriv

lemma heat_dxx (t x : ℝ) (ht : 0 < t) :
    HasDerivAt (deriv (fun z => heat t z)) ((x ^ 2 / t ^ 2 - 1 / t) * heat t x) x := by
  rw [heat_deriv_x t ht]
  have h1 : HasDerivAt (fun y : ℝ => -(y / t)) (-(1 / t)) x :=
    ((hasDerivAt_id' x).div_const t).neg
  have h : HasDerivAt (fun y : ℝ => -(y / t) * heat t y)
      (-(1 / t) * heat t x + -(x / t) * (-(x / t) * heat t x)) x :=
    h1.mul (heat_dx t x ht)
  convert h using 1
  ring

lemma heat_dt (t x : ℝ) (ht : 0 < t) :
    HasDerivAt (fun s => heat s x) ((x ^ 2 / (2 * t ^ 2) - 1 / (2 * t)) * heat t x) t := by
  have hpos : 0 < 2 * π * t := by positivity
  have hne : sqrt (2 * π * t) ≠ 0 := (sqrt_pos.mpr hpos).ne'
  have h2t : (2 : ℝ) * t ≠ 0 := mul_ne_zero two_ne_zero ht.ne'
  have hs : HasDerivAt (fun s : ℝ => 2 * π * s) (2 * π * 1) t :=
    (hasDerivAt_id' t).const_mul (2 * π)
  have hsq : HasDerivAt (fun s : ℝ => sqrt (2 * π * s))
      (2 * π * 1 / (2 * sqrt (2 * π * t))) t := hs.sqrt hpos.ne'
  have hq : HasDerivAt (fun s : ℝ => -x ^ 2 / (2 * s))
      ((0 * (2 * t) - -x ^ 2 * (2 * 1)) / (2 * t) ^ 2) t :=
    (hasDerivAt_const t (-x ^ 2)).div ((hasDerivAt_id' t).const_mul 2) h2t
  have key : HasDerivAt (fun s => heat s x)
      ((exp (-x ^ 2 / (2 * t)) * ((0 * (2 * t) - -x ^ 2 * (2 * 1)) / (2 * t) ^ 2)
          * sqrt (2 * π * t)
        - exp (-x ^ 2 / (2 * t)) * (2 * π * 1 / (2 * sqrt (2 * π * t))))
        / sqrt (2 * π * t) ^ 2) t :=
    hq.exp.div hsq hne
  convert key using 1
  have hS : sqrt (2 * π * t) ^ 2 = 2 * π * t := sq_sqrt hpos.le
  unfold heat
  generalize exp (-x ^ 2 / (2 * t)) = E
  generalize sqrt (2 * π * t) = S at hS hne ⊢
  have hπ : π ≠ 0 := pi_ne_zero
  have ht' : t = S ^ 2 / (2 * π) := by
    rw [eq_div_iff (mul_ne_zero two_ne_zero hπ)]
    linear_combination (-1 : ℝ) * hS
  subst ht'
  field_simp
  ring

/-- The heat kernel solves `∂_t p = (1/2) ∂_xx p` for `t > 0`. -/
theorem heat_equation (t x : ℝ) (ht : 0 < t) :
    deriv (fun s => heat s x) t = (1 / 2) * deriv (deriv (fun z => heat t z)) x := by
  rw [(heat_dt t x ht).deriv, (heat_dxx t x ht).deriv]
  ring
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
