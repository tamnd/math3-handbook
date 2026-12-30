---
title: Phép nghiêng mũ
source: content/P3-probability-theory/08-large-deviations/04-ldev-tilting.md
source_hash: "09db6e74"
translator: agent
reviewed_by: ""
---

Một biến cố hiếm dưới một phân phối có thể là một biến cố điển hình dưới một phân phối khác. Mục này thay đổi phân phối của mỗi số hạng sao cho trung bình hiếm trở thành trung bình kỳ vọng, và ghi lại cái giá phải trả bằng một hàm mật độ. Đây là phép nghiêng của @eq:pexp-tilt, áp dụng cho từng số hạng của một tổng.

## Một đồng xu làm cho biến cố hiếm trở thành điển hình

Với một đồng xu cân đối, $600$ lần ra mặt ngửa trong $1000$ lần tung là hiếm. Với một đồng xu có xác suất ra mặt ngửa $0.6$, điều đó là điển hình: chương trình Go cho $\mathbb{P}(S_{100} \ge 60) = 0.54329$ và $\mathbb{P}(S_{1000} \ge 600) = 0.51373$ với đồng xu đó. So sánh hai đồng xu trên một lần tung với kết quả $h \in \{0, 1\}$:
$$ \frac{0.6^h \, 0.4^{1 - h}}{0.5} = \frac{e^{\theta h}}{M(\theta)} , \qquad \theta = \log 1.5 = 0.405465 , \quad M(\theta) = \frac{1 + e^\theta}{2} = 1.25 . $$
Quả thật $e^\theta / M(\theta) = 1.2$ và $1/M(\theta) = 0.8$. Vậy đồng xu lệch là đồng xu cân đối với hàm mật độ $e^{\theta h - \Lambda(\theta)}$, trong đó $\Lambda(\theta) = \log 1.25$. Với $n$ lần tung độc lập, các hàm mật độ nhân với nhau, và đồng xu lệch có hàm mật độ $e^{\theta S_n - n\Lambda(\theta)}$ trên các dãy độ dài $n$.

Ký hiệu $\mathbb{P}_\theta$ cho đồng xu lệch và $W = e^{-\theta S_n + n\Lambda(\theta)}$ cho hàm mật độ nghịch đảo. Khi đó
$$ \mathbb{P}(S_n \ge 0.6 n) = \mathbb{E}_\theta\big[ W \, \mathbf{1}\{S_n \ge 0.6n\} \big] . $$ {#eq:ldev-coin-tilt}
Trên biến cố đó, $S_n \ge 0.6n$ và $\theta > 0$, nên $W \le e^{-n(0.6\theta - \Lambda(\theta))} = e^{-n I(0.6)}$, vì $\theta = \log 1.5$ là điểm đạt cực đại của @ex:lln-chernoff-coin. Điều này lại cho cận Chernoff. Cận dưới của @sec:ldev-cramer đến từ cùng công thức đó: dưới $\mathbb{P}_\theta$, biến cố có xác suất gần $\frac12$, và $W$ không nhỏ hơn $e^{-nI(0.6)}$ nhiều trên một phần của biến cố.

## Các phân phối nghiêng

::: definition def:ldev-tilted (Phân phối nghiêng)
Cho $X$ có phân phối $\mu$ và hàm sinh tích lũy $\Lambda$, và cho $\theta \in D_\Lambda$. **Phân phối nghiêng** của $\mu$ với tham số $\theta$ là
$$ \mu_\theta(dy) = e^{\theta y - \Lambda(\theta)} \, \mu(dy) . $$
Việc chuyển từ $\mu$ sang $\mu_\theta$ được gọi là **phép nghiêng mũ**.
:::

::: lean def:ldev-tilted
:::

Hàm mật độ $e^{\theta y - \Lambda(\theta)}$ dương và có tích phân $\mathbb{E}[e^{\theta X}] e^{-\Lambda(\theta)} = 1$, nên $\mu_\theta$ là một độ đo xác suất. Nó là phân phối của $X$ dưới phép đổi xác suất với hàm mật độ $Z_\theta = e^{\theta X}/M(\theta)$ của @eq:pexp-tilt, theo phần 3 của @prop:pexp-change-law. Khi $\theta > 0$, nó dời khối lượng sang phải, và khi $\theta < 0$, nó dời sang trái.

::: proposition prop:ldev-tilted-mean (Phân phối nghiêng và kỳ vọng của nó)
Cho $\theta$ là một điểm trong của $D_\Lambda$.

1. $\mu_\theta$ có hàm sinh tích lũy $t \mapsto \Lambda(\theta + t) - \Lambda(\theta)$, kỳ vọng $\Lambda'(\theta)$ và phương sai $\Lambda''(\theta)$.
2. Cho $X_1, \ldots, X_n$ độc lập cùng phân phối $\mu$ dưới $\mathbb{P}$, và cho $\mathbb{P}_\theta$ có hàm mật độ $e^{\theta S_n - n\Lambda(\theta)}$ đối với $\mathbb{P}$. Dưới $\mathbb{P}_\theta$, các biến $X_1, \ldots, X_n$ độc lập cùng phân phối $\mu_\theta$.
3. Với mỗi biến cố $A$ chỉ phụ thuộc vào $X_1, \ldots, X_n$, ta có $\mathbb{P}(A) = \mathbb{E}_\theta\big[ e^{-\theta S_n + n\Lambda(\theta)} \mathbf{1}_A \big]$.
4. Nếu $X$ không hầu chắc chắn bằng hằng số, thì $\Lambda'' > 0$ trên phần trong của $D_\Lambda$, và $\Lambda'$ tăng ngặt ở đó.
:::

::: proof
1. $\int e^{ty} e^{\theta y - \Lambda(\theta)} \, \mu(dy) = e^{\Lambda(\theta + t) - \Lambda(\theta)}$, hữu hạn khi $t$ gần $0$. Theo phần 3 của @prop:ldev-convex áp dụng cho $\mu_\theta$, kỳ vọng và phương sai là hai đạo hàm đầu tiên tại $t = 0$, tức là $\Lambda'(\theta)$ và $\Lambda''(\theta)$.
2. Hàm mật độ là một tích: $e^{\theta S_n - n\Lambda(\theta)} = \prod_{i=1}^n e^{\theta X_i - \Lambda(\theta)}$. Với các tập Borel $B_1, \ldots, B_n$, tính độc lập dưới $\mathbb{P}$ (@thm:expectation-product-independent) cho
$$ \mathbb{P}_\theta(X_1 \in B_1, \ldots, X_n \in B_n) = \prod_{i=1}^n \mathbb{E}\big[ e^{\theta X_i - \Lambda(\theta)} \mathbf{1}_{B_i}(X_i) \big] = \prod_{i=1}^n \mu_\theta(B_i) . $$
Các tích của tập Borel xác định phân phối đồng thời, nên phân phối đồng thời dưới $\mathbb{P}_\theta$ là tích của $n$ bản sao của $\mu_\theta$.
3. Hàm mật độ dương, nên theo phần 2 của @prop:pexp-change-law, $\mathbb{P}$ có hàm mật độ $e^{-\theta S_n + n\Lambda(\theta)}$ đối với $\mathbb{P}_\theta$.
4. $\mu_\theta$ và $\mu$ có cùng các tập có độ đo không, vì hàm mật độ dương. Vậy $\mu_\theta$ là một khối lượng điểm chỉ khi $\mu$ là một khối lượng điểm, và trong trường hợp còn lại, phương sai $\Lambda''(\theta)$ của nó dương.
:::

::: lean prop:ldev-tilted-mean
:::

Vậy phép nghiêng với $\Lambda'(\theta) = x$ biến $x$ thành kỳ vọng, và theo luật số lớn, trung bình mẫu tập trung tại $x$ dưới $\mathbb{P}_\theta$. Theo phần 4, có nhiều nhất một $\theta$ như vậy. Các phân phối nghiêng của bốn phân phối trong @prop:ldev-rate-table lại thuộc cùng các họ đó:

| phân phối $\mu$ | phân phối nghiêng $\mu_\theta$ | kỳ vọng $\Lambda'(\theta)$ |
| --- | --- | --- |
| Bernoulli, $p$ | Bernoulli, $pe^\theta / (1 - p + pe^\theta)$ | $pe^\theta / (1 - p + pe^\theta)$ |
| Poisson, $\lambda$ | Poisson, $\lambda e^\theta$ | $\lambda e^\theta$ |
| chuẩn, $(m, \sigma^2)$ | chuẩn, $(m + \sigma^2\theta, \sigma^2)$ | $m + \sigma^2\theta$ |
| mũ, $\lambda$ | mũ, $\lambda - \theta$, với $\theta < \lambda$ | $1/(\lambda - \theta)$ |

Với phân phối chuẩn, $e^{\theta y - m\theta - \sigma^2\theta^2/2} e^{-(y - m)^2/(2\sigma^2)} = e^{-(y - m - \sigma^2\theta)^2/(2\sigma^2)}$, đẳng thức này cho thấy kỳ vọng bị dịch chuyển. Các trường hợp khác tương tự, và @exr:ldev-poisson-tilt yêu cầu bạn làm trường hợp Poisson.

Một con xúc xắc không có họ nào như vậy. Phân phối nghiêng của nó có các khối lượng $e^{\theta k}/\sum_{j=1}^6 e^{\theta j}$, và kỳ vọng $4$ cần $\theta = 0.174629$, lấy từ hàm Go `Gibbs`. Khi đó các khối lượng là $0.1031$, $0.1227$, $0.1461$, $0.1740$, $0.2072$ và $0.2468$, như ở hình (a) của @fig:ldev-tilting.

::: figure fig:ldev-tilting {fig=p3-ldev-tilting width=1.0 panels=2}
Phép nghiêng mũ. (a) Con xúc xắc cân đối (các cột chỉ có viền) và phân phối nghiêng của nó với kỳ vọng $4$ (các cột tô bóng), với các khối lượng $e^{\theta k}/\sum_j e^{\theta j}$ khi $\theta = 0.1746$. (b) Phân phối của số lần ra mặt ngửa $S_{100}$ với đồng xu cân đối (các chấm) và với phép nghiêng của nó có xác suất ra mặt ngửa $0.6$ (các vòng tròn). Biến cố $S_{100} \ge 60$, tại hoặc bên phải đường nét đứt, có xác suất $0.028$ dưới phân phối thứ nhất và $0.543$ dưới phân phối thứ hai.
:::

## Một mô phỏng có nghiêng

Công thức @eq:ldev-coin-tilt cho một cách mô phỏng một biến cố hiếm. Tung đồng xu lệch $n$ lần, và ghi lại $W \mathbf{1}\{S_n \ge 0.6n\}$. Trung bình của các giá trị ghi lại này qua nhiều lần chạy ước lượng $\mathbb{P}(S_n \ge 0.6n)$ dưới đồng xu cân đối, vì kỳ vọng của mỗi giá trị ghi lại chính là xác suất đó. Phương pháp thông thường tung đồng xu cân đối và đếm số lần chạy có $S_n \ge 0.6n$.

::: algorithm alg:ldev-tilted (Một đuôi hiếm bằng phân phối nghiêng) {lean="none: được các phép thử Go kiểm tra"}
```go file=examples/P3/largedev/largedev.go region=tilted
// TiltedCoinTail estimates P(S_n >= x n) for a coin with success probability
// p < x by importance sampling. It tosses a coin with success probability x,
// the tilted law with theta = log(x(1-p)/(p(1-x))), and weights each hit by
// the likelihood ratio exp(-theta S + n cgf(theta)). It returns the estimate
// and its relative standard error.
func TiltedCoinTail(rng *rand.Rand, n int, x, p float64, samples int) (float64, float64) {
    k := Threshold(n, x)
    theta := math.Log(x * (1 - p) / (p * (1 - x)))
    lam := math.Log(1 - p + p*math.Exp(theta))
    sum, sum2 := 0.0, 0.0
    for s := 0; s < samples; s++ {
        h := heads(rng, n, x)
        if h >= k {
            w := math.Exp(-theta*float64(h) + float64(n)*lam)
            sum += w
            sum2 += w * w
        }
    }
    m := sum / float64(samples)
    v := sum2/float64(samples) - m*m
    return m, math.Sqrt(v/float64(samples)) / m
}

```
:::

Với $10^4$ lần chạy cho mỗi phương pháp và hạt giống $n$, chương trình Go cho:

| $n$ | chính xác | thông thường | sai số tương đối | nghiêng | sai số tương đối |
| --- | --- | --- | --- | --- | --- |
| $100$ | $0.028444$ | $0.0275$ | $0.060$ | $0.0281$ | $0.015$ |
| $500$ | $4.4700 \times 10^{-6}$ | $0$ | (không trúng lần nào) | $4.5779 \times 10^{-6}$ | $0.022$ |
| $1000$ | $1.3642 \times 10^{-10}$ | $0$ | (không trúng lần nào) | $1.3758 \times 10^{-10}$ | $0.026$ |

Sai số tương đối là độ lệch chuẩn ước lượng của trung bình, chia cho trung bình. Phương pháp thông thường cần khoảng $1/p$ lần chạy cho một lần trúng, tức là $7 \times 10^9$ lần chạy khi $n = 1000$. Phương pháp nghiêng có sai số vài phần trăm với $10^4$ lần chạy cho mỗi $n$. @sec:ldev-uses giải thích vì sao sai số vẫn nhỏ khi $n$ tăng.

::: check chk:ldev-tilting
1. Tìm phân phối nghiêng của phân phối mũ với cường độ $1$ có kỳ vọng $2$, và $\theta$ tương ứng.
2. Chứng minh rằng phân phối nghiêng của $\mu_\theta$ với tham số $t$ là $\mu_{\theta + t}$.
3. Trong @eq:ldev-coin-tilt, $W$ bằng bao nhiêu khi có đúng $S_n = 0.6n$? Tính nó với $n = 100$.
:::
