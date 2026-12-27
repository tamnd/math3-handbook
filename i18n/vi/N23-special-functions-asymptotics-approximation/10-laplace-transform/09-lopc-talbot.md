---
title: "Phép nghịch đảo trên một đường tốt hơn"
source: content/N23-special-functions-asymptotics-approximation/10-laplace-transform/09-lopc-talbot.md
source_hash: "dfb84364"
translator: agent
reviewed_by: ""
---

## Vì sao đường thẳng chậm

Ta muốn có các số $f(t)$ từ một chương trình tính $F(s)$. Tích phân Bromwich là một khởi đầu kém. Trên đường thẳng, $|e^{st}|$ có độ lớn không đổi $e^{ct}$, nên chỉ có $F$ làm cho hàm dưới dấu tích phân nhỏ. Với $F(s) = \frac{1}{s^2 + 1}$, $t = 1$ và $c = 1$, tích phân từ $1 - 100i$ đến $1 + 100i$ khác $\sin 1$ một lượng $4 \cdot 10^{-5}$. Không quy tắc tính tích phân số nào có thể làm tốt hơn trên đoạn này.

Theo định lý Cauchy, ta có thể uốn đường thẳng. Nếu hai đầu của nó đi về bên trái, thì $|e^{st}| = e^{t \operatorname{Re} s}$ giảm theo hàm mũ dọc theo đường đi, như trên vòng trong @sec:lopc-heat. Khi bị uốn, đường đi không được vượt qua một điểm kỳ dị nào của $F$. Ý tưởng này có tên là **phương pháp Talbot** nếu đường lấy tích phân là một đường cong trơn vòng quanh nửa trục âm và tích phân được tính bằng quy tắc hình thang. @fig:lopc-talbot cho thấy một đường thuộc loại này.

::: figure fig:lopc-talbot {fig=n23-lopc-talbot width=0.9}
Đường lấy tích phân @eq:lopc-talbot-contour với $N = 16$ và $t = 1$ cùng 16 nút của nó. Các sắc độ cho thấy độ lớn của $e^{st}$, từ lớn hơn 1 ở bên phải trục ảo xuống đến nhỏ hơn $10^{-8}$ ở bên trái. Các nút ở hai đầu bên trái đóng góp gần như bằng không. Các dấu chéo là các cực điểm $\pm i$ của $\frac{1}{s^2 + 1}$.
:::

## Một parabol và quy tắc hình thang

Đường lấy tích phân đơn giản nhất là một parabol. Với $\mu > 0$, đặt
$$ s(u) = \mu (1 + iu)^2 = \mu (1 - u^2) + 2i\mu u \qquad (u \in \mathbb{R}) . $$ {#eq:lopc-parabola}
Cho $F$ chỉnh hình trong mặt phẳng có vết cắt với $|F(s)| \le C$ khi $|s| \ge s_1$. Như trong @thm:lopc-large-time, ta lấy $f(t)$ là tích phân trên đường đi đã uốn. Với $\mu > s_1$,
$$ f(t) = \int_{-\infty}^\infty g(u) \, du , \qquad g(u) = \frac{1}{2\pi i} \, e^{t s(u)} F(s(u)) \, s'(u) , \qquad f(t) \approx h \sum_{k=-N}^{N} g(kh) . $$ {#eq:lopc-parabola-rule}
Vì sao tổng này tốt? Trong dải $|{\operatorname{Im} u}| < 1$, số $1 + iu$ có phần thực dương. Vậy $s(u)$ vẫn ở trong mặt phẳng có vết cắt, và $g$ chỉnh hình trong dải ấy. Đây là tình huống của @thm:eums-trapezoid-line. Cho $0 < a < 1$ và $\mu (1 - a)^2 \ge s_1$. Với $u = x + ib$ có $|b| \le a$, ta có $|s(u)| \ge \mu (1 - a)^2$ và $\operatorname{Re} s(u) = \mu \big( (1 - b)^2 - x^2 \big)$. Vậy
$$ |g(x + ib)| \le \frac{C \mu}{\pi} \, (2 + |x|) \, e^{\mu t (1 + a)^2 - \mu t x^2} , $$
và sai số của tổng vô hạn không vượt quá một hằng số nhân với $\mu \, e^{\mu t (1 + a)^2 - 2\pi a/h}$, khi $\mu t$ bị chặn dưới bởi một số dương. Các số hạng mà ta bỏ đi có độ lớn $e^{\mu t (1 - (Nh)^2)}$.

Bây giờ $\mu$ và $h$ phải phụ thuộc $N$. Với
$$ h = \frac3N , \qquad \mu = \frac{\pi N}{12 t} $$ {#eq:lopc-parabola-parameters}
số mũ thứ nhất là $-\frac{\pi N}{12} \big( 8a - (1 + a)^2 \big)$, và tiến tới $-\frac{\pi N}{3}$ khi $a \to 1$. Số mũ thứ hai là $-\frac{2\pi N}{3}$. Vậy với $t$ cố định, sai số là $O(e^{-\beta N})$ với mỗi $\beta < \frac\pi3$. Weideman và Trefethen xét riêng hai phía của dải. Ở nửa trên của dải, $e^{ts}$ nhỏ hơn, và ở nửa dưới, ta có thể đi quá $\operatorname{Im} u = -1$. Với phân tích tốt hơn này, họ thấy rằng các tham số @eq:lopc-parabola-parameters cân bằng ba sai số cỡ $e^{-2\pi N/3}$ [@weidemantrefethen2007]. Vậy thêm một nút ở mỗi phía thì sai số được chia cho khoảng 8. Trong một phép thử của cuốn này với $f(1) = \operatorname{erfc}(\frac12)$ và $N = 8$, nghĩa là 17 nút, sai số là $1.1 \cdot 10^{-7}$, còn $e^{-2\pi N/3}$ là $5.3 \cdot 10^{-8}$.

## Đường Talbot

Talbot dùng đường cong $\theta \cot\theta + i\theta$ với $-\pi < \theta < \pi$, cùng một phép tịnh tiến và các hệ số tỉ lệ. Một phiên bản với các hằng số tốt là [@trefethenweideman2014, Mục 16]
$$ s(\theta) = \frac Nt \big( -0.6122 + 0.5017 \, \theta \cot(0.6407 \, \theta) + 0.2645 \, i\theta \big) , \qquad -\pi \le \theta \le \pi , $$ {#eq:lopc-talbot-contour}
với một số chẵn $N$ nút tại các điểm giữa của $N$ phần bằng nhau của $[-\pi, \pi]$:
$$ f(t) \approx \frac{1}{iN} \sum_{k=0}^{N-1} e^{s(\theta_k) t} F(s(\theta_k)) \, s'(\theta_k) , \qquad \theta_k = -\pi + \frac{(2k + 1)\pi}{N} . $$ {#eq:lopc-talbot-rule}
Đường này hữu hạn. Hai đầu của nó có phần thực $-1.358 \, \frac Nt$, nên phần còn thiếu có cỡ $e^{-1.36 N}$. Các hằng số được chọn sao cho, đối với một hàm $F$ có mọi điểm kỳ dị trên nửa trục thực âm, sai số của quy tắc hình thang cũng có cỡ này. Với $f$ thực, các nút đi thành từng cặp liên hợp, và chỉ cần $\frac N2$ giá trị của $F$.

```go file=examples/N23/laplace/talbot.go region=talbot
sum := 0.0
for k := 0; k < n; k++ {
    th := -math.Pi + float64(2*k+1)*math.Pi/float64(n)
    sin, cos := math.Sincos(0.6407 * th)
    cot := cos / sin
    s := complex(r*(-0.6122+0.5017*th*cot), r*0.2645*th)
    ds := complex(r*0.5017*(cot-0.6407*th/(sin*sin)), r*0.2645)
    sum += imag(cmplx.Exp(s*complex(t, 0)) * F(s) * ds)
}
return sum / float64(n)
```

Ở đây `r` là $\frac Nt$, và $f$ là thực, nên ta chỉ cần phần thực của @eq:lopc-talbot-rule.

::: example ex:lopc-talbot (Hai biến đổi tại $t = 1$)
Ta lấy $\frac{1}{s^2 + 1}$, với $f(1) = \sin 1 = 0.8414709848$, và $\frac1s e^{-\sqrt s}$, với $f(1) = \operatorname{erfc}(\frac12) = 0.4795001222$ (@prop:lopc-heat). Bảng cho sai số của @eq:lopc-talbot-rule, giá trị xấp xỉ trừ giá trị đúng, trong số học với 40 chữ số.

| $N$ | sai số với $\frac{1}{s^2 + 1}$ | sai số với $\frac1s e^{-\sqrt s}$ |
| --- | --- | --- |
| 8 | $-1.7 \cdot 10^{-2}$ | $-3.9 \cdot 10^{-5}$ |
| 16 | $5.4 \cdot 10^{-6}$ | $-7.9 \cdot 10^{-10}$ |
| 24 | $1.2 \cdot 10^{-10}$ | $-1.6 \cdot 10^{-14}$ |
| 32 | $-1.7 \cdot 10^{-13}$ | $-3.5 \cdot 10^{-19}$ |

Trong cột sai số thứ hai, thêm 8 nút thì sai số được chia cho một thừa số từ $4 \cdot 10^4$ đến $5 \cdot 10^4$. Điều này phù hợp với $e^{1.36 \cdot 8} \approx 5 \cdot 10^4$. Cột sai số thứ nhất kém hơn, vì các cực điểm $\pm i$ không nằm trên nửa trục âm. Đường lấy tích phân có kích thước cỡ $\frac Nt$, và với $N$ nhỏ, các cực điểm ở gần đường này so với kích thước ấy.
:::

Điều gì xảy ra trong số học thông thường với 53 chữ số nhị phân? Số hạng lớn nhất có cỡ $e^{0.17 N}$, vì đường lấy tích phân cắt trục thực tại $0.1708 \, \frac Nt$. Vậy sai số làm tròn tăng theo $N$. Với chương trình của cuốn này, sai số đối với $\frac{1}{s^2 + 1}$ có môđun dưới $10^{-12}$ tại $N = 32$ và tại $N = 48$, và bằng $4 \cdot 10^{-9}$ tại $N = 128$. Đây là các quan sát, và các máy khác có thể cho các chữ số khác. Khoảng 24 đến 32 nút là một lựa chọn tốt trong số học này, và nhiều nút hơn thì có hại.

::: pitfall pit:lopc-talbot-poles (Mọi điểm kỳ dị phải nằm ở phía bên trái)
Đường lấy tích phân phụ thuộc $t$. Theo biến $z = st$, đường này cố định, và cắt trục ảo tại $\pm 0.3268 \, i N$. Các cực điểm $\pm i$ của $\frac{1}{s^2 + 1}$ là các điểm $\pm it$ theo biến này. Vậy với $t > 0.3268 \, N$, chúng nằm ở phía sai, và quy tắc cho giá trị của tích phân không kể các cực điểm ấy. Với $N = 24$:

| $t$ | kết quả | $\sin t$ |
| --- | --- | --- |
| 1 | 0.841471 | 0.841471 |
| 5 | -0.957206 | -0.958924 |
| 10 | 0.021314 | -0.544021 |
| 30 | -0.000000 | -0.988032 |

Kết quả cuối cùng nhỏ và trông giống như một sự tắt dần, nhưng kết quả ấy sai. Tại $t = 30$, cần $N \ge 92$ để các cực điểm nằm ở phía bên trái, và khi đó sai số làm tròn lấy đi các chữ số. Với một hàm $F$ như vậy, hãy dùng thặng dư tại các cực điểm, hoặc dịch chuyển đường lấy tích phân.
:::

Một giá trị thứ hai của $N$ là một phép thử tốt, vì đường lấy tích phân thay đổi theo $N$. Với $t = 10$, các giá trị ứng với 24 và 32 nút là $0.0213$ và $-0.2236$, nên không thể tin kết quả. Với $t = 30$, phép thử này không giúp được gì: cả hai kết quả đều gần 0. Vì vậy ta phải biết $F$ kỳ dị ở đâu.

::: check chk:lopc-talbot
1. Bạn cần $N$ nào để các cực điểm của $\frac{1}{s^2 + 4}$ nằm bên trái đường @eq:lopc-talbot-contour tại $t = 3$?
2. Với $F(s) = \frac{1}{s - 2}$ và $t = 1$, điểm $s = 2$ cũng phải nằm bên trái đường lấy tích phân. Điều này đúng với những $N$ nào? Bạn có thể làm gì nếu $F(s) = \frac{1}{s - 50}$?
3. Vì sao phương pháp không dùng được với $F(s) = \frac{1 - e^{-s}}{s}$ và $t < 1$, mặc dù hàm $F$ này là hàm nguyên?
:::
