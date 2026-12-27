---
title: "Công thức Tanaka"
source: content/P6-stochastic-calculus/09-local-time/02-ltim-tanaka.md
source_hash: "ffa5cfff"
translator: agent
reviewed_by: ""
---

Cho $X = X_0 + M + A$ là một semimartingale liên tục (@def:qvs-semimartingale). Móc của nó là $\langle X \rangle = \langle M \rangle$ (@thm:qvs-semimartingale-bracket), và $\int H \, dX$ là tích phân của @def:itoi-semimartingale-integral.

::: theorem thm:ltim-tanaka (Công thức Tanaka)
Cho $X$ là một semimartingale liên tục và $a \in \mathbb{R}$. Tồn tại một quá trình $L^a$ liên tục, tăng, thích nghi và thỏa mãn $L^a_0 = 0$ sao cho, hầu chắc chắn, với mọi $t \ge 0$,
$$ \lvert X_t - a \rvert = \lvert X_0 - a \rvert + \int_0^t \operatorname{sgn}(X_s - a) \, dX_s + L^a_t , $$ {#eq:ltim-tanaka}
và $\int_0^\infty \mathbf{1}\{X_s \ne a\} \, dL^a_s = 0$ hầu chắc chắn. Hơn nữa,
$$ (X_t - a)^+ = (X_0 - a)^+ + \int_0^t \mathbf{1}\{X_s > a\} \, dX_s + \tfrac12 L^a_t , \qquad (X_t - a)^- = (X_0 - a)^- - \int_0^t \mathbf{1}\{X_s \le a\} \, dX_s + \tfrac12 L^a_t . $$ {#eq:ltim-plus}
:::

::: definition def:ltim-local-time (Thời gian địa phương)
Quá trình $L^a$ của @thm:ltim-tanaka là **thời gian địa phương** của $X$ tại mức $a$.
:::

Thời gian địa phương là duy nhất theo nghĩa hai quá trình như vậy không phân biệt được, vì @eq:ltim-tanaka xác định nó. **Công thức Tanaka** là đẳng thức @eq:ltim-tanaka, và nó đúng với mọi semimartingale liên tục. Thời gian địa phương chỉ tăng trên tập $\{t : X_t = a\}$, một tập thời điểm đóng và, với chuyển động Brown, có độ đo Lebesgue $0$.

::: proof
Thay $X$ bằng $X - a$ không làm thay đổi các tích phân và móc, nên có thể cho $a = 0$. Cố định một hàm $\rho \in C^\infty(\mathbb{R})$ thỏa mãn $\rho \ge 0$, $\int \rho = 1$, có giá trong $[\frac18, \frac78]$, và $\rho \ge c > 0$ trên $[\frac14, \frac34]$. Đặt $\rho_n(y) = n \rho(ny)$, một mật độ có giá trong $(0, 1/n)$, và
$$ f_n(x) = \int \lvert x - y \rvert \, \rho_n(y) \, dy = \int_{-\infty}^{x} (x - y) \, \rho_n(y) \, dy + \int_{x}^{\infty} (y - x) \, \rho_n(y) \, dy . $$
Khi đó $f_n \in C^\infty$, vì $f_n(x) = \int \lvert u \rvert \rho_n(x - u) \, du$ và các đạo hàm tác động lên $\rho_n$. Lấy đạo hàm dạng thứ hai, ta được
$$ f_n'(x) = \int_{-\infty}^x \rho_n(y) \, dy - \int_x^\infty \rho_n(y) \, dy , \qquad f_n''(x) = 2 \rho_n(x) . $$
Vậy $\lvert f_n' \rvert \le 1$, $f_n'(x) = -1$ khi $x \le 0$ và $f_n'(x) = 1$ khi $x \ge 1/n$. Do đó $f_n'(x) \to \operatorname{sgn}(x)$ với mọi $x$, kể cả $x = 0$, nơi cả hai vế bằng $-1$. Ngoài ra, $\lvert f_n(x) - \lvert x \rvert \rvert \le \int \lvert y \rvert \rho_n(y) \, dy \le 1/n$.

Áp dụng công thức Itô cho $f_n$, ta được, hầu chắc chắn với mọi $t$,
$$ f_n(X_t) = f_n(X_0) + \int_0^t f_n'(X_s) \, dX_s + L^n_t , \qquad L^n_t = \int_0^t \rho_n(X_s) \, d\langle X \rangle_s . $$ {#eq:ltim-smooth}
Cho $n \to \infty$. Khi đó $f_n(X) \to \lvert X \rvert$ đều. Các hàm dưới dấu tích phân $f_n'(X_s)$ dần tới $\operatorname{sgn}(X_s)$ tại mọi điểm và bị chặn bởi $1$, nên theo @thm:itoi-dominated, $\int_0^s f_n'(X) \, dX \to \int_0^s \operatorname{sgn}(X) \, dX$ đều trên $[0, t]$, theo xác suất. Do đó $L^n$ hội tụ đều trên $[0, t]$, theo xác suất, tới quá trình liên tục và thích nghi
$$ L_t = \lvert X_t \rvert - \lvert X_0 \rvert - \int_0^t \operatorname{sgn}(X_s) \, dX_s . $$
Sự hội tụ theo xác suất cho một dãy con hội tụ hầu chắc chắn, và một lập luận đường chéo trên $t = 1, 2, \ldots$ cho một dãy con $n_k$ chung sao cho $L^{n_k} \to L$ đều trên các tập compact, hầu chắc chắn. Mỗi $L^n$ tăng và $L^n_0 = 0$, nên $L$ tăng và $L_0 = 0$ hầu chắc chắn; trên tập ngoại lệ có độ đo không, đặt $L = 0$. Điều này chứng minh @eq:ltim-tanaka, trong đó $L^0 = L$.

Tiếp theo là phần về giá. Cố định $\varepsilon > 0$ và hàm liên tục $\phi_\varepsilon(x) = \min(1, (\lvert x \rvert - \varepsilon)^+/\varepsilon)$, hàm này bằng không trên $[-\varepsilon, \varepsilon]$. Khi $n > 1/\varepsilon$, $\phi_\varepsilon \rho_n = 0$, nên $\int_0^t \phi_\varepsilon(X_s) \, dL^n_s = 0$. Dọc theo $n_k$, các hàm tăng $L^{n_k}$ hội tụ đều trên $[0, t]$ tới $L$, và khi đó $\int_0^t g \, dL^{n_k} \to \int_0^t g \, dL$ với mọi hàm liên tục $g$. Điều này đúng với các hàm bậc thang. Một hàm liên tục $g$ là giới hạn đều của các hàm bậc thang $g'$ trên $[0, t]$, và sai số không quá $\sup \lvert g - g' \rvert \, (L^{n_k}_t + L_t)$. Lấy $g(s) = \phi_\varepsilon(X_s)$, ta được $\int_0^t \phi_\varepsilon(X_s) \, dL_s = 0$. Khi $\varepsilon \downarrow 0$, $\phi_\varepsilon$ tăng tới $\mathbf{1}\{x \ne 0\}$, và hội tụ đơn điệu (@thm:mct-monotone) cho $\int_0^t \mathbf{1}\{X_s \ne 0\} \, dL_s = 0$ với mọi $t$.

Cuối cùng, $x^+ = (\lvert x \rvert + x)/2$ và $x^- = (\lvert x \rvert - x)/2$. Cộng hoặc trừ $X_t = X_0 + \int_0^t 1 \, dX_s$ trong @eq:ltim-tanaka rồi chia cho $2$. Vì $(\operatorname{sgn}(x) + 1)/2 = \mathbf{1}\{x > 0\}$ và $(\operatorname{sgn}(x) - 1)/2 = -\mathbf{1}\{x \le 0\}$, ta được @eq:ltim-plus.
:::

Chứng minh cho thấy nhiều hơn thế: $L^a_t$ là giới hạn theo xác suất của $\int_0^t \rho_n(X_s - a) \, d\langle X \rangle_s$, tức là thời gian ở trong một dải mỏng ngay phía trên $a$, có trọng số $\rho_n$ và đo bằng đồng hồ $\langle X \rangle$. Với chuyển động Brown, Mục 9.5 chứng minh rằng ước lượng bằng dải @eq:ltim-band hội tụ hầu chắc chắn tới $L^0_t$, tại mọi mức và mọi thời điểm cùng một lúc. @fig:ltim-tanaka cho thấy ba số hạng của @eq:ltim-tanaka trên quỹ đạo của @ex:ltim-one-path.

::: figure fig:ltim-tanaka {fig=p6-ltim-tanaka width=0.75}
Ba số hạng của @eq:ltim-tanaka tại $a = 0$ trên quỹ đạo của @ex:ltim-one-path: $\lvert B_t \rvert$ (nét liền), các tổng $W_t$ của $\operatorname{sgn}(B) \, dB$ (nét đứt) và $L^0_t = \lvert B_t \rvert - W_t$ (nét chấm). Thời gian địa phương chỉ tăng khi $B$ ở tại $0$. Tại $t = 1$, $W_1 = -0.6841$ và $L^0_1 = 0.7582$.
:::

Với một quá trình có biến phân hữu hạn, $\langle X \rangle = 0$, nên $L^n = 0$ trong chứng minh và thời gian địa phương bằng $0$; trong trường hợp đó, giải tích thông thường đã cho $\lvert X_t \rvert = \lvert X_0 \rvert + \int_0^t \operatorname{sgn}(X_s) \, dX_s$. Thời gian địa phương là một đặc điểm của phần martingale.

::: example ex:ltim-mean (Trung bình của thời gian địa phương của chuyển động Brown)
Cho $B$ xuất phát từ $0$ và cố định $a$ và $t > 0$. Hàm dưới dấu tích phân của $\int \operatorname{sgn}(B_s - a) \, dB_s$ bị chặn, nên tích phân có trung bình $0$ (@cor:itoi-isometry), và @eq:ltim-tanaka cho
$$ \mathbb{E} L^a_t = \mathbb{E} \lvert B_t - a \rvert - \lvert a \rvert = 2 \sqrt t \, \varphi(a/\sqrt t) + a \big( 2 \Phi(a/\sqrt t) - 1 \big) - \lvert a \rvert , $$ {#eq:ltim-mean}
trong đó dạng thứ hai có được khi lấy tích phân của $\lvert x - a \rvert$ theo mật độ của $B_t$. Tại $t = 1$, trung bình là $0.7979$ khi $a = 0$, như trong @eq:ltim-mean-one, và là $0.3956$, $0.1666$ và $0.0170$ khi $a = 0.5$, $1$ và $2$. Thời gian địa phương ở xa điểm xuất phát thì nhỏ, vì quỹ đạo hiếm khi đến đó trước thời điểm $1$.
:::

::: example ex:ltim-plus (Công thức Tanaka cho một quyền chọn mua)
Cho $a = 0.5$. Vì $(B_0 - a)^+ = 0$, @eq:ltim-plus trở thành
$$ (B_1 - 0.5)^+ = \int_0^1 \mathbf{1}\{B_s > 0.5\} \, dB_s + \tfrac12 L^{0.5}_1 . $$
Lấy trung bình, ta được $\mathbb{E}(B_1 - 0.5)^+ = \frac12 \cdot 0.3956 = 0.1978$. Theo ngôn ngữ tài chính, $(B_1 - a)^+$ là một quyền chọn mua trên một tài sản có giá $B$. Chiến lược giữ một đơn vị khi $B > a$ và không giữ gì trong thời gian còn lại bắt đầu từ số vốn $0$ và không đạt tới khoản chi trả: nó thiếu $\frac12 L^a_1$. Mỗi lần quỹ đạo đi qua $a$, chiến lược mua hoặc bán ở một giá kém hơn $a$ một chút, và các khoản lỗ nhỏ này cộng lại thành thời gian địa phương.
:::

Trên một lưới $x_0, x_1, \ldots, x_n$, các tổng trái của $\int \operatorname{sgn}(x - a) \, dx$ cho một thời gian địa phương rời rạc. Số hạng của bước $k$ là $\lvert x_{k+1} - a \rvert - \lvert x_k - a \rvert - \operatorname{sgn}(x_k - a)(x_{k+1} - x_k)$. Nó bằng $2(x_{k+1} - a)^+$ nếu $x_k \le a$ và bằng $2(a - x_{k+1})^+$ nếu $x_k > a$, nên không bao giờ âm, và chỉ khác $0$ ở một bước đi qua $a$. Gói Go dùng các tổng này làm thời gian địa phương của một quỹ đạo trên lưới. Trên quỹ đạo của @ex:ltim-one-path, chúng cho $0.7582$, cách ước lượng bằng dải với $\varepsilon = 0.01$ không quá $0.001$.

::: algorithm alg:ltim-tanaka (Thời gian địa phương của một quỹ đạo trên lưới)
Hàm `TanakaLocalTime` trả về các tổng của công thức Tanaka tại mọi điểm lưới.

```go file=examples/P6/localtime/localtime.go region=tanaka
for k := 0; k+1 < len(x); k++ {
    d := math.Abs(x[k+1]-a) - math.Abs(x[k]-a) - Sgn(x[k]-a)*(x[k+1]-x[k])
    l[k+1] = l[k] + d
}
```
:::

::: check chk:ltim-tanaka
1. Viết @eq:ltim-tanaka cho quá trình có biến phân hữu hạn $X_t = t$ và $a = \frac12$, rồi kiểm tra rằng thời gian địa phương bằng $0$.
2. Cho $B$ xuất phát từ $0$ và $a > 0$. Vì sao $L^a_t = 0$ trên biến cố $\{\max_{s \le t} B_s < a\}$?
:::
