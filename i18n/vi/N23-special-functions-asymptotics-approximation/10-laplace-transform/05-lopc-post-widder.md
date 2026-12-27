---
title: "Phép nghịch đảo với các số thực"
source: content/N23-special-functions-asymptotics-approximation/10-laplace-transform/05-lopc-post-widder.md
source_hash: "a41df8f2"
translator: agent
reviewed_by: ""
---

## Các mật độ tập trung tại một điểm

Tích phân Bromwich cần $F$ trên một đường thẳng trong mặt phẳng phức. Nhưng theo @thm:lopc-lerch, các giá trị của $F$ trên nửa trục dương xác định $f$. Cũng có một công thức cho $f$ chỉ dùng số thực.

Theo @eq:lopc-derivative, đạo hàm cấp $n$ là, sai khác một dấu, tích phân của $f(u)$ với trọng $u^n e^{-su}$. Trọng này có đỉnh tại $u = \frac ns$. Với $s = \frac nt$, đỉnh nằm tại $t$, và với $n$ lớn, đỉnh hẹp. Vì vậy với $t > 0$ và $n = 1, 2, \dots$, đặt
$$ L_n f(t) = \frac{(-1)^n}{n!} \Big( \frac nt \Big)^{n+1} F^{(n)}\Big( \frac nt \Big) . $$ {#eq:lopc-widder-operator}
Biểu thức này có nghĩa nếu $\frac nt > \sigma_c$, nên với mỗi $t$, nó xác định với mọi $n$ đủ lớn. Phép thế $u = tv$ trong @eq:lopc-derivative cho
$$ L_n f(t) = \int_0^\infty k_n(v) \, f(tv) \, dv , \qquad k_n(v) = \frac{n^{n+1}}{n!} \, v^n e^{-nv} . $$ {#eq:lopc-widder-kernel}
@fig:lopc-widder cho thấy các mật độ $k_n$. Theo tích phân Euler cho hàm gamma,
$$ \int_0^\infty v^j k_n(v) \, dv = \frac{(n + j)!}{n! \, n^j} \qquad (j = 0, 1, 2, \dots) . $$ {#eq:lopc-widder-moments}
Với $j = 0$, tích phân này bằng 1. Vậy $L_n f(t)$ là một trung bình của các giá trị của $f$ ở gần $t$.

::: figure fig:lopc-widder {fig=n23-lopc-widder width=0.85}
Các mật độ $k_n(v) = \frac{n^{n+1}}{n!} v^n e^{-nv}$ với $n = 5$, $20$ và $80$. Mỗi mật độ có giá trị lớn nhất tại $v = 1$, khoảng $\sqrt{n/(2\pi)}$. Độ lệch chuẩn là $\sqrt{n + 1}/n$. Khi cấp $n$ lớn gấp bốn lần, đỉnh có bề rộng còn khoảng một nửa.
:::

Ta cần một cận cho $k_n$ ở xa đỉnh. Đặt $\varphi(v) = v e^{1 - v}$. Hàm này tăng trên $[0, 1]$ từ 0 đến 1 và giảm trên $[1, \infty)$. Vì $n! \ge (\frac ne)^n$,
$$ k_n(v) = \frac{n^{n+1}}{n! \, e^n} \, \varphi(v)^n \le n \, \varphi(v)^n . $$ {#eq:lopc-widder-bound}

::: theorem thm:lopc-post-widder (Post và Widder) {lean="none: Mathlib không có công thức nghịch đảo nào dùng các đạo hàm của biến đổi"}
Cho $f$ khả tích địa phương trên $[0, \infty)$, và giả sử biến đổi của $f$ hội tụ tại một điểm nào đó.

1. Nếu $f$ liên tục tại $t > 0$, thì $L_n f(t) \to f(t)$ khi $n \to \infty$. Nếu $f$ liên tục trên một khoảng mở $J \subseteq (0, \infty)$, thì sự hội tụ là đều trên mỗi tập con compact của $J$.
2. Nếu $f(u) = f(t) + f'(t) (u - t) + \frac12 f''(t) (u - t)^2 + o\big( (u - t)^2 \big)$ khi $u \to t$, với hai số $f'(t)$ và $f''(t)$, thì
$$ L_n f(t) = f(t) + \frac1n \Big( t f'(t) + \frac{t^2}{2} f''(t) \Big) + o\Big( \frac1n \Big) \qquad (n \to \infty) . $$ {#eq:lopc-widder-error}
:::

Phần thứ nhất là **công thức Post-Widder**:
$$ f(t) = \lim_{n \to \infty} \frac{(-1)^n}{n!} \Big( \frac nt \Big)^{n+1} F^{(n)}\Big( \frac nt \Big) . $$ {#eq:lopc-post-widder}
Giả thiết của phần thứ hai đúng nếu $f$ có hai đạo hàm tại $t$. Chứng minh là phương pháp Laplace cho mật độ $k_n$. Chỉ phần ở xa về bên phải cần cẩn thận, vì ở đó tích phân có thể chỉ hội tụ có điều kiện.

::: proof
Cho $K$ là một tập con compact của $(0, \infty)$, và lấy một số thực $s_0 > 0$ mà tại đó biến đổi hội tụ. Cho $0 < \eta < 1$, và đặt $q = \max(\varphi(1 - \eta), \varphi(1 + \eta)) < 1$.

*Phần bên trái.* Với $0 \le v \le 1 - \eta$, ta có $k_n(v) \le n q^n$ theo @eq:lopc-widder-bound. Vậy với $t \in K$,
$$ \int_0^{1 - \eta} k_n(v) \, |f(tv)| \, dv \le n q^n \, \frac1t \int_0^t |f(u)| \, du , $$
và vế phải tiến tới 0 đều với $t \in K$.

*Phần bên phải.* Cho $\rho$ như trong @eq:lopc-rest và đặt $R = \sup_{t \ge 0} |\rho(t)|$. Ta viết
$$ k_n(v) f(tv) = h(v) \, e^{-s_0 tv} f(tv) , \qquad h(v) = k_n(v) \, e^{s_0 tv} . $$
Với $v \ge 1 + \eta$, đạo hàm của $\ln h$ là $\frac nv - n + s_0 t \le -\frac{n\eta}{1 + \eta} + s_0 t$. Với $n$ lớn, đạo hàm này âm với mọi $t \in K$. Vậy $h$ giảm trên $[1 + \eta, \infty)$, và $h(v) \to 0$ khi $v \to \infty$. Hàm $-\frac1t \rho(tv)$ có đạo hàm $e^{-s_0 tv} f(tv)$ hầu khắp nơi. Tích phân từng phần cho
$$ \Big| \int_{1 + \eta}^\infty k_n(v) f(tv) \, dv \Big| \le \frac Rt \Big( h(1 + \eta) + \int_{1 + \eta}^\infty |h'(v)| \, dv \Big) = \frac{2R}{t} \, h(1 + \eta) . $$
Vế phải không vượt quá $\frac{2R}{t} \, n q^n e^{2 s_0 t}$. Đại lượng này tiến tới 0 đều với $t \in K$.

*Phần 1.* Cả hai bước cũng áp dụng được cho hàm 1, và với hàm này $L_n 1 = 1$. Vậy tích phân của $k_n$ trên $|v - 1| \ge \eta$ tiến tới 0. Do đó
$$ |L_n f(t) - f(t)| \le \sup_{|v - 1| \le \eta} |f(tv) - f(t)| + o(1) . $$
Số hạng $o(1)$ là đều với $t \in K$ nếu $f$ bị chặn trên $K$. Nếu $f$ liên tục tại $t$, ta lấy $K = \{t\}$, và cận trên đúng nhỏ tùy ý khi $\eta$ nhỏ. Nếu $f$ liên tục trên $J$ và $K \subset J$ compact, thì $f$ liên tục đều trên một lân cận compact của $K$ trong $J$. Vậy cận trên đúng tiến tới 0 đều với $t \in K$ khi $\eta \to 0$.

*Phần 2.* Từ @eq:lopc-widder-moments với $j = 1, 2$,
$$ \int_0^\infty (v - 1) \, k_n(v) \, dv = \frac1n , \qquad \int_0^\infty (v - 1)^2 \, k_n(v) \, dv = \frac{(n+1)(n+2)}{n^2} - \frac{2(n + 1)}{n} + 1 = \frac{n + 2}{n^2} . $$ {#eq:lopc-widder-variance}
Gọi $p(u)$ là đa thức $f(t) + f'(t)(u - t) + \frac12 f''(t) (u - t)^2$. Theo các công thức này,
$$ L_n p(t) = f(t) + \frac{t f'(t)}{n} + \frac{t^2 f''(t)}{2} \cdot \frac{n + 2}{n^2} , $$
và biểu thức này có dạng @eq:lopc-widder-error. Cho $\varepsilon > 0$. Có một $\eta$ sao cho $|f(tv) - p(tv)| \le \varepsilon (v - 1)^2$ với $|v - 1| \le \eta$. Phần này của tích phân của $k_n(v) (f - p)(tv)$ không vượt quá $\varepsilon \frac{n + 2}{n^2} \le \frac{3\varepsilon}{n}$. Các phần với $|v - 1| \ge \eta$ là $O(n q^n)$ theo hai bước đầu, áp dụng cho $f - p$. Vậy $n \, |L_n f(t) - L_n p(t)| \le 4\varepsilon$ với $n$ đủ lớn.
:::

## Tốt cho chứng minh, kém cho tính số

::: example ex:lopc-post-widder (Sai số đối với $e^{-t}$)
Với $f(t) = e^{-t}$, ta có $F(s) = \frac{1}{s + 1}$ và $F^{(n)}(s) = \frac{(-1)^n n!}{(s + 1)^{n+1}}$. Vậy
$$ L_n f(t) = \Big( \frac{n/t}{1 + n/t} \Big)^{n+1} = \Big( 1 + \frac tn \Big)^{-n-1} , $$
và giới hạn là một giới hạn quen thuộc. Tại $t = 1$:

| $n$ | $L_n f(1)$ | $L_n f(1) - e^{-1}$ | $-\frac{1}{2n} e^{-1}$ |
| --- | --- | --- | --- |
| 10 | 0.3504939 | -0.0173855 | -0.0183940 |
| 100 | 0.3660507 | -0.0018287 | -0.0018394 |

Giới hạn là $e^{-1} = 0.3678794$. Cột cuối là số hạng đầu của sai số, $\frac1n (t f' + \frac12 t^2 f'')$. Khi cấp lớn gấp mười lần, ta được thêm một chữ số.
:::

Sai số cỡ $\frac1n$ là một khó khăn. Khó khăn kia là đạo hàm cấp $n$. Nếu ta chỉ biết $F$ qua các giá trị có sai số nào đó, thì một đạo hàm cấp cao tính bằng số là vô dụng. Giá trị chính xác của các đạo hàm có thể lấy từ một chuỗi lũy thừa, và đây là một cách làm cho một số hàm. Để tính số, ta dùng đường lấy tích phân của @sec:lopc-talbot.

Đối với các chứng minh, công thức này rất tốt. Ví dụ, công thức cho thấy $f \ge 0$ trên $(0, \infty)$ đối với một hàm $f$ liên tục mà biến đổi của nó thỏa mãn $(-1)^n F^{(n)}(s) \ge 0$ với mọi $n$ và mọi $s$ đủ lớn. Mục sau hỏi những hàm $F$ nào có tính chất này.

::: pitfall pit:lopc-widder-order (Cấp phải lớn so với $t$)
Số $L_n f(t)$ dùng $F$ ở gần điểm $\frac nt$. Nếu $\frac nt$ không lớn hơn $\sigma_c$, số này không có nghĩa. Với $f(t) = e^{2t}$ và $t = 10$, ta cần $n > 20$. Ở đây $L_n f(t) = \big( 1 - \frac{2t}{n} \big)^{-n-1}$. Giá trị này chỉ gần $e^{2t}$ khi $\frac{(2t)^2}{n} = \frac{400}{n}$ nhỏ, nên $n$ phải cỡ hàng nghìn.
:::

::: check chk:lopc-post-widder
1. Tìm $L_n f(t)$ với $f(t) = t$. So sánh sai số với @eq:lopc-widder-error.
2. Cho $f = 0$ trên $[0, 1)$ và $f = 1$ trên $[1, \infty)$. @thm:lopc-post-widder nói gì về $L_n f(t)$ với $t < 1$ và với $t > 1$?
3. Dùng @eq:lopc-widder-kernel để chỉ ra rằng: nếu $f$ liên tục và bị chặn bởi $M$, thì $|F^{(n)}(s)| \le \frac{M \, n!}{s^{n+1}}$. Ước lượng trực tiếp @eq:lopc-derivative có cho cùng một cận không?
:::
