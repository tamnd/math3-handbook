---
title: Một phân phối bất kỳ của thời gian lây nhiễm
source: content/C23-mathematical-biology/04-sir-model/03-sirm-kermack-mckendrick.md
source_hash: "13efd6a4"
translator: agent
reviewed_by: ""
---

Mô hình SIR cho thời gian mắc bệnh một phân phối mũ. Ít bệnh có tính chất như vậy: phần lớn các bệnh có một thời gian tiềm ẩn khi người bệnh chưa có khả năng lây nhiễm, và có độ dài ít biến động hơn. Quy mô cuối cùng của @sec:sirm-final-size có thay đổi khi phân phối của thời gian lây nhiễm thay đổi không?

## Sự lây nhiễm theo tuổi lây nhiễm

Kermack và McKendrick viết mô hình năm 1927 của họ cho mọi phân phối [@kermack1927]. Ta gọi thời gian kể từ lúc một người bị nhiễm là tuổi lây nhiễm của người đó. Gọi $A(\tau)$ là tốc độ trung bình mà một người bị nhiễm cách đây $\tau$ đơn vị thời gian lây nhiễm cho người khác trong một quần thể gồm những người dễ nhiễm. Giá trị trung bình này tính cả xác suất người đó đã hồi phục. Gọi $q(t) = -s'(t)$ là tốc độ mới mắc, tức là tỉ phần của quần thể bị nhiễm trong một đơn vị thời gian. Những người bị nhiễm trước thời điểm $0$ thêm vào một lực lây nhiễm đã biết $\Lambda_0(t)$.

::: definition def:sirm-age-of-infection (Mô hình theo tuổi lây nhiễm) {lean="none: mô hình là một phương trình vi tích phân, phương trình này chưa có dạng Lean trong bộ sách này"}
Cho $A : [0, \infty) \to [0, \infty)$ bị chặn và đo được với $R_0 = \int_0^\infty A < \infty$. Cho $\Lambda_0 : [0, \infty) \to [0, \infty)$ liên tục, bị chặn và khả tích, và cho $s_0 \in (0, 1]$. **Mô hình theo tuổi lây nhiễm** là bài toán
$$ s'(t) = -s(t) \Lambda(t) , \qquad \Lambda(t) = \Lambda_0(t) + \int_0^t A(\tau) \big( {-s'(t - \tau)} \big) \, d\tau , \qquad s(0) = s_0 . $$ {#eq:sirm-kermack}
Một nghiệm là một hàm $s$ thuộc lớp $C^1$ trên $[0, \infty)$ có các tính chất này. Hàm $\Lambda$ là lực lây nhiễm.
:::

Mô hình SIR là trường hợp $A(\tau) = \beta e^{-\gamma \tau}$ và $\Lambda_0(t) = \beta i_0 e^{-\gamma t}$. Một người bị nhiễm cách đây $\tau$ vẫn còn ốm với xác suất $e^{-\gamma \tau}$, và khi đó lây nhiễm với tốc độ $\beta$. Ở đây $\int_0^\infty A = \beta/\gamma$ và $\int_0^\infty \Lambda_0 = R_0 i_0$. Đặt $i(t) = i_0 e^{-\gamma t} + \int_0^t e^{-\gamma \tau} q(t - \tau) \, d\tau$. Khi đó $\Lambda = \beta i$ và $i' = q - \gamma i$, tức là @eq:sirm-sir.

Mô hình có một dạng tích phân. Cho $s$ là một nghiệm, đặt $\Phi_0(t) = \int_0^t \Lambda_0$ và $\bar A(\tau) = \int_0^\tau A$. Theo @eq:sirm-kermack, $\ln(s_0/s(t)) = \int_0^t \Lambda$. Định lý Fubini cho
$$ \int_0^t \! \int_0^v A(v - u) q(u) \, du \, dv = \int_0^t q(u) \bar A(t - u) \, du = \int_0^t A(t - \sigma) \big( s_0 - s(\sigma) \big) \, d\sigma . $$
Đẳng thức thứ hai cũng đến từ định lý Fubini, với $s_0 - s(\sigma) = \int_0^\sigma q$. Do đó
$$ s(t) = s_0 \exp \Big( -\Phi_0(t) - \int_0^t A(t - \sigma) \big( s_0 - s(\sigma) \big) \, d\sigma \Big) . $$ {#eq:sirm-kermack-integral}

::: theorem thm:sirm-kermack (Kermack và McKendrick) {lean="none: chứng minh dùng định lý Fubini và định lý hội tụ bị trội của N6, cùng định lý điểm bất động Banach, các định lý này chưa có dạng Lean trong bộ sách này"}
Cho $A$, $\Lambda_0$ và $s_0$ như trong @def:sirm-age-of-infection.

1. Phương trình tích phân @eq:sirm-kermack-integral có đúng một nghiệm liên tục $s$ trên $[0, \infty)$, và trên mỗi khoảng $[0, T]$ không có nghiệm liên tục nào khác. Hàm $s$ này dương, không tăng và thuộc lớp $C^1$, và nó là nghiệm duy nhất của @eq:sirm-kermack.
2. Giới hạn $s_\infty = \lim_{t \to \infty} s(t)$ dương, và
$$ \ln \frac{s_0}{s_\infty} = R_0 (s_0 - s_\infty) + \int_0^\infty \Lambda_0 . $$ {#eq:sirm-kermack-final}
3. Nếu $\int_0^\infty \Lambda_0 > 0$, thì $s_\infty$ là nghiệm duy nhất của @eq:sirm-kermack-final trong $(0, s_0)$, và $R_0 s_\infty < 1$. Nếu $\int_0^\infty \Lambda_0 = 0$, thì $s(t) = s_0$ với mọi $t$. Trong trường hợp này @eq:sirm-kermack-final có nghiệm $s_0$, và nó có một nghiệm thứ hai trong $(0, s_0)$ khi và chỉ khi $R_0 s_0 > 1$.
:::

Kế hoạch: một ánh xạ $\mathcal T$ dựng từ vế phải của @eq:sirm-kermack-integral là một ánh xạ co với một chuẩn có trọng số, và điều này cho sự tồn tại. Bất đẳng thức Grönwall cho tính duy nhất. Ánh xạ giữ các hàm không tăng, nên $s$ không tăng. Một cận cho sự tăng của số mũ làm cho $s$ liên tục Lipschitz, và sau đó định lý Fubini làm cho nó thuộc lớp $C^1$. Định lý hội tụ bị trội cho giới hạn, và tính lồi cho số nghiệm.

::: proof
Với một hàm $g$ bị chặn và đo được trên $[0, \infty)$, đặt $(A * g)(t) = \int_0^t A(t - \sigma) g(\sigma) \, d\sigma$. Mở rộng $A$ và $g$ bằng $0$ lên $\mathbb{R}$, để $A \in L^1(\mathbb{R})$. Khi đó $\lvert (A * g)(t + h) - (A * g)(t) \rvert \le \lVert g \rVert_\infty \int_{\mathbb{R}} \lvert A(x + h) - A(x) \rvert \, dx$, và đại lượng này dần tới $0$ khi $h \to 0$ do tính liên tục của phép tịnh tiến trong $L^1$. Vậy $A * g$ liên tục.

*Sự tồn tại.* Gọi $X$ là tập các hàm liên tục $u : [0, \infty) \to [0, s_0]$, với khoảng cách $\lVert u - v \rVert_\theta = \sup_t e^{-\theta t} \lvert u(t) - v(t) \rvert$ cho $\theta = 2 s_0 \lVert A \rVert_\infty + 1$. Một dãy Cauchy trong $X$ hội tụ đều trên mỗi $[0, T]$ tới một $u \in X$ nào đó, và khi đó cũng hội tụ theo khoảng cách này. Vậy $X$ đầy đủ. Đặt
$$ \mathcal T u(t) = s_0 \exp \big( -\Phi_0(t) - (A * (s_0 - u))(t) \big) . $$
Số mũ $\le 0$, nên $\mathcal T u \in X$. Với $a, b \ge 0$ ta có $\lvert e^{-a} - e^{-b} \rvert \le \lvert a - b \rvert$. Vậy với $u, v \in X$,
$$ \lvert \mathcal T u(t) - \mathcal T v(t) \rvert \le s_0 \lVert A \rVert_\infty \int_0^t \lvert u - v \rvert \le s_0 \lVert A \rVert_\infty \lVert u - v \rVert_\theta \frac{e^{\theta t}}{\theta} . $$
Do đó $\lVert \mathcal T u - \mathcal T v \rVert_\theta \le \frac12 \lVert u - v \rVert_\theta$, và $\mathcal T$ là một [[contraction|ánh xạ co]]. Định lý điểm bất động Banach cho một điểm bất động $s \in X$, tức là một nghiệm của @eq:sirm-kermack-integral.

*Tính duy nhất.* Cho $u$ là một nghiệm liên tục trên $[0, T]$, với $M = \max \lvert u \rvert$. Viết $u = s_0 e^{-a_u}$ và $s = s_0 e^{-a_s}$ như ở trên. Khi đó $a_s \ge 0$ và $a_u \ge -c$ với $c = T \lVert A \rVert_\infty (M + s_0)$, và $e^{-x}$ liên tục Lipschitz với hằng số $e^{c}$ trên $[-c, \infty)$. Vậy $\lvert u(t) - s(t) \rvert \le L \int_0^t \lvert u - s \rvert$ với $L = e^{c} s_0 \lVert A \rVert_\infty$. Theo [[gronwall-inequality|bất đẳng thức Grönwall]], $u = s$ trên $[0, T]$.

*Tính đơn điệu.* Cho $u \in X$ không tăng. Khi đó $(A * (s_0 - u))(t) = \int_0^t A(\tau) (s_0 - u(t - \tau)) \, d\tau$ có một hàm dưới dấu tích phân $\ge 0$ không giảm theo $t$, trên một khoảng lớn dần theo $t$. Ngoài ra $\Phi_0$ không giảm. Vậy $\mathcal T u$ không tăng. Các hàm không tăng tạo thành một tập con đóng của $X$, nên các phần tử lặp của $\mathcal T$ từ $u = s_0$ nằm trong tập con đó, và giới hạn $s$ của chúng cũng vậy. Ngoài ra $s = \mathcal T s > 0$.

*Tính trơn.* Viết $s = s_0 e^{-a}$ với $a = \Phi_0 + A * (s_0 - s)$. Với $h > 0$, $a(t + h) - a(t)$ là tổng của ba số hạng $\ge 0$:
$$ \int_t^{t + h} \! \Lambda_0 + \int_t^{t + h} \! A(\tau) \big( s_0 - s(t + h - \tau) \big) d\tau + \int_0^t \! A(\tau) \big( s(t - \tau) - s(t + h - \tau) \big) d\tau . $$
Tích phân cuối cùng nhiều nhất bằng $\lVert A \rVert_\infty (\int_0^h s - \int_t^{t + h} s) \le \lVert A \rVert_\infty s_0 h$. Vậy $0 \le a(t + h) - a(t) \le (\lVert \Lambda_0 \rVert_\infty + 2 s_0 \lVert A \rVert_\infty) h$. Do đó $a$ và $s$ liên tục Lipschitz. Khi đó $s$ có đạo hàm hầu khắp nơi, $q = -s'$ bị chặn và đo được, và $s_0 - s(\sigma) = \int_0^\sigma q$. Phép tính trước định lý, đọc theo chiều ngược lại, cho $a(t) = \int_0^t (\Lambda_0 + A * q)$. Hàm dưới dấu tích phân liên tục, nên $a$ thuộc lớp $C^1$ với $a' = \Lambda_0 + A * q$. Vậy $s$ thuộc lớp $C^1$, $q = -s'$ tại mọi điểm, và $s' = -s \Lambda$ với $\Lambda = \Lambda_0 + A * (-s')$. Mọi nghiệm của @eq:sirm-kermack đều là nghiệm của @eq:sirm-kermack-integral, nên nó bằng $s$.

*Giới hạn.* Hàm $s$ giảm tới một $s_\infty \ge 0$ nào đó. Trong $a(t) = \Phi_0(t) + \int_0^t A(\tau) (s_0 - s(t - \tau)) \, d\tau$, hàm dưới dấu tích phân dần tới $A(\tau)(s_0 - s_\infty)$ với mỗi $\tau$ và luôn nằm dưới $s_0 A(\tau)$. Định lý hội tụ bị trội cho $a(t) \to \int_0^\infty \Lambda_0 + R_0 (s_0 - s_\infty)$, một số hữu hạn. Vậy $s_\infty = s_0 e^{-a(\infty)} > 0$, và đây là @eq:sirm-kermack-final.

*Các nghiệm.* Đặt $c_0 = \int_0^\infty \Lambda_0$ và $g(x) = \ln(s_0/x) - R_0(s_0 - x) - c_0$ trên $(0, s_0]$. Hàm này lồi ngặt, và $g(s_0) = -c_0$. Nếu $c_0 > 0$, thì $s_\infty \ne s_0$, và phần 4 của chứng minh @thm:sirm-final-size, với $g$ thay cho $f$, cho các khẳng định. Nếu $c_0 = 0$, hàm liên tục $\Lambda_0 \ge 0$ bằng $0$. Khi đó $u = s_0$ là một điểm bất động của $\mathcal T$, nên $s = s_0$. Lúc này $g(s_0) = 0$ và $g'(s_0) = R_0 - 1/s_0$. Nếu $R_0 s_0 > 1$, thì $g < 0$ trên một khoảng ở bên trái $s_0$, và $g(x) \to +\infty$ khi $x \to 0$, nên $g$ có một nghiệm trong $(0, s_0)$. Nếu $R_0 s_0 \le 1$, thì $g' < 0$ trên $(0, s_0)$ và $g > 0$ ở đó.
:::

Vậy $s$ là duy nhất trong các hàm liên tục, và nó thuộc lớp $C^1$ mặc dù $A$ không nhất thiết liên tục. Hệ thức cuối cùng @eq:sirm-kermack-final chỉ chứa $A$ qua $R_0 = \int A$. Miller đi tới cùng kết luận cho một lớp rộng các mô hình: quy mô cuối cùng phụ thuộc vào xác suất lây truyền, không phụ thuộc vào nhịp thời gian của nó [@miller2012]. Với mô hình SIR, @eq:sirm-kermack-final với $\int \Lambda_0 = R_0 i_0$ là @eq:sirm-final-relation. Với một lần lây nhiễm ban đầu nhỏ, chứng minh của @prop:sirm-final-equation lại áp dụng được, và cho @eq:sirm-final-size.

::: example ex:sirm-three-laws (Ba phân phối, một quy mô cuối cùng)
Lấy $R_0 = 2$ và ba nhân với đơn vị thời gian là một ngày. Thứ nhất, mô hình SIR với thời gian mắc bệnh trung bình 7 ngày, $A(\tau) = \frac27 e^{-\tau/7}$. Thứ hai, một bệnh kéo dài đúng 7 ngày, $A = \frac27$ trên $[0, 7)$ và bằng $0$ sau đó. Thứ ba, $A(\tau) = \frac{8}{49} \tau e^{-2\tau/7}$, mà @sec:sirm-growth-rate gọi là một phân phối gamma với tham số hình dạng 2 cho thời gian giữa hai ca. Cho tỉ phần $i_0 = 10^{-4}$ bị nhiễm tại thời điểm $0$, nên $\Lambda_0 = i_0 A$ và $s_0 = 1 - i_0$. Theo @eq:sirm-kermack-final, $s_\infty = 0.20315$ cho cả ba, tức là giá trị của @sec:sirm-opening. Ngày mà một nửa quần thể đã nhiễm thì khác nhau. Ngày này đến từ một nghiệm số của @eq:sirm-kermack-integral:

| Nhân | mũ | cố định 7 ngày | gamma |
| --- | --- | --- | --- |
| ngày có $s = 1/2$ | 63.5 | 39.5 | 75.9 |
| $s_\infty$ | 0.20315 | 0.20315 | 0.20315 |
:::

Chương trình giải @eq:sirm-kermack-integral trên một lưới. Giá trị mới $s(t)$ có mặt ở cả hai vế, với trọng số $h A(0)/2$, nên mỗi bước thực hiện bốn bước của một phép lặp điểm bất động. Phép thử `TestThreeLaws` của phần ví dụ so sánh giá trị cuối cùng cho ba nhân với `FinalSize`.

```go file=examples/C23/sir/sir.go region=kermack
// Kermack solves s(t) = s0 exp(-Phi0(t) - int_0^t a(t - u) (s0 - s(u)) du) on the grid t = k h
// by the trapezoid rule. Phi0 is the integral of lam0, and four steps find each new value.
func Kermack(a, lam0 func(float64) float64, s0, h float64, n int) []float64 {
    s, phi0 := make([]float64, n+1), 0.0
    s[0] = s0
    for k := 1; k <= n; k++ {
        phi0 += h / 2 * (lam0(float64(k-1)*h) + lam0(float64(k)*h))
        conv := 0.0
        for j := 1; j < k; j++ {
            conv += h * a(float64(k-j)*h) * (s0 - s[j])
        }
        s[k] = s[k-1]
        for range 4 {
            s[k] = s0 * math.Exp(-phi0-conv-h/2*a(0)*(s0-s[k]))
        }
    }
    return s
}
```

::: pitfall pit:sirm-no-seed (Một nghiệm mà lời giải không đi tới)
Nếu $\Lambda_0 = 0$ và $R_0 s_0 > 1$, @eq:sirm-kermack-final có một nghiệm dưới $1/R_0$, nhưng lời giải vẫn ở tại $s_0$: không có lần lây nhiễm ban đầu thì không có dịch bệnh. Nghiệm dưới $1/R_0$ là giới hạn của các giá trị cuối cùng khi lần lây nhiễm ban đầu dần tới $0$, không phải giá trị cuối cùng của mô hình không có lây nhiễm.
:::

::: check chk:sirm-kermack-mckendrick
1. Một người có khả năng lây nhiễm từ ngày 2 đến ngày 5 sau khi bị nhiễm, và trong thời gian đó lây nhiễm với tốc độ $\beta$. Tìm $A$ và $R_0$.
2. Chứng minh dùng tính bị chặn của $A$ ở bước nào, và dùng tính khả tích của nó ở bước nào?
3. Vì sao $\int_0^\infty \Lambda_0 = 0$ buộc $\Lambda_0 = 0$?
:::
