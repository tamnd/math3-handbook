---
title: Định lý Berry-Esseen
source: content/P3-probability-theory/07-lindeberg-feller/06-lind-berry-esseen.md
source_hash: "6ad18c86"
translator: agent
reviewed_by: ""
---

P1 đã phát biểu cận Berry-Esseen với hằng số $0.4748$ và không chứng minh (@prop:berry-esseen). Mục này chứng minh nó với hằng số $3$, dưới tên **định lý Berry-Esseen**. Chứng minh cần một công cụ mới: một bất đẳng thức biến một cận cho hàm đặc trưng thành một cận cho hàm phân phối.

## Sai số chính xác với phân phối nhị thức

::: example ex:lind-binomial-error (Phân phối nhị thức với p = 0.1)
Cho $S_n$ có phân phối nhị thức với các tham số $n$ và $p = 0.1$, và đặt $d_n = \sup_x \lvert \mathbb{P}(S_n \le x) - \Phi((x - np)/\sqrt{npq}) \rvert$. Phân phối nhị thức là một phân phối lưới, nên cận trên đúng đạt tại một nguyên tử, lấy từ bên trái hoặc từ bên phải. @alg:lind-berry-esseen tính nó từ phân phối chính xác. Với một lần thử, $\rho/\sigma^3 = (p^2 + q^2)/\sqrt{pq} = 2.7333$. Bảng cho $d_n$, tích $\sqrt{n} \, d_n$, và tỉ số của $d_n$ với $\rho/(\sigma^3 \sqrt{n})$.

| $n$ | $10$ | $100$ | $1000$ | $10^4$ |
|:---|---:|---:|---:|---:|
| $d_n$ | $0.23610$ | $0.08316$ | $0.02660$ | $0.00842$ |
| $\sqrt{n} \, d_n$ | $0.7466$ | $0.8316$ | $0.8411$ | $0.8421$ |
| $d_n \sigma^3 \sqrt{n} / \rho$ | $0.2732$ | $0.3042$ | $0.3077$ | $0.3081$ |

Với đồng xu cân đối, $\rho/\sigma^3 = 1$ và $\sqrt{n} \, d_n$ bằng $0.3891$, $0.3979$, $0.3988$ và $0.3989$. Vậy $d_n$ giảm như $1/\sqrt{n}$, và hằng số đứng trước $\rho/(\sigma^3 \sqrt{n})$ luôn nhỏ hơn $0.4$ trong cả hai trường hợp.
:::

::: algorithm alg:lind-berry-esseen (Sai số chính xác với phân phối nhị thức)
```go file=examples/P3/clt/clt.go region=berryesseen
m, s := float64(n)*p, math.Sqrt(float64(n)*p*(1-p))
return KolmogorovLattice(Binomial(n, p), m, s)
```
:::

`Binomial` tính các xác suất $\binom{n}{k} p^k q^{n-k}$ bằng lôgarit của hàm gamma, và `KolmogorovLattice` so sánh hàm phân phối với $\Phi$ tại mỗi nguyên tử, từ cả hai phía. Nó cần $O(n)$ bước. @fig:lind-berry-esseen vẽ khoảng cách với $n = 100$ và tích $\sqrt{n} \, d_n$ với cả hai giá trị của $p$.

::: figure fig:lind-berry-esseen {fig=p3-lind-berry-esseen width=1.0 panels=2}
(a) Hàm phân phối của phân phối nhị thức chuẩn hóa với $n = 100$ và $p = 0.1$, so với $\Phi$. Khoảng cách lớn nhất, $0.083$, nằm tại một bước nhảy. (b) Tích $\sqrt{n} \, d_n$ theo $\log_{10} n$, với $p = 0.1$ (chấm) và $p = 0.5$ (vòng tròn), cùng các cận Berry-Esseen $0.4748 \rho/\sigma^3$ (nét đứt).
:::

## Bất đẳng thức làm trơn

Một hàm phân phối $F$ không trơn, và hàm đặc trưng của nó không nhất thiết khả tích. Ý tưởng là cộng thêm một biến nhỏ độc lập $Y$ có phân phối trơn, mà hàm đặc trưng bằng không bên ngoài $[-T, T]$. Khi đó công thức nghịch đảo áp dụng được cho $X + Y$, và sai số mà $Y$ thêm vào có cỡ $1/T$. Phân phối của $Y$ lấy từ @prop:chf-polya. Sau khi co giãn theo $1/T$, nó có hàm mật độ và hàm đặc trưng
$$ h_T(y) = \frac{1 - \cos Ty}{\pi T y^2} , \qquad \omega_T(t) = \Big( 1 - \frac{\lvert t \rvert}{T} \Big)_+ . $$ {#eq:lind-smoothing-kernel}

::: proposition prop:lind-smoothing (Bất đẳng thức làm trơn)
Cho $F$ và $G$ là các hàm phân phối có các hàm đặc trưng $\varphi$ và $\gamma$ và các mômen tuyệt đối bậc nhất hữu hạn. Giả sử $G$ có một hàm mật độ bị chặn bởi $m$. Khi đó với mỗi $T > 0$,
$$ \sup_x \lvert F(x) - G(x) \rvert \le \frac{1}{\pi} \int_{-T}^{T} \frac{\lvert \varphi(t) - \gamma(t) \rvert}{\lvert t \rvert} \, dt + \frac{24 m}{\pi T} . $$ {#eq:lind-smoothing}
:::

::: proof
Đặt $\Delta = F - G$, $\eta = \sup_x \lvert \Delta(x) \rvert$, và $\eta_T = \frac{1}{2\pi} \int_{-T}^{T} \lvert \varphi(t) - \gamma(t) \rvert / \lvert t \rvert \, dt$. Khi đó @eq:lind-smoothing nói rằng $\eta \le 2 \eta_T + 24m/(\pi T)$. Ta có thể giả sử $\eta_T < \infty$. Thật ra $\lvert \varphi(t) - 1 \rvert \le \lvert t \rvert \int \lvert x \rvert \, dF(x)$, do $\lvert e^{iu} - 1 \rvert \le \lvert u \rvert$, và điều tương tự đúng với $\gamma$, nên hàm dưới dấu tích phân bị chặn.

Bước 1. Cho $X \sim F$, $X' \sim G$, và $Y$ có hàm mật độ $h_T$, độc lập với $X$ và với $X'$. Theo @prop:chf-sum, $X + Y$ và $X' + Y$ có các hàm đặc trưng $\varphi \omega_T$ và $\gamma \omega_T$. Chúng bằng không bên ngoài $[-T, T]$, nên theo @prop:chf-density, hai phân phối có các hàm mật độ liên tục $f_T$ và $g_T$, với
$$ f_T(x) - g_T(x) = \frac{1}{2\pi} \int_{-T}^{T} e^{-itx} (\varphi(t) - \gamma(t)) \omega_T(t) \, dt . $$
Đặt $\Delta_T(x) = \mathbb{P}(X + Y \le x) - \mathbb{P}(X' + Y \le x)$. Theo định lý Fubini (@thm:fub-fubini), $\Delta_T(x) = \int \Delta(x - y) h_T(y) \, dy$. Đặt
$$ R(x) = \frac{1}{2\pi} \int_{-T}^{T} e^{-itx} \, \frac{(\varphi(t) - \gamma(t)) \omega_T(t)}{-it} \, dt . $$
Hàm $u(t) = (\varphi(t) - \gamma(t)) \omega_T(t)/(-it)$ bị chặn và bằng không bên ngoài $[-T, T]$. Theo @thm:mct-parameter-derivative, $R' = f_T - g_T = \Delta_T'$. Theo bổ đề Riemann-Lebesgue (@exr:ftc-riemann-lebesgue), $R(x) \to 0$ khi $x \to \pm \infty$, và $\Delta_T(x) \to 0$ cũng vậy, vì nó là hiệu của hai hàm phân phối. Vậy $R - \Delta_T$ là một hằng số dần tới $0$, và $\Delta_T = R$. Do đó $\lvert \Delta_T(x) \rvert \le \eta_T$ với mọi $x$.

Bước 2. Cho $0 < \varepsilon < \eta$. Trước hết giả sử $\Delta(x_0) \ge \eta - \varepsilon$ với một $x_0$ nào đó. Với $s \ge 0$, $F(x_0 + s) \ge F(x_0)$ và $G(x_0 + s) \le G(x_0) + ms$, nên $\Delta(x_0 + s) \ge \eta - \varepsilon - ms$. Đặt $h = \eta/(2m)$ và $x_1 = x_0 + h$. Với $\lvert y \rvert \le h$, điểm $x_1 - y = x_0 + (h - y)$ có $0 \le h - y \le 2h$, nên
$$ \Delta(x_1 - y) \ge \eta - \varepsilon - m(h - y) = \frac{\eta}{2} - \varepsilon + my . $$
Với $\lvert y \rvert > h$, $\Delta(x_1 - y) \ge -\eta$. Hàm mật độ $h_T$ là hàm chẵn, nên tích phân của số hạng $my$ trên $\lvert y \rvert \le h$ bằng $0$. Với $q = \mathbb{P}(\lvert Y \rvert > h)$,
$$ \eta_T \ge \Delta_T(x_1) \ge \Big( \frac{\eta}{2} - \varepsilon \Big)(1 - q) - \eta q \ge \frac{\eta}{2} - \varepsilon - \frac{3 \eta}{2} q . $$
Vì $1 - \cos Ty \le 2$, $q \le 2 \int_h^\infty \frac{2}{\pi T y^2} \, dy = \frac{4}{\pi T h}$, và $\frac{3\eta}{2} q \le \frac{6 \eta}{\pi T h} = \frac{12 m}{\pi T}$. Cho $\varepsilon \to 0$: $\eta \le 2 \eta_T + 24m/(\pi T)$. Nếu ngược lại $\Delta(x_0) \le -\eta + \varepsilon$, cùng các bước với $s \le 0$, $x_1 = x_0 - h$, và các dấu đảo ngược cho cùng cận đó.
:::

Số hạng $24m/(\pi T)$ là cái giá của việc làm trơn. Một $T$ lớn làm nó nhỏ, nhưng khi đó tích phân phủ nhiều phần hơn của đường thẳng, nơi $\varphi$ và $\gamma$ có thể khác nhau nhiều hơn. Chứng minh của định lý chọn $T$ cỡ $\sqrt{n}$.

## Định lý

::: theorem thm:lind-berry-esseen (Định lý Berry-Esseen)
Cho $X_1, X_2, \ldots$ độc lập cùng phân phối, với trung bình $\mu$, phương sai $\sigma^2 > 0$, và $\rho = \mathbb{E} \lvert X_1 - \mu \rvert^3 < \infty$. Gọi $F_n$ là hàm phân phối của $(X_1 + \cdots + X_n - n \mu)/(\sigma \sqrt{n})$. Khi đó với mỗi $n \ge 1$,
$$ \sup_x \lvert F_n(x) - \Phi(x) \rvert \le \frac{3 \rho}{\sigma^3 \sqrt{n}} . $$
:::

::: proof
Thay $X_k$ bởi $(X_k - \mu)/\sigma$. Khi đó $\mu = 0$, $\sigma = 1$, $\rho$ trở thành $\rho/\sigma^3$, và $\rho \ge 1$ theo nhận xét sau @prop:berry-esseen. Với $n \le 9$, cận không nhỏ hơn $3/\sqrt{9} = 1$, và khoảng cách giữa hai hàm phân phối không quá $1$. Vậy cho $n \ge 10$.

Gọi $\varphi$ là hàm đặc trưng của $X_1$. Khi đó $F_n$ có hàm đặc trưng $\varphi(t/\sqrt{n})^n$, theo @prop:chf-sum và phần 4 của @prop:chf-basic. Áp dụng @prop:lind-smoothing với $G = \Phi$, $m = 1/\sqrt{2\pi}$ và $T = 4\sqrt{n}/(3\rho)$. Số hạng thứ hai là
$$ \frac{24 m}{\pi T} = \frac{18}{\pi \sqrt{2\pi}} \cdot \frac{\rho}{\sqrt{n}} = 2.2858 \, \frac{\rho}{\sqrt{n}} . $$
Với số hạng thứ nhất, cố định $t$ với $\lvert t \rvert \le T$ và đặt $s = t/\sqrt{n}$, sao cho $\rho \lvert s \rvert \le 4/3$. Theo phần 3 của @thm:chf-moments với $n = 2$,
$$ \Big\lvert \varphi(s) - 1 + \frac{s^2}{2} \Big\rvert \le \frac{\rho \lvert s \rvert^3}{6} \le \frac{4}{3} \cdot \frac{s^2}{6} = \frac{2 s^2}{9} . $$
Vì $\rho \ge 1$, ta cũng có $\lvert s \rvert \le 4/3$, nên $1 - s^2/2 \ge 0$, và do đó $\lvert \varphi(s) \rvert \le 1 - s^2/2 + 2s^2/9 = 1 - 5s^2/18 \le e^{-5s^2/18}$. Đặt $a = \varphi(s)$, $b = e^{-s^2/2}$ và $c = e^{-5s^2/18}$. Khi đó $\lvert a \rvert \le c$ và $b \le c$. Theo @lem:chf-power-gap áp dụng cho $a/c$ và $b/c$,
$$ \lvert a^n - b^n \rvert = c^n \Big\lvert \Big( \frac{a}{c} \Big)^n - \Big( \frac{b}{c} \Big)^n \Big\rvert \le n c^{n-1} \lvert a - b \rvert . $$
Vì $\lvert e^{-x} - 1 + x \rvert \le x^2/2$ với $x \ge 0$, ta có $\lvert a - b \rvert \le \rho \lvert s \rvert^3/6 + s^4/8$. Với $n \ge 10$, $c^{n-1} = e^{-5(n-1)t^2/(18n)} \le e^{-t^2/4}$. Vậy
$$ \lvert \varphi(t/\sqrt{n})^n - e^{-t^2/2} \rvert \le e^{-t^2/4} \Big( \frac{\rho \lvert t \rvert^3}{6\sqrt{n}} + \frac{t^4}{8n} \Big) . $$
Chia cho $\lvert t \rvert$ và lấy tích phân trên $\mathbb{R}$, với $\int t^2 e^{-t^2/4} \, dt = 4\sqrt{\pi}$ và $\int \lvert t \rvert^3 e^{-t^2/4} \, dt = 16$:
$$ \frac{1}{\pi} \int_{-T}^{T} \frac{\lvert \varphi(t/\sqrt{n})^n - e^{-t^2/2} \rvert}{\lvert t \rvert} \, dt \le \frac{2}{3\sqrt{\pi}} \cdot \frac{\rho}{\sqrt{n}} + \frac{2}{\pi n} . $$
Vì $\rho \ge 1$ và $n \ge 10$, ta có $\frac{2}{\pi n} \le \frac{2}{\pi \sqrt{10}} \cdot \frac{\rho}{\sqrt{n}}$. Ba hằng số là $0.3761$, $0.2013$ và $2.2858$, và tổng của chúng là $2.8632 < 3$.
:::

Hằng số $3$ không phải là tốt nhất. Chứng minh bị mất mát ở mỗi bước: nhân làm trơn không phải là nhân tốt nhất, cận cho $\lvert \varphi \rvert$ còn thô, và các số hạng sai số được cộng dồn. Chứng minh đầu tiên của Esseen cho $7.59$ [@esseen1942]. Với nhiều công sức hơn hẳn, Shevtsova giảm nó xuống $0.4748$ [@shevtsova2011], và P1 trích dẫn kết quả của bà. Không có hằng số nào nhỏ hơn $0.4097$ đúng với mọi phân phối. Trong ví dụ, tỉ số $d_n \sigma^3 \sqrt{n}/\rho$ ở gần $0.31$ với $p = 0.1$ và gần $0.40$ với đồng xu cân đối.

Cùng phương pháp áp dụng được cho các số hạng độc lập có phân phối khác nhau. Khi đó $\rho/(\sigma^3 \sqrt{n})$ được thay bởi tỉ số Lyapunov $\rho_n = \sum_k \mathbb{E} \lvert X_{n,k} \rvert^3$ của @def:lind-lyapunov với $\delta = 1$. Feller chứng minh cận $6 \rho_n$ ở dạng này [@feller1971]. Với các chu trình của @ex:lind-cycles-clt, tỉ số $d_n/\rho_n$ bằng $0.3254$, $0.3007$, $0.2873$, $0.2773$ và $0.2756$ với $n = 10, 10^2, \ldots, 10^5$. Vậy sai số của xấp xỉ chuẩn cho số chu trình vào khoảng $0.28 \rho_n$, và $\rho_n$ bằng $0.29$ với $n = 10^5$. @fig:lind-opening cho thấy cả hai.

::: check chk:lind-berry-esseen
1. Với đồng xu cân đối, $\rho/\sigma^3 = 1$. $n$ phải lớn đến mức nào để cận của @thm:lind-berry-esseen không quá $0.01$? Và với cận $0.4748 \rho/(\sigma^3 \sqrt{n})$ thì sao?
2. Trong chứng minh của @prop:lind-smoothing, vì sao ta không thể lấy $Y = 0$?
3. Phân phối nhị thức với $n = 100$ và $p = 0.1$ có $d_n = 0.08316$. So sánh nó với các cận của @thm:lind-berry-esseen và của @prop:berry-esseen.
:::
