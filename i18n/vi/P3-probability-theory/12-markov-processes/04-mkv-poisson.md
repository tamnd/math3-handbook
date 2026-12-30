---
title: Quá trình Poisson
source: content/P3-probability-theory/12-markov-processes/04-mkv-poisson.md
source_hash: "d71dcddb"
translator: agent
reviewed_by: ""
---

Khách hàng đến một quầy tại các thời điểm ngẫu nhiên, trung bình ba người mỗi phút. Ta mô hình hóa các khoảng cách giữa họ bằng các thời gian mũ độc lập có trung bình $\frac13$ (P1, @def:exponential-law), và đếm số lần đến $N_t$ cho đến thời điểm $t$. Hàm Go `CountStats` chạy việc này $10^5$ lần trên $[0, 2]$ với hạt giống $3$. Số đếm $N_1$ có trung bình $3.0089$ và phương sai $2.9966$, và số đếm của hai phút có hiệp phương sai $-0.0068$. Tần suất của $N_1 = 0, \ldots, 5$ là
$$ 0.0488, \ 0.1487, \ 0.2237, \ 0.2240, \ 0.1679, \ 0.1019 , $$
so với các xác suất Poisson $e^{-3} 3^k / k!$, lần lượt là $0.0498$, $0.1494$, $0.2240$, $0.2240$, $0.1680$ và $0.1008$. Vậy các số đếm trông như có phân phối Poisson, với trung bình và phương sai $3$, và hai phút trông như độc lập.

::: definition def:mkv-poisson-process (Quá trình Poisson)
Cho $\lambda > 0$. Một **quá trình Poisson** cường độ $\lambda$ là một họ $(N_t)_{t \ge 0}$ các biến ngẫu nhiên nhận giá trị trong $\{0, 1, 2, \ldots\}$ sao cho

1. $N_0 = 0$, và mỗi quỹ đạo $t \mapsto N_t$ là tăng, liên tục phải, và chỉ tăng bằng các bước nhảy cỡ $1$;
2. với $0 \le t_0 < t_1 < \cdots < t_k$, các số gia $N_{t_1} - N_{t_0}, \ldots, N_{t_k} - N_{t_{k-1}}$ là độc lập;
3. $N_t - N_s \sim \operatorname{Poisson}(\lambda (t - s))$ với $s < t$.
:::

::: lean def:mkv-poisson-process
:::

Các phân phối hữu hạn chiều được xác định bởi phần 2 và 3, nên mọi quá trình Poisson cường độ $\lambda$ có cùng một phân phối trên các quỹ đạo. Cách xây dựng chính là cách của quầy hàng. Cho $G_1, G_2, \ldots$ độc lập với phân phối $\operatorname{Exp}(\lambda)$, cho $T_n = G_1 + \cdots + G_n$ là các thời điểm đến, với $T_0 = 0$, và đặt
$$ N_t = \#\{n \ge 1 : T_n \le t\} . $$ {#eq:mkv-gaps}
Theo luật mạnh, $T_n / n \to 1 / \lambda$, nên hầu chắc chắn $T_n \to \infty$ và $N_t$ hữu hạn với mỗi $t$. Phần 1 đúng trên biến cố này.

::: theorem thm:mkv-poisson-increments (Các số đếm có phân phối Poisson) {lean="none: chứng minh cần luật đồng thời của các thời điểm đến của quá trình dựng từ các khoảng mũ độc lập, mà thư viện này chưa tính"}
Quá trình @eq:mkv-gaps là một quá trình Poisson cường độ $\lambda$. Hơn nữa, với mỗi $t \ge 0$, quá trình dịch $N_{t+u} - N_t$, $u \ge 0$, là một quá trình Poisson cường độ $\lambda$ độc lập với $\mathcal{F}_t = \sigma(N_s : s \le t)$.
:::

::: proof
Vectơ $(G_1, \ldots, G_{n+1})$ có mật độ $\lambda^{n+1} e^{-\lambda (g_1 + \cdots + g_{n+1})}$ trên $(0, \infty)^{n+1}$. Ánh xạ tuyến tính sang $(T_1, \ldots, T_{n+1})$ có định thức $1$, nên $(T_1, \ldots, T_{n+1})$ có mật độ $\lambda^{n+1} e^{-\lambda t_{n+1}}$ trên $\{0 < t_1 < \cdots < t_{n+1}\}$. Cố định $t > 0$. Trên biến cố $\{N_t = n\}$, tức là $\{T_n \le t < T_{n+1}\}$, viết $T_{n+1} = t + R$. Khi đó vectơ $(T_1, \ldots, T_n, R, G_{n+2}, G_{n+3}, \ldots, G_{n+m})$ có mật độ
$$ \lambda^n e^{-\lambda t} \, \mathbf{1}_{\{0 < t_1 < \cdots < t_n < t\}} \cdot \lambda e^{-\lambda r} \cdot \prod_{j=2}^{m} \lambda e^{-\lambda g_{n+j}} $$ {#eq:mkv-poisson-density}
với $r > 0$ và $g_{n+j} > 0$. Trước hết lấy tích phân theo $r$ và các $g_{n+j}$: mỗi thừa số $\lambda e^{-\lambda r}$ và $\lambda e^{-\lambda g_{n+j}}$ có tích phân bằng $1$. Còn lại mật độ $\lambda^n e^{-\lambda t}$ trên đơn hình $\{0 < t_1 < \cdots < t_n < t\}$. Sau đó lấy tích phân trên đơn hình, vốn có thể tích $t^n / n!$. Ta được $\mathbb{P}(N_t = n) = \lambda^n e^{-\lambda t} \cdot t^n / n!$. Vậy $N_t \sim \operatorname{Poisson}(\lambda t)$.

Mật độ @eq:mkv-poisson-density là một tích. Vậy khi biết $N_t = n$, các thời gian $R, G_{n+2}, G_{n+3}, \ldots$ độc lập với phân phối $\operatorname{Exp}(\lambda)$, và độc lập với $(T_1, \ldots, T_n)$. Quá trình dịch có các thời điểm đến $R$, $R + G_{n+2}$, và cứ thế. Vậy nó được xây dựng theo @eq:mkv-gaps từ các khoảng cách mũ độc lập mới, và nó độc lập với $N_t$ và $(T_1, \ldots, T_{N_t})$. Các biến này xác định $N_s$ với mỗi $s \le t$, và chúng sinh ra $\mathcal{F}_t$. Điều này chứng minh khẳng định thứ hai. Phần 3 của @def:mkv-poisson-process suy ra từ đó, vì $N_t - N_s$ là số đếm đến thời điểm $t - s$ của quá trình dịch đi $s$. Với phần 2, áp dụng khẳng định thứ hai tại $t_{k-1}$: số gia cuối cùng độc lập với các số gia trước đó, vốn đo được đối với $\mathcal{F}_{t_{k-1}}$. Quy nạp theo $k$ hoàn tất chứng minh.
:::

Chứng minh còn cho nhiều hơn các số đếm. Trên $\{N_t = n\}$, mật độ của $(T_1, \ldots, T_n)$, sau khi lấy tích phân theo $R$, là $\lambda^n e^{-\lambda t}$ trên đơn hình, một hằng số. Chia cho $\mathbb{P}(N_t = n)$.

::: proposition prop:mkv-order-statistics (Các thời điểm đến khi biết số đếm) {lean="none: chứng minh cần mật độ đồng thời của các thời điểm đến, mà thư viện này chưa tính"}
Khi biết $N_t = n$, các thời điểm đến $(T_1, \ldots, T_n)$ có mật độ $n! / t^n$ trên $\{0 < t_1 < \cdots < t_n < t\}$. Đây là phân phối của $n$ điểm đều độc lập trên $[0, t]$, xếp theo thứ tự tăng dần.
:::

Thứ tự của $n$ điểm đều độc lập là đều trên $n!$ thứ tự, và vectơ đã sắp xếp có mật độ $n! / t^n$ trên đơn hình. Vậy cách thứ hai để xây dựng quá trình trên $[0, t]$ là rút $N_t \sim \operatorname{Poisson}(\lambda t)$, rồi rút $N_t$ điểm đều, và sắp xếp chúng. Mã Go xây dựng quá trình theo cả hai cách.

::: algorithm alg:mkv-poisson (Quá trình Poisson bằng các khoảng cách và bằng thống kê thứ tự) {lean="none: được các phép thử Go kiểm tra"}
```go file=examples/P3/markov/markov.go region=poisson
// PoissonByGaps returns the arrival times in [0, T] of a Poisson process of
// rate lambda, built from independent exponential gaps.
func PoissonByGaps(rng *rand.Rand, lambda, T float64) []float64 {
    var t []float64
    s := rng.ExpFloat64() / lambda
    for s <= T {
        t = append(t, s)
        s += rng.ExpFloat64() / lambda
    }
    return t
}

// PoissonByOrder returns the arrival times in [0, T] of a Poisson process of
// rate lambda: first the number N of arrivals, with the Poisson law of mean
// lambda T, then N uniform points of [0, T] in increasing order.
func PoissonByOrder(rng *rand.Rand, lambda, T float64) []float64 {
    n := PoissonSample(rng, lambda*T)
    t := make([]float64, n)
    for i := range t {
        t[i] = T * rng.Float64()
    }
    sort.Float64s(t)
    return t
}

// PoissonSample draws from the Poisson law of mean m by inversion of its
// distribution function.
func PoissonSample(rng *rand.Rand, m float64) int {
    u := rng.Float64()
    k, p := 0, math.Exp(-m)
    cdf := p
    for u > cdf && p > 0 {
        k++
        p *= m / float64(k)
        cdf += p
    }
    return k
}

```
:::

Với hạt giống $4$, phương pháp thứ hai cho trung bình $3.0026$, phương sai $3.0100$ và hiệp phương sai $0.0123$ cho các số đếm của phần mở đầu, và tần suất sai khác phân phối Poisson không quá $0.003$. @fig:mkv-poisson cho thấy các quỹ đạo của quá trình và phân phối của $N_{10}$, và @fig:mkv-order-statistics kiểm tra @prop:mkv-order-statistics.

::: figure fig:mkv-poisson {fig=p3-mkv-poisson width=1.0 panels=2}
Quá trình Poisson cường độ $1$ từ các khoảng cách mũ, từ hạt giống numpy $3$. (a) Ba quỹ đạo của $N_t$ trên $[0, 20]$, với đường thẳng $t$ nét đứt. (b) Tần suất của $N_{10}$ trong $10\,000$ lần chạy, với các xác suất của $\operatorname{Poisson}(10)$ được vẽ bằng các chấm.
:::

::: figure fig:mkv-order-statistics {fig=p3-mkv-order-statistics width=1.0 panels=2}
Các quá trình cường độ $10$ trên $[0, 1]$, từ hạt giống numpy $14$, chỉ được giữ lại khi $N_1 = 10$. Khoảng $0.127$ số lần chạy được giữ lại, so với $\mathbb{P}(N_1 = 10) = 0.125$. (a) Các thời điểm đến của tám lần chạy được giữ lại. (b) Các thời điểm đến của $10\,000$ lần chạy được giữ lại, gộp chung, với mật độ đều nét đứt. Khoảng cách Kolmogorov đến phân phối đều là $0.0036$.
:::

Luật số nhỏ cho cùng quá trình đó theo một con đường thứ hai. Chia $[0, t]$ thành $m$ đoạn có độ dài $t / m$, và trong mỗi đoạn đặt một lần đến với xác suất $\lambda t / m$, một cách độc lập. Số đếm trong $[0, t]$ có phân phối $\operatorname{Bin}(m, \lambda t / m)$, tiến tới $\operatorname{Poisson}(\lambda t)$ khi $m \to \infty$ (P1, @thm:poisson-limit). Số đếm trong các khoảng rời nhau dùng các đoạn rời nhau, nên chúng độc lập. Theo nghĩa này, một quá trình Poisson là giới hạn của nhiều cơ hội đến hiếm và độc lập.

::: check chk:mkv-poisson
1. Tìm $\mathbb{P}(T_1 > t)$ từ @eq:mkv-gaps và từ $N_t \sim \operatorname{Poisson}(\lambda t)$. Hai kết quả có khớp nhau không?
2. Tìm $\mathbb{E}[N_t N_s]$ với $s < t$. Gợi ý: $N_t = N_s + (N_t - N_s)$.
3. Khi biết $N_1 = 1$, phân phối của $T_1$ là gì? Khi biết $N_1 = 2$, $\mathbb{E}[T_1]$ bằng bao nhiêu?
:::
