---
title: "Lời giải"
source: content/P7-mathematical-statistics/08-minimax-bounds/solutions.md
source_hash: "cf24df45"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mnlb-opening
1. Kỳ vọng $E \hat f_h$ là mật độ $\varphi_{1 + h^2}$ của tổng của một dữ liệu và một biến $N(0, h^2)$ độc lập với nó. Vậy tích phân là $\frac{1}{\sqrt{2\pi (2 + h^2)}}$. Tích phân này có mặt trong sai số với thừa số $-2$, và đó là số hạng thứ ba.
2. Phải tăng $n$ lên $2^{1/r}$ lần.
3. Phương sai có cấp $\frac{1}{nh}$. Khi $n$ lớn hơn, phương sai vẫn nhỏ cả với $h$ nhỏ hơn, và khi đó độ chệch nhỏ hơn.
:::

::: answer chk:mnlb-kernel
1. “Có” với $\beta = 1$, vì $\big\lvert \lvert x \rvert - \lvert y \rvert \big\rvert \le \lvert x - y \rvert$. “Không” với $\beta = 2$, vì hàm này không có đạo hàm tại $0$.
2. Tốc độ là $n^{-1/2}$. Bậc $m = 1$ là đủ, vì $m \ge \beta$.
3. Đa thức $q(u) = \frac{9 - 15 u^2}{8}$ có bậc nhỏ hơn $3$. Vậy $\int K^2 = \int q K = q(0) = \frac98$.
:::

::: answer chk:mnlb-regression
1. Với $l = 0$, ta có $U = 1$, nên $w_i = K(u_i)/\sum_k K(u_k)$.
2. Với $g(x) = a + bx$, theo phần 2 của @lem:mnlb-weights. Với một hàm trơn $g$ có $g''(x) \ne 0$ và một hạch $K$ đối xứng, độ chệch tại một điểm trong $x$ có cấp $h^2$ và khác $0$ khi $h$ nhỏ và $nh$ lớn.
3. Khi đó $B_x$ là một bội của $U(u_i) U(u_i)^{\mathsf T}$ và có hạng $1$. Với $l \ge 1$, trị riêng nhỏ nhất của $B_x$ là $0$, và có nhiều đa thức cùng cho tổng bình phương nhỏ nhất. Điều kiện $nh \ge c_0$ loại trừ trường hợp này.
:::

::: answer chk:mnlb-two-points
1. Rủi ro lớn hơn trong hai rủi ro ít nhất là $\frac{s^2}{2}$ với mọi $n$. Có thêm bao nhiêu dữ liệu cũng không giúp gì.
2. Vì $f_1$ phải là một mật độ xác suất, mà $\int f_0 = 1$ rồi.
3. Trong ký hiệu của ví dụ đó, $s = 1$. Vậy $1 - d_{TV} = 2 \Phi(-1) = 0.3173$, và cận là $\frac{1 \cdot \Phi(-1)}{100} = 0.0016$.
:::

::: answer chk:mnlb-fano
1. Vế phải là $- \frac{D(P_1 \Vert P_2) + D(P_2 \Vert P_1)}{4 \ln 2} \le 0$. Vậy bổ đề không cho biết gì. Với hai phân phối, ta cần @prop:umpt-error-sum.
2. Phương pháp này dùng một bướu. Bình phương khoảng cách tích phân và entropy tương đối của một quan sát đều có cấp $m^{-2\beta - 1}$. Vậy $m^{2\beta + 1}$ có cấp $n$, và cận chỉ có cấp $\frac1n$.
3. Khi đó có những cặp chỉ khác nhau ở một bướu. Số $4 s^2$ trong @lem:mnlb-reduction là bình phương khoảng cách nhỏ nhất, nên số này sẽ nhỏ đi một thừa số cấp $m$.
:::

::: answer chk:mnlb-assouad
1. Trung bình của hai rủi ro ít nhất là $\frac{s^2}{2} (1 - d_{TV})$ với hai điểm cách nhau ít nhất $2s$. Đây là @eq:mnlb-le-cam.
2. Hình lập phương này có $10 \cdot 2^9 = 5120$ cạnh.
3. Ở bước đầu tiên. Từ $\hat w$ được xác định với mỗi giá trị của $T$, và $d(q(\hat w), q(w)) \le 2 d(T, q(w))$ chỉ cần bất đẳng thức tam giác.
:::

::: answer chk:mnlb-series
1. Ta có $(10^4)^{1/3} = 21.5$, nên $N = 21$. Mặt khác, $r = 0.01^{4/3} = 0.00215$. Hai cận là $0.0043$ và $0.00017$.
2. Đó là những hệ số có $a_j \ge \frac1\mu$. Với $a_j = j^\beta$, đó là mọi $j \ge \mu^{-1/\beta}$.
3. Quy tắc này an toàn, vì $\Theta(2, 1)$ là tập con của $\Theta(1, 1)$. Nhưng tốc độ của quy tắc này không nhất thiết tốt trên $\Theta(2, 1)$. Quy tắc tuyến tính tốt nhất cho $\Theta(1, 1)$ có phương sai cấp $\varepsilon^{4/3}$, cả khi $\theta = 0$. Tốc độ minimax cho $\Theta(2, 1)$ là $\varepsilon^{8/5}$, nhỏ hơn.
:::

::: answer chk:mnlb-adaptation
1. Định lý cho $2 \ln d + 1$. Chứng minh cho $d \cdot \rho(0) \le 1$.
2. Có $d$ tọa độ, và gần như mọi $\theta_j$ có thể bằng $0$. Với $\rho(0) \le 1$, cận sẽ là $d$, tức là rủi ro khi không dùng ngưỡng nào.
3. Các giá trị là $-1.5$, $0$ và $0.5$.
:::

::: answer chk:mnlb-privacy
1. Ta có $\varepsilon = \ln \frac{0.75}{0.25} = \ln 3 = 1.099$.
2. Phân phối của câu trả lời là như nhau với mọi giá trị $x$. Vậy câu trả lời không chứa thông tin nào.
3. Với $p = 0.7311$, ta được $\hat\pi = \frac{0.4 - 0.2689}{0.4621} = 0.284$.
:::

::: answer chk:mnlb-computing
1. Ước lượng tại $x_i$ chứa cái bướu của chính $x_i$, có độ cao $\frac{K(0)}{nh}$. Vậy $\frac1n \sum_i \hat f_h(x_i)$ tiến tới vô cùng khi $h \to 0$. Một tiêu chuẩn dùng tổng này sẽ lấy độ rộng băng nhỏ nhất.
2. “Có”. Theo @eq:mnlb-cv-mean, kỳ vọng của $\mathrm{CV}(h)$ là sai số trừ đi $\int f^2$, và với một $h$ tốt, hiệu này âm.
3. Hệ số góc là $-\frac23$.
:::

## Bài tập

::: solution exr:mnlb-histogram
Cho $x$ nằm trong ô $[a, a + h)$, và đặt $p = \int_a^{a+h} f$. Số dữ liệu trong ô có phân phối nhị thức, nên $E \hat f(x) = \frac ph$ là trung bình của $f$ trên ô đó. Với $f \in \mathcal{P}(1, L)$, trung bình này khác $f(x)$ nhiều nhất $Lh$. Phương sai là $\frac{p(1-p)}{n h^2} \le \frac{Fh}{n h^2} = \frac{F}{nh}$ với $F$ từ @lem:mnlb-bounded. Vậy sai số bình phương không vượt quá $L^2 h^2 + \frac{F}{nh}$. Với $h = n^{-1/3}$, sai số này có cấp $n^{-2/3}$.

Cho $x = a$ là đầu mút trái của một ô. Khi đó độ chệch là
$$ \frac1h \int_0^h \big( f(x + t) - f(x) \big) \, dt = \frac1h \int_0^h \big( f'(x) t + o(t) \big) \, dt = \frac h2 f'(x) + o(h) . $$
Vậy biểu đồ tần số ghép nhóm không được lợi gì khi mật độ trơn hơn. Với $\beta = 2$, các ước lượng hạch có tốc độ $n^{-4/5}$. Nếu $x$ là đầu mút trái của một ô với mỗi $n$ thì tại đó biểu đồ tần số ghép nhóm có tốc độ tốt nhất chỉ là $n^{-2/3}$.
:::

::: solution exr:mnlb-two-normals
Các moment bậc lẻ bằng $0$ do tính đối xứng, và mọi moment đều hữu hạn. Tích phân là $a + b$, và moment bậc hai là $a + b c^2$. Vậy ta cần $a + b = 1$ và $a + b c^2 = 0$. Từ đó
$$ b = - \frac{1}{c^2 - 1} , \qquad a = \frac{c^2}{c^2 - 1} . $$
Với $c^2 = 2$, hạch là $2 \varphi_1 - \varphi_2$.
:::

::: solution exr:mnlb-uniform-kernel
Ta có $R = \int_{-1}^1 \frac14 \, du = \frac12$ và $\kappa = \int_{-1}^1 \frac12 u^2 \, du = \frac13$. Vậy $S = \frac19 \cdot \frac{3}{8 \sqrt\pi \, \sigma^5} = \frac{1}{24 \sqrt\pi \, \sigma^5}$. Do đó
$$ h = \Big( \frac{R}{S n} \Big)^{1/5} = (12 \sqrt\pi)^{1/5} \, \sigma n^{-1/5} = 1.843 \, \sigma n^{-1/5} . $$
:::

::: solution exr:mnlb-die
Xác suất của một câu trả lời thật là $p = \frac56$. Tỉ số giữa các xác suất của cùng một câu trả lời khi có hai sự thật khác nhau không vượt quá $\frac{5/6}{1/6} = 5$, nên $\varepsilon = \ln 5 = 1.609$. Ước lượng @eq:mnlb-warner là $\hat\pi = \frac{0.4 - 1/6}{2/3} = 0.35$. Theo @ex:mnlb-private-survey, phương sai lớn gấp $\big( \frac{5 + 1}{5 - 1} \big)^2 = 2.25$ lần so với các câu trả lời công khai. Vậy cần $2250$ câu trả lời như vậy.
:::

::: solution exr:mnlb-uniform-end
Mật độ của hai mẫu là $1$ trên $[0, 1]^n$ và $(1 + \delta)^{-n}$ trên $[0, 1 + \delta]^n$. Tích phân của hàm nhỏ hơn trong hai mật độ là $1 - d_{TV} = (1 + \delta)^{-n}$. Vậy $d_{TV} = 1 - (1 + \delta)^{-n}$.

Lấy $\delta = \frac2n \le 2$. Hai tham số khác nhau $2s = \delta$. Theo @thm:mnlb-le-cam và $\big( 1 + \frac2n \big)^n \le e^2$, rủi ro lớn hơn trong hai rủi ro ít nhất là
$$ \frac{\delta^2}{8} (1 + \delta)^{-n} \ge \frac{1}{2 n^2} \, e^{-2} \ge \frac{0.067}{n^2} . $$
Giá trị lớn nhất $M$ của dữ liệu đạt tốc độ này. Với $\theta = 1$, mật độ của $M$ là $n t^{n-1}$, nên
$$ E (1 - M)^2 = 1 - \frac{2n}{n + 1} + \frac{n}{n + 2} = \frac{2}{(n + 1)(n + 2)} . $$
Với $\theta$ khác, sai số này được nhân với $\theta^2 \le 9$. Tốc độ là $n^{-2}$ mà không phải $n^{-1}$, vì giá của phân phối phụ thuộc vào $\theta$.
:::

::: solution exr:mnlb-derivative
*Cận dưới.* Ta đi lại chứng minh của @thm:mnlb-point-lower với bướu $K(u) = u \, \eta(u)$. Hàm này lẻ, nên $\int K = 0$. Hàm này bằng $0$ ở ngoài $[-1, 1]$, và ta có $\lvert K \rvert \le 1$ và $K'(0) = \eta(0) = 1$. Với $f_1$ từ @eq:mnlb-bump, các đạo hàm tại $x_0$ khác nhau $2s = L_1 h^{\beta - 1}$. Lớp hàm và @eq:mnlb-chi-bound không thay đổi, nên $h = (2Cn)^{-1/(2\beta + 1)}$ lại cho $d_{TV} \le \frac12$. Rủi ro lớn hơn trong hai rủi ro ít nhất là $\frac{s^2}{4} = \frac{L_1^2}{16} h^{2\beta - 2}$, và số này có cấp $n^{-2(\beta - 1)/(2\beta + 1)}$.

*Cận trên.* Ta có $\hat f_h'(x) = - \frac{1}{n h^2} \sum_i K' \big( \frac{X_i - x}{h} \big)$. Tích phân từng phần cho
$$ E \hat f_h'(x) = - \frac1h \int K'(u) f(x + hu) \, du = \int K(u) f'(x + hu) \, du . $$
Hàm $f'$ thuộc $\Sigma(\beta - 1, L)$. Như trong @thm:mnlb-kernel-upper, độ chệch có giá trị tuyệt đối không vượt quá $\frac{L}{(l-1)!} h^{\beta - 1} \int \lvert u \rvert^{\beta - 1} \lvert K \rvert$. Phương sai không vượt quá $\frac{1}{n h^4} E K' \big( \frac{X_1 - x}{h} \big)^2 \le \frac{F}{n h^3} \int (K')^2$. Với $h = n^{-1/(2\beta + 1)}$, cả $h^{2\beta - 2}$ và $\frac{1}{n h^3}$ đều bằng $n^{-2(\beta - 1)/(2\beta + 1)}$.
:::

::: solution exr:mnlb-many-dimensions
*Cận trên.* Cho $K \ge 0$ là một mật độ bị chặn trên $\mathbb{R}^d$ và bằng $0$ ở ngoài hình cầu đơn vị. Lấy ước lượng $\frac{1}{n h^d} \sum_i K \big( \frac{X_i - x}{h} \big)$. Kỳ vọng của ước lượng này là $\int K(u) f(x + hu) \, du$, nên độ chệch không vượt quá $L h^\beta \int \lvert u \rvert^\beta K(u) \, du$. Với $h = 1$, từ đó ta cũng được một cận $F = \sup K + L$ cho mọi mật độ của lớp, như trong @lem:mnlb-bounded. Phương sai không vượt quá $\frac{F}{n h^d} \int K^2$. Với $h = n^{-1/(2\beta + d)}$, cả hai số hạng có cấp $n^{-2\beta/(2\beta + d)}$.

*Cận dưới.* Lấy $f_0$ là mật độ chuẩn với kỳ vọng $x_0$ và ma trận hiệp phương sai $\tau^2 \mathbf{1}_d$. Khi $\tau$ lớn, mật độ này thỏa mãn điều kiện với $\frac L2$. Lấy bướu $K(u) = \eta(\lvert u \rvert) - \eta(\lvert u - 2 e_1 \rvert)$ với vectơ đơn vị thứ nhất $e_1$. Tích phân của $K$ là $0$, và $K(0) = 1$. Trong @eq:mnlb-chi-bound, bây giờ thể tích của bướu là $h^d$ mà không phải $h$. Vậy entropy tương đối của các mẫu không vượt quá $n C h^{2\beta + d}$. Với $h = (2Cn)^{-1/(2\beta + d)}$, cận $\frac{L_1^2}{16} h^{2\beta}$ có cấp $n^{-2\beta/(2\beta + d)}$.

Với $\beta = 1$ và $d = 10$, số mũ là $\frac{2}{12} = \frac16$. Muốn giảm sai số một nửa, ta cần số dữ liệu gấp $2^6 = 64$ lần.
:::

::: solution exr:mnlb-fano-normal
Cho $W$ là một tập các từ như trong @lem:mnlb-varshamov-gilbert với $m = d$, và đặt $\theta_w = \delta w$ với $w \in W$. Bình phương khoảng cách của hai điểm như vậy ít nhất là $\frac{\delta^2 d}{8}$. Ta gọi số này là $(2s)^2$. Entropy tương đối của hai mẫu là $\frac n2 \lvert \theta_w - \theta_{w'} \rvert^2 \le \frac{n \delta^2 d}{2}$. Vì $\ln M \ge \frac d8 \ln 2$, xác suất sai lầm trung bình trong @lem:mnlb-fano ít nhất là
$$ 1 - \frac{4 n \delta^2}{\ln 2} - \frac8d . $$
Lấy $\delta^2 = \frac{\ln 2}{16 n}$. Với $d \ge 32$, xác suất sai lầm trung bình ít nhất là $1 - \frac14 - \frac14 = \frac12$. Theo @lem:mnlb-reduction, có một rủi ro ít nhất là $\frac{s^2}{2} = \frac{\delta^2 d}{64} = \frac{\ln 2}{1024} \cdot \frac dn$. Vậy ta có $c = \frac{\ln 2}{1024} \approx 0.00068$.
:::

::: solution exr:mnlb-assouad-normal
Lấy $2^d$ điểm $\theta$ có các tọa độ $\pm \delta$. Bình phương khoảng cách giữa hai điểm là $4 \delta^2$ nhân với số dấu khác nhau, nên @eq:mnlb-cube-distance đúng với $s = \delta$. Kỳ vọng của hai đỉnh kề khác nhau $2\delta$ ở một tọa độ. Trung bình mẫu của tọa độ đó là thống kê đủ, nên $1 - d_{TV} = 2 \Phi(-\sqrt n \, \delta)$. Với $v = \sqrt n \, \delta$, cận của @thm:mnlb-assouad là
$$ \frac d2 \, \delta^2 \cdot 2 \Phi(-v) = \frac dn \, v^2 \Phi(-v) . $$
Theo @ex:mnlb-normal-mean, giá trị lớn nhất là $0.1657 \, \frac dn$. Rủi ro minimax thật sự là $\frac dn$, nên cận này nhỏ hơn rủi ro đó $6$ lần với mọi $d$. Cận Fano trong bài tập trước nhỏ hơn rủi ro đó khoảng $1500$ lần.
:::

::: solution exr:mnlb-finite-variance
Lấy các phân phối $N(t, \sigma^2)$ và $N(-t, \sigma^2)$ cho một quan sát, và gọi $\psi$ là kiểm định của @lem:mnlb-reduction cho hai điểm $q = \pm t$ với $s = t$. Theo bổ đề này, mỗi xác suất sai lầm của $\psi$ không vượt quá xác suất để $\lvert T - \mu \rvert \ge t$, nên không vượt quá $\delta$. Entropy tương đối của các mẫu là $n \frac{(2t)^2}{2 \sigma^2} = \frac{2 n t^2}{\sigma^2}$. Theo @prop:umpt-error-sum và phần 3 của @prop:umpt-affinity-bounds
$$ 2 \delta \ge 1 - d_{TV} \ge \tfrac12 \exp \Big( - \frac{2 n t^2}{\sigma^2} \Big) . $$
Giải bất đẳng thức này theo $t$, ta được $t \ge \sigma \sqrt{\ln (\frac{1}{4\delta})/(2n)}$.

Trung vị của các trung bình có sai số không vượt quá khoảng $5.7 \, \sigma \sqrt{\ln(\frac1\delta)/n}$ với xác suất $1 - \delta$. Với $\delta$ nhỏ, sai số này có cùng cấp với cận dưới, và chỉ có hằng số lớn hơn. Vậy không ước lượng nào có cấp tốt hơn cho mọi phân phối có phương sai hữu hạn.
:::

::: solution exr:mnlb-square-integral
Đặt $B = \sup f$, $\Psi = \Psi(f)$ và $g = f - \Psi$. Khi đó $E g(X) = \int f^2 - \Psi = 0$ và $\lvert g \rvert \le B$. Với $\lvert t \rvert \le \frac1B$, hàm $f_t = f (1 + t g)$ là một mật độ. Vì $\int f^2 g = E \big( g(X) f(X) \big) = \operatorname{Var} f(X) = V$, ta có
$$ \Psi(f_t) = \int f^2 (1 + tg)^2 = \Psi + 2 t V + t^2 \int f^2 g^2 \ge \Psi + 2 t V . $$
Theo bước đầu tiên của @eq:mnlb-chi-bound, entropy tương đối không vượt quá
$$ D(f_t \Vert f) \le \ln \int \frac{f_t^2}{f} = \ln (1 + t^2 V) \le t^2 V . $$
Lấy $t = \frac{1}{\sqrt{2 n V}}$, số này không vượt quá $\frac1B$ với $n \ge \frac{B^2}{2V}$. Khi đó entropy tương đối của các mẫu không vượt quá $\frac12$, và $d_{TV} \le \frac12$. Theo @thm:mnlb-le-cam với $s = tV$, rủi ro lớn hơn trong hai rủi ro tại $f$ và $f_t$ ít nhất là $\frac{t^2 V^2}{4} = \frac{V}{8n}$.

Ta có $V = 0$ khi và chỉ khi $f(X)$ hầu chắc chắn là hằng số, tức là $f$ là hằng số trên tập $\{f > 0\}$, sai khác một tập có độ dài $0$. Một ví dụ là mật độ đều. Khi đó $g = 0$ trên tập này, và $f_t = f$. Với mật độ đều, $\Psi$ có giá trị nhỏ nhất $1$, nên một thay đổi nhỏ cấp $t$ của mật độ chỉ làm $\Psi$ thay đổi một lượng cấp $t^2$.
:::

::: solution exr:mnlb-hard-threshold
Đặt $h(y) = y$ với $\lvert y \rvert > \lambda$ và $h(y) = 0$ trong trường hợp còn lại. Ta xét một tọa độ $y = \theta + \xi$ và rủi ro $\rho(\theta)$ của nó, và cho $\theta \ge 0$.

*Cho $\theta \ge 1$.* Nếu $y$ được giữ lại, sai số là $\lvert \xi \rvert$. Nếu không, sai số là $\theta \le \lvert y \rvert + \lvert \xi \rvert \le \lambda + \lvert \xi \rvert$. Vậy $\rho(\theta) \le E (\lambda + \lvert \xi \rvert)^2 \le 2 \lambda^2 + 2$.

*Cho $\theta \le 1$.* Khi đó $\rho(\theta) \le \theta^2 + q(\theta)$ với
$$ q(\theta) = E \, \xi^2 \mathbf{1}_{\lvert \theta + \xi \rvert > \lambda} = \int_{\lambda - \theta}^\infty x^2 \varphi(x) \, dx + \int_{\lambda + \theta}^\infty x^2 \varphi(x) \, dx . $$
Đặt $\psi(x) = x^2 \varphi(x)$. Khi đó $q'(\theta) = \psi(\lambda - \theta) - \psi(\lambda + \theta)$ và $q''(\theta) = - \psi'(\lambda - \theta) - \psi'(\lambda + \theta)$. Ở đây $\psi'(x) = 2x \varphi(x) - x^3 \varphi(x)$. Với $x \ge 0$, phần thứ nhất nằm trong $[0, 0.484]$ và phần thứ hai nằm trong $[0, 0.463]$, với các giá trị lớn nhất tại $x = 1$ và $x = \sqrt3$. Vậy $\lvert \psi' \rvert \le \frac12$, cả với $x < 0$, và $\lvert q'' \rvert \le 1$. Vì $q'(0) = 0$, ta được $q(\theta) \le q(0) + \frac{\theta^2}{2}$.

Tích phân từng phần cho $q(0) = 2 \big( \lambda \varphi(\lambda) + \Phi(-\lambda) \big)$. Ta có $e^{-\lambda^2/2} = \frac1d$, nên $\varphi(\lambda) = \frac{1}{\sqrt{2\pi} \, d}$. Mặt khác, $\Phi(-\lambda) \le \frac12 e^{-\lambda^2/2} = \frac{1}{2d}$, như trong chứng minh của @thm:mnlb-oracle. Vậy $q(0) \le \frac{\lambda + 1}{d}$, và
$$ \rho(\theta) \le \tfrac32 \theta^2 + \frac{\lambda + 1}{d} \le (2 \lambda^2 + 2) \Big( \theta^2 + \frac1d \Big) . $$

Trong cả hai trường hợp, $\rho(\theta) \le (4 \ln d + 2) \big( \frac1d + \min(\theta^2, 1) \big)$. Lấy tổng trên $d$ tọa độ, ta được khẳng định.
:::

::: solution exr:mnlb-unbiased-risk
Đặt $\rho_N = \sum_{j > N} \theta_j^2$, $W_N = \sum_{j \le N} (\xi_j^2 - 1)$ và $S_N = \sum_{j \le N} \theta_j \xi_j$.

*Phần 1.* Thay $y_j^2 = \theta_j^2 + 2 \varepsilon \theta_j \xi_j + \varepsilon^2 \xi_j^2$ vào $C_N$. Từ đó
$$ C_N + \sum_j \theta_j^2 = R_N - \varepsilon^2 W_N - 2 \varepsilon S_N . $$
Kỳ vọng của $W_N$ và $S_N$ là $0$.

*Phần 2.* Với $0 \le v \le \frac14$, ta có $\ln E e^{v (\xi^2 - 1)} = - v - \frac12 \ln(1 - 2v) = \sum_{k \ge 2} \frac{(2v)^k}{2k} \le \frac{v^2}{1 - 2v} \le 2 v^2$. Theo bất đẳng thức Markov cho $e^{v W_N}$ với $v = \frac a4$, xác suất không vượt quá
$$ \exp \Big( 2 N \frac{a^2}{16} - \frac a4 (aN + t) \Big) = e^{-a^2 N/8 - at/4} . $$

*Phần 3.* Tổn thất của phép chiếu lên $N$ hệ số đầu tiên là $L_N = R_N + \varepsilon^2 W_N$. Gọi $N_0$ là một số có $R_N$ nhỏ nhất với $N \le m$. Từ $C_{\hat N} \le C_{N_0}$, ta được
$$ R_{\hat N} \le R_{N_0} + \varepsilon^2 (W_{\hat N} - W_{N_0}) + 2 \varepsilon (S_{\hat N} - S_{N_0}) . $$
Ta tìm cận trên cho hai phần ngẫu nhiên tại vị trí chưa biết $\hat N$. Cho $0 < a < \frac12$.

Trước hết, đặt $Z_1 = \max_N (W_N - aN)_+$. Theo phần 2 và $\sum_{N \ge 1} e^{-a^2 N/8} \le \frac{8}{a^2}$
$$ E Z_1 = \int_0^\infty P(Z_1 \ge t) \, dt \le \frac{8}{a^2} \int_0^\infty e^{-at/4} \, dt = \frac{32}{a^3} . $$
Mặt khác, $\varepsilon^2 W_{\hat N} \le a \varepsilon^2 \hat N + \varepsilon^2 Z_1 \le a R_{\hat N} + \varepsilon^2 Z_1$.

Tiếp theo, đặt $M_N = R_N + R_{N_0}$ và $Z_2 = \max_N \big( 2 \varepsilon (S_N - S_{N_0}) - a M_N \big)_+$. Với $N$ cố định, biến $2 \varepsilon (S_N - S_{N_0})$ có phân phối chuẩn với kỳ vọng $0$ và phương sai $4 \varepsilon^2 \lvert \rho_N - \rho_{N_0} \rvert \le 4 \varepsilon^2 \rho$, trong đó $\rho = \rho_N + \rho_{N_0}$. Vì $M_N \ge \rho + N \varepsilon^2$, ta có $M_N^2 \ge 2 \rho N \varepsilon^2$ và $M_N \ge \rho$. Vậy với $t > 0$
$$ P \big( 2 \varepsilon (S_N - S_{N_0}) \ge a M_N + t \big) \le \exp \Big( - \frac{(a M_N + t)^2}{8 \varepsilon^2 \rho} \Big) \le e^{-a^2 N/4 - at/(4 \varepsilon^2)} . $$
Với $\rho = 0$, xác suất là $0$. Tổng của $e^{-a^2 N/4}$ trên $N \ge 0$ không vượt quá $1 + \frac{4}{a^2} \le \frac{5}{a^2}$. Do đó $E Z_2 \le \frac{5}{a^2} \cdot \frac{4 \varepsilon^2}{a} = \frac{20 \varepsilon^2}{a^3}$.

Lấy kỳ vọng trong bất đẳng thức đầu tiên của phần này. Vì $E W_{N_0} = 0$
$$ E R_{\hat N} \le R_{N_0} + a E R_{\hat N} + \frac{32 \varepsilon^2}{a^3} + a E R_{\hat N} + a R_{N_0} + \frac{20 \varepsilon^2}{a^3} . $$
Vậy $(1 - 2a) E R_{\hat N} \le (1 + a) R_{N_0} + 52 \varepsilon^2/a^3$. Rủi ro là
$$ E L_{\hat N} = E R_{\hat N} + \varepsilon^2 E W_{\hat N} \le (1 + a) E R_{\hat N} + \frac{32 \varepsilon^2}{a^3} . $$
Với $a = \frac18$, thừa số của $R_{N_0}$ là $\frac{(9/8)^2}{3/4} = 1.6875 \le 2$. Thừa số của $\varepsilon^2$ là $512 \, (1.5 \cdot 52 + 32) = 56320$. Chứng minh này không cố làm cho thừa số đó nhỏ.

*Các ellipsoid.* Cho $m$ là số nguyên nhỏ nhất với $m \ge \varepsilon^{-2}$, và cố định $\beta$ và $Q$. Với $\varepsilon$ nhỏ, số $N$ của @thm:mnlb-projection không vượt quá $m$, và $\varepsilon^2 \le r$. Vậy rủi ro lớn nhất trên $\Theta(\beta, Q)$ không vượt quá $4 r + C \varepsilon^2 \le (4 + C) r$. Quy tắc này không dùng $\beta$ và cũng không dùng $Q$. Vậy đây là một ước lượng thích nghi cho họ gồm mọi ellipsoid này, và không mất thêm một thừa số lôgarit.
:::

::: solution exr:mnlb-pinsker
*Phần 1.* Đặt $T = \mu^{-1/\beta}$, tức là $\frac1\mu = T^\beta$. Khi đó @eq:mnlb-mu trở thành $\varepsilon^2 \sum_{j < T} j^\beta (T^\beta - j^\beta) = Q$. Khi $\varepsilon \to 0$, ta có $T \to \infty$, và các tổng chia cho $T$ tiến tới các tích phân. Vậy vế trái là
$$ (1 + o(1)) \, \varepsilon^2 T^{2\beta + 1} \int_0^1 x^\beta (1 - x^\beta) \, dx = (1 + o(1)) \, \varepsilon^2 T^{2\beta + 1} \frac{\beta}{(\beta + 1)(2\beta + 1)} . $$
Do đó $T = (1 + o(1)) \big( \frac{Q}{\varepsilon^2} \cdot \frac{(\beta + 1)(2\beta + 1)}{\beta} \big)^{1/(2\beta + 1)}$. Rủi ro là
$$ \varepsilon^2 \sum_{j < T} \Big( 1 - \frac{j^\beta}{T^\beta} \Big) = (1 + o(1)) \, \varepsilon^2 T \int_0^1 (1 - x^\beta) \, dx = (1 + o(1)) \, \varepsilon^2 T \frac{\beta}{\beta + 1} . $$
Thay $T$ vào đây. Ta có $\varepsilon^2 (Q/\varepsilon^2)^{1/(2\beta + 1)} = r$. Các thừa số còn lại là $\big( \frac{\beta}{\beta + 1} \big)^{1 - 1/(2\beta + 1)} (2\beta + 1)^{1/(2\beta + 1)} = P_\beta$.

*Phần 2.* Rủi ro với $N$ hệ số là $N \varepsilon^2 + \sum_{j > N} \theta_j^2$. Giá trị lớn nhất của rủi ro này trên ellipsoid là $N \varepsilon^2 + Q (N + 1)^{-2}$, khi toàn bộ trọng lượng nằm ở $\theta_{N+1}$. Với $N = (c + o(1)) (Q/\varepsilon^2)^{1/3}$, giá trị này là $(c + c^{-2} + o(1)) \, r$. Giá trị nhỏ nhất của $c + c^{-2}$ đạt tại $c = 2^{1/3}$, và bằng $2^{1/3} + 2^{-2/3} = 3 \cdot 2^{-2/3}$. Một $N$ có cấp khác cho rủi ro lớn hơn.

*Phần 3.* Với một số nguyên $t$, ta có $\sum_{j < t} j (t - j) = \frac{t (t^2 - 1)}{6}$. Vậy @eq:mnlb-mu với $Q = 1$ nói rằng $\varepsilon^2 = \frac{6}{t (t^2 - 1)}$. Rủi ro là $\varepsilon^2 \sum_{j < t} \big( 1 - \frac jt \big) = \varepsilon^2 \frac{t - 1}{2}$. Với $t = 40$, ta được $\varepsilon = \sqrt{\frac{6}{40 \cdot 1599}} = 0.00969$. Với $r = \varepsilon^{4/3}$, rủi ro là $0.8860 \, r$. Giới hạn là $0.9086 \, r$, nên chênh lệch là $2.5$ phần trăm.
:::

::: solution exr:mnlb-jump
Ta có $E \hat f_h(x) = \frac{1}{2h} \int_{x - h}^{x + h} f$. Với $h \le x \le 1 - h$, kỳ vọng này là $1$. Với $-h \le x \le h$, kỳ vọng này là $\frac{x + h}{2h}$, và ở đầu mút phải thì đối xứng.

*Độ chệch.* Trên $[-h, 0]$, bình phương độ chệch là $\big( \frac{x + h}{2h} \big)^2$, có tích phân $\frac{h}{12}$. Trên $[0, h]$, bình phương độ chệch là $\big( \frac{h - x}{2h} \big)^2$, cũng có tích phân $\frac{h}{12}$. Cả hai đầu mút cùng cho $\frac h3$.

*Phương sai.* Bình phương của hạch $\frac1h K \big( \frac{\cdot}{h} \big)$ là $\frac{1}{2h}$ nhân với chính hạch đó. Vậy phương sai của $\hat f_h(x)$ là $\frac1n \big( \frac{1}{2h} E \hat f_h(x) - (E \hat f_h(x))^2 \big)$. Tích phân của $E \hat f_h$ là $1$. Tích phân của bình phương của nó là $1 - 2h + 2 \int_{-h}^h \big( \frac{x + h}{2h} \big)^2 dx = 1 - 2h + \frac{4h}{3} = 1 - \frac{2h}{3}$. Tổng của hai phần là công thức cần chứng minh.

Đạo hàm theo $h$ là $\frac13 + \frac{2}{3n} - \frac{1}{2 n h^2}$. Vậy sai số nhỏ nhất đạt tại $h = \sqrt{\frac{3}{2n + 4}}$. Hàm `TestJump` trong `examples/P7/rates/` tính bảng này:

| $n$ | Sai số nhỏ nhất | Hệ số góc tính từ dòng trước |
| --- | --- | --- |
| $10^2$ | $0.0725$ | |
| $10^3$ | $0.0248$ | $-0.465$ |
| $10^4$ | $0.00807$ | $-0.489$ |
| $10^5$ | $0.00257$ | $-0.496$ |
| $10^6$ | $0.000815$ | $-0.499$ |

Với $n$ lớn, các số hạng chính là $\frac h3 + \frac{1}{2nh}$, có giá trị nhỏ nhất $\sqrt{\frac{2}{3n}}$. Vậy giới hạn của hệ số góc là $-\frac12$. Mật độ đều có bước nhảy tại $0$ và $1$, và không thuộc lớp $\Sigma(\beta, L)$ nào trên $\mathbb{R}$. Trên một đoạn có độ dài cấp $h$ quanh mỗi bước nhảy, độ chệch có cấp $1$. Vậy tích phân của bình phương độ chệch có cấp $h$ mà không phải $h^4$, và hệ số góc $-\frac45$ cần độ trơn lớn hơn.
:::

::: solution exr:mnlb-lean
Với mỗi $x$, hai số hạng ở vế phải ít nhất là $\min(p_0, p_1)$ nhân với các bình phương, và $2 (T - a)^2 + 2 (T - b)^2 = (b - a)^2 + (2T - a - b)^2$.

```lean
example {X : Type*} [Fintype X] (p₀ p₁ T : X → ℝ) (a b : ℝ)
    (h₀ : ∀ x, 0 ≤ p₀ x) (h₁ : ∀ x, 0 ≤ p₁ x) :
    (b - a) ^ 2 / 2 * ∑ x, min (p₀ x) (p₁ x) ≤
      ∑ x, p₀ x * (T x - a) ^ 2 + ∑ x, p₁ x * (T x - b) ^ 2 := by
  rw [Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro x _
  have hm : 0 ≤ min (p₀ x) (p₁ x) := le_min (h₀ x) (h₁ x)
  have h1 := mul_le_mul_of_nonneg_right (min_le_left (p₀ x) (p₁ x)) (sq_nonneg (T x - a))
  have h2 := mul_le_mul_of_nonneg_right (min_le_right (p₀ x) (p₁ x)) (sq_nonneg (T x - b))
  have h3 := mul_nonneg hm (sq_nonneg (2 * T x - a - b))
  nlinarith
```
:::
