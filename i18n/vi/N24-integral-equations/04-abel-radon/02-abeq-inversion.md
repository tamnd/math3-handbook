---
title: "Phép nghịch đảo"
source: content/N24-integral-equations/04-abel-radon/02-abeq-inversion.md
source_hash: "ff4e21fe"
translator: agent
reviewed_by: ""
---

Cho $0 < \alpha < 1$ và $T > 0$. *Phương trình Abel* là
$$ \int_0^t \frac{u(s)}{(t - s)^\alpha} \, ds = f(t) , \qquad 0 < t < T . $$ {#eq:abeq-abel}
Bài toán hạt cườm có $\alpha = \frac12$, hàm ẩn $S'$ và vế phải $\sqrt{2g} \, T(h)$. Nhân này có kỳ dị yếu (@def:volt-weak), và @sec:volt-weak đã xét những nhân như vậy trong các phương trình loại hai. Với phương trình loại một, chuỗi của nhân giải không giúp được gì. Nhân cũng không có giá trị trên đường chéo, nên @thm:volt-first-kind không áp dụng được.

## Tích phân cấp bất kỳ

Với $\beta > 0$, đặt
$$ (J^\beta u)(t) = \frac{1}{\Gamma(\beta)} \int_0^t (t - s)^{\beta - 1} u(s) \, ds . $$ {#eq:abeq-order}
Ta gọi $J^\beta u$ là tích phân cấp $\beta$ của $u$. Tên gọi này đến từ các số nguyên dương: $J^1 u$ là tích phân của $u$ từ 0 đến $t$, và $J^n u$ là kết quả của $n$ lần lấy tích phân như vậy (@prop:bop-volterra-powers). Theo @lem:volt-weak-composition, $J^\beta$ là một toán tử bị chặn trên $L^1(0, T)$, và toán tử này ánh xạ $C[0, T]$ vào chính nó. Cũng bổ đề ấy cùng với @eq:volt-beta-integral cho nhân của tích hai toán tử như vậy, và ta được
$$ J^\beta J^\gamma = J^{\beta + \gamma} , \qquad \beta, \gamma > 0 . $$ {#eq:abeq-semigroup}

@fig:abeq-orders cho thấy $J^\beta$ của hằng số 1. Theo cùng công thức tích phân ấy, với mọi $\gamma > -1$,
$$ J^\beta t^\gamma = \frac{\Gamma(\gamma + 1)}{\Gamma(\gamma + \beta + 1)} \, t^{\gamma + \beta} . $$ {#eq:abeq-power}

::: figure fig:abeq-orders {fig=n24-abeq-orders width=0.72}
Các tích phân $J^\beta 1 = \frac{t^\beta}{\Gamma(\beta + 1)}$ với $\beta = \frac14, \frac12, \frac34, 1$. Với $\beta < 1$, đồ thị có tiếp tuyến thẳng đứng tại 0.
:::

Phương trình Abel là $\Gamma(1 - \alpha) \, J^{1 - \alpha} u = f$. Vậy dữ kiện là một tích phân cấp $1 - \alpha$ của $u$. Ta lấy tích phân một lần nữa, với cấp $\alpha$. Khi đó tổng của hai cấp bằng 1, và một đạo hàm thông thường cho $u$.

::: theorem thm:abeq-inversion (Phép nghịch đảo Abel) {lean="none: Mathlib không có phương trình Abel"}
Cho $0 < \alpha < 1$, cho $f \in L^1(0, T)$, và đặt $g(x) = \int_0^x f(t) \, (x - t)^{\alpha - 1} \, dt$.

1. Nếu $u \in L^1(0, T)$ thỏa mãn @eq:abeq-abel với hầu khắp $t$, thì $g(x) = \frac{\pi}{\sin \pi\alpha} \int_0^x u(s) \, ds$ với hầu khắp $x$. Vậy @eq:abeq-abel có nhiều nhất một nghiệm trong $L^1(0, T)$, và nghiệm đó là
$$ u(x) = \frac{\sin \pi\alpha}{\pi} \, \frac{d}{dx} \int_0^x \frac{f(t)}{(x - t)^{1 - \alpha}} \, dt . $$ {#eq:abeq-inversion}
2. Tồn tại một nghiệm $u \in L^1(0, T)$ khi và chỉ khi $g$ hầu khắp nơi bằng một hàm $G$ liên tục tuyệt đối trên $[0, T]$ với $G(0) = 0$. Khi đó $u = \frac{\sin \pi\alpha}{\pi} \, G'$.
:::

Trong @eq:abeq-inversion, tích phân được hiểu là hàm $G$ của phần 2, và đạo hàm tồn tại hầu khắp nơi.

::: proof
*Phần 1.* Đặt $\beta = 1 - \alpha$ trong @eq:volt-beta-integral. Với $s < x$, đẳng thức ấy cùng với công thức phản xạ của Euler (@thm:gz-reflection) cho ta
$$ \int_s^x \frac{dt}{(x - t)^{1 - \alpha} (t - s)^\alpha} = B(\alpha, 1 - \alpha) = \Gamma(\alpha) \Gamma(1 - \alpha) = \frac{\pi}{\sin \pi\alpha} . $$ {#eq:abeq-reflection}
Số ở vế phải không phụ thuộc vào $s$ và cũng không phụ thuộc vào $x$. Thay $f = \Gamma(1 - \alpha) \, J^{1 - \alpha} u$ vào $g = \Gamma(\alpha) \, J^\alpha f$. Theo @eq:abeq-semigroup,
$$ g = \Gamma(\alpha) \Gamma(1 - \alpha) \, J^\alpha J^{1 - \alpha} u = \frac{\pi}{\sin \pi\alpha} \, J^1 u $$
hầu khắp nơi. Việc đổi thứ tự lấy tích phân, với các giá trị tuyệt đối, là một phần của @lem:volt-weak-composition. Hàm $J^1 u$ liên tục tuyệt đối, bằng 0 tại 0, và có đạo hàm bằng $u$ hầu khắp nơi (@thm:ldiff-ftc, cho phần thực và cho phần ảo). Đó là @eq:abeq-inversion, và công thức này xác định $u$.

*Phần 2.* Nếu có một nghiệm, thì phần 1 cho $G = \frac{\pi}{\sin \pi\alpha} J^1 u$. Ngược lại, cho $G$ liên tục tuyệt đối với $G(0) = 0$ và $G = g$ hầu khắp nơi. Khi đó $u = \frac{\sin \pi\alpha}{\pi} G'$ thuộc $L^1(0, T)$. Ta phải chỉ ra rằng $u$ này là một nghiệm. Gọi $f_1 = \Gamma(1 - \alpha) \, J^{1 - \alpha} u$ là vế trái của @eq:abeq-abel với $u$ này. Phần 1 với $f_1$ thay cho $f$ cho
$$ \Gamma(\alpha) \, J^\alpha f_1 = \frac{\pi}{\sin \pi\alpha} \, J^1 u = J^1 G' = G = \Gamma(\alpha) \, J^\alpha f $$
hầu khắp nơi. Vậy $J^\alpha (f_1 - f) = 0$. Áp dụng $J^{1 - \alpha}$, ta được $J^1 (f_1 - f) = 0$. Hàm hằng 0 có đạo hàm bằng 0, nên $f_1 = f$ hầu khắp nơi.
:::

Trong công thức này, đạo hàm đứng bên ngoài tích phân. Với dữ kiện trơn, ta có thể đưa đạo hàm vào bên trong. Khi đó một giá trị $f(0) \ne 0$ để lại một số hạng riêng.

::: corollary cor:abeq-smooth-data (Dữ kiện trơn) {lean="none: Mathlib không có phương trình Abel"}
Cho $f$ liên tục tuyệt đối trên $[0, T]$. Khi đó @eq:abeq-abel có đúng một nghiệm trong $L^1(0, T)$, và với hầu khắp $t$ nghiệm này là
$$ u(t) = \frac{\sin \pi\alpha}{\pi} \bigg( \frac{f(0)}{t^{1 - \alpha}} + \int_0^t \frac{f'(s)}{(t - s)^{1 - \alpha}} \, ds \bigg) . $$ {#eq:abeq-smooth-data}
Nếu $f \in C^1[0, T]$ và $f(0) = 0$, thì nghiệm liên tục trên $[0, T]$, và $u(0) = 0$.
:::

::: proof
Ta có $f = f(0) + J^1 f'$. Theo @eq:abeq-power, $J^\alpha 1 = \frac{t^\alpha}{\Gamma(\alpha + 1)}$, và hàm này là $J^1 \frac{t^{\alpha - 1}}{\Gamma(\alpha)}$. Vậy
$$ g = \Gamma(\alpha) \, J^\alpha f = J^1 \big( f(0) \, t^{\alpha - 1} + \Gamma(\alpha) \, J^\alpha f' \big) . $$
Hàm trong ngoặc thuộc $L^1(0, T)$. Vậy $g$ liên tục tuyệt đối với $g(0) = 0$, và phần 2 của @thm:abeq-inversion cho @eq:abeq-smooth-data. Nếu $f'$ liên tục và $f(0) = 0$, thì $u$ là một bội của $J^\alpha f'$. Hàm $J^\alpha f'$ liên tục và có độ lớn không vượt quá $\frac{t^\alpha}{\Gamma(\alpha + 1)} \max |f'|$.
:::

::: example ex:abeq-powers (Các lũy thừa của $t$)
Cho $f(t) = t^\gamma$ với $\gamma > -1$. Ta tìm nghiệm dạng $u = c \, t^{\gamma + \alpha - 1}$. Hàm này thuộc $L^1$ nếu $\gamma + \alpha > 0$, và khi đó @eq:abeq-power cho
$$ u(t) = \frac{\Gamma(\gamma + 1)}{\Gamma(1 - \alpha) \, \Gamma(\gamma + \alpha)} \, t^{\gamma + \alpha - 1} . $$ {#eq:abeq-power-solution}
Với $\alpha = \frac12$ và $\gamma = \frac12$, nghiệm là hằng số $\frac{\Gamma(3/2)}{\Gamma(1/2) \Gamma(1)} = \frac12$. Kiểm tra: $\int_0^t \frac{ds}{2\sqrt{t - s}} = \sqrt t$. Với $\gamma = \frac32$, nghiệm là $\frac34 t$.

Với $-1 < \gamma \le -\alpha$, không có nghiệm trong $L^1$. Ở đây $g$ là một bội của $x^{\gamma + \alpha}$. Hàm này là một hằng số khác 0 với $\gamma = -\alpha$, và không bị chặn ở gần 0 với $\gamma < -\alpha$. Vậy $g$ không bằng một hàm liên tục tuyệt đối có giá trị 0 tại 0. Trong trường hợp $\gamma = -\alpha$, vế phải là chính nhân $t^{-\alpha}$. “Nghiệm” khi ấy sẽ là khối lượng 1 đặt tại điểm 0, và đó không phải là một hàm.
:::

Một nghiệm trong $L^1$ không nhất thiết bị chặn. Nếu $|u| \le M$, thì $|f(t)| \le \frac{M}{1 - \alpha} \, t^{1 - \alpha}$, nên $f$ tiến tới 0 tại 0. Vì vậy, với một hàm $f$ liên tục và $f(0) \ne 0$, nghiệm không bao giờ bị chặn. Bài toán hạt cườm cho thấy vì sao điều này hợp lý: một sợi dây mà trên đó một quãng đường ngắn mất nhiều thời gian phải gần như nằm ngang ở gần mặt đất, nên $S'(y)$ không thể bị chặn khi $y \to 0$.

## Chương trình

Một chương trình tính $g$ rồi lấy đạo hàm của $g$ cũng dùng được. Cách đơn giản hơn là thay $u$ bằng một hàm bậc thang và dùng phương trình tại các đầu mút của các bước.

::: algorithm alg:abeq-invert (Giải phương trình Abel bằng hàm bậc thang)
Đầu vào: các số `f[i-1]`, bằng $f(ih)$ với $i = 1, \dots, n$, số mũ `a`, bằng $\alpha$, bước $h$ và một hàm `k`. Với @eq:abeq-abel, ta lấy $k = 1$. Một hàm $k$ khác cho phương trình của @sec:abeq-general. Đầu ra: các số `u[j]`, là các xấp xỉ của $u$ tại điểm giữa của bước từ $jh$ đến $(j + 1)h$. Hàm `weight` trả về giá trị chính xác của tích phân $\int (t - s)^{-\alpha} \, ds$ trên một bước. Mỗi phương trình chứa một ẩn mới, nên chương trình tìm các giá trị từ trái sang phải. Đó là hàm `Invert` của `examples/N24/abel`.

```go file=examples/N24/abel/abel.go region=invert
u := make([]float64, len(f))
for i := range u {
    t := float64(i+1) * h
    rest := f[i]
    for j := 0; j <= i; j++ {
        lo, hi := float64(j)*h, float64(j+1)*h
        w := k(t, (lo+hi)/2) * weight(t, lo, hi, a)
        if j < i {
            rest -= w * u[j]
        } else {
            u[i] = rest / w
        }
    }
}
return u
```
:::

Với $f(t) = \sqrt t$ và $\alpha = \frac12$, nghiệm là hằng số $\frac12$. Một hàm bậc thang có thể bằng hằng số này, và chương trình cho kết quả chính xác, chỉ sai khác do làm tròn. Với $f(t) = t$, nghiệm là $\frac2\pi \sqrt t$. Bảng sau cho sai số lớn nhất tại các điểm giữa của các bước nằm giữa $\frac12$ và 1.

| $n$ | 50 | 100 | 200 | 400 |
| --- | --- | --- | --- | --- |
| sai số lớn nhất | $2.24 \cdot 10^{-5}$ | $5.62 \cdot 10^{-6}$ | $1.41 \cdot 10^{-6}$ | $3.52 \cdot 10^{-7}$ |

Khi bước giảm một nửa, sai số còn một phần tư. Ở gần 0, sai số lớn hơn, vì nghiệm $\frac2\pi \sqrt t$ có tiếp tuyến thẳng đứng tại đó. Trong bước đầu tiên có độ dài $h$, sai số vào khoảng $0.05 \sqrt h$. Sai số này là $0.0070$ với 50 bước và $0.0025$ với 400 bước.

::: check chk:abeq-inversion
1. Giải $\int_0^t \frac{u(s)}{\sqrt[3]{t - s}} \, ds = t$.
2. Cho $f(t) = 0$ với $t < \frac12$ và $f(t) = 1$ với $t \ge \frac12$. Phương trình @eq:abeq-abel có nghiệm trong $L^1(0, 1)$ không, dù $f$ có một bước nhảy? Hãy tìm nghiệm ấy.
3. Trong chứng minh của phần 2 của @thm:abeq-inversion, ta dùng sự kiện rằng $J^\alpha w = 0$ kéo theo $w = 0$ với $w \in L^1(0, T)$. Chỉ ra điều tương tự cho $J^\beta$ với mỗi $\beta > 0$.
:::
