---
title: "Phép tính toán tử"
source: content/N23-special-functions-asymptotics-approximation/10-laplace-transform/07-lopc-operational.md
source_hash: "3caecbb3"
translator: agent
reviewed_by: ""
---

## Các quy tắc của Heaviside

Oliver Heaviside giải các phương trình vi phân của vật lý bằng một ký hiệu $p$ thay cho $\frac{d}{dt}$. Ông tính với $p$ như với một số, và đánh giá các quy tắc của mình qua kết quả của chúng. Phép biến đổi đưa các quy tắc như vậy thành những phát biểu toán học. Một **phép tính toán tử** là một phương pháp thay các phép toán trên hàm, như đạo hàm và tích phân, bằng phép nhân với các hàm của một ký hiệu. Với biến đổi Laplace, ký hiệu này là biến $s$:

- đạo hàm $f'$ trở thành $s F(s) - f(0)$, theo @eq:lopc-derivative-rule;
- tích phân $\int_0^t f$ trở thành $\frac{F(s)}{s}$;
- tích chập với một hàm $k$ trở thành tích với $K(s)$.

Hai quy tắc nữa của Heaviside biến một hàm của $p$ thành một hàm của $t$. Quy tắc thứ nhất khai triển theo các lũy thừa của $\frac1p$, và quy tắc thứ hai dùng các phân thức đơn giản.

::: proposition prop:lopc-heaviside (Hai khai triển) {lean="none: Mathlib không có quy tắc toán tử nào cho biến đổi Laplace"}
1. Giả sử $|a_n| \le C R^n$ với $n = 0, 1, 2, \dots$, trong đó $C, R \ge 0$ là các hằng số. Khi đó $f(t) = \sum_{n \ge 0} a_n \frac{t^n}{n!}$ hội tụ với mọi $t \ge 0$, và
$$ F(s) = \sum_{n=0}^\infty \frac{a_n}{s^{n+1}} \qquad (\operatorname{Re} s > R) . $$ {#eq:lopc-heaviside-series}
2. Cho $P$ và $Q$ là các đa thức có $\deg P < \deg Q$, và giả sử $Q$ chỉ có các không điểm đơn $\alpha_1, \dots, \alpha_m$. Khi đó, với $\operatorname{Re} s > \max_k \operatorname{Re} \alpha_k$, hàm $\frac{P(s)}{Q(s)}$ là biến đổi của
$$ f(t) = \sum_{k=1}^m \frac{P(\alpha_k)}{Q'(\alpha_k)} \, e^{\alpha_k t} . $$ {#eq:lopc-heaviside-expansion}
:::

::: proof
*Phần 1.* Ta có $\sum_n |a_n| \frac{t^n}{n!} \le C e^{Rt}$, và $\int_0^\infty e^{-t \operatorname{Re} s} \, C e^{Rt} \, dt < \infty$ với $\operatorname{Re} s > R$. Theo định lý hội tụ bị trội cho các tổng riêng (@thm:mct-dominated), ta có thể lấy tích phân theo từng số hạng, và $\mathcal{L}\{t^n\} = n! \, s^{-n-1}$.

*Phần 2.* Hàm $\frac PQ - \sum_k \frac{P(\alpha_k)}{Q'(\alpha_k)} \frac{1}{s - \alpha_k}$ chỉ có các điểm kỳ dị bỏ được, vì thặng dư của $\frac PQ$ tại một không điểm đơn $\alpha_k$ của $Q$ là $\frac{P(\alpha_k)}{Q'(\alpha_k)}$. Vậy hàm này mở rộng được thành một hàm nguyên. Hàm nguyên ấy tiến tới 0 khi $|s| \to \infty$, và theo định lý Liouville (@thm:cif-liouville), nó bằng 0. Mỗi số hạng $\frac{1}{s - \alpha_k}$ là biến đổi của $e^{\alpha_k t}$.
:::

Quy tắc thứ nhất cho trong một dòng phép tính của @ex:lopc-bessel với $\operatorname{Re} s > 1$. Quy tắc này cũng dùng được theo chiều kia. Một hàm chỉnh hình với $|s| > R$ và có giá trị 0 tại $\infty$ là biến đổi của một hàm nguyên. Hãy so sánh với @ex:lopc-bessel-loop, ở đó các điểm kỳ dị nằm trong $|s| \le 1$.

::: pitfall pit:lopc-order (Thứ tự của $p$ và $p^{-1}$)
Gọi $D$ là phép lấy đạo hàm và $I$ là phép lấy tích phân từ 0. Khi đó $D I f = f$ đối với một hàm $f$ liên tục, nhưng $I D f = f - f(0)$ đối với một hàm $f$ có đạo hàm liên tục. Vậy $p \, p^{-1} = 1$ và $p^{-1} p \ne 1$, và một phép tính giản ước chúng sai thứ tự sẽ làm mất các giá trị ban đầu. Phép biến đổi giữ lại các giá trị ấy: $\frac1s \big( s F(s) - f(0) \big) = F(s) - \frac{f(0)}{s}$.
:::

## Tích phân cấp tùy ý

Quy tắc với $\frac1s$ có thể dùng nhiều lần. Hàm $s^{-n} F(s)$ ứng với tích phân lặp lại $n$ lần. Cái gì ứng với $s^{-1/2} F(s)$? Ta cần một hàm có biến đổi $s^{-\alpha}$. Với $\alpha > 0$ và $s > 0$, phép thế $w = st$ cho
$$ \frac{1}{\Gamma(\alpha)} \int_0^\infty t^{\alpha - 1} e^{-st} \, dt = s^{-\alpha} . $$ {#eq:lopc-power}
Vế trái hội tụ tuyệt đối với $\operatorname{Re} s > 0$ và chỉnh hình ở đó (@thm:lopc-abscissa). Điều này cũng đúng với $s^{-\alpha}$ theo nhánh chính, $s^{-\alpha} = e^{-\alpha \operatorname{Log} s}$. Theo định lý đồng nhất, @eq:lopc-power đúng với $\operatorname{Re} s > 0$. Từ đó ta có định nghĩa sau.

::: definition def:lopc-fractional (Tích phân phân thứ) {lean="none: Mathlib không có tích phân cấp phân thứ"}
Cho $\alpha > 0$ và $T > 0$, và cho $f \in L^1[0, T]$. **Tích phân phân thứ** cấp $\alpha$ của $f$ là
$$ I^\alpha f(t) = \frac{1}{\Gamma(\alpha)} \int_0^t (t - u)^{\alpha - 1} f(u) \, du $$ {#eq:lopc-fractional}
với mỗi $t \in [0, T]$ mà tại đó tích phân hội tụ tuyệt đối.
:::

Với $\alpha = 1$, đây là tích phân $\int_0^t f$. Giá trị tại $t$ chỉ phụ thuộc $f$ trên $[0, t]$. Vậy định nghĩa cũng áp dụng được cho một hàm khả tích địa phương trên $[0, \infty)$, và $T$ không có ảnh hưởng gì.

::: proposition prop:lopc-fractional (Các quy tắc cho tích phân phân thứ) {lean="none: Mathlib không có tích phân cấp phân thứ"}
Cho $\alpha, \beta > 0$ và $f \in L^1[0, T]$.

1. Giá trị $I^\alpha f(t)$ tồn tại với hầu hết mọi $t \in [0, T]$, và
$$ \lVert I^\alpha f \rVert_1 \le \frac{T^\alpha}{\Gamma(\alpha + 1)} \, \lVert f \rVert_1 \qquad \text{trong } L^1[0, T] . $$ {#eq:lopc-fractional-bound}
2. Ta có $I^\alpha I^\beta f = I^{\alpha + \beta} f$ hầu khắp nơi trên $[0, T]$.
3. Cho $f$ khả tích địa phương trên $[0, \infty)$, và giả sử biến đổi của $f$ hội tụ tuyệt đối tại một điểm $s$ có $\operatorname{Re} s > 0$. Khi đó biến đổi của $I^\alpha f$ hội tụ tuyệt đối tại $s$, và bằng $s^{-\alpha} F(s)$ theo nhánh chính.
:::

::: proof
*Phần 1.* Theo định lý Tonelli (@thm:fub-tonelli),
$$ \int_0^T \int_0^t (t - u)^{\alpha - 1} |f(u)| \, du \, dt = \int_0^T |f(u)| \, \frac{(T - u)^\alpha}{\alpha} \, du \le \frac{T^\alpha}{\alpha} \, \lVert f \rVert_1 . $$
Vậy tích phân bên trong hữu hạn với hầu hết mọi $t$. Phép chia cho $\Gamma(\alpha)$ cho ta cận cần tìm, vì $\alpha \Gamma(\alpha) = \Gamma(\alpha + 1)$.

*Phần 2.* Trước hết giả sử $f \ge 0$. Định lý Tonelli cho, với mỗi $t$,
$$ I^\alpha I^\beta f(t) = \frac{1}{\Gamma(\alpha) \Gamma(\beta)} \int_0^t f(u) \int_u^t (t - v)^{\alpha - 1} (v - u)^{\beta - 1} \, dv \, du . $$
Trong tích phân bên trong, ta đặt $v = u + (t - u) w$. Tích phân ấy bằng $(t - u)^{\alpha + \beta - 1} \int_0^1 (1 - w)^{\alpha - 1} w^{\beta - 1} \, dw$, và thừa số cuối là $\frac{\Gamma(\alpha) \Gamma(\beta)}{\Gamma(\alpha + \beta)}$ theo công thức cho [[beta-function|hàm Beta]] (@prop:gz-beta-gamma). Vậy $I^\alpha I^\beta f(t) = I^{\alpha + \beta} f(t)$ với mỗi $t$, trong đó cả hai vế có thể bằng $\infty$. Với $f$ tổng quát, các giá trị ứng với $|f|$ hữu hạn với hầu hết mọi $t$, theo phần 1. Tại các $t$ như vậy, định lý Fubini cho phép làm cùng phép tính ấy với $f$.

*Phần 3.* Hàm $I^\alpha f$ là tích chập của $f$ và $\frac{t^{\alpha - 1}}{\Gamma(\alpha)}$. Biến đổi của hàm thứ hai hội tụ tuyệt đối với $\operatorname{Re} s > 0$ và bằng $s^{-\alpha}$ theo @eq:lopc-power. Vậy khẳng định này chính là @thm:lopc-convolution.
:::

Nếu $f$ liên tục, phần 2 đúng tại mọi $t$, vì các giá trị ứng với $|f|$ hữu hạn ở mọi nơi. Phần thứ hai cũng có thể suy ra từ phần thứ ba và @cor:lopc-unique, sau khi mở rộng $f$ bằng 0 lên $[0, \infty)$.

## Phương trình Abel

**Phương trình tích phân Abel** là phương trình
$$ \frac{1}{\Gamma(\alpha)} \int_0^t (t - u)^{\alpha - 1} f(u) \, du = g(t) \qquad (0 \le t \le T) $$ {#eq:lopc-abel}
với ẩn $f$, trong đó $0 < \alpha < 1$. Phép biến đổi cho thấy nghiệm phải là gì. Viết qua các biến đổi, phương trình là $s^{-\alpha} F = G$. Vậy
$$ F = s^\alpha G = s^{\alpha - 1} \cdot s G = s^{-(1 - \alpha)} \big( g(0) + \mathcal{L}\{g'\} \big) , $$
và đây là biến đổi của $g(0) \frac{t^{-\alpha}}{\Gamma(1 - \alpha)} + I^{1 - \alpha} g'$. Định lý nói rằng điều này cũng đúng trên một khoảng hữu hạn, nơi không cần đến biến đổi nào.

::: theorem thm:lopc-abel-equation (Nghiệm của phương trình Abel) {lean="none: Mathlib không có định lý nào về phương trình tích phân Abel"}
Cho $0 < \alpha < 1$, cho $T > 0$, và cho $g$ liên tục tuyệt đối trên $[0, T]$. Khi đó có đúng một hàm $f \in L^1[0, T]$, sai khác các giá trị trên một tập có độ đo 0, với $I^\alpha f = g$ hầu khắp nơi trên $[0, T]$. Hàm đó là
$$ f(t) = \frac{1}{\Gamma(1 - \alpha)} \Big( g(0) \, t^{-\alpha} + \int_0^t (t - u)^{-\alpha} g'(u) \, du \Big) . $$ {#eq:lopc-abel-solution}
Hàm này cũng là đạo hàm của $I^{1 - \alpha} g$, hầu khắp nơi.
:::

::: proof
*Tính duy nhất.* Cho $f \in L^1[0, T]$ với $I^\alpha f = g$ hầu khắp nơi. Ta áp dụng $I^{1 - \alpha}$ cho cả hai vế. Theo @prop:lopc-fractional,
$$ \int_0^t f(u) \, du = I^1 f(t) = I^{1 - \alpha} I^\alpha f(t) = I^{1 - \alpha} g(t) $$ {#eq:lopc-abel-step}
với hầu hết mọi $t$. Vế trái liên tục theo $t$, và đạo hàm của nó là $f(t)$ với hầu hết mọi $t$ (@thm:ldiff-ftc). Vế phải cũng liên tục, vì $g$ liên tục và $I^{1 - \alpha} g(t) = \frac{1}{\Gamma(1 - \alpha)} \int_0^t w^{-\alpha} g(t - w) \, dw$. Vậy @eq:lopc-abel-step đúng với mọi $t$, và $g$ xác định $f$ hầu khắp nơi, là đạo hàm của $I^{1 - \alpha} g$.

*Sự tồn tại.* Gọi $f$ là hàm trong @eq:lopc-abel-solution. Vì $g' \in L^1[0, T]$, số hạng thứ hai là $I^{1 - \alpha} g'$, và thuộc $L^1[0, T]$ theo @prop:lopc-fractional. Số hạng thứ nhất khả tích vì $\alpha < 1$. Với $t > 0$, phép thế $u = tw$ cho
$$ I^\alpha \Big\{ \frac{u^{-\alpha}}{\Gamma(1 - \alpha)} \Big\}(t) = \frac{1}{\Gamma(\alpha) \Gamma(1 - \alpha)} \int_0^1 (1 - w)^{\alpha - 1} w^{-\alpha} \, dw = 1 , $$ {#eq:lopc-abel-one}
vì tích phân này bằng $\Gamma(\alpha) \Gamma(1 - \alpha)$ theo @prop:gz-beta-gamma. Theo phần 2 của @prop:lopc-fractional, $I^\alpha I^{1 - \alpha} g' = I^1 g'$ hầu khắp nơi. Kết hợp lại, ta được
$$ I^\alpha f(t) = g(0) + \int_0^t g'(u) \, du = g(t) $$
với hầu hết mọi $t \in [0, T]$, vì $g$ liên tục tuyệt đối (@thm:ldiff-ftc).
:::

::: example ex:lopc-abel (Bài toán Abel)
Một hạt cườm trượt không ma sát xuống theo một đường cong trong một mặt phẳng thẳng đứng, từ trạng thái đứng yên ở độ cao $h$ đến điểm thấp nhất ở độ cao 0. Giả sử ta biết thời gian trượt xuống $T(h)$ với mỗi $h$. Ta có thể tìm được đường cong không?

Gọi $S(y)$ là độ dài của đường cong từ điểm thấp nhất đến độ cao $y$, và gọi $\kappa$ là gia tốc trọng trường. Ở độ cao $y$, hạt cườm có tốc độ $\sqrt{2\kappa (h - y)}$. Vậy
$$ T(h) = \int_0^h \frac{S'(y)}{\sqrt{2\kappa (h - y)}} \, dy , \qquad \text{hay} \qquad I^{1/2} S' = \sqrt{\frac{2\kappa}{\pi}} \; T , $$
vì $\Gamma(\frac12) = \sqrt\pi$. Đây là phương trình Abel với $\alpha = \frac12$. Với $T$ liên tục tuyệt đối, @thm:lopc-abel-equation cho
$$ S'(y) = \frac{\sqrt{2\kappa}}{\pi} \Big( \frac{T(0)}{\sqrt y} + \int_0^y \frac{T'(h)}{\sqrt{y - h}} \, dh \Big) . $$ {#eq:lopc-abel-curve}
Chẳng hạn, với $T(h) = T_0 + bh$, ta được $S'(y) = \frac{\sqrt{2\kappa}}{\pi} \big( T_0 y^{-1/2} + 2b \, y^{1/2} \big)$.

Đường cong có thời gian trượt bằng nhau là đường nào? Bây giờ $T(h) = T_0$ với mọi $h$, và $S'(y) = \sqrt{2a/y}$ với $a = \frac{\kappa T_0^2}{\pi^2}$. Do đó $S(y)^2 = 8ay$. Một tọa độ nằm ngang $x$ tồn tại chừng nào $S'(y) \ge 1$, nghĩa là với $y \le 2a$. Đường cong là
$$ x = a (\varphi + \sin\varphi) , \qquad y = a (1 - \cos\varphi) \qquad (0 \le \varphi \le \pi) , $$
một nửa cung của đường cycloid. Để kiểm tra, ta lưu ý rằng $dx^2 + dy^2 = 2a^2 (1 + \cos\varphi) \, d\varphi^2 = 4a^2 \cos^2\frac\varphi2 \, d\varphi^2$. Vậy $S = 4a \sin\frac\varphi2$, và $S^2 = 16a^2 \sin^2\frac\varphi2 = 8ay$.

@fig:lopc-abel ở đầu chương cho thấy bốn hạt cườm trên đường cong này. Dọc theo đường cong, gia tốc là $-\kappa \frac{dy}{dS} = -\frac{\kappa}{4a} S$. Vậy $S(t) = S_0 \cos\omega t$ với $\omega = \sqrt{\kappa/(4a)}$, và mỗi hạt cườm đến nơi sau thời gian $\frac{\pi}{2\omega} = \pi \sqrt{a/\kappa} = T_0$.
:::

Với dữ liệu đo được, tích phân chứa $g'$ không phải là một cách làm tốt, vì ta không biết $g'$. Chương trình giải trực tiếp phương trình. Chương trình lấy $f$ bằng hằng số trên mỗi khoảng trong $n$ khoảng có độ dài $h = \frac Tn$ và đòi hỏi đẳng thức tại các điểm $t_i = ih$. Tích phân của nhân trên một khoảng thì ta biết, nên
$$ \frac{h^\alpha}{\Gamma(\alpha + 1)} \sum_{j=1}^{i} \big( (i - j + 1)^\alpha - (i - j)^\alpha \big) f_j = g(t_i) \qquad (i = 1, \dots, n) . $$ {#eq:lopc-abel-steps}
Số hạng với $j = i$ có thừa số 1, nên ta lần lượt tìm được $f_1, f_2, \dots$

```go file=examples/N23/laplace/abel.go region=abel
w := math.Gamma(alpha+1) / math.Pow(h, alpha)
for i := range f {
    s := w * g(float64(i+1)*h)
    for j := 0; j < i; j++ {
        k := float64(i - j)
        s -= (math.Pow(k+1, alpha) - math.Pow(k, alpha)) * f[j]
    }
    f[i] = s
}
```

Với $\alpha = \frac12$ và hàm hằng $g = 1$, nghiệm là $\frac{1}{\sqrt{\pi t}}$. Với $n = 100$ khoảng trên $[0, 1]$, giá trị cuối cùng là $0.567028$, còn nghiệm tại điểm giữa của khoảng cuối cùng là $0.565605$. Hiệu là $0.0014$, và với $n = 200$, hiệu là $0.0007$.

Cuốn N24 nghiên cứu tiếp các phương trình như vậy, với các nhân khác và với các dữ liệu không liên tục tuyệt đối. Cuốn ấy cũng chứng minh rằng một đường trượt có độ dốc liên tục và có thời gian trượt xuống bằng nhau là một cung của đường cycloid.

## Định lý Titchmarsh

::: remark rem:lopc-titchmarsh (Một phép nhân không có ước của không)
Ta phát biểu **định lý tích chập Titchmarsh** mà không chứng minh, và không có gì trong chương này phụ thuộc vào định lý ấy [@titchmarsh1926]. Cho $T > 0$ và $f, g \in L^1[0, T]$, với
$$ \int_0^t f(t - u) \, g(u) \, du = 0 \qquad \text{với hầu hết mọi } t \in [0, T] . $$
Khi đó có $\lambda, \mu \in [0, T]$ với $\lambda + \mu \ge T$, sao cho $f = 0$ hầu khắp nơi trên $[0, \lambda]$ và $g = 0$ hầu khắp nơi trên $[0, \mu]$.
:::

Vậy nếu $f$ và $g$ khả tích địa phương trên $[0, \infty)$ và $f * g = 0$, thì một trong hai hàm bằng 0 hầu khắp nơi. Nếu cả hai có biến đổi hội tụ tuyệt đối ở đâu đó thì việc này dễ: $F G = 0$ trong một nửa mặt phẳng, nên $F = 0$ hoặc $G = 0$ ở đó. Định lý không cần điều kiện nào về độ tăng. Định lý nói rằng các hàm liên tục trên $[0, \infty)$, với tích chập là phép nhân, lập thành một vành không có ước của không. Một vành như vậy có trường các thương. Trong trường này, ta có thể chia cho toán tử lấy tích phân, và ký hiệu $p$ có nghĩa mà không cần biến đổi nào.

::: check chk:lopc-operational
1. Tìm $I^{1/2} I^{1/2} f$ với $f = 1$ mà không tính $I^{1/2} f$.
2. Giải $I^{1/2} f(t) = t$ trên $[0, 1]$.
3. Hàm nào có biến đổi $\frac{s + 3}{s^2 + 3s + 2}$?
:::
