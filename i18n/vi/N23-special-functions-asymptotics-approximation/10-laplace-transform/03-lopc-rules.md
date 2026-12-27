---
title: "Quy tắc, tích và giới hạn"
source: content/N23-special-functions-asymptotics-approximation/10-laplace-transform/03-lopc-rules.md
source_hash: "14d5bed9"
translator: agent
reviewed_by: ""
---

## Bảng các quy tắc

Các quy tắc của N4 đúng cho mọi hàm khả tích địa phương, nhưng bây giờ cần cẩn thận với các điều kiện. Trong bảng, $f$ khả tích địa phương với hoành độ hội tụ $\sigma_c < \infty$, và $F$ là biến đổi của $f$.

| Hàm | Biến đổi | Đúng với |
| --- | --- | --- |
| $e^{at} f(t)$ với $a \in \mathbb{C}$ | $F(s - a)$ | $\operatorname{Re} s > \sigma_c + \operatorname{Re} a$ |
| $f(ct)$ với $c > 0$ | $\frac1c F\big(\frac sc\big)$ | $\operatorname{Re} s > c \sigma_c$ |
| $f(t - a)$ với $t \ge a$, và 0 với $t < a$, trong đó $a > 0$ | $e^{-as} F(s)$ | $\operatorname{Re} s > \sigma_c$ |
| $t^n f(t)$ với $n = 1, 2, \dots$ | $(-1)^n F^{(n)}(s)$ | $\operatorname{Re} s > \sigma_c$ |
| $\int_0^t f(u) \, du$ | $\frac{F(s)}{s}$ | $\operatorname{Re} s > \max(0, \sigma_c)$ |

Ba dòng đầu là các phép thế trong tích phân trên $[0, T]$. Dòng thứ tư là @eq:lopc-derivative. Đối với dòng cuối, đặt $f_1(t) = \int_0^t f(u) \, du$ và lấy một số thực $s_0 > \max(0, \sigma_c)$. Với $\Phi$ lấy từ @eq:lopc-phi, tích phân từng phần cho
$$ f_1(t) = \int_0^t e^{s_0 u} \Phi'(u) \, du = e^{s_0 t} \Phi(t) - s_0 \int_0^t e^{s_0 u} \Phi(u) \, du . $$
Hàm $\Phi$ bị chặn, nên
$$ |f_1(t)| \le 2 e^{s_0 t} \sup_{u \ge 0} |\Phi(u)| . $$ {#eq:lopc-primitive-bound}
Với $\operatorname{Re} s > s_0$, biến đổi của $f_1$ hội tụ tuyệt đối. Trong công thức
$$ \int_0^T e^{-st} f(t) \, dt = e^{-sT} f_1(T) + s \int_0^T e^{-st} f_1(t) \, dt $$
số hạng đầu ở vế phải tiến tới 0 khi $T \to \infty$. Đây chính là quy tắc, và $s_0$ có thể là bất kỳ số nào lớn hơn $\max(0, \sigma_c)$.

Quy tắc cho đạo hàm là dòng cuối, đọc theo chiều kia. Giả sử $f$ liên tục tuyệt đối trên mỗi khoảng $[0, T]$, và biến đổi của $f'$ có hoành độ hội tụ $\sigma < \infty$. Khi đó $f(t) = f(0) + \int_0^t f'(u) \, du$, và
$$ \mathcal{L}\{f'\}(s) = s F(s) - f(0) \qquad (\operatorname{Re} s > \max(0, \sigma)) . $$ {#eq:lopc-derivative-rule}
Ở đây sự hội tụ của biến đổi của $f$ là một kết quả, và ta không giả thiết một cận nào cho $f$. Chiều ngược lại là sai: $f$ có thể có biến đổi trong khi $f'$ có hoành độ lớn hơn. Với $f(t) = \sin(e^t)$, tích phân Laplace của $f$ hội tụ tại mỗi $s$ có $\operatorname{Re} s > -1$, còn $f'(t) = e^t \cos(e^t)$ cần $\operatorname{Re} s > 0$, theo @ex:lopc-abscissa.

## Biến đổi của một hàm Bessel

::: example ex:lopc-bessel (Biến đổi của $J_0$)
Ta muốn tìm biến đổi của [[bessel-function|hàm Bessel]] $J_0(t) = \sum_{m \ge 0} \frac{(-1)^m}{(m!)^2} \big( \frac t2 \big)^{2m}$ (@def:frob-bessel). Cho $s > 1$. Tổng các môđun của các số hạng không vượt quá $\sum_m \frac{t^{2m}}{(2m)!} \le e^t$, vì $4^m (m!)^2 \ge (2m)!$. Vậy ta có thể lấy tích phân theo từng số hạng (@thm:mct-dominated cho các tổng riêng). Với $\mathcal{L}\{t^{2m}\} = (2m)! \, s^{-2m-1}$,
$$ \mathcal{L}J_0(s) = \sum_{m=0}^{\infty} \frac{(-1)^m (2m)!}{4^m (m!)^2} \, s^{-2m-1} = \frac1s \sum_{m=0}^\infty \binom{-1/2}{m} s^{-2m} = \frac1s \Big( 1 + \frac{1}{s^2} \Big)^{-1/2} = \frac{1}{\sqrt{s^2 + 1}} , $$
theo chuỗi nhị thức (@prop:cps-binomial).

Điều này đúng với $s > 1$, nhưng một điều mạnh hơn cũng đúng. Từ $J_0'' + \frac1t J_0' + J_0 = 0$, ta được $\big( J_0^2 + (J_0')^2 \big)' = -\frac2t (J_0')^2 \le 0$ với $t > 0$. Vậy $J_0^2 + (J_0')^2$ không vượt quá giá trị 1 của nó tại $t = 0$, và $|J_0| \le 1$. Do đó biến đổi hội tụ tuyệt đối với $\operatorname{Re} s > 0$ và chỉnh hình ở đó. Số $s^2 + 1$ chỉ thuộc $(-\infty, 0]$ khi $s$ thuần ảo. Vậy $\frac{1}{\sqrt{s^2 + 1}}$ với căn chính cũng chỉnh hình với $\operatorname{Re} s > 0$. Theo [[identity-theorem|định lý đồng nhất]] (@thm:cif-identity),
$$ \mathcal{L}J_0(s) = \frac{1}{\sqrt{s^2 + 1}} \qquad (\operatorname{Re} s > 0) . $$ {#eq:lopc-bessel}
:::

Phương pháp này là điển hình. Một phép tính với $s$ thực lớn cho công thức, và định lý đồng nhất đưa công thức ấy ra cả nửa mặt phẳng.

## Tích chập

Với các hàm $f$ và $g$ khả tích địa phương trên $[0, \infty)$, đặt
$$ (f * g)(t) = \int_0^t f(t - u) \, g(u) \, du . $$ {#eq:lopc-convolution}
Đây là tích chập của N6 (@def:fub-convolution) nếu ta mở rộng $f$ và $g$ bằng 0 lên nửa trục âm. Đối với hai hàm có điểm kỳ dị, tích phân này có thể bằng vô hạn tại một số điểm. Ví dụ, cho $f(t) = t^{-1/2}$ và $g(t) = |t - 1|^{-1/2}$. Khi đó $(f * g)(1) = \int_0^1 (1 - u)^{-1/2} (1 - u)^{-1/2} \, du = \infty$.

::: theorem thm:lopc-convolution (Biến đổi của một tích chập) {lean="none: Mathlib có tích chập và không có định lý nào về biến đổi Laplace của tích chập"}
Cho $f$ và $g$ khả tích địa phương trên $[0, \infty)$.

1. Tích phân @eq:lopc-convolution hội tụ tuyệt đối với hầu hết mọi $t \ge 0$. Hàm $f * g$ khả tích địa phương, và $f * g = g * f$ hầu khắp nơi.
2. Nếu các biến đổi của $f$ và $g$ hội tụ tuyệt đối tại $s \in \mathbb{C}$, thì biến đổi của $f * g$ cũng vậy, và
$$ \mathcal{L}\{f * g\}(s) = F(s) \, G(s) . $$ {#eq:lopc-product}
:::

::: proof
*Phần 1.* Cố định $T > 0$. Gọi $f_T$ và $g_T$ là các hàm bằng $f$ và $g$ trên $[0, T]$ và bằng 0 trên phần còn lại của $\mathbb{R}$. Hai hàm này khả tích trên $\mathbb{R}$. Theo @prop:fub-convolution-l1, tích phân $\int f_T(t - u) \, g_T(u) \, du$ hội tụ tuyệt đối với hầu hết mọi $t$, và là một hàm khả tích của $t$. Với $0 \le t \le T$, hàm dưới dấu tích phân bằng 0 trừ khi $0 \le u \le t$, và ở đó $f_T$ và $g_T$ bằng $f$ và $g$. Vậy tích phân bằng $(f * g)(t)$ với hầu hết mọi $t \in [0, T]$, và $\int_0^T |f * g| \, dt < \infty$. Số $T$ là tùy ý. Phép thế $u \to t - u$ cho $f * g = g * f$ ở mọi nơi tích phân hội tụ.

*Phần 2.* Đặt $f_s(t) = e^{-st} f(t)$ và $g_s(t) = e^{-st} g(t)$ với $t \ge 0$, và đặt cả hai bằng 0 với $t < 0$. Theo giả thiết, cả hai khả tích trên $\mathbb{R}$. Vì $e^{-s(t - u)} e^{-su} = e^{-st}$, ta có $(f_s * g_s)(t) = e^{-st} (f * g)(t)$ với hầu hết mọi $t \ge 0$. Theo @prop:fub-convolution-l1, hàm này khả tích, và tích phân của nó là tích của các tích phân của $f_s$ và $g_s$. Đây chính là @eq:lopc-product.
:::

::: example ex:lopc-bessel-convolution (Một tích phân không cần tính)
Theo @eq:lopc-bessel và định lý trên, biến đổi của $J_0 * J_0$ là $\frac{1}{s^2 + 1}$ với $\operatorname{Re} s > 0$. Đây là biến đổi của $\sin t$. Cả hai hàm đều liên tục, nên theo @cor:lopc-unique,
$$ \int_0^t J_0(t - u) \, J_0(u) \, du = \sin t \qquad (t \ge 0) . $$
Với $t = 2$, cả hai vế là $0.909297$ với sáu chữ số.
:::

Định lý cần sự hội tụ tuyệt đối cho cả hai hàm. Trong @ex:lopc-abscissa, điều này nghĩa là $\operatorname{Re} s > 1$, mặc dù $F$ hội tụ với $\operatorname{Re} s > 0$.

## Hai đầu

Giá trị $t$ lớn đi với $s$ nhỏ, và $t$ nhỏ đi với $s$ lớn. Lý do là $e^{-st}$ gần bằng 1 khi $t$ nhỏ hơn $\frac1s$ nhiều và gần bằng 0 khi $t$ lớn hơn $\frac1s$ nhiều.

::: proposition prop:lopc-limits (Giới hạn ở hai đầu) {lean="none: Mathlib không có phát biểu nào về các giới hạn của một biến đổi Laplace"}
Cho $f$ khả tích địa phương trên $[0, \infty)$, và cho $s$ thực.

1. Nếu $f(t) \to L$ khi $t \to \infty$, thì biến đổi hội tụ tuyệt đối với $s > 0$, và $s F(s) \to L$ khi $s \to 0+$.
2. Nếu biến đổi hội tụ tại một điểm nào đó và $f(t) \to A$ khi $t \to 0+$, thì $s F(s) \to A$ khi $s \to +\infty$.
:::

::: proof
*Phần 1.* Cho $\varepsilon > 0$, và lấy $T$ sao cho $|f(t) - L| \le \varepsilon$ với $t \ge T$. Khi đó $f$ bị chặn trên $[T, \infty)$ và khả tích trên $[0, T]$, nên biến đổi hội tụ tuyệt đối với $s > 0$. Vì $s \int_0^\infty e^{-st} \, dt = 1$,
$$ |s F(s) - L| = \Big| s \int_0^\infty e^{-st} \big( f(t) - L \big) \, dt \Big| \le s \int_0^T |f(t) - L| \, dt + \varepsilon . $$
Số hạng đầu tiến tới 0 khi $s \to 0+$. Vậy giới hạn trên của $|s F(s) - L|$ không vượt quá $\varepsilon$, với mỗi $\varepsilon > 0$.

*Phần 2.* Theo @thm:lopc-abscissa, có một số thực $s_0$ mà tại đó biến đổi hội tụ. Cho $\varepsilon > 0$, và lấy $\delta > 0$ sao cho $|f(t) - A| \le \varepsilon$ với $0 < t \le \delta$. Với $s > \max(0, s_0)$,
$$ s F(s) - A = s \int_0^\delta e^{-st} \big( f(t) - A \big) \, dt - A e^{-s\delta} + s \int_\delta^\infty e^{-st} f(t) \, dt . $$
Số hạng đầu có môđun không vượt quá $\varepsilon$, và số hạng thứ hai tiến tới 0 khi $s \to \infty$. Tích phân thứ ba có thể chỉ hội tụ có điều kiện. Với $\rho$ lấy từ @eq:lopc-rest, $R = \sup_{t \ge 0} |\rho(t)|$ và $w = s - s_0 > 0$, @eq:lopc-parts với $T = \delta$ và $T' \to \infty$ cho
$$ \Big| \int_\delta^\infty e^{-st} f(t) \, dt \Big| \le e^{-w\delta} R + w \int_\delta^\infty e^{-wt} R \, dt = 2 R e^{-(s - s_0) \delta} . $$ {#eq:lopc-tail}
Đại lượng này nhân với $s$ tiến tới 0 khi $s \to \infty$. Vậy giới hạn trên của $|s F(s) - A|$ không vượt quá $\varepsilon$.
:::

Phần 1 là một định lý kiểu Abel: hàm có một giới hạn, nên một trung bình của hàm ấy có cùng giới hạn. Số $s F(s)$ là một trung bình của $f$ với mật độ $s e^{-st}$. Mệnh đề đảo là sai, như @exr:lopc-no-converse cho thấy. Mệnh đề đảo trở thành đúng khi có thêm một điều kiện Tauber đối với $f$, như trong Chương 4.

::: check chk:lopc-rules
1. Tìm biến đổi của $t e^{-t} J_0(t)$ với $\operatorname{Re} s > -1$.
2. Cho $f(t) = 1$ với $0 \le t < 1$ và $f(t) = 0$ với $t \ge 1$. Tìm $f * f$ và biến đổi của nó.
3. Hàm $F(s) = \frac{s}{s + 1}$ chỉnh hình với $\operatorname{Re} s > -1$. Chỉ ra rằng hàm này không phải là biến đổi của hàm khả tích địa phương nào. Áp dụng @prop:lopc-limits cho hàm $\Phi$ trong @eq:lopc-by-parts.
:::
