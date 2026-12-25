---
title: "Lời giải"
source: content/C6-signal-processing/06-time-frequency/solutions.md
source_hash: "8ae4bd85"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tfrq-opening
1. Với $r(t) = f(-t)$ ta có $\hat r(\xi) = \hat f(-\xi)$. Vậy các môđun chỉ trùng nhau nếu $|\hat f(-\xi)| = |\hat f(\xi)|$. Điều này đúng với $f$ thực nhưng không đúng với mọi $f$ phức.
2. Biến đổi của tín hiệu thứ hai bằng $(-1)^k$ lần biến đổi của tín hiệu thứ nhất, nên các môđun bằng nhau.
3. $\frac{1}{\sqrt{4000}} = 0.0158$ s, khoảng $16$ ms.
:::

::: answer chk:tfrq-stft
1. $\lVert f \rVert^2 \lVert g \rVert^2 = 4$.
2. Hai cửa sổ trực giao, với $\langle g, h \rangle = 0$, chẳng hạn một cửa sổ chẵn và một cửa sổ lẻ.
3. $\frac{1}{4\pi \cdot 0.005} = 15.9$ Hz.
:::

::: answer chk:tfrq-discrete
1. $8$ đoạn, mỗi đoạn $4$ số, tức là $32$.
2. Có, với $C = 1$. Nhưng các đoạn không chồng lên nhau, nên một thay đổi trong bảng gây ra bước nhảy ở biên của các đoạn.
3. $\Phi(-x) = -\Phi x$ có cùng các môđun như $\Phi x$.
:::

::: answer chk:tfrq-frames
1. Có. Tổng các bình phương là $2x^2 + y^2$, nên các cận tốt nhất là $1$ và $2$, và khung không chặt.
2. $\tilde\varphi_n = \frac12 \varphi_n$.
3. Thừa số là $\frac{11 - 9}{11 + 9} = \frac{1}{10}$, nên cần $6$ bước.
:::

::: answer chk:tfrq-gabor
1. Ba cửa sổ đã dời chồng lên nhau tại mỗi vị trí, nên $G = 3$. Khung là chặt với $A = \frac3b$.
2. $200$ thời điểm và $2$ tần số, nên khoảng $400$. Ở đây $ab = \frac12$, và hộp có diện tích $200$.
3. Không có khoảng bị chặn nào mà hàm Gauss bằng $0$ ở ngoài khoảng đó.
:::

::: answer chk:tfrq-balian-low
1. $\frac{100}{\pi^2} = 10.13$, vì $\sin 200\pi = 0$.
2. Ở đó $ab = \frac12$, và hệ là một khung chặt nhưng không phải là một cơ sở trực chuẩn.
3. Trong đẳng thức Parseval cho $\langle u, v \rangle$.
:::

::: answer chk:tfrq-mdct
1. $w[0] = w[1]$ và $2w[0]^2 = 1$, nên $w[0] = \pm\frac{1}{\sqrt2}$.
2. $(M + 1) N$. Phần thừa $N$ đến từ hai đầu.
3. Năng lượng bị bỏ là $478 - 7.072^2 - 20.038^2 = 26.5$, nên chuẩn là $5.14$.
:::

::: answer chk:tfrq-chirp
1. $f = \frac12 \cos(2\pi \cdot 105 t) + \frac12 \cos(2\pi \cdot 95 t)$, nên $f_+ = \cos(10\pi t) \, e^{200\pi i t}$. Tần số tức thời là $100$ Hz ở mọi nơi có $\cos(10\pi t) \ne 0$.
2. Với cửa sổ Gauss có $\sigma = \frac{1}{\sqrt{400\pi}} = 28.2$ ms.
3. Tích dưới dấu tích phân ứng với $u$ là $e^{2\pi i \xi_0 s}$ nhân với tích ứng với $f$ tại $x - x_0$. Thừa số này dời $\xi$ đến $\xi - \xi_0$.
:::

## Lời giải

::: solution exr:tfrq-count
Đoạn $m$ kết thúc ở mẫu $64m + 255$, và số này không được vượt quá $7999$. Vậy $m \le 121$, và có $122$ đoạn. Các tần số cách nhau $\frac{8000}{256} = 31.25$ Hz.
:::

::: solution exr:tfrq-tone-window
Ở đây $d = 10$ Hz, nên @eq:tfrq-tones đòi hỏi $\sigma > \frac{1}{20\pi} = 15.9$ ms. Tại giới hạn này độ phân tán theo tần số là $\frac{1}{4\pi\sigma} = 5$ Hz, một nửa khoảng cách giữa hai âm thuần. Hộp có các nửa cạnh $15.9$ ms và $5$ Hz.
:::

::: solution exr:tfrq-mercedes
Các hệ số của $f = (x, y)$ là $x$ và $-\frac x2 \pm \frac{\sqrt3}{2} y$. Các bình phương của hai hệ số cuối cộng lại bằng $\frac{x^2}{2} + \frac{3y^2}{2}$, nên tổng của cả ba bình phương là $\frac32 (x^2 + y^2)$. Với $f = (2, 1)$ các hệ số là $2$ và $-1 \pm \frac{\sqrt3}{2}$, và theo @eq:tfrq-tight
$$ (2, 1) = \frac43 \varphi_1 + \frac{\sqrt3 - 2}{3} \varphi_2 - \frac{\sqrt3 + 2}{3} \varphi_3 . $$
Kiểm tra: thành phần thứ nhất là $\frac43 + \frac{2}{3} = 2$, và thành phần thứ hai là $\frac{\sqrt3}{2} \cdot \frac{2\sqrt3}{3} = 1$.
:::

::: solution exr:tfrq-overlap-add
Biến đổi rời rạc ngược cho $x_m[j] = x[j + mH] \, w[j]$ với $0 \le j < N$, và cả hai vế bằng $0$ với các $j$ khác. Với $j = n - mH$,
$$ \sum_{m} v[n - mH] \, x_m[n - mH] = \sum_{m} v[n - mH] \, w[n - mH] \, x[n] = C \, x[n] . $$
Với $H > N$, có những $n$ không nằm trong đoạn nào. Khi đó tổng @eq:tfrq-cola bằng $0$ tại đó, nên điều kiện với $C \ne 0$ đã buộc $H \le N$.
:::

::: solution exr:tfrq-hann-third
Tại mỗi vị trí có ba cửa sổ chồng lên nhau, với các góc $\alpha_j = \theta + \frac{2\pi j}{3}$, $j = 0, 1, 2$. Tổng của các $\cos \alpha_j$ và tổng của các $\cos 2\alpha_j$ là $0$, vì các số $e^{2\pi i j/3}$ và các số $e^{4\pi i j/3}$ đều có tổng bằng $0$. Vậy tổng của các cửa sổ là $3 \cdot \frac12 = \frac32$, và theo @eq:tfrq-hann-square tổng các bình phương là $3 \cdot \frac38 = \frac98$. Với $H = \frac N2$ các góc là $\theta$ và $\theta + \pi$. Tổng của các cửa sổ vẫn là hằng số, bằng $1$, nhưng các số hạng $\cos 2\alpha_j$ không triệt tiêu nhau, và tổng các bình phương là $\frac34 + \frac14 \cos 2\theta$.
:::

::: solution exr:tfrq-three-vectors
Tổng các bình phương là $x^2 + (x + y)^2 + (x - y)^2 = 3x^2 + 2y^2$. Vậy $\Phi^* \Phi$ là ma trận chéo với các phần tử $3$ và $2$. Các cận tốt nhất là $2$ và $3$, và khung đối ngẫu là $(\frac13, 0)$, $(\frac13, \frac12)$, $(\frac13, -\frac12)$.
:::

::: solution exr:tfrq-triangle-window
Giá có độ dài $2 = \frac1b$. Với $0 \le t \le 1$ các cửa sổ tại $0$ và $1$ khác không, nên $G(t) = (1 - t)^2 + t^2$, được nối dài với chu kỳ $1$. Nó nằm giữa $\frac12$ (tại $t = \frac12$) và $1$. Vậy các cận tốt nhất là $A = \frac{1}{2b} = 1$ và $B = \frac1b = 2$. Cửa sổ đối ngẫu là $\tilde g = \frac{g}{2G}$, tức là $\frac{1 - |t|}{2(1 - |t|)^2 + 2t^2}$ với $|t| \le 1$.
:::

::: solution exr:tfrq-density
Theo định lý Tonelli $\int_0^a G(t) \, dt = \sum_n \int_0^a |g(t - na)|^2 \, dt = \lVert g \rVert^2$. Định lý cho $bA \le G \le bB$ hầu khắp nơi, và lấy tích phân trên $[0, a]$ ta được $abA \le \lVert g \rVert^2 \le abB$. Với một cơ sở trực chuẩn $A = B = 1$ và $\lVert g \rVert = 1$, nên $ab = 1$.
:::

::: solution exr:tfrq-envelope
Ta có $\hat f(\xi) = \frac12 \hat u(\xi - \nu) + \frac12 \hat u(\xi + \nu)$. Với $\xi > 0$ số hạng thứ hai bằng $0$, vì $\xi + \nu > \nu$. Với $\xi < 0$ số hạng thứ nhất bằng $0$. Vậy biến đổi của $f_+$, bằng $2\hat f(\xi)$ với $\xi > 0$ và bằng $0$ với $\xi < 0$, là $\hat u(\xi - \nu)$ hầu khắp nơi. Đây là biến đổi của $u(t) e^{2\pi i \nu t}$. Vì $u$ thực và trơn, @eq:tfrq-instantaneous cho $\nu_f(t) = \nu$ ở mọi nơi có $u(t) \ne 0$.
:::

::: solution exr:tfrq-sine-window
Với $\alpha_n = \frac{\pi(n + 1/2)}{2N}$ ta có $\alpha_{2N-1-n} = \pi - \alpha_n$, nên $w[2N - 1 - n] = w[n]$. Ngoài ra $\alpha_{n+N} = \alpha_n + \frac\pi2$, nên $w[n + N] = \cos \alpha_n$, và các bình phương cộng lại bằng $1$.

Trong trường hợp tổng quát, đặt $w[n] = \sin \beta[n]$ với $0 \le n < N$ và nối dài nó theo tính đối xứng. Khi đó $w[n + N] = w[N - 1 - n] = \sin \beta[N - 1 - n]$. Theo điều kiện trên $\beta$, giá trị này là $\cos \beta[n]$, và các bình phương cộng lại bằng $1$. Các số $\beta[n] = \alpha_n$ cho cửa sổ sin.
:::

::: solution exr:tfrq-frame-algorithm
Cho $T = \Phi^* \Phi$, $R = I - \frac{2}{A + B} T$ và $\rho = \frac{B - A}{B + A}$. Vì $h = Tu$, một bước cho $u - u_{k+1} = u - u_k - \frac{2}{A + B} T(u - u_k) = R (u - u_k)$. Theo @eq:tfrq-frame, $\langle f, Rf \rangle$ nằm giữa $(1 - \frac{2B}{A + B}) \lVert f \rVert^2 = -\rho \lVert f \rVert^2$ và $\rho \lVert f \rVert^2$. Toán tử $R$ tự liên hợp, nên $\lVert R \rVert \le \rho$ theo @prop:sptr-numerical-norm. Với $u_0 = 0$ ta được $\lVert u - u_K \rVert = \lVert R^K u \rVert \le \rho^K \lVert u \rVert$. Với một khung chặt có $A = B$ ta có $\rho = 0$, và một bước cho kết quả chính xác. Nếu một bước cho kết quả chính xác với mọi $h$ thì $R = 0$, nên $T = \frac{A + B}{2} I$, và khung là chặt.
:::

::: solution exr:tfrq-chirp
Theo @eq:tfrq-chirp-stft, với $\eta = \xi - cx$, $|V_{g_\sigma} f| = (2\pi\sigma^2)^{-1/4} |\hat k(\eta)|$ với $k(s) = e^{-\pi z s^2}$ và $z = \frac{1}{4\pi\sigma^2} - ic$. Theo @exr:tdis-chirp $\hat k(\eta) = z^{-1/2} e^{-\pi \eta^2/z}$, nên $|\hat k(\eta)|^2$ là một bội của $e^{-2\pi \eta^2 \operatorname{Re}(1/z)}$. Với $p = \frac{1}{4\pi\sigma^2}$ ta có $\operatorname{Re} \frac1z = \frac{p}{p^2 + c^2}$. Đây là một hàm có dạng mật độ chuẩn với phương sai
$$ \frac{1}{4\pi \operatorname{Re}(1/z)} = \frac{p}{4\pi} + \frac{c^2}{4\pi p} = \frac{1}{16\pi^2\sigma^2} + c^2 \sigma^2 . $$
Tích phân của nó theo $\eta$ là $\int |g_\sigma|^2 = 1$ theo định lý Plancherel, nên nó chính là mật độ đó.

Tại một $\xi$ cố định, biến $\eta = \xi - cx$ có hệ số góc $-c$ theo $x$. Vậy độ lệch chuẩn theo $x$ bằng độ lệch chuẩn của đường gờ chia cho $|c|$, tức căn bậc hai của $\frac{1}{16\pi^2 c^2 \sigma^2} + \sigma^2$. Nó nhỏ nhất với cùng $\sigma^2 = \frac{1}{4\pi|c|}$, và giá trị nhỏ nhất là $\frac{1}{\sqrt{2\pi|c|}}$.
:::

::: solution exr:tfrq-marginals
Cố định $x$. Hàm $k(s) = f(x + \frac s2) \overline{f(x - \frac s2)}$ nằm trong $\mathcal{S}(\mathbb{R})$, và $W_f(x, \cdot) = \hat k$. Theo định lý nghịch đảo (@thm:ftr-inversion) $\int \hat k(\eta) \, d\eta = k(0) = |f(x)|^2$.

Với phân phối biên thứ hai, đặt $u = y + \frac s2$, $v = y - \frac s2$ trong tích phân kép theo $y$ và $s$. Định thức có giá trị tuyệt đối $1$, và $s = u - v$. Tích phân của $|f(u)| |f(v)|$ hữu hạn, nên theo định lý Fubini
$$ \int_{\mathbb{R}} W_f(y, \xi) \, dy = \iint f(u) \, \overline{f(v)} \, e^{-2\pi i (u - v) \xi} \, du \, dv = \hat f(\xi) \, \overline{\hat f(\xi)} . $$
Lấy tích phân của phân phối biên thứ nhất theo $x$ ta được $\lVert f \rVert^2$.
:::

::: solution exr:tfrq-unit-tight
Cho $e_1, \dots, e_d$ là cơ sở chính tắc. Công thức của khung với mỗi $e_i$ cho $Ad = \sum_i \sum_j |\langle \varphi_j, e_i \rangle|^2 = \sum_j \lVert \varphi_j \rVert^2 = n$. Với $f = \varphi_i$ nó cho $\sum_j |\langle \varphi_j, \varphi_i \rangle|^2 = \frac nd$, và tổng theo $i$ là $\frac{n^2}{d}$.

Tổng quát, cho $T = \Phi^* \Phi$ có các trị riêng $\lambda_1, \dots, \lambda_d \ge 0$. Khi đó $\sum_i \lambda_i = \operatorname{tr} T = \operatorname{tr} \Phi\Phi^* = n$, và $\sum_{i, j} |\langle \varphi_i, \varphi_j \rangle|^2 = \operatorname{tr} (\Phi\Phi^*)^2 = \operatorname{tr} T^2 = \sum_i \lambda_i^2$. Theo bất đẳng thức Cauchy-Schwarz số này ít nhất là $\frac1d \big( \sum_i \lambda_i \big)^2 = \frac{n^2}{d}$. Dấu bằng xảy ra đúng khi mọi $\lambda_i$ bằng nhau, tức là với các khung chặt.
:::

::: hint exr:tfrq-painless-report
Lấy $g(t) = \sin \big( \frac\pi2 \nu(\frac t\lambda) \big)$ với $t \le a$ và $g(t) = \cos \big( \frac\pi2 \nu(\frac{t - a}{\lambda}) \big)$ với $t \ge a$. Vì $\lambda \le a$, nhiều nhất hai cửa sổ đã dời chồng lên nhau tại mỗi vị trí, và ở đó các bình phương là $\sin^2$ và $\cos^2$ của cùng một góc. Vậy $G = 1$ và $A = \frac1b$. Gần $t = \lambda$ và gần $t = a$ cửa sổ không đổi vì $\nu$ không đổi, nên các phần nối với nhau một cách trơn. Khi $ab \to 1$, $\lambda \to 0$, hai sườn trở nên dốc, và cửa sổ dần tới một hàm hộp.
:::

::: hint exr:tfrq-hudson
1. Với $g$ này hàm $W_g$ dương khắp nơi. Nếu $W_f \ge 0$ và không xảy ra trường hợp $W_f$ bằng $0$ hầu khắp nơi thì vế phải của @eq:tfrq-smoothing dương.
2. Hoàn thành bình phương: $V_g f(x, \xi) = e^{-\pi x^2} F(x - i\xi)$. Cùng với bất đẳng thức Cauchy-Schwarz, điều này cho $|F(z)| \le C e^{\pi (\operatorname{Re} z)^2}$, nên cấp không quá $2$.
3. Một hàm nguyên không có không điểm và có cấp không quá $2$ là $e^q$ với một đa thức $q$ có bậc không quá $2$. Trên trục ảo, $F(-i\xi)$ là biến đổi của $f(t) e^{-\pi t^2}$, nên nó dần tới $0$ khi $|\xi| \to \infty$. Do đó $q(-i\xi)$ có phần bậc hai với phần thực âm. Biến đổi ngược cho thấy $f(t) e^{-\pi t^2}$ là một hàm Gauss, và $f \in L^2(\mathbb{R})$ cho $\operatorname{Re} \alpha > 0$.
:::

::: solution exr:tfrq-compute
Kết quả phụ thuộc vào các số ngẫu nhiên. Với bộ sinh $s \leftarrow 1664525 s + 1013904223 \bmod 2^{32}$, các giá trị $\frac{s}{2^{31}} - 1$ và các hạt giống $1, \dots, 10$, các phép kiểm thử của gói `timefreq` cho
$$ 0.0062, \ 0.1357, \ 0.1831, \ 0.0014, \ 0.1600, \ 0.2531, \ 0.1978, \ 0.2511, \ 0.2336, \ 0.0017 . $$
Các lần chạy với các hạt giống $1$, $4$ và $10$ tiến gần $\pm x$, và bảy lần còn lại dừng ở một bản ghi sai. Trong mọi lần chạy sai số không bao giờ tăng.
:::

::: solution exr:tfrq-lean
Bình phương của $\sqrt3$ là $3$, và phần còn lại là một hằng đẳng thức đa thức.

```lean
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.LinearCombination

example (x y : ℝ) :
    x ^ 2 + (-x / 2 + √3 / 2 * y) ^ 2 + (-x / 2 - √3 / 2 * y) ^ 2
      = 3 / 2 * (x ^ 2 + y ^ 2) := by
  have h : √3 ^ 2 = (3 : ℝ) := Real.sq_sqrt (by norm_num)
  linear_combination y ^ 2 / 2 * h
```
:::
