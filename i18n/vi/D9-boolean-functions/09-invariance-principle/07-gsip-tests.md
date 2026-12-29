---
title: "Các hàm thử không trơn"
source: content/D9-boolean-functions/09-invariance-principle/07-gsip-tests.md
source_hash: "7f6643d8"
translator: agent
reviewed_by: ""
---

@thm:gsip-invariance cần một hàm thử có đạo hàm cấp ba Lipschitz. Các hàm thử mà ta quan tâm thì thô hơn. Giá trị tuyệt đối $\lvert s \rvert$ cho khoảng cách trung bình tới $0$, và hàm chỉ thị của $(-\infty, u]$ cho hàm phân phối. Mục này làm trơn các hàm thử như vậy bằng một nhân Gauss hoặc bằng một hàm bậc thang trơn, và trả giá cho việc làm trơn.

Trong suốt mục này, $F = \sum_{\lvert S \rvert \le k} c_S \, x^S$ là một đa thức đa tuyến tính, và $X$ và $Y$ là các vectơ ngẫu nhiên có các tọa độ độc lập thỏa mãn @eq:gsip-moments. Ta viết $\delta = 9^k \sum_{t = 1}^n \operatorname{Inf}_t[F]^2$, khi đó @eq:gsip-invariance trở thành $\lvert \mathbb{E}[\psi(F(X))] - \mathbb{E}[\psi(F(Y))] \rvert \le M \delta/12$. Theo @eq:gsip-sum-squares, $\delta \le 9^k k \tau \operatorname{Var}(F(X))$ khi mọi độ ảnh hưởng đều không quá $\tau$.

## Các hàm thử Lipschitz

Cho $\psi$ Lipschitz với hằng số $L$, và cho $\eta > 0$. Với một biến chuẩn tắc $Z$, đặt
$$ \psi_\eta(s) = \mathbb{E}[\psi(s + \eta Z)] = \int_{\mathbb{R}} \psi(v) \, \frac{1}{\eta} \Phi'\Big( \frac{v - s}{\eta} \Big) \, dv . $$
Hàm này cộng một biến Gauss độc lập vào đối số. Vì $\lvert \psi(s + \eta Z) - \psi(s) \rvert \le L \eta \lvert Z \rvert$ và $\mathbb{E} \lvert Z \rvert = \sqrt{2/\pi}$,
$$ \lvert \psi_\eta(s) - \psi(s) \rvert \le \sqrt{2/\pi} \, L \eta \qquad \text{với mọi } s . $$ {#eq:gsip-smooth-close}

Khi lấy đạo hàm của $\psi_\eta$, ta chỉ phải lấy đạo hàm của nhân. Đặt $z = (v - s)/\eta$. Theo @eq:gsip-rodrigues, $\frac{d^j}{ds^j} \Phi'((v - s)/\eta) = \eta^{-j} H_j(z) \, \Phi'(z)$, trong đó $H_j$ là đa thức của @def:gsip-hermite trước khi chuẩn hóa. Ta có thể lấy đạo hàm dưới dấu tích phân (@thm:mct-parameter-derivative). Thật vậy, $\lvert \psi(v) \rvert \le \lvert \psi(0) \rvert + L \lvert v \rvert$, và với $s$ trong một khoảng bị chặn, các đạo hàm của nhân bị chặn bởi một đa thức nhân với $e^{-v^2/(4 \eta^2)}$, một hàm khả tích. Vậy
$$ \psi_\eta'''(s) = \frac{1}{\eta^3} \, \mathbb{E}\big[ \psi(s + \eta Z) \, H_3(Z) \big] , \qquad H_3(z) = z^3 - 3z . $$
Với hai điểm $v$ và $w$, điều này cho $\lvert \psi_\eta'''(v) - \psi_\eta'''(w) \rvert \le \eta^{-3} L \lvert v - w \rvert \, \mathbb{E} \lvert H_3(Z) \rvert$. Trung bình đó là $c_4 = \mathbb{E} \lvert Z^3 - 3Z \rvert = 8 \, \Phi'(\sqrt{3}) + 2 \, \Phi'(0) = 1.5100$, vì $(1 - z^2) \Phi'(z)$ là một nguyên hàm của $(z^3 - 3z) \Phi'(z)$ và $z^3 - 3z$ đổi dấu tại $\sqrt{3}$. Vậy $\psi_\eta'''$ Lipschitz với hằng số $c_4 L/\eta^3$, và ta không cần đạo hàm nào của chính $\psi$.

::: corollary cor:gsip-lipschitz (Các hàm thử Lipschitz và các hàm phân phối ở bậc 1) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
Cho $F$, $X$, $Y$ và $\delta$ như trên.

1. Nếu $\psi : \mathbb{R} \to \mathbb{R}$ Lipschitz với hằng số $L$, thì
$$ \big\lvert \mathbb{E}[\psi(F(X))] - \mathbb{E}[\psi(F(Y))] \big\rvert \le 1.49 \, L \, \delta^{1/4} . $$
2. Cho $F = \sum_{i = 1}^n a_i x_i$ với $\sum_i a_i^2 = 1$, và cho $Y = G$ là một vectơ Gauss chuẩn tắc. Khi đó, với mọi $u \in \mathbb{R}$,
$$ \big\lvert \Pr[F(X) \le u] - \Phi(u) \big\rvert \le 2.88 \Big( \sum_{i = 1}^n a_i^4 \Big)^{1/5} . $$
:::

::: proof
Phần 1. Cả hai trung bình đều hữu hạn, vì $\lvert \psi(s) \rvert \le \lvert \psi(0) \rvert + L \lvert s \rvert$ và $F(X)$ và $F(Y)$ có mômen bậc hai hữu hạn. Hàm $\psi_\eta$ có đạo hàm mọi cấp, và $\psi_\eta'''$ Lipschitz với hằng số $c_4 L/\eta^3$. Vậy @thm:gsip-invariance áp dụng được cho $\psi_\eta$. Kết hợp với @eq:gsip-smooth-close ở cả hai phía, ta được
$$ \big\lvert \mathbb{E}[\psi(F(X))] - \mathbb{E}[\psi(F(Y))] \big\rvert \le 2 \sqrt{2/\pi} \, L \eta + \frac{c_4 L \delta}{12 \, \eta^3} . $$
Nếu $\delta = 0$, cho $\eta \to 0$. Trong trường hợp ngược lại, dùng giá trị nhỏ nhất $\frac{4}{3} a^{3/4} (3b)^{1/4}$ của $a \eta + b \eta^{-3}$ từ chứng minh của @prop:gsip-sums. Với $a = 2 \sqrt{2/\pi}$ và $b = c_4 \delta/12$, giá trị này bằng $1.4839 \, \delta^{1/4}$ nhân với $L$, đạt tại $\eta = 0.697 \, \delta^{1/4}$.

Phần 2. Ở đây ta cần một hàm bậc thang trơn có đạo hàm cấp ba Lipschitz. Đặt $r(v) = 1 - 35 v^4 + 84 v^5 - 70 v^6 + 20 v^7$ với $0 \le v \le 1$, với $r = 1$ trên $(-\infty, 0)$ và $r = 0$ trên $(1, \infty)$. Khi đó $r(0) = 1$, $r(1) = 0$ và $r'(v) = -140 \, v^3 (1 - v)^3$. Vậy $r$ giảm, và $r'$, $r''$ và $r'''$ bằng không tại $0$ và $1$. Do đó $r$ có đạo hàm cấp ba liên tục trên $\mathbb{R}$. Trên $[0, 1]$, ta có $r''''(v) = -140 \, (6 - 72 v + 180 v^2 - 120 v^3)$, và giá trị tuyệt đối lớn nhất của nó là $840$, đạt tại hai đầu mút. Đa thức bậc ba trong ngoặc có các điểm tới hạn tại $v = (1 \pm 1/\sqrt{5})/2$, nơi giá trị tuyệt đối của nó nhỏ hơn $2.7$. Vậy $r'''$ Lipschitz với hằng số $840$.

Cho $\eta > 0$ và $\psi(s) = r((s - u)/\eta)$. Khi đó $\mathbf{1}\{s \le u\} \le \psi(s) \le \mathbf{1}\{s \le u + \eta\}$, và $\psi'''$ Lipschitz với $M = 840/\eta^4$. Khi $k = 1$, ta có $\operatorname{Inf}_t[F] = a_t^2$ và $\delta = 9 \sum_t a_t^4$. Theo phần 2 của @prop:lind-gaussian-linear, $F(G)$ có phân phối chuẩn tắc. Vậy @thm:gsip-invariance và $\Phi' \le 1/\sqrt{2 \pi}$ cho
$$ \Pr[F(X) \le u] \le \mathbb{E}[\psi(F(G))] + \frac{840 \cdot 9}{12 \, \eta^4} \sum_t a_t^4 \le \Phi(u) + \frac{\eta}{\sqrt{2 \pi}} + \frac{630}{\eta^4} \sum_t a_t^4 . $$
Hàm bậc thang trơn $r((s - u + \eta)/\eta)$ cho cùng cận đó với $\Phi(u) - \Pr[F(X) \le u]$. Với $a, b > 0$, giá trị nhỏ nhất của $a \eta + b \eta^{-4}$ là $\frac{5}{4} a^{4/5} (4b)^{1/5}$, đạt tại $\eta = (4b/a)^{1/5}$. Với $a = 1/\sqrt{2 \pi}$ và $b = 630 \sum_t a_t^4$, giá trị này bằng $2.8702 \, (\sum_t a_t^4)^{1/5}$.
:::

Với các dấu và các hệ số bằng nhau $a_i = 1/\sqrt{n}$, phần 2 cho $2.87 \, n^{-1/5}$, so với $1.99 \, n^{-1/8}$ từ @prop:gsip-sums. Cận mới nhỏ hơn khi $n \ge 134$. Khi $n = 10^6$, hai cận là $0.181$ và $0.354$. Cả hai tốc độ đều còn xa cỡ thật sự $1/\sqrt{n}$.

## Các hàm phân phối ở bậc cao hơn

Khi $k = 1$, chứng minh của phần 2 dùng một sự kiện ở phía Gauss: $F(G)$ nằm trong một khoảng có độ dài $\eta$ với xác suất không quá $\eta/\sqrt{2 \pi}$. Với một đa thức bậc cao hơn, ta cần một cận như vậy cho xác suất để $F(G)$ nằm gần một điểm. Carbery và Wright đã chứng minh một cận như thế [@carberywright2001]. Ta phát biểu nó theo dạng của [@odonnell2014, Section 11.6], nơi trích dẫn Định lý 8 trong bài báo của hai tác giả. Ta không chứng minh nó ở đây.

**Định lý Carbery-Wright (chỉ phát biểu).** Có một hằng số tuyệt đối $C$ có tính chất sau. Cho $p : \mathbb{R}^n \to \mathbb{R}$ là một đa thức bậc không quá $k$, trong đó $k \ge 1$, không nhất thiết đa tuyến tính, và cho $G$ có phân phối $\gamma_n$ với $\mathbb{E}[p(G)^2] = 1$. Khi đó, với mọi $\varepsilon > 0$,
$$ \Pr\big[ \lvert p(G) \rvert \le \varepsilon \big] \le C k \, \varepsilon^{1/k} . $$ {#eq:gsip-carbery-wright}

Với $p(z) = z^k$ và $n = 1$, xác suất này có cỡ $\varepsilon^{1/k}$, nên không thể cải thiện số mũ $1/k$. Ta thừa nhận @eq:gsip-carbery-wright. Cho $k \ge 1$ và $\operatorname{Var}(F(G)) = 1$. Khi đó, áp dụng @eq:gsip-carbery-wright cho $(F - u - \eta/2)/s$, với $s = \lVert F(G) - u - \eta/2 \rVert_2 \ge 1$, ta được $\Pr[u < F(G) \le u + \eta] \le C k \, \eta^{1/k}$. Sau đó, hàm bậc thang trơn $r$ cho, như trong phần 2,
$$ \big\lvert \Pr[F(X) \le u] - \Pr[F(G) \le u] \big\rvert \le C k \, \eta^{1/k} + \frac{70 \, \delta}{\eta^4} , $$
và $\eta = \delta^{k/(4k + 1)}$ làm cho vế phải bằng $(C k + 70) \, \delta^{1/(4k + 1)}$. @exr:gsip-cdf-degree yêu cầu trình bày các chi tiết. Nếu mọi độ ảnh hưởng đều không quá $\tau$, thì $\delta \le 9^k k \tau$, và sai số không vượt quá một hằng số nhân với $k \, \tau^{1/(4k + 1)}$.

Đây là cận mà [@odonnell2014, Theorem 11.71] phát biểu cho $X$ có phân phối đều trên hình lập phương, $F$ có bậc không quá $k$ với mọi độ ảnh hưởng không quá $\tau$, và $\operatorname{Var}(F(X)) = 1$. Mossel, O'Donnell và Oleszkiewicz chứng minh các cận loại này cho các vectơ có các tọa độ là dấu, biến Gauss hoặc biến có phân phối đều trên $[-\sqrt{3}, \sqrt{3}]$, và cho các vectơ tổng quát hơn [@mosselodonnelloleszkiewicz2010]. Số mũ $1/(4k + 1)$ nhỏ. Việc chuyển sang các hàm thử thô làm mất phần lớn sức mạnh của dạng trơn. Chương 10 chỉ cần dạng trơn, thông qua @sec:gsip-bounded.

::: check chk:gsip-tests

1. Tính $\psi_\eta$ với $\psi(s) = s$. Hằng số Lipschitz của $\psi_\eta'''$ bằng bao nhiêu?
2. Chỉ ra rằng $r(\frac{1}{2}) = \frac{1}{2}$.
3. Với $F = (x_1 + \dots + x_n)/\sqrt{n}$, cận của phần 2 trong @cor:gsip-lipschitz nhỏ hơn $0.1$ với những $n$ nào?
:::
