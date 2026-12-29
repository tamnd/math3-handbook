---
title: "Các hàm bị chặn có đuôi nhỏ"
source: content/D9-boolean-functions/09-invariance-principle/08-gsip-bounded.md
source_hash: "84b3af07"
translator: agent
reviewed_by: ""
---

Chương 10 thay các biến Gauss vào dạng đa tuyến tính của một hàm $f$ trên hình lập phương có giá trị trong $[0, 1]$. Theo @eq:gsip-multilinear, việc này giữ nguyên độ ổn định với nhiễu, nhưng các giá trị có thể ra khỏi $[0, 1]$. Với hàm đa số của ba bit, $\frac{1}{2}(G_1 + G_2 + G_3) - \frac{1}{2} G_1 G_2 G_3$ nhận mọi giá trị thực. Mục này chỉ ra rằng, sau khi thêm một chút nhiễu và nếu các độ ảnh hưởng nhỏ, các giá trị vẫn ở gần khoảng đó theo trung bình bình phương. Một chút nhiễu làm cho phần bậc cao nhỏ, để thừa số $9^k$ vẫn nằm trong tầm kiểm soát. Hàm thử ở đây là bình phương của khoảng cách tới khoảng đó, và đạo hàm cấp hai của nó có bước nhảy. Một phép làm trơn Gauss như trong @sec:gsip-tests khắc phục điều này.

## Bình phương của khoảng cách

Cho $a < b$ và đặt $\zeta(s) = \operatorname{dist}(s, [a, b])^2 = (s - b)_+^2 + (a - s)_+^2$, trong đó $v_+ = \max(v, 0)$. Hàm $\zeta$ lồi và bằng $0$ trên $[a, b]$, và $\zeta'(s) = 2 (s - b)_+ - 2 (a - s)_+$ Lipschitz với hằng số $2$. Vậy với mọi $s$ và $h$,
$$ 0 \le \zeta(s + h) - \zeta(s) - \zeta'(s) \, h = \int_0^h \big( \zeta'(s + v) - \zeta'(s) \big) \, dv \le h^2 . $$ {#eq:gsip-zeta-taylor}
Khoảng cách tới $[a, b]$ thay đổi không quá $\lvert h \rvert$ khi $s$ dịch chuyển một đoạn $h$. Bình phương lên và dùng $2 v w \le v^2 + w^2$, ta được
$$ \zeta(s + h) \le 2 \zeta(s) + 2 h^2 . $$ {#eq:gsip-zeta-split}
Nếu $s \in [a, b]$, thì ta còn có $\zeta(s + h) \le h^2$.

Với $\eta > 0$ và một biến chuẩn tắc $Z$, đặt $\zeta_\eta(s) = \mathbb{E}[\zeta(s + \eta Z)]$. Theo tính lồi và bất đẳng thức Jensen, $\zeta_\eta(s) \ge \zeta(s + \eta \, \mathbb{E}[Z]) = \zeta(s)$. Lấy trung bình của @eq:gsip-zeta-taylor với $h = \eta Z$, ta được $\zeta_\eta(s) \le \zeta(s) + \eta^2$, vì $\mathbb{E}[\zeta'(s) \eta Z] = 0$. Vậy
$$ \zeta \le \zeta_\eta \le \zeta + \eta^2 . $$ {#eq:gsip-zeta-sandwich}
@fig:gsip-clip cho thấy ba hàm này với $[a, b] = [-1, 1]$.

::: figure fig:gsip-clip {fig=d9-gsip-clip width=0.75}
Bình phương $\zeta$ của khoảng cách tới $[-1, 1]$, dạng trơn $\zeta_\eta$ của nó với $\eta = \frac{1}{2}$, và $\zeta + \eta^2$ (nét đứt). Dạng trơn nằm giữa hai hàm kia.
:::

Các đạo hàm của $\zeta_\eta$ có dạng tường minh. Cho $0 < \lvert h \rvert \le 1$ và $v = s + \eta Z$. Vì $\lvert \zeta'(w) \rvert \le 2 (\lvert w \rvert + \lvert a \rvert + \lvert b \rvert)$, tỉ sai phân của $\zeta$ tại $v$ không vượt quá $2 (\lvert v \rvert + 1 + \lvert a \rvert + \lvert b \rvert)$, một biến có trung bình hữu hạn. Tỉ sai phân của $\zeta'$ tại $v$ không vượt quá $2$. Khi $h \to 0$, hai tỉ sai phân này hội tụ tới $\zeta'(v)$ và, với $v \notin \{a, b\}$, tới $2 \cdot \mathbf{1}\{v > b\} + 2 \cdot \mathbf{1}\{v < a\}$. Vậy định lý hội tụ bị trội (@thm:mct-dominated) cho phép ta lấy đạo hàm dưới dấu trung bình hai lần:
$$ \zeta_\eta'(s) = \mathbb{E}[\zeta'(s + \eta Z)] , \qquad \zeta_\eta''(s) = 2 \Phi\Big( \frac{s - b}{\eta} \Big) + 2 \Phi\Big( \frac{a - s}{\eta} \Big) . $$
Vế phải là một hàm trơn. Vì $\Phi'' (z) = -z \Phi'(z)$,
$$ \zeta_\eta''''(s) = -\frac{2}{\eta^2} \big( z_1 \Phi'(z_1) + z_2 \Phi'(z_2) \big) , \qquad z_1 = \frac{s - b}{\eta} , \quad z_2 = \frac{a - s}{\eta} . $$
Hàm $z \Phi'(z)$ có đạo hàm $(1 - z^2) \Phi'(z)$, nên giá trị tuyệt đối lớn nhất của nó là $\Phi'(1) = 0.24197$. Do đó $\zeta_\eta'''$ Lipschitz với hằng số $4 \Phi'(1)/\eta^2$.

## Mệnh đề

Với $f$ trên hình lập phương và $t \in [n]$, ta dùng phần của độ ảnh hưởng đến từ các mức không quá $k$, tức là $\sum_{S \ni t , \, \lvert S \rvert \le k} \hat{f}(S)^2$. Số này bằng $\operatorname{Inf}_t[f^{\le k}]$, với $f^{\le k}$ như trong @sec:wcub-parseval, và nó không vượt quá $\operatorname{Inf}_t[f]$. Chương 10 gọi nó là một độ ảnh hưởng bậc thấp.

::: proposition prop:gsip-bounded (Các hàm bị chặn vẫn nằm gần khoảng giá trị của chúng) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
Cho $a < b$ với $b - a \le 2$, và cho $f : \{-1, 1\}^n \to [a, b]$. Cho $0 < \gamma \le \frac{1}{2}$ và $0 < \varepsilon < 1$, và đặt $k = \lfloor \ln(1/\varepsilon)/\ln 81 \rfloor$. Giả sử $\operatorname{Inf}_t[f^{\le k}] \le \varepsilon$ với mọi $t \in [n]$. Cho $F = T_{1 - \gamma} f = \sum_S (1 - \gamma)^{\lvert S \rvert} \hat{f}(S) \, x^S$, và cho $G$ có phân phối $\gamma_n$. Khi đó
$$ \mathbb{E}\big[ \operatorname{dist}(F(G), [a, b])^2 \big] \le 5 \, \varepsilon^{\gamma/3} . $$ {#eq:gsip-bounded}
Vậy trong chuẩn của $L^2(\gamma_n)$, $F(G)$ khác điểm gần nhất của nó trong $[a, b]$ không quá $\sqrt{5} \, \varepsilon^{\gamma/6}$.
:::

::: proof
Viết $F = F^{\le k} + F^{> k}$, trong đó $F^{\le k}$ gồm các số hạng có $\lvert S \rvert \le k$. Cho $x$ có phân phối đều trên hình lập phương.

Bước 1, phần đuôi. Theo tính trực chuẩn của các tích $x^S$, với các dấu cũng như với các biến Gauss (phần 1 của @lem:gsip-bonami),
$$ \mathbb{E}\big[ F^{> k}(G)^2 \big] = \mathbb{E}\big[ F^{> k}(x)^2 \big] = \sum_{\lvert S \rvert > k} (1 - \gamma)^{2 \lvert S \rvert} \hat{f}(S)^2 \le (1 - \gamma)^{2k + 2} \operatorname{Var}(f) . $$
Ngoài ra $\operatorname{Var}(f) \le \mathbb{E}[(f - \frac{a + b}{2})^2] \le (\frac{b - a}{2})^2 \le 1$. Vậy cả hai trung bình đều không vượt quá $\theta = (1 - \gamma)^{2k + 2}$.

Bước 2, hình lập phương. Theo @def:nstb-noise-operator, $F(x) = \mathbb{E}[f(y)]$ với $y$ là một bản sao của $x$ tương quan với hệ số $1 - \gamma$. Đây là trung bình của các giá trị trong $[a, b]$, nên $F(x) \in [a, b]$. Khi đó $F^{\le k}(x) = F(x) - F^{> k}(x)$, và nhận xét sau @eq:gsip-zeta-split cho $\zeta(F^{\le k}(x)) \le F^{> k}(x)^2$. Theo Bước 1, $\mathbb{E}[\zeta(F^{\le k}(x))] \le \theta$.

Bước 3, phép thay thế. Đa thức $F^{\le k}$ có bậc không quá $k$, và các độ ảnh hưởng của nó là $\operatorname{Inf}_t[F^{\le k}] = \sum_{S \ni t, \, \lvert S \rvert \le k} (1 - \gamma)^{2 \lvert S \rvert} \hat{f}(S)^2 \le \varepsilon$. Theo phần 4 của @lem:gsip-bonami, $\sum_t \operatorname{Inf}_t[F^{\le k}] \le k \operatorname{Var}(F^{\le k}(x)) \le k$. Vậy $\sum_t \operatorname{Inf}_t[F^{\le k}]^2 \le \varepsilon k$. Bây giờ áp dụng @thm:gsip-invariance cho $\zeta_\eta$, với $M = 4 \Phi'(1)/\eta^2$, vectơ $x$ gồm các dấu có phân phối đều và vectơ Gauss $G$. Kết hợp với @eq:gsip-zeta-sandwich ở cả hai phía, ta được
$$ \begin{aligned} \mathbb{E}[\zeta(F^{\le k}(G))] & \le \mathbb{E}[\zeta_\eta(F^{\le k}(G))] \le \mathbb{E}[\zeta_\eta(F^{\le k}(x))] + \frac{\Phi'(1)}{3 \eta^2} \, 9^k \varepsilon k \\ & \le \theta + \eta^2 + \frac{\Phi'(1)}{3 \eta^2} \, 9^k \varepsilon k . \end{aligned} $$
Khi $k = 0$, cho $\eta \to 0$. Khi $k \ge 1$, giá trị nhỏ nhất của $\eta^2 + B \eta^{-2}$ là $2 \sqrt{B}$, nên
$$ \mathbb{E}[\zeta(F^{\le k}(G))] \le \theta + c_1 \, 3^k \sqrt{\varepsilon k} , \qquad c_1 = 2 \sqrt{\Phi'(1)/3} = 0.56800 . $$

Bước 4, tổng. Theo @eq:gsip-zeta-split với $s = F^{\le k}(G)$ và $h = F^{> k}(G)$, và theo Bước 1 và Bước 3,
$$ \mathbb{E}[\zeta(F(G))] \le 2 \, \mathbb{E}[\zeta(F^{\le k}(G))] + 2 \, \mathbb{E}\big[ F^{> k}(G)^2 \big] \le 4 \theta + c_2 \, 3^k \sqrt{\varepsilon k} , \qquad c_2 = 2 c_1 . $$ {#eq:gsip-bounded-k}

Bước 5, cách chọn $k$. Đặt $\ell = \ln(1/\varepsilon) > 0$. Vì $k \le \ell/\ln 81$, ta có $9^k = 81^{k/2} \le \varepsilon^{-1/2}$, nên $3^k \le \varepsilon^{-1/4}$. Khi đó
$$ \begin{aligned} c_2 \, 3^k \sqrt{\varepsilon k} & \le \frac{c_2}{\sqrt{\ln 81}} \, \varepsilon^{1/4} \sqrt{\ell} = 0.54191 \, \varepsilon^{1/6} \, e^{-\ell/12} \sqrt{\ell} \\ & \le 0.54191 \cdot \sqrt{6} \, e^{-1/2} \, \varepsilon^{1/6} \le 0.806 \, \varepsilon^{1/6} . \end{aligned} $$
Ở đây $e^{-\ell/12} \sqrt{\ell}$ đạt giá trị lớn nhất tại $\ell = 6$. Vì $\gamma \le \frac{1}{2}$ và $\varepsilon < 1$, ta có $\varepsilon^{1/6} \le \varepsilon^{\gamma/3}$. Với phần đuôi, $k + 1 > \ell/\ln 81$ và $1 - \gamma \le e^{-\gamma}$ cho
$$ \theta = (1 - \gamma)^{2(k + 1)} < e^{-2 \gamma \ell/\ln 81} = \varepsilon^{\gamma/(2 \ln 3)} \le \varepsilon^{\gamma/3} , $$
vì $2 \ln 3 = 2.197 < 3$. Vậy vế phải của @eq:gsip-bounded-k nhỏ hơn $4.806 \, \varepsilon^{\gamma/3}$. Lấy căn bậc hai của @eq:gsip-bounded, ta được khẳng định cuối cùng.
:::

Cách chọn $k$ cân bằng phần đuôi $\theta$ với thừa số $3^k$. Giả thiết chỉ liên quan đến các mức không quá $k$, nên nó đúng khi mọi độ ảnh hưởng đều không quá $\varepsilon$, và Chương 10 dùng cả hai dạng. Khi $k = 0$, giả thiết luôn đúng, và cận $4 (1 - \gamma)^2$ đúng nhưng vô ích.

@fig:gsip-tail cho thấy tác động của nhiễu lên các trọng lượng của một hàm đa số.

::: figure fig:gsip-tail {fig=d9-gsip-tail width=0.75}
Các trọng lượng Fourier $W^k[\mathrm{Maj}_{101}]$ ở các mức lẻ $k$, và các trọng lượng $(0.9)^{2k} \, W^k[\mathrm{Maj}_{101}]$ của $T_{0.9} \mathrm{Maj}_{101}$, trên thang lôgarit. Các mức chẵn có trọng lượng $0$.
:::

::: example ex:gsip-majority-tail (Hàm đa số của 101 bit)
Cho $f = \mathrm{Maj}_{101}$, có giá trị trong $[-1, 1]$. Mỗi độ ảnh hưởng bằng $\binom{100}{50} 2^{-100} = 0.0796$, và $W^1[f] = 0.6398$. Với $\varepsilon = 0.0796$, ta được $\ln(1/\varepsilon)/\ln 81 = 0.58$, nên $k = 0$. Chứng minh cho $4 (1 - \gamma)^2$, bằng $3.24$ khi $\gamma = 0.1$, và @eq:gsip-bounded cho $5 \varepsilon^{0.1/3} = 4.60$. Cả hai cận đều không nói lên điều gì. Khi $\gamma = 0.1$, cận $5 \varepsilon^{\gamma/3}$ chỉ xuống dưới $1$ khi $\varepsilon < 5^{-30} \approx 1.07 \cdot 10^{-21}$.

Sự thật tốt hơn nhiều. Trên máy chạy phép thử, chúng tôi đã thay $100\,000$ mẫu của $G$, với hạt giống $1$, vào dạng đa tuyến tính của $T_{1 - \gamma} f$, thông qua các đa thức đối xứng sơ cấp của $G$.

| $\gamma$ | $\mathbb{E}[F(G)^2]$ | $\Pr[\lvert F(G) \rvert > 1]$ | $\mathbb{E}[\operatorname{dist}(F(G), [-1, 1])^2]$ |
| --- | --- | --- | --- |
| $0.1$ | $0.6055$ | $0.234$ | $0.0012$ |
| $0.2$ | $0.4448$ | $0.064$ | $0.000018$ |

Cột thứ hai là giá trị chính xác $\sum_k (1 - \gamma)^{2k} W^k[f]$, và các cột khác là các giá trị mẫu. Khi $\gamma = 0.1$, gần một phần tư số giá trị ra khỏi $[-1, 1]$, nhưng chỉ vượt ra ngoài một chút.
:::

Mệnh đề này là công cụ cuối cùng mà Chương 10 cần từ chương này. Ở đó $f$ có giá trị trong $[0, 1]$, và sai số $\sqrt{5} \, \varepsilon^{\gamma/6}$ phải trả một lần cho mỗi hàm mà dạng Gauss của nó được đưa vào $[0, 1]$. Điều mà ta chưa biết là giá trị lớn nhất của $\operatorname{Stab}_\rho$ trong không gian Gauss trên các hàm có giá trị trong $[0, 1]$ và có trung bình cho trước. Chương 10 tìm ra giá trị đó.

::: check chk:gsip-bounded

1. Tính $\zeta_\eta''(a)$ khi $b - a$ lớn so với $\eta$.
2. Bước 2 dùng $\lvert 1 - \gamma \rvert \le 1$. Điều gì sai với $T_\rho x_1$ khi $\rho = \frac{3}{2}$?
3. Với $\varepsilon = 10^{-12}$, tính $k$ và thừa số $3^k$.
:::
