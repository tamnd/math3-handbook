---
title: Martingale, thời điểm thoát và cực đại
source: content/P3-probability-theory/13-brownian-motion/06-brown-martingales.md
source_hash: "904f9053"
translator: agent
reviewed_by: ""
---

Cho một quỹ đạo xuất phát tại $0$ và dừng nó khi nó rời khoảng $(-1, 2)$. Hàm Go `ExitLeft` chạy $20\,000$ quỹ đạo lưới với bước lưới $1/1000$ từ hạt giống $8$. Một tỉ lệ $0.6663$ trong số đó rời khoảng tại $-1$, và thời điểm thoát trung bình là $2.0573$. Với bước ngẫu nhiên đơn giản trên các số nguyên, bài toán phá sản của con bạc cho xác suất $\frac{2}{1 + 2} = \frac23$ để rời khoảng tại $-1$ và thời gian trung bình $1 \cdot 2 = 2$ (phần 1 của @prop:mart-gambler-ruin). @fig:brown-exit cho thấy chuyển động Brown tuân theo cùng các quy luật này.

::: figure fig:brown-exit {fig=p3-brown-exit width=1.0 panels=2}
Các quỹ đạo Brown rời một khoảng, từ hạt giống numpy $9$. (a) Tám quỹ đạo lưới với bước lưới $1/2000$, chạy cho đến khi rời $(-1, 2)$, có một màu khi rời tại $2$ và một màu khác khi rời tại $-1$. (b) Với $a = 1$ và $b = 0.5, 1, \ldots, 4$, tỉ lệ trong $4000$ quỹ đạo lưới với bước lưới $1/400$ rời $(-a, b)$ tại $-a$, biểu diễn bằng các chấm, so với $b/(a + b)$.
:::

Một quỹ đạo lưới chỉ được kiểm tra tại các thời điểm lưới. Nó có thể rời khoảng giữa hai thời điểm như vậy rồi quay lại, nên lưới thấy sự thoát muộn. Điều này giải thích vì sao $2.0573$ lớn hơn $2$ một chút.

## Ba martingale

Đặt $\mathcal{F}_t = \sigma(B_u : u \le t)$. Như trong Chương 10, một quá trình $(X_t)$ thích nghi với $(\mathcal{F}_t)$ mà mỗi $X_t$ khả tích là một martingale nếu $\mathbb{E}[X_t \mid \mathcal{F}_s] = X_s$ với $s \le t$. Một thời điểm ngẫu nhiên $\tau$ là một thời điểm dừng nếu $\{\tau \le t\} \in \mathcal{F}_t$ với mọi $t$.

::: proposition prop:brown-martingales (Các martingale của chuyển động Brown)
Các quá trình $B_t$, $B_t^2 - t$ và, với mỗi $\theta \in \mathbb{R}$, $\exp(\theta B_t - \theta^2 t / 2)$ là các martingale đối với $(\mathcal{F}_t)$.
:::

::: proof
Mọi mômen của các biến chuẩn đều hữu hạn, nên mỗi biến đều khả tích. Cho $s < t$ và $D = B_t - B_s$. Theo phần 3 của @thm:brown-invariance, $D \sim N(0, t - s)$ độc lập với $\mathcal{F}_s$. Theo @prop:cexp-independent, $\mathbb{E}[D \mid \mathcal{F}_s] = 0$ và $\mathbb{E}[D^2 \mid \mathcal{F}_s] = t - s$. Vậy $\mathbb{E}[B_t \mid \mathcal{F}_s] = B_s$. Tiếp theo, $B_t^2 = B_s^2 + 2 B_s D + D^2$. Quy tắc lấy ra phần đã biết (phần 4 của @thm:cexp-properties) cho $\mathbb{E}[B_s D \mid \mathcal{F}_s] = B_s \, \mathbb{E}[D \mid \mathcal{F}_s] = 0$, nên $\mathbb{E}[B_t^2 \mid \mathcal{F}_s] = B_s^2 + t - s$. Cuối cùng, $e^{\theta B_t} = e^{\theta B_s} e^{\theta D}$ và $\mathbb{E} e^{\theta D} = e^{\theta^2 (t - s)/2}$, nên $\mathbb{E}[e^{\theta B_t} \mid \mathcal{F}_s] = e^{\theta B_s} e^{\theta^2 (t - s)/2}$.
:::

::: lean prop:brown-martingales
:::

## Thoát khỏi một khoảng

::: proposition prop:brown-exit (Thoát khỏi một khoảng)
Cho $a, b > 0$ và $\tau = \inf\{t \ge 0 : B_t \notin (-a, b)\}$. Khi đó $\tau < \infty$ hầu chắc chắn, và
$$ \mathbb{P}(B_\tau = -a) = \frac{b}{a + b} , \qquad \mathbb{E}[\tau] = ab . $$
:::

::: proof
Thời điểm $\tau$ là một thời điểm dừng, vì do tính liên tục, $\tau \le t$ khi và chỉ khi khoảng cách từ $B_q$ đến phần bù của $(-a, b)$ có infimum bằng $0$ trên các $q \le t$ hữu tỉ và $q = t$. Nếu $\lvert B_k - B_{k-1} \rvert \ge a + b$ với một $k \le n$ nào đó, thì quỹ đạo đã rời $(-a, b)$ trước thời điểm $n$. Các số gia này là các biến $N(0, 1)$ độc lập, nên $\mathbb{P}(\tau > n) \le (1 - p)^n$ với $p = \mathbb{P}(\lvert Z \rvert \ge a + b) > 0$. Do đó $\tau < \infty$ hầu chắc chắn.

Cố định $n$ và $N$, và đặt $\sigma_n = \lceil 2^n \tau \rceil / 2^n$, thời điểm lưới đầu tiên với bước lưới $2^{-n}$ tại hoặc sau $\tau$. Các giá trị $X_k = B_{k 2^{-n}}$ tạo thành một martingale đối với $\mathcal{G}_k = \mathcal{F}_{k 2^{-n}}$, và $X_k^2 - k 2^{-n}$ cũng vậy, theo @prop:brown-martingales. Thời điểm $2^n \sigma_n$ là một thời điểm dừng đối với $(\mathcal{G}_k)$, vì $\{\sigma_n \le k 2^{-n}\} = \{\tau \le k 2^{-n}\}$. Áp dụng định lý dừng tùy chọn tại thời điểm bị chặn $2^n (\sigma_n \wedge N)$ (phần 1 của @thm:mart-optional-stopping) cho
$$ \mathbb{E}\big[B_{\sigma_n \wedge N}\big] = 0 , \qquad \mathbb{E}\big[B_{\sigma_n \wedge N}^2\big] = \mathbb{E}[\sigma_n \wedge N] . $$
Khi $n \to \infty$, $\sigma_n \downarrow \tau$, nên $B_{\sigma_n \wedge N} \to B_{\tau \wedge N}$ do tính liên tục. Các biến này bị chặn bởi $\sup_{s \le N} \lvert B_s \rvert$, biến này bình phương khả tích theo @eq:brown-doob. Định lý hội tụ bị trội cho $\mathbb{E}[B_{\tau \wedge N}] = 0$ và $\mathbb{E}[B_{\tau \wedge N}^2] = \mathbb{E}[\tau \wedge N]$.

Bây giờ cho $N \to \infty$. Vì $\lvert B_{\tau \wedge N} \rvert \le \max(a, b)$ và $\tau < \infty$, định lý hội tụ bị trội ở vế trái và định lý hội tụ đơn điệu ở vế phải cho $\mathbb{E}[B_\tau] = 0$ và $\mathbb{E}[B_\tau^2] = \mathbb{E}[\tau]$. Đặt $q = \mathbb{P}(B_\tau = -a)$. Khi đó $-aq + b(1 - q) = 0$, nên $q = b/(a + b)$, và $\mathbb{E}[\tau] = a^2 q + b^2 (1 - q) = ab$.
:::

::: lean prop:brown-exit
:::

Chứng minh cho thấy một khuôn mẫu: dừng trên một lưới, dùng định lý rời rạc của Chương 10, và cho bước lưới tiến tới $0$ nhờ tính liên tục. Với một bước ngẫu nhiên có các bước bị chặn bởi $c$, @prop:mart-exit-time chỉ cho các cận của thời điểm thoát trung bình, vì bước ngẫu nhiên có thể nhảy vượt qua các đầu mút. Một quỹ đạo liên tục không có phần vượt quá, nên các cận trở thành một đẳng thức.

## Cực đại của một bước ngẫu nhiên

Phần mở đầu đã hỏi về $\mathbb{P}(\max_{t \le 1} B_t \ge 1)$. Với bước ngẫu nhiên đơn giản, nguyên lý phản xạ của D1, Chương 3 cho phân phối chính xác của cực đại $M_n = \max_{k \le n} S_k$. @fig:brown-reflection minh họa ý tưởng này.

::: figure fig:brown-reflection {fig=p3-brown-reflection width=0.9}
Nguyên lý phản xạ, từ hạt giống numpy $7$. Một bước ngẫu nhiên gồm $30$ bước đạt tới mức $a = 4$ tại thời điểm $T$ và kết thúc dưới $a$. Sau $T$, bước ngẫu nhiên phản xạ, vẽ bằng nét đứt, đi theo ảnh gương qua mức $a$, và nó kết thúc tại $2a - S_{30}$.
:::

::: theorem thm:brown-walk-reflection (Nguyên lý phản xạ cho bước ngẫu nhiên)
Cho $a \ge 0$ và $b \le a$ là các số nguyên. Khi đó
$$ \mathbb{P}(M_n \ge a, \, S_n = b) = \mathbb{P}(S_n = 2a - b) . $$
Do đó $\mathbb{P}(M_n \ge a) = \mathbb{P}(S_n \ge a) + \mathbb{P}(S_n > a)$ và $\mathbb{P}(M_n = a) = \mathbb{P}(S_n = a) + \mathbb{P}(S_n = a + 1)$.
:::

::: proof
Với một quỹ đạo $(s_0, \ldots, s_n)$ có $\max_k s_k \ge a$, gọi $T$ là $k$ đầu tiên với $s_k = a$. Đặt $s'_k = s_k$ với $k \le T$ và $s'_k = 2a - s_k$ với $k > T$. Quỹ đạo mới cũng đến $a$ lần đầu tại $T$, nên ánh xạ này là nghịch đảo của chính nó. Nó là một song ánh trên các quỹ đạo có cực đại ít nhất bằng $a$, và nó biến điểm cuối $b$ thành $2a - b$. Mỗi quỹ đạo trong $2^n$ quỹ đạo có xác suất $2^{-n}$. Vậy các quỹ đạo có $M_n \ge a$ và $S_n = b$ có khả năng như các quỹ đạo có $M_n \ge a$ và $S_n = 2a - b$. Vì $2a - b \ge a$, điều kiện thứ hai kéo theo điều kiện thứ nhất, và công thức được suy ra. Lấy tổng theo $b < a$ cho $\mathbb{P}(M_n \ge a, S_n < a) = \mathbb{P}(S_n > a)$, từ đó có công thức thứ hai. Công thức thứ ba là hiệu của công thức thứ hai tại $a$ và tại $a + 1$.
:::

::: lean thm:brown-walk-reflection
:::

Đây là D1, @thm:reflection-principle, phát biểu bằng ngôn ngữ của bước ngẫu nhiên. Với $n = 10$, hàm Go `WalkMaxCount` duyệt qua tất cả $1024$ quỹ đạo. Số quỹ đạo có $M_{10} = 0, 1, \ldots, 10$ là $252, 210, 210, 120, 120, 45, 45, 10, 10, 1, 1$, đúng như công thức thứ ba dự đoán: $\binom{10}{5}$, rồi $\binom{10}{6}$ hai lần, và cứ thế tiếp tục.

::: algorithm alg:brown-walk-max (Phân phối của cực đại của một bước ngẫu nhiên) {lean="none: được các phép thử Go kiểm tra"}
```go file=examples/P3/brownian/brownian.go region=walkmax
// WalkMaxLaw returns P(M_n = a) for a = 0, ..., n, where M_n is the maximum
// of S_0 = 0, S_1, ..., S_n. By the reflection principle P(M_n >= a) equals
// P(S_n >= a) + P(S_n > a), so P(M_n = a) = P(S_n = a) + P(S_n = a + 1).
func WalkMaxLaw(n int) []float64 {
    s := WalkLaw(n)
    at := func(x int) float64 {
        if x > n {
            return 0
        }
        return s[x+n]
    }
    m := make([]float64, n+1)
    for a := 0; a <= n; a++ {
        m[a] = at(a) + at(a+1)
    }
    return m
}

```
:::

Chia cho $\sqrt{n}$. Theo định lý giới hạn trung tâm (@thm:chf-clt), $\mathbb{P}(S_n > x\sqrt{n}) \to 1 - \Phi(x)$. Mỗi giá trị đơn lẻ có $\mathbb{P}(S_n = k) \le \binom{n}{\lfloor n/2 \rfloor} 2^{-n} \to 0$. Vậy
$$ \mathbb{P}\big(M_n \ge x \sqrt{n}\big) \to 2\big(1 - \Phi(x)\big) = \mathbb{P}(\lvert Z \rvert \ge x) , $$ {#eq:brown-walk-max-limit}
và $M_n / \sqrt{n} \Rightarrow \lvert Z \rvert$. Với $x = 1$, các giá trị chính xác từ `WalkMaxLaw` là $0.3197$ với $n = 100$, và $0.3173$ với $n = 10^4$ và $n = 10^6$. Giới hạn là $2(1 - \Phi(1)) = 0.3173$. @fig:brown-maximum so sánh phân phối của $M_n / \sqrt{n}$ với phân phối của $\lvert Z \rvert$.

::: figure fig:brown-maximum {fig=p3-brown-maximum width=1.0 panels=2}
Cực đại của một bước ngẫu nhiên, từ hạt giống numpy $8$. (a) Một biểu đồ tần suất của $M_n / \sqrt{n}$ cho $20\,000$ bước ngẫu nhiên gồm $n = 900$ bước, với các ô có độ rộng $0.2$, mỗi ô chứa sáu giá trị của $M_n$, so với mật độ $2\varphi(x)$ của $\lvert Z \rvert$. (b) Đuôi chính xác $\mathbb{P}(M_n \ge x\sqrt{n})$ với $n = 100$ từ @thm:brown-walk-reflection, biểu diễn bằng các chấm, so với $2(1 - \Phi(x))$.
:::

Cùng phân phối này đúng cho chuyển động Brown, dưới dạng của Bachelier.

::: proposition prop:brown-maximum (Cực đại của chuyển động Brown)
Với $a > 0$ và $t > 0$,
$$ \mathbb{P}\Big(\max_{s \le t} B_s \ge a\Big) = 2 \, \mathbb{P}(B_t \ge a) = \mathbb{P}(\lvert B_t \rvert \ge a) . $$
:::

::: lean prop:brown-maximum
:::

Ta phát biểu kết quả này mà không chứng minh. Một cách chứng minh là phản xạ quỹ đạo Brown tại lần đầu đến $a$, và cần tính Markov mạnh của P4. Một cách khác đi từ bước ngẫu nhiên sang chuyển động Brown nhờ định lý Donsker trong @sec:brown-next. Theo @eq:brown-max-scaling, chỉ cần xét $t = 1$, và khi đó công thức là giới hạn trong @eq:brown-walk-max-limit.

::: check chk:brown-martingales
1. Tìm $\mathbb{P}(B_\tau = 3)$ và $\mathbb{E}[\tau]$ cho sự thoát khỏi $(-1, 3)$.
2. Dùng công thức thứ ba của @thm:brown-walk-reflection để tìm $\mathbb{P}(M_4 = 1)$, và kiểm tra lại bằng cách liệt kê $16$ quỹ đạo.
3. Dùng @prop:brown-maximum để tìm $\mathbb{P}(\max_{s \le 4} B_s \ge 2)$ theo $\Phi$.
:::
